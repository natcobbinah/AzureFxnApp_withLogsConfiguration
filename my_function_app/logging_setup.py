import logging
from azure.monitor.opentelemetry import configure_azure_monitor

def setup_logging():
    # Initialize Azure Monitor OpenTelemetry
    configure_azure_monitor(
        logging_enable=True,
        # tracing_enable=True,
        # metrics_enable=False
    )

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # Azure Functions already captures stdout,
    # so we only need a StreamHandler
    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(message)s"
    )
    handler.setFormatter(formatter)

    # Avoid duplicate handlers
    if not root_logger.handlers:
        root_logger.addHandler(handler)
