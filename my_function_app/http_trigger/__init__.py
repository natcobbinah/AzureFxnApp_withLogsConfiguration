import azure.functions as func
import uuid

from logging_setup import setup_logging
from startup import setup_telemetry
from app_logger import log, LogLevel

# Initialize once per worker
setup_telemetry()

def main(req: func.HttpRequest) -> func.HttpResponse:
    
    correlation_id = str(uuid.uuid4())

    log(
        level=LogLevel.INFO,
        message={"test":"HTTP request received"},
        component="HttpTrigger",
        event="RequestReceived",
        function_name="HttpTrigger.main",
        correlation_id=correlation_id,
        data={
            "method": req.method,
            "url": req.url
        }
    )

    name = req.params.get("name", "anonymous")

    log(
        level=LogLevel.INFO,
        message={"test":"Processing request"},
        component="HttpTrigger",
        event="Processing",
        function_name="HttpTrigger.main",
        correlation_id=correlation_id,
        data={"name": name}
    )

    return func.HttpResponse(
        f"Hello {name}",
        status_code=200
    )
