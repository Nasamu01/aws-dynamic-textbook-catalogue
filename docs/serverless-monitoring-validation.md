# Serverless monitoring and failure-queue validation

**Date:** 11 December 2026  
**Region:** eu-west-1 (Ireland)

## Alarm configuration

| Alarm | Namespace / metric | Threshold | Period | Evaluation periods | Missing data |
|---|---|---|---|---|---|
| textbook-catalogue-high-cpu-alarm | AWS/EC2 / CPUUtilization | >80% | 300 s | 2 | missing |
| textbook-rds-high-cpu-alarm | AWS/RDS / CPUUtilization | >80% | 300 s | 2 | missing |
| textbook-low-stock-lambda-error-alarm | AWS/Lambda / Errors | >=1 | 60 s | 1 | notBreaching |
| textbook-sqs-failure-queue-alarm | AWS/SQS / ApproximateNumberOfMessagesVisible | >=1 | 60 s | 1 | notBreaching |

All four alarm actions were enabled. Lambda dimension: FunctionName=TextbookLowStockFunction. SQS dimension: QueueName=TextbookLowStockFailureQueue.

## Monitoring architecture

```mermaid
flowchart TD
  EC2[EC2 CPU] --> A[CloudWatch CPU alarm]
  RDS[RDS CPU] --> B[CloudWatch CPU alarm]
  L[Lambda Errors] --> C[CloudWatch Lambda alarm]
  Q[SQS visible messages] --> D[CloudWatch SQS alarm]
  A --> E[SNS textbook-monitoring-alerts]
  B --> E
  C --> F[SNS TextbookSystemErrorAlert]
  D --> F
  E --> G[Administrator email]
  F --> G
```

Three SNS email subscriptions were confirmed: TextbookSystemErrorAlert, TextbookLowStockAlert (business inventory alerts), and textbook-monitoring-alerts (infrastructure alerts).

## Testing and validation

- Lambda: manually set the alarm to ALARM using AWS CLI. Email received with reason "Manual test of Lambda error notification". Alarm subsequently returned to OK with missing data treated as non-breaching. This verifies notification delivery, not a real Lambda execution error.
- SQS: initial queue counts were zero. Sent a synthetic message with test=true, source=manual-monitoring-test and reason=Simulated textbook processing failure. CloudWatch observed one visible message and automatically entered ALARM at 14:29:05 UTC. SNS email received.
- SQS cleanup: received the synthetic message, inspected its body, and deleted it using its receipt handle. Visible, delayed and in-flight approximate counts returned to zero. CloudWatch automatically returned to OK at 14:42:05 UTC after observing a zero datapoint.
- Final audit: Lambda and SQS alarms OK; EC2 and RDS alarms INSUFFICIENT_DATA because both resources were stopped. Actual sustained CPU threshold breach and automatic Lambda-to-failure-queue delivery were not established by this test.

## Operational runbook

1. On Lambda alarm, inspect CloudWatch Logs for execution errors and inspect the failure queue.
2. On SQS alarm, inspect message content and investigate the underlying failure. Preserve genuine failed events until remediation and safe replay or disposal are approved.
3. For a known synthetic test message only, delete using the current receipt handle; do not purge the entire queue.
4. Verify queue counts and allow time for CloudWatch metric publication and reevaluation.
5. Treat OK with missing data configured as notBreaching as absence of a detected breach, not proof of successful execution. Consider separate heartbeat monitoring if required.

## Read-only CLI audit

```bash
aws cloudwatch describe-alarms --alarm-name-prefix textbook- \
  --query 'MetricAlarms[].{Name:AlarmName,State:StateValue,Metric:MetricName,Threshold:Threshold,ActionsEnabled:ActionsEnabled}' \
  --region eu-west-1 --output table --no-cli-pager

aws sns list-subscriptions --region eu-west-1 \
  --query 'Subscriptions[].{Topic:TopicArn,Protocol:Protocol,Status:SubscriptionArn}' \
  --output table --no-cli-pager
```

## Cost and security notes

EC2 and RDS were stopped at final verification. RDS automatically restarts after seven consecutive days stopped. Storage, backups and monitoring may continue to incur charges. Review billing and scheduled automation before leaving the lab unattended. Redact account IDs, email addresses, receipt handles and credentials from portfolio screenshots.

## Skills demonstrated

CloudWatch metric alarms, SNS notifications, SQS message lifecycle, AWS CLI auditing, incident triage, metric-based recovery validation and operational cost awareness.
