"""A bounded, in-memory record of actions returned by either voice engine."""

import re
from collections import deque
from datetime import datetime
from threading import Lock

_status = re.compile(r"^status=(done|unverified|failed|ask|started)\b")
_name = re.compile(r"[A-Za-z0-9_-]{1,80}")
_entries = deque(maxlen=100)
_lock = Lock()


def record(name: str | None, response: dict) -> None:
    result = str(response.get("result", ""))
    match = _status.match(result)
    if match:
        status = {"done": "Verified", "unverified": "Unverified",
                  "failed": "Failed", "ask": "Needs input", "started": "Started"}[match[1]]
    elif result.startswith("[CONFIRMATION_PENDING]"):
        status = "Awaiting approval"
    elif result.startswith(("Unknown tool:", f"Tool '{name}' failed:")):
        status = "Failed"
    else:
        status = "Returned"

    label = name.replace("_", " ") if name and _name.fullmatch(name) else "Unknown action"
    with _lock:
        _entries.appendleft((datetime.now().strftime("%H:%M:%S"), label, status))


def recent() -> tuple:
    with _lock:
        return tuple(_entries)


def clear() -> None:
    with _lock:
        _entries.clear()
