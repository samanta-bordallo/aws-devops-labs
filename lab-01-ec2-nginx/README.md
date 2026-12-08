# Lab 01: EC2 + Docker + nginx

**Region:** `eu-north-1` · **Goal:** rent a VM on AWS, connect over SSH, run a Docker container and open it in the browser.

## What I did
1. Launched an EC2 instance:
   - Ubuntu Server LTS, `t3.micro`
   - Key pair (RSA, `.pem`)
   - Security group: SSH (22) **only from my IP**, HTTP (80) open to the internet
   - 8 GB EBS volume (default), auto-assigned public IP
2. Waited for the status checks (3/3 passed), then connected:
   ```bash
   chmod 400 lab-key.pem
   ssh -i lab-key.pem ubuntu@<PUBLIC-IP>
   ```
3. Installed Docker and ran nginx:
   ```bash
   sudo apt update && sudo apt install -y docker.io
   sudo docker run -d -p 80:80 --name web nginx
   ```
4. Opened `http://<PUBLIC-IP>` and saw "Welcome to nginx!".

## What I learned
- **IAM role vs user:** a role gives temporary credentials; a user has fixed keys, which are riskier if leaked.
- **Security group** = firewall. The launch wizard defaults SSH to `0.0.0.0/0`; I changed it to "My IP". Administration is restricted, public web traffic is open.
- **Public vs private IP:** the internet reaches the public one; the private one (`172.31.x.x`) is for traffic inside the VPC.
- **Status checks:** one tests the hardware/network, the other the operating system. SSH only works after both pass.
- **Stop vs terminate:** stop keeps the disk (still billed); terminate deletes the instance and its volume.
- Losing the `.pem` means losing SSH access to that instance, and AWS cannot recover it.

## Cleanup
- [x] Terminated the instance
- [x] Checked that no volumes were left
- [x] Checked billing: $0 due
