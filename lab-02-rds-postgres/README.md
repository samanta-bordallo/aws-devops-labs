# Lab 02: RDS PostgreSQL reachable only from one EC2 instance

**Region:** `eu-north-1` · **Goal:** create a managed PostgreSQL database and prove that only the lab EC2 instance can reach it, through a security group rule.

## What I did
1. Launched an EC2 client instance (Ubuntu, `t3.micro`) and installed only the client: `sudo apt install -y postgresql-client`.
2. Created the RDS instance: PostgreSQL, free tier, Single-AZ, `db.t4g.micro`, 20 GiB, storage autoscaling off, password chosen myself and kept outside the repo.
   - The free plan hides the *Connectivity* section, so the database started with the VPC's `default` security group.
3. Created a security group `rds-lab-sg` with **one inbound rule: PostgreSQL 5432, source = the EC2 instance's security group** (not an IP address).
4. **Before:** `psql` from the EC2 instance timed out. The firewall dropped the connection before any password prompt.
5. In **Modify**, replaced the `default` security group with `rds-lab-sg`.
6. **After:** `psql` asked for the password and connected over TLS 1.3:
   ```bash
   export RDSHOST="<rds-endpoint>"
   psql "host=$RDSHOST port=5432 dbname=postgres user=postgres sslmode=require"
   ```
7. Created a table with made-up data ([`schema.sql`](schema.sql)).
8. **Private-access proof:** from my own computer, `nc -vz -w 5 <endpoint> 5432` timed out, and the endpoint resolved to a private `172.31.x.x` address. The database is not reachable from the internet.

## What I learned
- **RDS** is PostgreSQL managed by AWS (backups, patching, recovery). I use the database; AWS runs the rest.
- **Security group as the source of a rule** means "accept 5432 from anything in group X". It keeps working if the EC2 instance is replaced, unlike an IP rule.
- **The firewall decides before the password does.** A wrong security group shows up as a timeout, not an authentication error.
- **Encryption in transit:** `sslmode=require` encrypts; `verify-full` with AWS's `global-bundle.pem` also verifies the server's identity.
- **Single-AZ vs Multi-AZ:** Multi-AZ adds a standby in another availability zone with automatic failover, for roughly twice the cost (99.5% vs 99.95% availability). I used Single-AZ for the lab.
- Databases holding sensitive data should not have a public IP. Defense in depth: private network, security group, TLS, then credentials.
- Container Postgres vs RDS is a **shared responsibility** question: in a container I maintain the database and its security; on RDS, AWS takes over much of that.

## Cleanup
- [x] Deleted the RDS instance (no final snapshot)
- [x] Terminated the EC2 instance
- [x] Checked volumes and billing: nothing left, $0 due
