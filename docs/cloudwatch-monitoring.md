# CloudWatch monitoring

## Objective
Monitor the AWS textbook catalogue web server and MySQL database in eu-west-1 (Ireland).

Dashboard: `textbook-catalogue-monitoring-dashboard`.

| Widget | Metrics | Purpose |
|---|---|---|
| EC2 CPU | CPUUtilization | Server load |
| RDS CPU | CPUUtilization | Database load |
| Database connections | DatabaseConnections | Connection activity |
| Free storage | FreeStorageSpace | Remaining database storage (bytes) |
| Network traffic | NetworkIn, NetworkOut | EC2 traffic (bytes) |
| Alarm status | Both CPU alarms | Operational status |

## Reproduce
In CloudWatch, create a dashboard with the name above. Add line widgets using the EC2 per-instance metrics for `textbook-catalogue-server` and RDS per-database metrics for `textbook-lab-db`. Select the corresponding metrics above. CPU graphs use Average over five minutes. Add an alarm status widget containing both CPU alarms. Save the dashboard.

## Cost and limitations
Stopped resources may not publish metrics. Dashboards, alarms and retained storage may incur charges. Review billing allowances. Live metric verification remains pending.
