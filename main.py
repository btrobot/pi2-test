"""Pi5 离线双语语音交互系统 - 入口"""
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    logger.info("Pi5 离线翻译系统启动中...")
    # TODO: T-APP-02 实现 CLI 交互入口
    logger.info("系统就绪")


if __name__ == "__main__":
    main()
