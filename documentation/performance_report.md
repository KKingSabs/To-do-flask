# JMeter performance report

## Test design

The JMeter plan in `jmeter/performance_test.jmx` targets the local `GET /api/tasks` endpoint only. Set `-Jusers=5` and `-Jusers=20` for the two configurations; thread count and ramp-up are parameterized while the endpoint and loop count stay constant.

## Results

| Virtual users | Average response time | Throughput | Error rate | Result file |
|---:|---:|---:|---:|---|
| 5 | 12.00 ms | 12.73 requests/sec | 0.00% (0/50) | `jmeter/results/5-users/audit-results.jtl` |
| 20 | 14.10 ms | 43.57 requests/sec | 0.00% (0/200) | `jmeter/results/20-users/audit-results.jtl` |

## Interpretation and reproduction

The audit rerun at 20 users produced higher observed throughput with a 2.10 ms higher average response time. These measurements describe the current development server and machine only. They are not a production capacity estimate. Each user ran 10 GET requests; ramp-up was 5 seconds in both profiles. The original run files are also retained as `results.jtl` and `report/` in each profile folder; the `audit-results.jtl` and `audit-report/` pair is the final audit measurement.

The final audit HTML dashboards are under `jmeter/results/5-users/audit-report/` and `jmeter/results/20-users/audit-report/`. JMeter 5.6.3 is installed at `C:\Users\HP 840 G5\apache-jmeter-5.6.3\bin\jmeter.bat`. To reproduce from the project root:

```powershell
New-Item -ItemType Directory -Force jmeter/results/5-users, jmeter/results/20-users | Out-Null
$jmeter = 'C:\Users\HP 840 G5\apache-jmeter-5.6.3\bin\jmeter.bat'
& $jmeter -n -t jmeter/performance_test.jmx -Jusers=5 -l jmeter/results/5-users/results.jtl -e -o jmeter/results/5-users/report
& $jmeter -n -t jmeter/performance_test.jmx -Jusers=20 -l jmeter/results/20-users/results.jtl -e -o jmeter/results/20-users/report
```

The `.jtl` and HTML reports for both profiles are already included in their result folders.
