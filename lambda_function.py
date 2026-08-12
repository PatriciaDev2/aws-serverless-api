import json


def lambda_handler(event, context):
    response = {
        "status": "success",
        "message": "Hello from my AWS serverless API!",
        "service": "AWS Lambda"
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response)
    }
