# AWS Python Serverless API – Cloud Infrastructure & Security
![CI Pipeline](https://github.com/asfak3/aws-python-cloud-api/actions/workflows/deploy.yml/badge.svg)
## Project Overview

This project demonstrates the design and implementation of a serverless Python API using AWS Lambda, Terraform Infrastructure as Code (IaC), and GitHub Actions for continuous integration.

The project focuses on cloud infrastructure automation, IAM permissions, security-conscious configuration, and automated testing.

## Architecture


### Architecture Diagram

```mermaid
flowchart TD
    A[Client] --> B[AWS Lambda Function URL]
    B --> C[Python API]
    C --> D[JSON Response]

    E[Terraform] --> F[AWS Infrastructure]
    F --> G[IAM Execution Role]
    F --> H[AWS Lambda]
    H --> I[CloudWatch Logs]

    J[GitHub Repository] --> K[GitHub Actions]
    K --> L[Python Unit Tests]
    K --> M[Terraform Validation]
```

**Request flow:**

Client → AWS Lambda Function URL → Python API → JSON Response

**Infrastructure components:**
- AWS Lambda – Serverless compute.
- AWS IAM – Lambda execution role and permissions.
- Amazon CloudWatch – Logging and monitoring.
- Terraform – Infrastructure provisioning and management.
- GitHub Actions – Automated testing and infrastructure validation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | API development |
| AWS Lambda | Serverless compute |
| AWS IAM | Access control |
| CloudWatch | Logging |
| Terraform | Infrastructure as Code |
| GitHub Actions | CI automation |
| Git | Version control |

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Returns application information |
| `/health` | Returns API health status |
| `/unknown` | Returns HTTP 404 |

## Security Considerations

- Configured a dedicated IAM execution role for Lambda.
- Attached the AWS Lambda basic execution policy for CloudWatch logging.
- Avoided embedding AWS credentials or secrets in source code.
- Used Terraform to manage infrastructure configuration.
- Configured a Lambda Function URL with public access (`NONE` authentication); this is intended for a demonstration and is not suitable for sensitive or production workloads without additional security controls.

## Automated Testing and CI

GitHub Actions automatically runs the following checks when code is pushed to the main branch or a pull request is opened:

1. Python unit tests.
2. Terraform initialisation.
3. Terraform configuration validation.

## Running Tests Locally

Run the following command from the project root:

```bash
py -m unittest discover -s tests -p "test_*.py" -v
```

## Terraform Validation

```bash
terraform -chdir=terraform fmt
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate
```

These commands validate the infrastructure configuration without deploying AWS resources.

## Project Structure

```text
aws-python-cloud-api/
├── app.py
├── requirements.txt
├── tests/
│   └── test_app.py
├── terraform/
│   ├── main.tf
│   ├── outputs.tf
│   └── .terraform.lock.hcl
├── .github/
│   └── workflows/
│       └── deploy.yml
├── .gitignore
└── README.md
```

## Current Project Status

- [x] Python API implemented.
- [x] Unit tests implemented and passing.
- [x] Terraform infrastructure configuration created.
- [x] IAM execution role and logging permissions configured.
- [x] GitHub Actions CI pipeline configured.
- [x] Terraform validation successful.
- [ ] AWS infrastructure deployment.
- [ ] Authenticated API access and additional production security controls.

**Note:** AWS infrastructure has not yet been deployed. The project currently demonstrates local development, infrastructure configuration, and automated CI validation.

## Future Improvements

- Configure GitHub Actions deployment using AWS IAM OIDC federation.
- Implement authenticated API access.
- Add CloudWatch monitoring and alarms.
- Introduce Terraform security scanning.
- Add integration tests for the deployed API.

## Repository

GitHub: https://github.com/asfak3/aws-python-cloud-api