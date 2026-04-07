"""Flask 应用工厂 — Pi5 离线翻译系统 HTTP 服务"""

# 1. Standard library
import logging

# 2. Third-party
from flask import Flask, jsonify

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

    @app.route("/api/health", methods=["GET"])
    def health() -> tuple:
        """系统健康检查"""
        return jsonify({"status": "ok"}), 200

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
