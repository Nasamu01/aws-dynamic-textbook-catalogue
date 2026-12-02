# Monitoring test results

Date: 2026-12-02. Region: eu-west-1.

| Test | Result |
|---|---|
| Both CPU alarms created | Pass |
| Both alarm actions enabled | Pass |
| RDS manual state transition | Pass |
| SNS action execution and email receipt | Pass (RDS test) |
| Six dashboard widgets visible | Pass |
| Live metric collection | Pending |
| Real CPU threshold breach | Not tested |

## Evidence
RDS alarm history shows creation at 11:19:21 UTC, manual transition from INSUFFICIENT_DATA to ALARM and successful SNS action at 13:03:58 UTC, and return to INSUFFICIENT_DATA at 13:04:40 UTC. The received email identifies the manual test as its reason. This validates notification delivery, not actual CPU overload detection.

## Next verification
During the next planned lab session, start resources as needed, wait for metrics, refresh the dashboard and check both alarms. Allow at least two five-minute periods and ingestion time. If no data appears, check region, resource dimensions, time range and resource status. Stop resources again when finished to limit cost. Avoid deliberate overload on production systems.
