# Fixed Terminal-Bench 2 task: log-report

This repository contains the repaired Harbor task.

## Validation

```bash
harbor run -p log-report -a oracle
harbor run -p log-report --agent nop
```

Expected rewards:

- Oracle: `1`
- No-op: `0`

The leaked `environment/solution_hint.py` file from the broken task was removed and is not copied into the agent image.
