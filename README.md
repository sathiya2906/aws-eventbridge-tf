# aws-eventbridge-tf

An offline-validated **AWS Terraform** infrastructure blueprint modeling a scheduled **EventBridge** trigger connected to an **SQS** ingestion queue (with dead-letter redrive) and a hardened, encrypted **S3** archive bucket.

**Deployment Status:** `Not deployed` (zero AWS spend). Validated offline with `terraform validate` and automated pytest policy checks.

## Architecture Flowchart
```mermaid
flowchart LR
  EB["EventBridge Rule (rate: 1 day)"] --> SQS["SQS Ingest Queue (visibility: 60s)"]
  SQS -->|maxReceiveCount: 3| DLQ["SQS Dead-Letter Queue (14d retention)"]
  SQS --> S3["S3 Archive Bucket (AES256 + Public Access Blocked)"]
```

## Security Guardrails Enforced
- All four S3 public-access block flags explicitly set to `true`.
- Server-side encryption enabled by default using `AES256`.
- SQS dead-letter queue configured for failed delivery isolation.
- Static policy test (`tests/test_tf_policy.py`) blocks wildcard `Action = "*"` IAM statements.

## Offline Validation
```bash
terraform init -backend=false
terraform validate
python -m pytest -v
```

## Optional Manual Deployment
Configure AWS CLI credentials with billing alerts enabled, review costs, and run `terraform init && terraform plan` before applying.

## License
MIT License — Copyright (c) 2026 Sathiyapriya S.
