# Xernix v4 (Code Version)

This repo now includes a runnable code conversion of the Xernix v4 behavior.

## Files
- `xernix_v4.py`
  - `SYSTEM_PROMPT_V4`: system prompt text
  - `DEVELOPER_PROMPT_V4`: implementation constraints
  - `MEMORY_TEMPLATE_V4`: memory fallback block
  - `XernixV4`: kickoff + execution-plan helper

## Run
```bash
python3 xernix_v4.py
```

## Integrate in your app
Import constants and pass them to your LLM stack:

```python
from xernix_v4 import SYSTEM_PROMPT_V4, DEVELOPER_PROMPT_V4, XernixV4, UserContext
```

Then call `XernixV4().create_execution_plan(...)` with user context.
