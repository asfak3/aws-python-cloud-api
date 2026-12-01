
import json


def lambda_handler(event, context):
    path = event.get("rawPath", "/")

    if path == "/health":
        result = {
            "status": "healthy",
            "message": "Python API is running on AWS Lambda"
        }

    elif path == "/":
        result = {
            "application": "AWS Python Cloud API",
            "version": "1.0",
            "message": "Welcome to my cloud project!"
        }

    else:
        return {
            "statusCode": 404,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "Not found"})
        }

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(result)
    }
