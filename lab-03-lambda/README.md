# Lab 03: Lambda (Python) with a Function URL

**Region:** `eu-north-1` · **Goal:** run a Python function with no server, call it over HTTPS and read its logs.

## What I did
1. Created the function `hello-lab` (Python), pasted the handler ([`lambda_function.py`](lambda_function.py)) and clicked **Deploy**.
2. Ran a console test event: [`results/console-test-response.json`](results/console-test-response.json).
3. Added a **Function URL** (auth type `NONE`, public, for the lab only) and opened it in the browser. It returned the same JSON.
4. Read the invocation in **CloudWatch Logs** (`/aws/lambda/hello-lab`). The HTTP request arrives as a large `event` ([`results/function-url-event.json`](results/function-url-event.json), values redacted).
5. Compared the two invocations in [`results/execution-report.txt`](results/execution-report.txt).
6. Fixed an over-permissive role (below), then deleted everything.

## Cold start vs warm start
| | 1st call | 2nd call |
|---|---|---|
| Init Duration | 103 ms | none |
| Billed Duration | 106 ms | 31 ms |

The first call also pays for preparing the execution environment (cold start). Later calls reuse it (warm start).

## Finding: an over-permissive execution role
The function's execution role, created by the account, turned out to be `PowerUserRole` with the AWS-managed `PowerUserAccess` policy ([`policies/power-user-access.json`](policies/power-user-access.json)). Its first statement uses `NotAction` ("everything except IAM, Organizations and Account") on every resource. That is far too much for a function that only writes logs.

I created a new role with `AWSLambdaBasicExecutionRole` ([`policies/lambda-basic-execution.json`](policies/lambda-basic-execution.json)), which only allows creating log groups/streams and writing log events, switched the function to it, and confirmed the function and its logs still worked. If it ever needs S3, I would add `s3:GetObject` on that one bucket rather than `s3:*` on `*`.

## What I learned
- **Handler and event:** `lambda_handler(event, context)`; the `event` carries whatever triggered the function.
- **Trigger:** here an HTTPS request through a Function URL; it could also be a schedule or an S3 upload.
- **Execution role:** the function assumes an IAM role, so no keys live in the code. Least privilege applies to it too.
- **Function URL with auth `NONE`** is open to the whole internet. Fine for a hello-world, wrong for anything that touches data.
- **Logs contain personal data:** the HTTP event includes the caller's IP. Log only what is needed and set a retention period.

## Cleanup
- [x] Deleted the Function URL, the function and its log group
- [x] Deleted both IAM roles
- [x] Checked billing: $0 due
