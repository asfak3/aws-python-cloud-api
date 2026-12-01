
# AWS Python Cloud API

## Project Overview

This project demonstrates the development of a simple Python REST-style API designed to run on AWS Lambda.

The infrastructure is defined using Terraform, and GitHub Actions automates Python testing and Terraform validation.

The project demonstrates practical cloud engineering concepts, infrastructure as code, automated testing, and CI/CD fundamentals.

## Architecture

- **Python:** Application logic and API endpoints.
- **AWS Lambda:** Serverless application runtime.
- **AWS Lambda Function URL:** HTTP access to the API.
- **Terraform:** Infrastructure as Code.
- **GitHub Actions:** Continuous Integration pipeline.
- **Git:** Source control and version management.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Returns application information |
| `/health` | Returns API health status |
| `/unknown` | Returns a 404 response |

## Project Structure

```text
aws-python-cloud-api/
├── app.py
├── requirements.txt
├── tests/
│   └── test_app.py
├── terraform/
│   ├── main.tf
│   └── outputs.tf
├── .github/
│   └── workflows/
│       └── deploy.yml
├── .gitignore
└── README.md
```

## Run Locally

Run the Python unit tests:

```powershell
py -m unittest discover -s tests -p "test_*.py" -v
```

## Terraform Validation

Navigate to the Terraform directory:

```powershell
cd terraform
terraform init -backend=false
terraform fmt
terraform validate
```

## CI/CD

GitHub Actions automatically runs:

1. Python unit tests.
2. Terraform initialisation.
3. Terraform configuration validation.

## Infrastructure

Terraform defines:

- AWS Lambda function.
- IAM execution role.
- AWS Lambda Function URL.
- AWS provider configuration in the Ireland region (`eu-west-1`).

## Security Considerations

- AWS credentials are not stored in the repository.
- Terraform state files are excluded from Git.
- GitHub Actions deployment authentication will use AWS OIDC when deployment is implemented.
- The demo Function URL is configured for public access and should be protected appropriately before production use.

## Current Project Status

- Python API implemented.
- Unit tests implemented and passing.
- Terraform configuration created and validated.
- GitHub Actions CI pipeline configured.
- AWS deployment not yet completed.

## Future Improvements

- Implement secure AWS deployment using GitHub Actions and OIDC.
- Add structured logging and monitoring.
- Add API authentication and access controls.
- Add automated security scanning.
