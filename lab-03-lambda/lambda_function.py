import json
from datetime import datetime, timezone


def lambda_handler(event, context):
    # In production I would not print the whole event: an HTTP event carries
    # the caller's IP address, which is personal data.
    print("event received", json.dumps(event))
    body = {
        "message": "Hello from Lambda",
        "time": datetime.now(timezone.utc).isoformat(),
    }
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
