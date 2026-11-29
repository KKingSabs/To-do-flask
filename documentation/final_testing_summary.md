# Final testing summary

Black-box design covers equivalence partitioning, boundary value analysis, decision tables, state transitions, scenario-based testing, and error guessing across 14 planned cases. White-box analysis selects the shared validator, with three decisions and cyclomatic complexity 4.

- **Black-box execution:** All 14 documented case IDs passed as checks in the 27-test Pytest run.
- **Defects:** Two genuine source defects were fixed and verified: disabled UI actions/missing edit flow, and inconsistent invalid-input handling.
- **Selenium:** 3 JavaScript cases passed (add, reject blank title, update status); screenshots and log saved.
- **Postman:** 6 requests and 12 assertions passed, including invalid status; JSON execution report saved.
- **JMeter:** Reusable 5/20 user plan created. No metrics collected because disk space was insufficient for extraction.
- **Quality assessment:** Core API and UI behavior passed the executed unit, browser, and API checks. Performance testing and the missing instructor PDF review remain incomplete; do not treat quality as fully validated until these are done.
