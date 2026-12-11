# Security Documentation

## AWS Dynamic Textbook Catalogue

Company: Hiddekel-Pishon Trading Company Limited

## 1. Security Objectives

- Protect the database from public access.
- Restrict unauthorized network connections.
- Protect database credentials.
- Apply the principle of least privilege.
- Encrypt database communication.
- Reduce the application attack surface.

## 2. Network Security

The application runs inside a dedicated Amazon VPC.

The EC2 instance hosts the web application.

The Amazon RDS MySQL database is configured
with public accessibility disabled.

Database connections are restricted using
AWS security groups.

## 3. Security Groups

### EC2 Security Group

- HTTP: TCP port 80 for website access.
- SSH: TCP port 22 for authorized administration.
- Gunicorn port 8000 is not publicly exposed.

SSH access should be restricted to authorized
administrative sources.

### RDS Security Group

- MySQL: TCP port 3306.
- Inbound source: EC2 security group.
- No unrestricted public inbound database access.

Security groups are stateful virtual firewalls.

## 4. Database Access Control

The application uses a dedicated database
account named catalogue_app.

The account has SELECT permission on
textbook_catalogue.books.

The application does not require permission to:

- INSERT records.
- UPDATE records.
- DELETE records.
- DROP tables.
- Create database users.

The database administrator account is not
used by the Flask application.

This implements the principle of least privilege.

## 5. Encryption in Transit

Database connections use TLS encryption.

The application uses the AWS RDS CA certificate
bundle to verify the database server.

Certificate verification and server identity
verification are enabled in the Python application.

The database application account requires SSL.

Public website traffic currently uses HTTP.

HTTPS must be implemented before production use.

## 6. Credential Management

Database credentials are supplied through
environment variables.

Passwords are not hardcoded into the application.

The .env.example file contains placeholders only.

The .gitignore file excludes sensitive files,
environment files and private keys.

Actual credentials must never be uploaded
to GitHub.

Production deployments should use a managed
secret storage service such as AWS Secrets Manager.

## 7. Application Security

The Flask application uses parameterized
SQL queries for textbook searches.

Parameterized queries help prevent SQL injection.

Gunicorn listens on 127.0.0.1:8000.

Apache acts as the public-facing reverse proxy.

The application runs without requiring
root privileges.

## 8. Service Management

Apache and the textbook application are
managed using systemd.

Persistent services support automatic startup
after the EC2 instance restarts.

Service logs can assist with troubleshooting
and operational investigations.

## 9. AWS Shared Responsibility Model

AWS is responsible for security of the cloud,
including the underlying physical infrastructure.

The customer is responsible for security
in the cloud, including:

- EC2 operating system updates.
- Application security.
- IAM permissions.
- Security group configuration.
- Database access management.
- Credential protection.
- Data protection.

## 10. Production Security Improvements

- Configure HTTPS and a custom domain.
- Implement AWS Secrets Manager.
- Restrict administrative access further.
- Implement AWS Systems Manager Session Manager.
- Extend the existing CloudWatch monitoring and alarms with centralised application logs and additional production-level monitoring.
- Enable and verify database encryption at rest.
- Configure and test database backups.
- Implement AWS WAF with a supported resource.
- Perform regular vulnerability assessments.
- Establish credential rotation procedures.

## 11. Current Limitations

This project is an educational demonstration.

The public website does not yet use HTTPS.

High availability and disaster recovery
have not been fully implemented or tested.

Database encryption at rest requires verification.

The application must undergo further security
review before handling sensitive production data.
