# Resume Visitor Counter API
Serverless backend for my online resume. It tracks and returns a visitor count, deployed with AWS SAM.

## Architecture
- **API Gateway (HTTP API)**: Exposes the `/visitors` endpoint
- **Lambda (Python)**: Handles the request logic
- **DynamoDB**: Stores the visitor's count (using on-demand)

## API

| Method | Path        | Description                                     |
|------------------------------------------------------------------------|
| GET    | `/visitors` | Returns the current visitor's count             |
| POST   | `/visitors` | Increments the vistor's count and return it     |

## Running the tests

``` bash
python -m venv .venv
source .venv/bin/activate.fish # I use fish, if you don't its just source .venv/bin/activate
pip install pytest "moto[dynamodb]" boto3
pytest -v
```

Tests use `pytest` and `moto` to mock DynamoDB, so no AWS account is needed

## Deploying

``` bash
sam build 
sam deploy --guided
```

## Tech Stack
Python, AWS SAM, Lambda, API Gateway, DynamoDB, pytest, moto

## Blog 
https://dev.to/lois_aleghe_9996ad4e5536c

## Live site
https://www.lois-aleghe-resume.com