# White-box testing

## Selected function

Function: `validate_task_data` in `app.py`. It validates JSON/form task fields and returns either normalized values or an error. The source function has three sequential decision points (`not isinstance(data, dict)`, invalid title predicate, and invalid status predicate).

```python
def validate_task_data(data, existing=None):
    if not isinstance(data, dict):
        return None, "A task object is required"
    title = data.get("title", existing["title"] if existing else None)
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 100:
        return None, "Title must contain 1 to 100 characters"
    status = data.get("status", existing["status"] if existing else "pending")
    if not isinstance(status, str) or status not in VALID_STATUSES:
        return None, "Status must be 'pending' or 'completed'"
    values = {
        "title": title.strip(),
        "description": data.get("description", existing["description"] if existing else ""),
        "due_date": data.get("due_date", existing["due_date"] if existing else ""),
        "status": status,
    }
    return values, None
```

## Control flow graph

```mermaid
flowchart TD
    A([Start]) --> B{D1: data is dict?}
    B -- No --> X1[Return object error]
    B -- Yes --> C[Read title]
    C --> D{D2: title invalid?}
    D -- Yes --> X2[Return title error]
    D -- No --> E[Read status]
    E --> F{D3: status invalid?}
    F -- Yes --> X3[Return status error]
    F -- No --> G[Build normalized values]
    G --> H([Return success])
```

## Cyclomatic complexity

There are three binary decisions and one connected component.

- Decisions + 1: `3 + 1 = 4`.
- `E − N + 2P`: nodes N=12 (Start, D1, error1, Read title, D2, error2, Read status, D3, error3, build, success return, End); edges E=14 (including the three exits to End); components P=1. Thus `14 − 12 + 2(1) = 4`.

## Independent paths and tests

| Path | Branch sequence | Test input | Expected |
|---|---|---|---|
| P1 | D1 No → D2 Yes | `[]` | Object error |
| P2 | D1 Yes → D2 Yes | `{title: " "}` | Title error |
| P3 | D1 Yes → D2 No → D3 Yes | `{title: "Task", status: "blocked"}` | Status error |
| P4 | D1 Yes → D2 No → D3 No | `{title: "Task", status: "pending"}` | Normalized task values |

Each path is linearly independent and the four cases execute every branch outcome.
