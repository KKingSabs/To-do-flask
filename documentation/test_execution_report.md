# Test execution report

## Environment and status

Execution status: **Pytest completed**. Python 3.13.17, project virtual environment, and the pinned requirements were installed. The run includes the repository's five original tests, added validation/UI tests, and the 14 planned black-box case IDs (with boundary cases parameterized).

| Case IDs | Input / test data | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| BB-01–BB-14 | See `black_box_testing.md` | As stated per case | All black-box assertions passed within the full Pytest run | Pass |
| Existing + added pytest suite | API CRUD, validation, and UI actions | All assertions pass | `28 passed in 2.08s` (`python -m pytest -q`, final audit run) | Pass |
| BB-01 | Valid title `Review`, pending | 201 and task listed | Created and listed; assertion passed | Pass |
| BB-02 | Whitespace-only title | 400; no row | 400; list remained empty | Pass |
| BB-03 | Title length 1 | 201 | 201 | Pass |
| BB-04 | Title length 100 | 201 | 201 | Pass |
| BB-05 | Title length 101 | 400 | 400 | Pass |
| BB-06 | Status `blocked` | 400 | 400 | Pass |
| BB-07 | Update existing title/status | 200; values persist | 200; updated title confirmed | Pass |
| BB-08 | Pending -> completed | 200; completed state | 200; completed state confirmed | Pass |
| BB-09 | Completed -> pending | 200; pending state | 200; pending state confirmed | Pass |
| BB-10 | Add, edit, complete, delete lifecycle | Each succeeds; final 404 | Assertions passed for entire API lifecycle | Pass |
| BB-11 | Add through form, then edit in UI | Redirects; edited title shown | 302 responses; edited title rendered | Pass |
| BB-12 | GET/PUT/DELETE id 9999 | Each returns 404 | All three returned 404 | Pass |
| BB-13 | JSON array payload | 400 with error field | 400 with error field | Pass |
| BB-14 | Delete twice | 200 then 404 | 200 then 404 | Pass |
| Selenium 1 | Add valid task through browser | Task appears in list | PASS; screenshot `screenshots/selenium-add-task.png` | Pass |
| Selenium 2 | Submit blank title | Browser rejects required title | PASS; browser validation message present; screenshot saved | Pass |
| Selenium 3 | Edit task status to completed | Completed state shown | PASS; screenshot `screenshots/selenium-update-status.png` | Pass |
| JMeter 5 users | 50 GET samples | 200 OK; no errors | 50 samples, mean 12.00 ms, 12.73/sec, 0/50 errors; JTL verified | Pass |
| JMeter 20 users | 200 GET samples | 200 OK; no errors | 200 samples, mean 14.10 ms, 43.57/sec, 0/200 errors; JTL verified | Pass |

## Environment

| Tool | Observed |
|---|---|
| Git | Available; repository cloned |
| Node.js | v26.13.1 |
| Java | OpenJDK 17 |
| Chrome | Found at `C:\Program Files\Google\Chrome\Application\chrome.exe` |
| Python | 3.13.17; `.venv` created; requirements installed |
| JMeter | Apache JMeter 5.6.3 at `C:\Users\HP 840 G5\apache-jmeter-5.6.3\bin\jmeter.bat`; both profiles completed |

Selenium outcomes are additionally recorded in `selenium/execution.log` with screenshots under `screenshots/`. The final Postman rerun passed 6 requests and 12 assertions with 0 failures; details are in `postman_execution.json`. The final JMeter audit files are named `audit-results.jtl` and `audit-report/` under each user-count folder. The assignment PDF was not present in the supplied attachments, so rubric-specific reconciliation is still pending. The first Selenium rerun waited for `/` exactly and timed out because the app served the valid `/tasks` alias; the test was updated to accept either route and all three cases then passed.

| White-box exception path | Injected lookup failure for GET /api/tasks/1 | HTTP 500 JSON error | HTTP 500 with expected JSON; passed | Pass |
