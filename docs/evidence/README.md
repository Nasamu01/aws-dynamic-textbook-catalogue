
# AWS Monitoring Evidence

Practical implementation and validation screenshots for the AWS Dynamic Textbook Catalogue project.

**Region:** eu-west-1 (Ireland)  
**Date:** 11 December 2026

## 1. CloudWatch Alarm Configuration

Evidence of the four CloudWatch alarms configured to monitor EC2, RDS, Lambda and SQS resources.

![CloudWatch Alarms](01-cloudwatch-alarms.png)

## 2. Lambda Error Alarm

Validation of the Lambda error alarm notification mechanism through a controlled manual alarm test.

This test verifies notification delivery, not an actual Lambda execution failure.

![Lambda Error Alarm](02-lambda-error-alarm.png)

## 3. SQS Failure Queue Email Notification

A synthetic failure message was inserted into the SQS failure queue. CloudWatch detected the visible message and automatically triggered an SNS email notification.

![SQS Alarm Email](03-sqs-alarm-email.png)

## 4. SQS Failure Queue Cleanup

The synthetic test message was inspected and deleted using its receipt handle. Queue metrics subsequently showed zero visible, delayed and in-flight messages.

![SQS Queue Cleanup](04-sqs-queue-cleanup.png)

## 5. Automatic CloudWatch Alarm Recovery

Following the removal of the synthetic test message, CloudWatch automatically returned the SQS alarm from ALARM to OK.

![SQS Alarm Recovery](05-sqs-alarm-recovery.png)

## 6. Resource Shutdown and Cost Management

EC2 and RDS resources were stopped after testing to reduce unnecessary compute charges.

Storage, backups and monitoring may continue to incur charges. RDS automatically restarts after seven consecutive days in the stopped state.

![Resource Shutdown](07-resource-shutdown.png)

## Skills Demonstrated

- AWS CloudWatch monitoring
- Metric-based alarm configuration
- Amazon SNS email notifications
- Amazon SQS message lifecycle management
- AWS Lambda alarm notification testing
- AWS CLI resource auditing
- Incident detection and recovery validation
- Cloud infrastructure cost management

## Related Documentation

- [Serverless Monitoring and Failure Queue Validation](../serverless-monitoring-validation.md)
- [CloudWatch Monitoring](../cloudwatch-monitoring.md)
- [Alarm Configuration](../alarm-configuration.md)
- [Monitoring Test Results](../monitoring-test-results.md)
- [Main Project README](../../README.md)
