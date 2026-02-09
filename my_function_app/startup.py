# startup.py
from azure.monitor.opentelemetry import configure_azure_monitor
import logging.config
#from my_function_app.app_logger import LOG_CONFIG

def setup_telemetry():
    # Configure OpenTelemetry to send logs to Application Insights
    configure_azure_monitor(
        logging_enable=True,
        # tracing_enable=True
    )

    logging.getLogger().setLevel(logging.INFO)

    # Apply logging config (console + jsonformatter)
    #logging.config.dictConfig(LOG_CONFIG)
