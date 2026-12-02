# CPU alarm configuration

| Setting | EC2 | RDS |
|---|---|---|
| Name | textbook-catalogue-high-cpu-alarm | textbook-rds-high-cpu-alarm |
| Namespace | AWS/EC2 | AWS/RDS |
| Resource | textbook-catalogue-server | textbook-lab-db |
| Metric | CPUUtilization | CPUUtilization |
| Statistic | Average (recommended; verify) | Average |
| Period | 5 minutes | 5 minutes |
| Threshold | Greater than 80% | Greater than 80% |
| Datapoints | 2 of 2 | 2 of 2 |
| Missing data | Verify in console | Treat as missing |
| Actions | Enabled; verify topic | SNS textbook-monitoring-alerts |

Create metric alarms using the resource-specific CPU metric. Use a static threshold and configure the ALARM notification. Review and create. The EC2 condition and enabled actions were visible in the alarm list; its full configuration was not independently inspected here.

RDS tags: Project=TextbookCatalogue, Environment=Development, Purpose=Monitoring.
