# Black-box testing

## Rules and equivalence classes

The application accepts a trimmed title containing 1–100 characters and a status of `pending` or `completed`. API routes are `POST /api/tasks`, `GET /api/tasks`, `PUT /api/tasks/<id>`, and `DELETE /api/tasks/<id>`. Form routes support add, edit, completion, and deletion. A due date is optional at the server.

| Field | Class | Example | Expected |
|---|---|---|---|
| Title | Valid, 1–100 characters after trimming | `A`, `Review` | Accepted |
| Title | Empty/whitespace | ` ` | Rejected, 400 |
| Title | Too long | 101 `a` characters | Rejected, 400 |
| Status | Valid pending | `pending` | Accepted |
| Status | Valid completed | `completed` | Accepted |
| Status | Invalid or wrong type | `blocked`, `[]` | Rejected, 400 |
| Task ID | Existing | `1` | Operation succeeds |
| Task ID | Missing | `9999` | 404 |

## Boundary values

| Test | Title length | Expected |
|---|---:|---|
| BVA-01 | 0 | Reject |
| BVA-02 | 1 | Accept |
| BVA-03 | 100 | Accept |
| BVA-04 | 101 | Reject |

## Decision table: create/update validation

| Rule | Valid JSON object? | Title length 1–100? | Status valid? | Result |
|---|---|---|---|---|
| D1 | No | — | — | 400 |
| D2 | Yes | No | — | 400 |
| D3 | Yes | Yes | No | 400 |
| D4 | Yes | Yes | Yes | Continue / success |

## State transition diagram

```mermaid
stateDiagram-v2
    [*] --> Pending: create valid task
    Pending --> Completed: set status completed / Complete action
    Completed --> Pending: set status pending
    Pending --> [*]: delete
    Completed --> [*]: delete
```

## Test cases

Execution steps for API cases: submit the stated request to the running local server; inspect status and JSON; where relevant GET the task to confirm persisted state. Use an isolated database per case.

| ID | Feature / technique | Preconditions | Input data | Execution steps | Expected result | Justification |
|---|---|---|---|---|---|---|
| BB-01 | Create / equivalence partitioning | Empty DB | `POST /api/tasks`, title=`Review`, status=`pending` | Submit valid JSON; GET list | 201; task appears with pending status | Representative valid title/status classes |
| BB-02 | Create / equivalence partitioning | Empty DB | title=`   ` | POST JSON | 400 with validation error; no row | Whitespace-only belongs to invalid title class |
| BB-03 | Create / boundary value | Empty DB | title length 1 | POST JSON | 201 | Lower accepted boundary |
| BB-04 | Create / boundary value | Empty DB | title length 100 | POST JSON | 201 | Upper accepted boundary |
| BB-05 | Create / boundary value | Empty DB | title length 101 | POST JSON | 400; no row | Just outside upper boundary |
| BB-06 | Create / decision table | Empty DB | valid title, status=`blocked` | POST JSON | 400; no row | Invalid status decision rule |
| BB-07 | Update / decision table | Existing pending task id 1 | `PUT /api/tasks/1` title=`Updated`, status=`completed` | Submit JSON; GET id | 200; fields persist | Valid update rule |
| BB-08 | Status / state transition | Existing pending task | status=`completed` | PUT status; GET id | Pending → completed | Tests legal transition |
| BB-09 | Status / state transition | Existing completed task | status=`pending` | PUT status; GET id | Completed → pending | Verifies reverse legal transition |
| BB-10 | Task lifecycle / scenario based | Empty DB | Add `Submit assignment`, edit title, complete, delete | Perform each API operation; GET list | Each operation succeeds; final task absent | Represents end-to-end user workflow |
| BB-11 | Browser lifecycle / scenario based | Server running, browser available | Add then edit task using UI | Submit form; edit; inspect list | Updated title appears | Exercises user-facing forms and navigation |
| BB-12 | Missing task / error guessing | No task id 9999 | GET/PUT/DELETE `/api/tasks/9999` | Call each method | Each returns 404 and stable error JSON | Common invalid identifier edge case |
| BB-13 | Malformed payload / error guessing | Empty DB | POST JSON `[]` or no JSON body | Submit request | 400 validation response, no 500 | Guards against wrong payload type |
| BB-14 | Delete / error guessing | Existing task | DELETE id, then repeat | Delete twice | First 200; second 404 | Detects repeated-operation handling |

## Scenario count and coverage

The cases above cover six required techniques. Scenario groups: valid create/edit (BB-01, BB-07); validation boundaries (BB-02–BB-06); status lifecycle (BB-08–BB-09); end-to-end web/API use (BB-10–BB-11); error conditions (BB-12–BB-14). Results are recorded separately in `test_execution_report.md`; planned expectations are not evidence of execution.
