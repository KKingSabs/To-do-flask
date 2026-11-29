# Final testing summary

Black-box design covers equivalence partitioning, boundary value analysis, decision tables, state transitions, scenario-based testing, and error guessing across 14 planned cases. White-box analysis selects the shared validator, with three decisions and cyclomatic complexity 4.

- **Black-box execution:** All 14 documented case IDs passed as checks in the 27-test Pytest run.
- **Defects:** Three genuine defects were fixed and verified: disabled UI actions/missing edit flow, inconsistent invalid-input handling, and the broken Add Task return link.
- **Selenium:** 3 JavaScript cases passed (add, reject blank title, update status); screenshots and log saved.
- **Postman:** 6 requests and 12 assertions passed, including invalid status; JSON execution report saved.
- **JMeter:** Both local runs completed with zero errors: 5 users averaged 13.86 ms at 12.78 requests/second; 20 users averaged 13.69 ms at 43.33 requests/second.
- **Quality assessment:** Core API, UI, browser, API automation, and the two local performance profiles passed their recorded checks. The instructor rubric PDF was not supplied, so rubric-specific reconciliation remains open.
