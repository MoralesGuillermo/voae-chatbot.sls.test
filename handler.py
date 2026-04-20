import json


def hello(event, context):
    body = {
        "message": "Go Serverless v4.0! Your function executed successfully!",
    }

    response = {"statusCode": 200, "body": json.dumps(body)}

    return response


def goodbye(event, context):
    body = {
        "message": "Goodbye world! Your function executed successfully!",
    }

    response = {"statusCode": 200, "body": json.dumps(body)}

    return response



def ws(event, context):
    body = {
        "message": "Go Serverless v4.0! Your function executed successfully!",
    }

    response = {"statusCode": 200, "body": json.dumps(body)}

    return response
