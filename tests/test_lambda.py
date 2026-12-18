import importlib
import json

import boto3
import pytest
from moto import mock_aws

@pytest.fixture
def lambda_module(monkeypatch):
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ca-central-1")
    monkeypatch.setenv("TABLE_NAME", "visitor-counter")

    with mock_aws():
        dynamodb = boto3.resource("dynamodb")
        table = dynamodb.create_table(
            TableName="visitor-counter",
            KeySchema=[{"AttributeName": "id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )
        table.put_item(Item={"id": "visitors", "count": 5}) 

        import src.lambda_function as lambda_function
        importlib.reload(lambda_function)

        yield lambda_function, table


def make_event(method):
    return {"requestContext": {"http": {"method": method}}}


def test_post_increments_count(lambda_module):
   module, table = lambda_module
   result = module.lambda_handler(make_event("POST"), None) 

   assert result["statusCode"] == 200
   assert json.loads(result["body"])["count"] == 6

def test_get_count(lambda_module):
   module, table = lambda_module
   result = module.lambda_handler(make_event("GET"), None) 

   assert result["statusCode"] == 200
   assert json.loads(result["body"])["count"] == 5
   assert table.get_item(Key={"id": "visitors"})["Item"]["count"] == 5

def test_get_empty_table(lambda_module):
    module, table = lambda_module
    table.delete_item(Key={"id": "visitors"})

    result = module.lambda_handler(make_event("GET"), None)

    assert result["statusCode"] == 200
    assert json.loads(result["body"])["count"] == 0
    assert "Item" not in table.get_item(Key={"id": "visitors"})


@pytest.mark.parametrize("method", ["DELETE", "PUT", "PATCH"])
def test_other_methods_rejected(lambda_module, method):
    module, table = lambda_module
    result = module.lambda_handler(make_event(method), None) 

    assert result["statusCode"] == 405
    assert table.get_item(Key={"id":"visitors"})["Item"]["count"] == 5