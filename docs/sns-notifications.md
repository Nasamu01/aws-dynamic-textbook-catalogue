# SNS notifications

Region: eu-west-1. Topic: `textbook-monitoring-alerts`.

## Reproduce
1. In Amazon SNS, create a Standard topic with the name above, or reuse the existing topic.
2. Create an Email subscription using an authorized recipient address.
3. Confirm the subscription through the confirmation email.
4. Configure each CloudWatch CPU alarm to notify the topic when entering ALARM.
5. Verify the subscription and alarm history.

The RDS manual alarm test delivered an email on 2026-12-02. Do not publish email addresses, account identifiers or credentials in public documentation.
