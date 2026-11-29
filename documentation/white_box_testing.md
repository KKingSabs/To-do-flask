# White-box testing

## Selected function

The selected unit is `get_task_by_id_api` in `app.py`. It has two sequential binary decisions: whether the lookup raises an exception, and (when it does not) whether a task exists.

```python
def get_task_by_id_api(task_id):
    try:
        task = get_task_by_id(task_id, app.config["DB_NAME"])
        if not task:
            return jsonify({"error": "Task not found"}), 404
        return jsonify(task), 200
    except Exception as e:
        logging.error(f"Error fetching task {task_id}: {e}")
        return jsonify({"error": "Internal server error"}), 500
```

## Control-flow graph

```mermaid
flowchart TD
    A([Start]) --> B[Lookup task]
    B --> C{Lookup raises?}
    C -- Yes --> E[Log exception; return 500]
    C -- No --> D{Task exists?}
    D -- No --> F[Return 404]
    D -- Yes --> G[Return task 200]
    E --> H([End])
    F --> H
    G --> H
```

The exception decision represents the `try`/`except` control-flow split; the existence decision is the explicit `if not task` statement.

## Cyclomatic complexity

There are two binary control-flow decisions and one connected component. Therefore `M = decisions + 1 = 2 + 1 = 3`.

For the explicit CFG above, nodes are Start, lookup, exception decision, 500 return, existence decision, 404 return, 200 return, and End (`N=8`). Edges are Start→lookup, lookup→exception decision, exception-yes→500, exception-no→existence decision, existence-no→404, existence-yes→200, and each of three returns→End (`E=9`). Thus `M = E − N + 2P = 9 − 8 + 2(1) = 3`.

## Independent paths and execution

| Path | Branch sequence | Test | Expected / observed |
|---|---|---|---|
| P1 | Lookup raises | `test_get_task_by_id_returns_500_on_lookup_exception` monkeypatches lookup to raise | HTTP 500 JSON error; passed |
| P2 | Lookup succeeds; task absent | `BB-12` requests ID 9999 | HTTP 404; passed |
| P3 | Lookup succeeds; task exists | Existing-task GET assertion in API CRUD tests | HTTP 200 with task JSON; passed |

These three paths form a linearly independent basis and cover both outcomes of each decision. The full 28-test suite passes.
