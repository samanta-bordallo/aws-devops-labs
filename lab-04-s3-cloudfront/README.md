# Lab 04: static site on a private S3 bucket behind CloudFront

**Region:** `eu-north-1` · **Goal:** serve a web page over HTTPS from a bucket that nobody on the internet can read directly.

```
browser --HTTPS--> CloudFront (cache) --signed request (OAC)--> private S3 bucket
```

## What I did
1. Created an S3 bucket with **Block all public access** on and uploaded [`index.html`](index.html). Opening the object URL returned `Access Denied`.
2. Created a CloudFront distribution with the bucket as origin, using **Origin Access Control (OAC)**.
3. Checked the bucket policy the console generated ([`policies/bucket-policy.json`](policies/bucket-policy.json)): only the CloudFront service may call `s3:GetObject`, and only on behalf of this one distribution.
4. Set the **Default root object** to `index.html`, so the bare domain shows the page.
5. Changed the page from `Version 1` to `Version 2`, uploaded it again and watched the cache.
6. Created an **invalidation** for `/index.html` and `/`.

## The cache, observed
After the upload, the same URL served two different versions:

| Request | Served | `x-cache` |
|---|---|---|
| No compression (`Accept-Encoding: identity`) | Version 1 | `Hit from cloudfront` |
| `gzip` or `br` | Version 2 | `Miss from cloudfront` |

CloudFront cached a separate copy per encoding. The uncompressed copy was already stored, so it was still the old one; there was no compressed copy, so CloudFront fetched the new file from S3. After the invalidation, the uncompressed request returned Version 2 as well.

```bash
curl -si https://<DISTRIBUTION-DOMAIN>/ | grep -iE 'x-cache|age|last-modified|version'
```

## What I learned
- **S3** stores the files. **CloudFront** is a CDN that keeps copies near the visitor and adds HTTPS.
- **OAC** lets CloudFront sign its requests to S3, so the bucket stays private.
- A **bucket policy** is a resource policy: it has a `Principal` (who gets access). The `AWS:SourceArn` condition stops other distributions from using it.
- Uploading a new file does not update the cache. Invalidate it, or publish under a new file name (for example `app.v2.js`).
- In a deploy pipeline the order is: upload, then invalidate.

## Cleanup
- [x] Disabled and deleted the distribution
- [x] Deleted the Origin Access Control
- [x] Emptied and deleted the bucket
- [x] Deleted the WAF web ACL, if one was created
- [x] Checked billing: $0 due ($0.02 of usage this month across all labs, covered by free plan credits)

## The same lab with Terraform
The whole setup is also described in [`terraform/main.tf`](terraform/main.tf): bucket, public access block, page upload, OAC, distribution and bucket policy.

```bash
aws login --profile lab   # temporary credentials, no access keys
eval "$(aws configure export-credentials --profile lab --format env)"
cd terraform
terraform init
terraform plan            # preview
terraform apply           # create
terraform destroy         # delete everything
```

What I saw:
- `plan` showed `6 to add`; `apply` built it all, about 3 minutes of which was the distribution.
- After changing the page to `Version 3`, `apply` re-uploaded only the file (detected through `etag`).
- Terraform does not clear the CDN cache: I still had to run `aws cloudfront create-invalidation --distribution-id <DISTRIBUTION-ID> --paths "/*"`.
- Temporary credentials expire (`ExpiredToken`); exporting them again fixes it.
- The state file is Terraform's record of what it created. It stays out of git; `.terraform.lock.hcl` goes in.
- `destroy` removed everything: the site stopped resolving and the bucket returned 404.
