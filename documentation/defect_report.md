# Defect report

## DEF-01 — UI task actions were disabled (fixed)

- **Description:** Complete and Delete buttons in the task list had the HTML `disabled` attribute; there was no edit action.
- **Reproduction:** Open task list with an existing task; click Complete or Delete.
- **Expected:** Status changes, task is removed, and user can edit task details.
- **Actual before fix:** Buttons could not be activated; no edit route existed.
- **Resolution:** Added active completion, delete, and edit forms/routes.
- **Verification:** Pending live execution because Python is not installed/available on PATH.

## DEF-02 — Invalid API data produced server errors (fixed in source)

- **Description:** Invalid status reached SQLite's CHECK constraint and was caught as generic 500. A malformed JSON list could raise when `.get` was called. Title length was not validated.
- **Reproduction:** POST `{"title":"Task","status":"blocked"}` or POST a JSON array; test title exceeding 100 characters.
- **Expected:** Consistent 400 validation response.
- **Actual before fix:** Could produce generic 500 or accept overlong title.
- **Resolution:** Added shared `validate_task_data` for form and API create/update.
- **Verification:** Pending execution.
