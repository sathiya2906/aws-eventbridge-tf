# aws-eventbridge-tf

Offline-validated **AWS Terraform** blueprint modeling a scheduled EventBridge rule feeding an SQS queue (with DLQ redrive) and an encrypted, public-access-blocked S3 archive bucket.

**Status:** Not deployed (zero AWS spend). Validated offline with `terraform validate` and static policy tests.

## Optional Manual Deployment
Configure AWS CLI credentials with budget alerts enabled, then run `terraform init && terraform plan`.

## License
MIT License — Copyright (c) 2026 Sathiyapriya S.
