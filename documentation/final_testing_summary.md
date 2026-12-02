# Final testing summary

Black-box design covers equivalence partitioning, boundary value analysis, decision tables, state transitions, scenario-based testing, and error guessing across 14 planned cases. White-box analysis selects the GET-by-ID handler, with two decisions and cyclomatic complexity 3.

- **Black-box execution:** All 14 documented case IDs passed as checks in the 28-test Pytest run.
- **Defects:** Three genuine defects were fixed and verified: disabled UI actions/missing edit flow, inconsistent invalid-input handling, and the broken Add Task return link.
- **Selenium:** 3 JavaScript cases passed (add, reject blank title, update status); screenshots and log saved.
- **Postman:** 6 requests and 12 assertions passed, including invalid status; JSON execution report saved.
- **JMeter:** The final audit runs completed with zero errors: 5 users averaged 12.00 ms at 12.73 requests/second; 20 users averaged 14.10 ms at 43.57 requests/second.
- **Git collaboration:** The assignment branch `feature/sqa-assignment-3` is published to the group repository, and the pull request has been opened for review. The repository and member role split are documented in the README and final report.
- **Quality assessment:** Core API, UI, browser, API automation, and the two local performance profiles passed their recorded checks. The original assignment PDF was reviewed against all eight tasks, and all eight rubric tasks are documented as complete. Group members: Saboor Khan (24P-3006) and Aun Anis (24P-3017).

