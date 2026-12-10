# AWS DevOps labs

Hands-on AWS exercises I am doing while learning cloud and DevOps. Each lab is built by hand in the console, documented, and then fully cleaned up so nothing keeps running or costing money.

All labs run in `eu-north-1` on a free-plan account, with made-up data only.

| Lab | What I built | Key ideas |
|---|---|---|
| [01 - EC2 + Docker + nginx](lab-01-ec2-nginx/) | An Ubuntu VM, reached by SSH, running nginx in Docker | Security groups, key pairs, EBS, stop vs terminate |
| [02 - RDS PostgreSQL](lab-02-rds-postgres/) | A private managed database reachable only from one EC2 instance | Security-group-to-security-group rules, TLS in transit, Single-AZ vs Multi-AZ |
| [03 - Lambda (Python)](lab-03-lambda/) | A Python function behind an HTTPS Function URL, with logs in CloudWatch | Handler/event, cold vs warm start, least-privilege execution role |
| [04 - S3 + CloudFront](lab-04-s3-cloudfront/) | A static page in a private bucket, served over HTTPS by a CDN | Origin Access Control, bucket policy, caching and invalidation |

## Next

- Terraform for labs 01-03 (lab 04 is done)
- GitHub Actions CI/CD
- Cloudflare, Sentry

## Safety rules I follow

- No access keys, `.pem` files, `.env` files or Terraform state in the repo (see `.gitignore`).
- Account IDs, IP addresses and public URLs are removed from anything I publish.
- Everything is terminated or deleted at the end of each lab, then I check billing.
