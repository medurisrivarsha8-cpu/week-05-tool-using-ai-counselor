"""Argument-validating allowlist dispatcher."""
from tools import get_course_duration, get_course_prerequisites

ALLOWED_TOOLS = {
    "get_course_duration": {
        "function": get_course_duration,
        "allowed_args": {"course_id"},
    },
    "get_course_prerequisites": {
        "function": get_course_prerequisites,
        "allowed_args": {"course_id"},
    },
}

def dispatch(action: str, arguments: dict) -> dict:
    if action not in ALLOWED_TOOLS:
        raise ValueError(f"Unknown action: {action}")
    if not isinstance(arguments, dict):
        raise TypeError("arguments must be a dictionary")
    allowed = ALLOWED_TOOLS[action]["allowed_args"]
    unexpected = set(arguments) - allowed
    missing = allowed - set(arguments)
    if unexpected:
        raise ValueError(f"Unexpected argument(s): {sorted(unexpected)}")
    if missing:
        raise ValueError(f"Missing argument(s): {sorted(missing)}")
    return ALLOWED_TOOLS[action]["function"](**arguments)
