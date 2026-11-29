# JMeter performance report

## Test design

The JMeter plan in `jmeter/performance_test.jmx` targets the local `GET /api/tasks` endpoint only. Set `-Jusers=5` and `-Jusers=20` for the two configurations; thread count and ramp-up are parameterized while the endpoint and loop count stay constant.

## Results

| Virtual users | Average response time | Throughput | Error rate | Result file |
|---:|---:|---:|---:|---|
| 5 | Not measured | Not measured | Not measured | Not run |
| 20 | Not measured | Not measured | Not measured | Not run |

No performance samples were produced. The official binary archive was downloaded, but extraction exhausted available disk space before JMeter could run. An initial attempt also stopped at report output-directory setup. Do not interpret the empty result directories as zero latency or zero errors. After JMeter is installed and space is available, run from the project root:

```powershell
New-Item -ItemType Directory -Force jmeter/results/5-users, jmeter/results/20-users | Out-Null
jmeter -n -t jmeter/performance_test.jmx -Jusers=5 -Jresults=jmeter/results/5-users/results.jtl -e -o jmeter/results/5-users/report
jmeter -n -t jmeter/performance_test.jmx -Jusers=20 -Jresults=jmeter/results/20-users/results.jtl -e -o jmeter/results/20-users/report
```

Retain the generated `.jtl` and HTML reports and enter average response time, throughput, and error rate above.
