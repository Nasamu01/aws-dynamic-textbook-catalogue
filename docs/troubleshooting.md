# Troubleshooting Guide

## AWS Dynamic Textbook Catalogue

Company: Hiddekel-Pishon Trading Company Limited

## 1. Troubleshooting Methodology

Investigate problems systematically:

1. Identify the symptom.
2. Check AWS resource availability.
3. Verify network connectivity.
4. Check security group rules.
5. Inspect application services.
6. Review application logs.
7. Verify database connectivity.
8. Resolve the identified problem.
9. Test and document the solution.

## 2. Website Unavailable After EC2 Stop and Start

### Symptoms

- Previously working website does not open.
- Browser reports a connection timeout.
- Old public IP address is no longer reachable.

### Possible Cause

An automatically assigned EC2 public IPv4
address can change after a stop and start.

### Solution

- Open the EC2 console.
- Select the textbook catalogue instance.
- Confirm the instance is running.
- Wait for status checks to pass.
- Copy the current public IPv4 address.
- Open the current address in a browser.

### Lesson Learned

A public IP address is not a permanent
application endpoint unless configured
appropriately.

A custom domain and stable endpoint are
recommended for production deployments.

## 3. SSH Connection Failure

### Possible Causes

- EC2 instance is stopped.
- Incorrect public IP address.
- Security group does not permit SSH.
- Incorrect SSH username.
- Unauthorized connection source.

### Solution

- Confirm EC2 is running.
- Verify the current public IP address.
- Check inbound TCP port 22.
- Verify the authorized SSH source.
- Use the correct Amazon Linux username.

Default username: ec2-user

Do not expose SSH to the entire internet
as a troubleshooting shortcut.

## 4. Apache Service Failure

Check the Apache service:

    sudo systemctl status httpd

Check Apache configuration:

    sudo apachectl configtest

Inspect Apache logs:

    sudo journalctl -u httpd -n 50 --no-pager

Test the local web server:

    curl -I http://127.0.0.1/

Restart Apache only after identifying
and correcting the problem:

    sudo systemctl restart httpd

## 5. Gunicorn or Flask Application Failure

Check the application service:

    sudo systemctl status textbook-app

Inspect application logs:

    sudo journalctl -u textbook-app -n 50 --no-pager

Test the local application:

    curl -I http://127.0.0.1:8000/

Check listening ports:

    sudo ss -lntp

Gunicorn should listen on:

    127.0.0.1:8000

Do not expose port 8000 publicly.

## 6. HTTP 502 or 503 Error

### Possible Causes

- Gunicorn is not running.
- Apache cannot reach the application.
- Incorrect reverse proxy configuration.
- Application startup failure.

### Solution

- Check the textbook-app service.
- Test localhost port 8000.
- Inspect application logs.
- Verify Apache reverse proxy settings.
- Correct the identified problem.

## 7. MySQL Access Denied Error

### Example

ERROR 1045 (28000): Access denied for user

### Possible Causes

- Incorrect database password.
- Incorrect database username.
- Database account host restriction.
- Account locked or unavailable.
- Authentication configuration mismatch.

### Solution

- Verify the database username.
- Confirm the correct password.
- Verify the authorized database account host.
- Check account status and privileges.
- Confirm the required TLS configuration.

Never print or publish actual passwords.

The Flask application must use its dedicated
read-only database account rather than admin.

## 8. RDS Connection Timeout

### Possible Causes

- RDS instance is stopped or starting.
- Incorrect database endpoint.
- Incorrect database port.
- Security group restrictions.
- Network connectivity problems.

### Solution

- Confirm RDS status is Available.
- Verify the database endpoint.
- Verify TCP port 3306.
- Confirm the RDS inbound security group
  permits connections from the EC2 group.
- Verify VPC network connectivity.

Do not enable public database access
to resolve private connectivity problems.

## 9. TLS Certificate Errors

### Possible Causes

- Missing RDS CA certificate bundle.
- Incorrect certificate file path.
- Invalid or expired certificate.
- Database hostname mismatch.

### Solution

- Verify the RDS CA bundle exists.
- Confirm the configured certificate path.
- Obtain the current official AWS CA bundle.
- Connect using the correct RDS endpoint.
- Retain certificate and identity verification.

Do not disable TLS verification as a shortcut.

## 10. Python Dependency Errors

Activate the virtual environment:

    cd ~/textbook-app
    source venv/bin/activate

Verify installed dependencies:

    pip list

Install required dependencies if missing:

    pip install -r requirements.txt

Check Python syntax:

    python -m py_compile app.py

## 11. Missing Environment Variables

### Symptoms

- Python KeyError.
- Application startup failure.
- Database authentication failure.

### Solution

Verify that the application service receives:

- DB_HOST
- DB_PORT
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_SSL_CA

Check the service configuration securely.

Do not display secret values in screenshots,
terminal output or GitHub documentation.

Environment variables from one interactive
SSH session are not automatically inherited
by another session or by systemd services.

## 12. Services Not Starting After Reboot

Check whether services are enabled:

    sudo systemctl is-enabled httpd
    sudo systemctl is-enabled textbook-app

Check whether services are active:

    sudo systemctl is-active httpd
    sudo systemctl is-active textbook-app

If required, enable automatic startup:

    sudo systemctl enable httpd
    sudo systemctl enable textbook-app

## 13. Bash Command Errors

### Example

command not found

### Possible Cause

Copying the terminal prompt together
with the actual command.

### Solution

Copy only the command itself.

Do not copy the username, hostname,
directory name or dollar-sign prompt.

## 14. GitHub Security Precautions

Before publishing source code:

- Review all files for credentials.
- Verify .gitignore exclusions.
- Exclude actual environment files.
- Exclude private keys.
- Exclude the Python virtual environment.
- Use placeholder configuration values.
- Review staged files before committing.

A .gitignore file does not remove secrets
that have already been committed.

## 15. Cost Management

- Stop EC2 when the laboratory is not needed.
- Stop RDS when the laboratory is not needed.
- Remember that stopped RDS instances
  automatically restart after seven days.
- Monitor AWS Billing and Cost Explorer.
- Review storage, snapshots and public IP costs.
- Delete unnecessary resources when appropriate.

Stopped resources can still incur charges.


## 16. CloudWatch Metrics Not Displaying

### Possible Causes

- Incorrect AWS region.
- Incorrect metric namespace or resource dimension.
- EC2 or RDS instance is stopped.
- Incorrect dashboard time range.
- Delay in metric publication.

### Solution

- Confirm the AWS region is eu-west-1.
- Verify the selected resource and metric.
- Check the resource status.
- Adjust the dashboard time range.
- Allow sufficient time for metric publication.

## 17. CloudWatch Alarm Not Triggering

### Possible Causes

- Incorrect alarm threshold.
- Incorrect evaluation period.
- Insufficient metric data.
- Incorrect resource dimension.
- Alarm actions are disabled.

### Solution

- Review the alarm configuration.
- Verify the threshold and evaluation periods.
- Inspect the alarm history.
- Review missing data treatment.
- Confirm alarm actions are enabled.

## 18. SNS Email Notification Not Received

### Possible Causes

- Email subscription is pending confirmation.
- Incorrect email address.
- Notification was filtered as spam.
- Incorrect SNS topic configured in the alarm.
- Alarm has not transitioned into the configured state.

### Solution

- Verify the SNS subscription status.
- Confirm the subscribed email address.
- Check the spam or junk folder.
- Verify the alarm's SNS action.
- Review CloudWatch alarm history.
- Perform a controlled notification test.

## 19. AWS Lambda Monitoring Validation Failure

### Possible Causes

- Insufficient IAM permissions.
- Incorrect function configuration.
- Invalid test event.
- Function execution timeout.
- Incorrect SNS topic configuration, where applicable.

### Solution

- Review the Lambda execution results.
- Inspect the associated CloudWatch logs.
- Verify the execution role permissions.
- Confirm the test event configuration.
- Verify the SNS topic configuration, where applicable.
- Correct the identified issue and repeat the test.

Maintain least-privilege IAM permissions throughout troubleshooting.

## 20. Related Monitoring Documentation

- [CloudWatch Monitoring](cloudwatch-monitoring.md)
- [Alarm Configuration](alarm-configuration.md)
- [SNS Notifications](sns-notifications.md)
- [Monitoring Test Results](monitoring-test-results.md)
- [Serverless Monitoring Validation](serverless-monitoring-validation.md)

The monitoring troubleshooting scenarios above are operational guidance. Not every failure scenario has been deliberately reproduced or tested.

## 21. Final Lessons Learned

- Troubleshoot one layer at a time.
- Verify configurations before changing them.
- Use logs to identify root causes.
- Protect credentials during troubleshooting.
- Maintain least-privilege access.
- Document problems and their solutions.
- Verify application functionality after changes.

This guide includes encountered problems
and potential troubleshooting scenarios.
Not every failure scenario has been tested.
