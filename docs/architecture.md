# AWS Architecture

## Dynamic Textbook Catalogue

Company: Hiddekel-Pishon Trading Company Limited

AWS Region: eu-west-1 (Ireland)

## Infrastructure Diagram

```mermaid
flowchart TD
    U["Internet Users / Web Browser"]

    subgraph AWS["AWS Cloud - eu-west-1"]
        subgraph VPC["textbook-lab-vpc"]
            IGW["Internet Gateway"]

            subgraph EC2["Amazon EC2 - t3.micro"]
                WSG["Web Security Group"]
                AP["Apache Reverse Proxy"]
                GU["Gunicorn"]
                FL["Python Flask Application"]
                SY["systemd Service"]
                ENV["Protected Environment Configuration"]
            end

            subgraph DB["Private Amazon RDS"]
                DSG["Database Security Group"]
                RDS["MySQL - db.t4g.micro"]
                TB["textbook_catalogue.books"]
            end
        end
    end

    U -->|HTTP Port 80| IGW
    IGW --> WSG
    WSG --> AP
    AP -->|localhost Port 8000| GU
    GU --> FL
    SY -. Manages .-> GU
    ENV -. Configuration .-> FL
    FL -->|TLS Port 3306| DSG
    DSG --> RDS
    RDS --> TB

    classDef compute fill:#FF9900,color:#000,stroke:#CC7700
    classDef database fill:#527FFF,color:#fff,stroke:#3455AA
    classDef security fill:#248814,color:#fff,stroke:#176610

    class AP,GU,FL compute
    class RDS,TB database
    class WSG,DSG security
```

## Traffic Flow

1. A customer accesses the website through a browser.
2. HTTP traffic enters the VPC through the internet gateway.
3. The EC2 security group permits traffic on port 80.
4. Apache receives the HTTP request.
5. Apache forwards the request to Gunicorn on localhost.
6. Flask processes the request.
7. Flask connects to RDS using TLS on port 3306.
8. MySQL retrieves the requested textbook records.
9. Flask renders the HTML template.
10. Apache returns the response to the customer.

## Security Boundaries

- SSH access is restricted.
- HTTP is permitted on port 80.
- Gunicorn listens on localhost port 8000.
- RDS is not publicly accessible.
- RDS inbound access references the EC2 security group.
- Database connections use TLS certificate verification.
- The application database account has read-only access.
- Database credentials are excluded from source control.

## Architecture Limitations

This is a single-server educational deployment.

The public website currently uses HTTP rather than HTTPS.

High availability, load balancing and automated scaling
are planned future improvements.

## Monitoring and Observability Architecture

The application infrastructure is complemented by an AWS monitoring and notification architecture using Amazon CloudWatch, AWS Lambda and Amazon SNS.

The monitoring architecture is documented separately to distinguish application traffic flow from operational monitoring and automated notifications.

![AWS Monitoring Architecture](monitoring-architecture.png)

### Related Monitoring Documentation

- [CloudWatch Monitoring](cloudwatch-monitoring.md)
- [Alarm Configuration](alarm-configuration.md)
- [SNS Notifications](sns-notifications.md)
- [Monitoring Test Results](monitoring-test-results.md)
- [Serverless Monitoring Validation](serverless-monitoring-validation.md)
