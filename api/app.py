"""Flask 应用工厂 — Pi5 离线翻译系统 HTTP 服务"""

# 1. Standard library
import logging

# 2. Third-party
from flask import Flask, jsonify, render_template, request

logger = logging.getLogger(__name__)


def create_app(config: dict) -> Flask:
    """创建并配置 Flask 应用。

    Args:
        config: 应用配置字典（来自 default.yaml）。

    Returns:
        配置好的 Flask 实例。
    """
    app = Flask(__name__)
    app.config["APP_CONFIG"] = config

    # 注册蓝图
    from api.history_routes import history_bp
    from api.recording_routes import recording_bp

    app.register_blueprint(history_bp)
    app.register_blueprint(recording_bp)

    @app.route("/", methods=["GET"])
    def index() -> str:
        """渲染 Web UI 首页"""
        return render_template("index.html")

    @app.route("/api/health", methods=["GET"])
    def health() -> tuple:
        """系统健康检查"""
        return jsonify({"status": "ok"}), 200

    @app.route("/api/translate", methods=["POST"])
    def translate() -> tuple:
        """触发翻译流水线。

        请求体 JSON 字段：
          - mode (int): 翻译模式 1~4
          - text (str): 待翻译文本（可为空，空时走 ASR 输入）
          - source_lang (str): 源语言代码
          - target_lang (str): 目标语言代码
        """
        body = request.get_json(silent=True) or {}
        mode = body.get("mode")
        text = body.get("text", "")
        source_lang = body.get("source_lang", "")
        target_lang = body.get("target_lang", "")

        if mode not in (1, 2, 3, 4):
            return jsonify({"error": "mode 必须为 1~4"}), 400

        try:
            cfg = app.config["APP_CONFIG"]
            from pipeline.runner import PipelineRunner  # type: ignore[import]

            runner = PipelineRunner(cfg)
            result = runner.run(
                mode=mode,
                text=text,
                source_lang=source_lang,
                target_lang=target_lang,
            )
            return jsonify({"result": result}), 200
        except Exception as e:
            logger.error("翻译失败: mode=%s, error=%s", mode, str(e))
            return jsonify({"error": "翻译失败: " + str(e)}), 500

    @app.route("/api/record", methods=["POST"])
    def record() -> tuple:
        """触发一次录音并保存。"""
        try:
            cfg = app.config["APP_CONFIG"]
            from pipeline.runner import PipelineRunner  # type: ignore[import]

            runner = PipelineRunner(cfg)
            runner.record()
            return jsonify({"message": "录音完成"}), 200
        except Exception as e:
            logger.error("录音失败: error=%s", str(e))
            return jsonify({"error": "录音失败: " + str(e)}), 500

    logger.info("Flask 应用初始化完成")
    return app


def run_server(config: dict) -> None:
    """启动 Flask 开发服务器。

    Args:
        config: 应用配置字典。
    """
    app = create_app(config)
    api_cfg = config.get("api", {})
    host = api_cfg.get("host", "0.0.0.0")
    port = api_cfg.get("port", 5000)
    logger.info("启动 API 服务器: host=%s, port=%d", host, port)
    app.run(host=host, port=port)
