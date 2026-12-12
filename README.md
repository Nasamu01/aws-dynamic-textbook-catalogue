# AWS Dynamic Textbook Catalogue

## Project Overview

A cloud-hosted, database-driven textbook catalogue
developed for Hiddekel-Pishon Trading Company Limited,
Abuja, Nigeria.

This project demonstrates the migration of a static
HTML website into a dynamic Python Flask application
integrated with Amazon RDS MySQL.

## Project Objectives

### Cloud Infrastructure and Application Deployment

- Deploy a dynamic web application on Amazon EC2.
- Migrate a static HTML website to a database-driven Python Flask application.
- Integrate a private Amazon RDS MySQL database.
- Configure Apache as a reverse proxy.
- Deploy Flask using Gunicorn.
- Configure persistent application services using systemd.

### Cloud Security

- Implement secure database connectivity using TLS encryption.
- Apply AWS security group configurations and least privilege principles.
- Restrict database access to authorized application resources.
- Protect sensitive credentials using environment-based configuration.
- Implement parameterized SQL queries to mitigate SQL injection risks.

### Monitoring and Observability

- Implement centralized infrastructure monitoring using Amazon CloudWatch.
- Monitor EC2 and RDS performance metrics.
- Configure CloudWatch dashboards and automated alarms.
- Implement email notifications using Amazon SNS.
- Validate live infrastructure metrics and alarm configurations.

### Serverless Monitoring and Failure Handling

- Configure monitoring for AWS Lambda execution errors.
- Monitor Amazon SQS failure-queue messages.
- Implement automated technical error notifications.
- Validate failure-queue alarm detection using controlled test messages.
- Demonstrate message inspection, cleanup and automatic alarm recovery.

### Cloud Operations and Documentation

- Perform infrastructure and application troubleshooting.
- Apply cloud resource and cost management practices.
- Audit AWS resource configurations using the AWS CLI.
- Document architecture, deployment, security and operational procedures.
- Maintain technical documentation and implementation evidence using GitHub.
- Develop a practical cloud engineering portfolio based on a real-world business use case.


## Technologies Used

### AWS Cloud Infrastructure

- Amazon EC2
- Amazon RDS MySQL
- Amazon VPC
- AWS IAM
- AWS Security Groups

### Monitoring and Serverless Services

- Amazon CloudWatch
- Amazon Simple Notification Service (SNS)
- AWS Lambda
- Amazon Simple Queue Service (SQS)

### Operating System and Administration

- Amazon Linux 2023
- AWS Command Line Interface (AWS CLI)
- Linux Shell (Bash)
- systemd

### Application Development

- Python
- Flask
- PyMySQL
- Gunicorn
- Apache HTTP Server
- HTML and CSS
- SQL

### Version Control and Documentation

- Git
- GitHub
- Markdown


## Application Features

- Dynamic textbook catalogue
- Database-driven textbook information
- Textbook search functionality
- Prices displayed in Nigerian Naira
- Stock availability
- Responsive catalogue interface
- Persistent application services

## Architecture

```text
Internet Users
      |
      | HTTP - Port 80
      v
Amazon EC2 - Apache Reverse Proxy
      |
      | Localhost - Port 8000
      v
Gunicorn and Python Flask
      |
      | TLS - Port 3306
      v
Private Amazon RDS MySQL Database
```

## Security Implementation

- Restricted SSH access.
- Private RDS database.
- Security group-based database access.
- Least privilege database application user.
- TLS-encrypted database connections.
- Database certificate and hostname verification.
- Parameterized SQL queries.
- Environment-based database credentials.
- Sensitive files excluded using .gitignore.
- Gunicorn accessible only through localhost.

## Database Design

Database: textbook_catalogue

Table: books

Columns:

- book_id: Primary key
- title: Textbook title
- publisher: Book publisher
- price: Textbook price
- stock: Available quantity
- created_at: Record creation timestamp

## Repository Structure

```text
aws-dynamic-textbook-catalogue/
├── app.py
├── test_db.py
├── requirements.txt
├── schema.sql
├── seed.sql
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── docs/
    ├── architecture.md
    ├── deployment.md
    ├── security.md
    ├── troubleshooting.md
    ├── cloudwatch-monitoring.md
    ├── alarm-configuration.md
    ├── sns-notifications.md
    ├── monitoring-test-results.md
    ├── monitoring-architecture.png
    ├── serverless-monitoring-validation.md
    └── evidence/
```

### Directory Overview

- `app.py` — Main Flask application.
- `test_db.py` — Database connectivity validation script.
- `requirements.txt` — Python application dependencies.
- `schema.sql` — Database structure.
- `seed.sql` — Demonstration textbook records.
- `.env.example` — Environment variable configuration template.
- `.gitignore` — Excludes sensitive and unnecessary local files.
- `templates/` — Application HTML templates.
- `docs/` — Architecture, deployment, security, monitoring and operational documentation.
- `docs/evidence/` — Visual evidence of implementation, testing and monitoring validation.
- `README.md` — Main project overview and documentation index.


## Database Setup

Use schema.sql to create the database structure.

Use seed.sql to populate a new, empty demonstration
database with six sample textbook records.

Database setup requires an appropriately privileged
database administrator account.

The application account requires read-only access.

## Environment Configuration

Use .env.example as a reference for the required
environment variables.

Configure the actual variables securely in the
deployment environment.

Never commit real credentials to GitHub.

## Deployment Status

The application has been deployed and tested on AWS.

This is an educational cloud engineering project
using demonstration textbook data.

## Current Limitations

- Single EC2 application server.
- Public website currently uses HTTP.
- No administrative inventory management interface.
- No automated deployment pipeline.

## Future Improvements

- HTTPS encryption using TLS certificates.
- Application Load Balancer.
- EC2 Auto Scaling.
- AWS Secrets Manager.
 - Advanced CloudWatch monitoring, application logs, and custom metrics.
- Automated CI/CD deployment.
- Administrative inventory management.
- Infrastructure as Code using Terraform.

## Skills Demonstrated

### AWS Cloud Engineering

- AWS infrastructure deployment and configuration.
- Amazon EC2 instance provisioning and administration.
- Amazon RDS MySQL database deployment.
- Amazon VPC networking and security groups.
- AWS Identity and Access Management (IAM).
- AWS resource configuration auditing using AWS CLI.

### Linux and Application Deployment

- Amazon Linux 2023 administration.
- Linux command-line operations and Bash.
- Python virtual environment management.
- Flask web application deployment.
- Gunicorn application server configuration.
- Apache reverse proxy configuration.
- Persistent service management using systemd.
- Application troubleshooting and service recovery.

### Database Engineering and Security

- MySQL relational database administration.
- Database schema design and SQL queries.
- Private database connectivity.
- TLS-encrypted database communication.
- Database certificate and hostname verification.
- Least-privilege database access.
- Parameterised SQL queries.
- Environment-based credential management.

### Monitoring and Observability

- Amazon CloudWatch metrics and dashboards.
- EC2 and RDS performance monitoring.
- CloudWatch alarm configuration.
- Amazon SNS email notifications.
- Infrastructure health monitoring.
- Live metric validation.
- Alarm state analysis and troubleshooting.

### Serverless Monitoring and Incident Recovery

- AWS Lambda execution error monitoring.
- Amazon SQS failure-queue monitoring.
- Event-driven technical notifications.
- Controlled alarm notification testing.
- Metric-based failure-queue detection.
- SQS message inspection and cleanup.
- Automatic CloudWatch alarm recovery.
- Incident investigation and operational documentation.

### Cloud Operations and Cost Management

- AWS resource lifecycle management.
- Infrastructure and application troubleshooting.
- Cloud resource shutdown and restart procedures.
- Cloud cost awareness and resource optimisation.
- Operational validation and configuration auditing.

### Version Control and Technical Documentation

- Git and GitHub repository management.
- Markdown technical documentation.
- Cloud architecture documentation.
- Deployment and troubleshooting guides.
- Security implementation documentation.
- Operational runbook development.
- Implementation evidence and test result documentation.

## Engineering Lessons Learned

### Cloud Architecture

- Separating the application and database layers improves security and maintainability.
- Private database deployment reduces unnecessary public exposure.
- AWS security groups provide granular control over network communication.
- Cloud architecture should balance security, reliability, performance and cost.

### Application Deployment

- Gunicorn provides a production-oriented application server for Flask.
- Apache reverse proxy configuration separates public web access from internal application services.
- systemd enables persistent application services and automatic recovery from process failures.
- Python virtual environments improve dependency isolation and reproducibility.

### Database Security

- TLS encryption protects database communication in transit.
- Certificate and hostname verification strengthen database connection security.
- Least-privilege database accounts reduce the impact of compromised credentials.
- Parameterised SQL queries help prevent SQL injection.
- Sensitive credentials should never be committed to source control.

### Monitoring and Observability

- Infrastructure metrics provide visibility into resource health and performance.
- CloudWatch alarms enable proactive detection of operational issues.
- Amazon SNS supports automated technical notifications.
- Monitoring configurations should be validated through controlled testing.

### Serverless Operations and Incident Recovery

- Serverless applications require monitoring even when infrastructure is managed by AWS.
- SQS failure queues help retain failed messages for investigation.
- Controlled failure testing helps validate monitoring and notification workflows.
- Alarm recovery should be verified after resolving the underlying issue.

### Cloud Cost Management

- Unused cloud resources should be reviewed to minimise unnecessary expenditure.
- Stopping compute resources does not eliminate all associated storage costs.
- Cloud resource lifecycle management is an essential operational responsibility.
- Cost awareness should be incorporated throughout the architecture lifecycle.

### Professional Engineering Practices

- Troubleshooting should follow a structured, evidence-based approach.
- Technical documentation improves reproducibility and maintainability.
- Architecture diagrams communicate infrastructure design decisions.
- GitHub provides version control and a platform for demonstrating practical engineering experience.
- Implementation evidence and test results strengthen the credibility of a technical portfolio.


## Author

Nasamu Udo

Cloud Engineering | Applied AI | SaaS Development

## Disclaimer

This project is an educational demonstration.
Textbook prices and stock quantities are sample data.

## Detailed Documentation

- [AWS Architecture Diagram](docs/architecture.md)
- [Deployment Guide](docs/deployment.md)
- [Security Documentation](docs/security.md)
- [Troubleshooting Guide](docs/troubleshooting.md)

## Monitoring and Observability

The application infrastructure is monitored using Amazon
CloudWatch and Amazon Simple Notification Service (SNS)
in the AWS EU (Ireland) region, eu-west-1.

### CloudWatch Dashboard

A centralised monitoring dashboard was created to provide
visibility into application infrastructure performance.

The dashboard includes:

- EC2 CPU Utilisation
- RDS CPU Utilisation
- RDS Database Connections
- RDS Free Storage Space
- EC2 Network Traffic (NetworkIn and NetworkOut)
- EC2 and RDS Alarm Status

### Automated Alerts

Two CloudWatch CPU alarms were configured:

- EC2 High CPU Utilization Alarm
- RDS High CPU Utilization Alarm

Both alarms are configured to trigger when CPU utilization
exceeds 80% for two consecutive five-minute periods.

Amazon SNS provides email notifications to the
administrator when the configured alarm enters the ALARM state.

### Monitoring Architecture

![AWS Monitoring Architecture](docs/monitoring-architecture.png)

### Monitoring Documentation

- [CloudWatch Monitoring](docs/cloudwatch-monitoring.md)
- [Alarm Configuration](docs/alarm-configuration.md)
- [SNS Notifications](docs/sns-notifications.md)
- [Monitoring Test Results](docs/monitoring-test-results.md)

### Validation Status

- CloudWatch dashboard creation: Completed
- EC2 and RDS alarm creation: Completed
- RDS manual alarm test: Successful
- SNS email notification delivery: Successful
- EC2 live metric collection: Verified
- RDS live metric collection: Verified
- EC2 and RDS alarm states: OK during live validation
- EC2 alarm threshold configuration: Verified
- EC2 SNS notification action: Verified
- Actual CPU threshold breach: Not tested

### Live Monitoring Validation

Live monitoring was successfully verified on December 2, 2026,
after restarting the Amazon EC2 instance and Amazon RDS database.

The dynamic textbook catalogue was accessible, and its database-driven
search functionality operated successfully.

CloudWatch displayed live CPU utilization, database connections,
available database storage, and EC2 network traffic metrics.

Both CPU alarms reported an OK state during validation.

The EC2 alarm notification action was confirmed to target the
textbook-monitoring-alerts Amazon SNS topic.

An actual sustained CPU threshold breach was not tested.



### Skills Demonstrated

- AWS infrastructure monitoring
- CloudWatch metrics and dashboards
- CloudWatch alarm configuration
- Event-driven notifications using Amazon SNS
- Infrastructure observability
- Operational troubleshooting
- Cloud cost awareness
- Technical documentation using GitHub

## Serverless Monitoring and Failure Handling

On December 11, 2026, monitoring was extended to AWS Lambda execution errors and Amazon SQS visible failure-queue messages. Both alarms use a one-minute period and a threshold of at least one. Technical alerts are routed through the TextbookSystemErrorAlert SNS topic.

- Lambda manual alarm notification: verified.
- SQS metric-based detection, email notification and automatic recovery: verified using a synthetic message.
- All four alarm configurations and three confirmed SNS email subscriptions: audited using AWS CLI.
- Real Lambda execution failure and automatic failure-queue delivery: not verified by this monitoring test.

See [Serverless monitoring and failure-queue validation](docs/serverless-monitoring-validation.md) for the architecture, configuration, test evidence summary and operational runbook.

## Monitoring and Incident Recovery Evidence

The project includes practical implementation and validation of AWS infrastructure monitoring, serverless error notifications and failure-queue recovery.

### Implementation Evidence

- CloudWatch monitoring for EC2, RDS, Lambda and SQS.
- SNS email notification delivery.
- Controlled Lambda alarm notification testing.
- Automatic SQS failure-queue alarm detection.
- SQS message inspection and cleanup.
- Automatic CloudWatch alarm recovery.
- Resource shutdown and cloud cost management.

### Technical Documentation

- [Serverless Monitoring and Failure Queue Validation](docs/serverless-monitoring-validation.md)
- [Visual Evidence and Implementation Screenshots](docs/evidence/README.md)
