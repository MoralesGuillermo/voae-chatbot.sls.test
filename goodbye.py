import json


def goodbye(event, context):
    body = {
        "message": "Goodbye world! Your function executed successfully!",
    }

    response = {"statusCode": 200, "body": json.dumps(body)}

    return response
