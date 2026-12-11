# Deployment Guide

## AWS Dynamic Textbook Catalogue

Company: Hiddekel-Pishon Trading Company Limited

## 1. Prerequisites

- AWS account
- Amazon EC2 instance
- Amazon Linux 2023
- Amazon RDS MySQL 8
- Amazon VPC
- Python 3
- Apache HTTP Server
- Git

## 2. AWS Infrastructure

Create or configure the following resources:

- VPC with public and private subnets
- Internet gateway and public route table
- EC2 instance: t3.micro
- RDS instance: db.t4g.micro
- RDS database subnet group
- EC2 security group
- RDS security group

The RDS database must not be publicly accessible.

Allow MySQL port 3306 from the EC2 security group.

## 3. Install System Packages

    sudo dnf update -y
    sudo dnf install -y python3 python3-pip httpd git

## 4. Prepare the Application

Navigate to the application directory.

    cd ~/textbook-app
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

## 5. Configure the Database

Connect to RDS using an authorized database
administrator account.

Execute schema.sql to create the database and table.

Execute seed.sql only on a fresh demonstration
database to populate the sample textbook records.

Create a dedicated application database account
with SELECT permission on textbook_catalogue.books.

Require encrypted database connections.

Do not use the database administrator account
inside the application.

## 6. Download the RDS CA Certificate

    curl -o ~/global-bundle.pem https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem

## 7. Configure Environment Variables

Use .env.example as a configuration reference.

Configure the following variables securely:

- DB_HOST
- DB_PORT
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_SSL_CA

Export the variables for manual testing or configure
a protected systemd environment file.

The application does not automatically load .env files.

Never commit actual credentials to GitHub.

## 8. Test Database Connectivity

    python test_db.py

Confirm that textbook records are returned and
the database connection uses TLS.

## 9. Test the Application

    gunicorn --workers 2 --bind 127.0.0.1:8000 app:app

From a second terminal:

    curl -I http://127.0.0.1:8000/

Expected response: HTTP 200 OK.

Stop the manual Gunicorn process before starting
the persistent systemd service.

## 10. Configure Persistent Services

Configure a systemd service named textbook-app.

Use the application directory as WorkingDirectory.

Run Gunicorn using the virtual environment.

Use a protected environment configuration file.

Configure automatic restart on failure.

After creating the service:

    sudo systemctl daemon-reload
    sudo systemctl enable --now textbook-app

## 11. Configure Apache Reverse Proxy

Configure Apache to forward incoming HTTP
requests to Gunicorn at 127.0.0.1:8000.

Required Apache modules:

- mod_proxy
- mod_proxy_http

Example proxy directives:

    ProxyPass / http://127.0.0.1:8000/
    ProxyPassReverse / http://127.0.0.1:8000/

Validate the Apache configuration:

    sudo apachectl configtest

Start or reload Apache:

    sudo systemctl enable --now httpd
    sudo systemctl reload httpd

## 12. Verify Deployment

    sudo systemctl is-active httpd
    sudo systemctl is-active textbook-app
    curl -I http://127.0.0.1/

Open the current EC2 public IPv4 address
in a web browser.

Verify textbook listings, prices, stock quantities
and search functionality.

## 13. Cost Management

Stop EC2 and RDS when the laboratory is not in use.

Storage, backups and other retained resources
may continue to incur charges.

Stopped RDS instances automatically restart
after seven consecutive days.

Review AWS Billing and Cost Explorer regularly.

## 14. Future Improvements

- HTTPS and custom domain
- AWS Secrets Manager
- Application Load Balancer
- Auto Scaling
- Multi-AZ database deployment
- Infrastructure as Code
- CI/CD pipeline
- Enhanced CloudWatch monitoring, centralised application logging and additional production-level alarms
