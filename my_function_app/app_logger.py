import logging
from enum import Enum
from typing import Optional, Dict, Any
from jsonformatter import JsonFormatter

logger = logging.getLogger("app")

class LogLevel(Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    DEBUG = "DEBUG"

def log(
    *,
    level: LogLevel,
    message: str,
    component: Optional[str] = None,
    event: Optional[str] = None,
    function_name: Optional[str] = None,
    correlation_id: Optional[str] = None,
    data: Optional[Dict[str, Any]] = None,
):
    custom_dimensions = {
        "component": component,
        "event": event,
        "function_name": function_name,
        "correlation_id": correlation_id,
    }

    if data:
        for k, v in data.items():
            custom_dimensions[f"data.{k}"] = v

    # Remove None values
    custom_dimensions = {
        k: v for k, v in custom_dimensions.items() if v is not None
    }

    extra = {
        "custom_dimensions": custom_dimensions
    }

    if level == LogLevel.INFO:
        logger.info(message, extra=extra)
    elif level == LogLevel.WARNING:
        logger.warning(message, extra=extra)
    elif level == LogLevel.ERROR:
        logger.error(message, extra=extra)
    elif level == LogLevel.DEBUG:
        logger.debug(message, extra=extra)


LOG_CONFIG = {
    "version":1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {
            "class": "jsonformatter.JsonFormatter",
            "format": "%(asctime)s %(levelname)s %(message)s %(custom_dimensions)s"
        },
        "standard": {
            "format": "%(asctime)s %(levelname)s %(message)s"
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "json"
        }
    },
    "loggers": {
        "app": {
            "handlers": ["console"],
            "level": "DEBUG",
            "propagate": False
        }
    }
}