\"\"\"日志配置工具。\"\"\"
import logging
import os
from datetime import datetime


def setup_logger(name: str, log_dir: str = "./logs") -> logging.Logger:
    \"\"\"创建带时间戳的 logger。

    Args:
        name: logger 名称
        log_dir: 日志目录

    Returns:
        配置好的 Logger 实例
    \"\"\"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs(log_dir, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # 文件 handler
    fh = logging.FileHandler(
        os.path.join(log_dir, f"{name}_{timestamp}.log")
    )
    fh.setLevel(logging.INFO)

    # 控制台 handler
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    fh.setFormatter(formatter)
    ch.setFormatter(formatter)

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger
