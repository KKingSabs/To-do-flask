# Software Quality Engineering Assignment 3

This repository contains the group submission for Software Quality Engineering Assignment 3. The subject under test is a Flask and SQLite to-do application. The work applies black-box and white-box test design, browser automation, API testing, and load testing, then records the test evidence and findings in the `documentation/` folder.

The application is based on the open-source [YugG03/todo-flask-app](https://github.com/YugG03/todo-flask-app). Its original authorship is acknowledged; this repository is the group's assignment work. The group's GitHub repository is [KKingSabs/To-do-flask](https://github.com/KKingSabs/To-do-flask).

## Group members and work split

| Member | Registration | Main responsibility | Assignment evidence |
|---|---|---|---|
| **Saboor Khan** | 24P-3006 | Black-box and white-box test design and analysis. | `documentation/black_box_testing.md` covers scenarios, test cases, and the required black-box techniques. `documentation/white_box_testing.md` explains the selected function, control-flow graph, cyclomatic complexity, independent paths, and path tests. |
| **Aun Anis** | 24P-3017 | Automated and tool-assisted testing: Selenium, Postman/Newman, and JMeter. | `selenium/` and `screenshots/` contain browser automation evidence; `postman/` and `documentation/postman_execution.json` contain API collection and run evidence; `jmeter/` and `documentation/performance_report.md` contain the load-test plan, results, and comparison. |

The execution, defect, and final summary documents consolidate the results from these activities. Commit history should be used as the record of Git contributions; this table describes the agreed assignment responsibilities.

## What the application does

The application provides a small task manager with a server-rendered web interface and JSON API. Users can create, list, view, edit, complete, and delete tasks. Task records are stored in SQLite using a direct SQL data-access layer.

The API is rooted at `/api/tasks`:

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/tasks` | List tasks |
| `POST` | `/api/tasks` | Create a task |
| `GET` | `/api/tasks/<id>` | Retrieve one task |
| `PUT` | `/api/tasks/<id>` | Update a task |
| `DELETE` | `/api/tasks/<id>` | Delete a task |

The web interface includes `/tasks`, `/add-task`, and task editing routes. Task titles are validated, and status values are restricted to `pending` and `completed`.

## Assignment work and evidence

- **Black-box testing:** equivalence partitioning, boundary-value analysis, decision tables, state-transition testing, and use-case testing are documented in `documentation/black_box_testing.md`.
- **White-box testing:** `documentation/white_box_testing.md` documents the selected handler, its control-flow graph, cyclomatic complexity, independent paths, and tests for those paths.
- **Execution and defects:** `documentation/test_execution_report.md` records expected and actual outcomes; `documentation/defect_report.md` records reported defects and their disposition.
- **Selenium:** JavaScript WebDriver tests exercise browser navigation and task interactions, including a negative validation case. Logs and screenshots are saved under `selenium/` and `screenshots/`.
- **Postman/Newman:** `postman/collection.json` is the importable API collection. `postman/` includes the Newman package setup, and `documentation/postman_execution.json` records execution evidence.
- **JMeter:** `jmeter/performance_test.jmx` is the load-test plan. Results for the 5-user and 20-user profiles are stored in `jmeter/results/`; the analysis and comparison are in `documentation/performance_report.md`.
- **Final report:** `documentation/assignment_report.pdf` is the submission report; `documentation/assignment_report.html` is its source. `documentation/final_testing_summary.md` provides the concise test summary.
- **Checklist:** `FINAL_SUBMISSION_CHECKLIST.md` maps assignment requirements to their evidence and notes any remaining submission actions.

## Project structure

```text
SQE_Assignment_3/
├── app.py                              # Flask routes, JSON API, and web handlers
├── db.py                               # SQLite connection and task CRUD helpers
├── schema.sql                          # Tasks table schema and status constraint
├── requirements.txt                    # Python dependencies
├── README.md                           # Project, assignment, and contribution guide
├── FINAL_SUBMISSION_CHECKLIST.md       # Requirement-to-evidence checklist
├── templates/
│   ├── tasks.html                      # Task list and actions
│   ├── add_task.html                   # Add-task form
│   └── edit_task.html                  # Edit-task form
├── tests/
│   ├── test_task.py                    # API and application tests
│   └── test_black_box_cases.py         # Black-box case checks
├── documentation/
│   ├── black_box_testing.md            # Black-box scenarios and test design
│   ├── white_box_testing.md            # CFG, complexity, paths, and tests
│   ├── test_execution_report.md        # Test execution outcomes
│   ├── defect_report.md                # Defect records and disposition
│   ├── performance_report.md           # JMeter results and comparison
│   ├── postman_execution.json          # API collection execution evidence
│   ├── final_testing_summary.md        # Concise final testing summary
│   ├── assignment_report.html          # Source for the final report
│   └── assignment_report.pdf           # Final submission report
├── selenium/
│   ├── package.json                    # Selenium test scripts and dependencies
│   ├── package-lock.json               # Locked Node dependencies
│   ├── execution.log                   # Recorded browser-test run
│   └── tests/tasks.test.js             # Browser automation tests
├── postman/
│   ├── collection.json                # Importable API test collection
│   ├── package.json                    # Newman scripts and dependencies
│   └── package-lock.json               # Locked Newman dependencies
├── jmeter/
│   ├── performance_test.jmx            # Configurable load-test plan
│   └── results/
│       ├── 5-users/                    # 5-user raw results and generated reports
│       └── 20-users/                   # 20-user raw results and generated reports
└── screenshots/
    ├── selenium-add-task.png           # Successful task creation evidence
    ├── selenium-update-status.png      # Status update evidence
    └── selenium-empty-title.png        # Empty-title validation evidence
```

## Technology

- Python 3.10 or newer
- Flask and SQLite
- pytest
- Selenium WebDriver with JavaScript/Node.js
- Postman or Newman
- Apache JMeter 5.6.3 for the recorded performance runs

## Run the application

From the repository root, create and activate a virtual environment, install dependencies, and start Flask:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser. Starting `app.py` initializes the SQLite database. The default database file is `tasks.db`; tests use an isolated temporary database.

## Run the tests

Run the Python suite from the repository root:

```powershell
python -m pytest -q
```

For the Selenium suite, keep the Flask server running in one terminal and run these commands in another:

```powershell
cd selenium
npm ci
npm test
```

For the Postman collection via Newman:

```powershell
cd postman
npm ci
npm test
```

The JMeter plan and recorded profile settings are described in `documentation/performance_report.md`. JMeter must be installed separately to rerun the load tests.

## Git and collaboration

The assignment branch, `feature/sqa-assignment-3`, has been published to the [group repository](https://github.com/KKingSabs/To-do-flask), and a pull request has been opened there for review. Preserve the upstream project attribution in this README. Assignment changes belong in the group's repository; do not push assignment commits to the original `YugG03/todo-flask-app` repository. The pull request is available from the repository's [Pull requests page](https://github.com/KKingSabs/To-do-flask/pulls).

## Database schema

The `tasks` table is defined in `schema.sql`. It stores an auto-incrementing ID, required title, optional description and due date, and a status restricted to `pending` or `completed`. `db.py` provides database initialization and create/read/update/delete helpers.
