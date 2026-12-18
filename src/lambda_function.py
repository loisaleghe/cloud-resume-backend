import json
import os
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

def lambda_handler(event, context):
    method = event["requestContext"]["http"]["method"]

    if method == "POST":
        response = table.update_item(
            Key={"id":"visitors"},
            UpdateExpression="ADD #c :inc",
            ExpressionAttributeNames={"#c":"count"},
            ExpressionAttributeValues={":inc":1},
            ReturnValues="UPDATED_NEW"
        )
        count = int(response["Attributes"]["count"])
    elif method == "GET":
        response = table.get_item(Key={"id":"visitors"})
        count = int(response.get("Item", {}).get("count", 0))
    else:
        return{
            'statusCode': 405,
            'headers':{'Content-Type': "application/json"},
            'body': json.dumps({"error": "Method not allowed"})
        }

    return {
        'statusCode': 200,
        'headers':{'Content-Type': "application/json"},
        'body': json.dumps({"count": count})
    }
