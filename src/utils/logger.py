"""
Structured logging setup.
"""

import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    """
    Formatter that outputs JSON strings after parsing the LogRecord.
    """
    def format(self, record: logging.LogRecord) -> str:
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "name": record.name,
            "message": record.getMessage(),
        }

        # Add any extra attributes passed to the logger
        if hasattr(record, 'extra'):
            log_record.update(record.extra)
            
        # Optional: Add specific keys from record.__dict__ if they aren't standard
        for key, value in record.__dict__.items():
            if key not in ['args', 'asctime', 'created', 'exc_info', 'exc_text', 'filename',
                           'funcName', 'id', 'levelname', 'levelno', 'lineno', 'module',
                           'msecs', 'message', 'msg', 'name', 'pathname', 'process',
                           'processName', 'relativeCreated', 'stack_info', 'thread', 'threadName', 'extra']:
                log_record[key] = value

        if record.exc_info:
            log_record["exc_info"] = self.formatException(record.exc_info)

        return json.dumps(log_record)

def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """
    Creates or retrieves a logger with the JSON formatter.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid duplicating handlers
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(JSONFormatter())
        logger.addHandler(handler)

    return logger
