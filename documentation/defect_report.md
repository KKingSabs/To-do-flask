# Defect report

## DEF-01 — UI task actions were disabled (fixed)

- **Description:** Complete and Delete buttons in the task list had the HTML `disabled` attribute; there was no edit action.
- **Reproduction:** Open task list with an existing task; click Complete or Delete.
- **Expected:** Status changes, task is removed, and user can edit task details.
- **Actual before fix:** Buttons could not be activated; no edit route existed.
- **Resolution:** Added active completion, delete, and edit forms/routes.
- **Verification:** Fixed and verified. Pytest form lifecycle checks and the Selenium status update passed; screenshots are in `screenshots/`.

## DEF-02 — Invalid API data produced server errors (fixed in source)

- **Description:** Invalid status reached SQLite's CHECK constraint and was caught as generic 500. A malformed JSON list could raise when `.get` was called. Title length was not validated.
- **Reproduction:** POST `{"title":"Task","status":"blocked"}` or POST a JSON array; test title exceeding 100 characters.
- **Expected:** Consistent 400 validation response.
- **Actual before fix:** Could produce generic 500 or accept overlong title.
- **Resolution:** Added shared `validate_task_data` for form and API create/update.
- **Verification:** Fixed and verified. Pytest title-boundary, invalid-status, malformed-payload, and update tests passed; the Postman invalid-status request returned 400 with an error field.

## DEF-03 — Add-page return link opened a missing route (fixed)

- **Description:** The Add Task page links back to `/tasks`, while the list page was originally registered only at `/`.
- **Reproduction:** Open `/add-task` and click “Back to Task List”.
- **Expected:** The task list opens.
- **Actual before fix:** The link returned 404.
- **Resolution:** Added `/tasks` as a second route for the task list.
- **Verification:** The BB-11 scenario loads `/tasks` after editing and confirms the edited task is rendered; Pytest passes.
