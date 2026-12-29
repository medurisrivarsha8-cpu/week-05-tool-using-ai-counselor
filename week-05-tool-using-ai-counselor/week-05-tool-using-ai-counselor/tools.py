"""Two read-only tools exposed by the campus counselor."""
from catalog import COURSES

def _get_course(course_id: str):
    if not isinstance(course_id, str) or not course_id.strip():
        raise ValueError("course_id must be a non-empty string")
    key = course_id.strip().lower().replace("-", "_").replace(" ", "_")
    if key not in COURSES:
        raise ValueError(f"Unknown course: {course_id}")
    return COURSES[key]

def get_course_duration(course_id: str) -> dict:
    """Allowed argument: course_id (string). Returns course title and duration."""
    course = _get_course(course_id)
    return {"course": course["title"], "duration": course["duration"]}

def get_course_prerequisites(course_id: str) -> dict:
    """Allowed argument: course_id (string). Returns prerequisite list."""
    course = _get_course(course_id)
    return {"course": course["title"], "prerequisites": course["prerequisites"]}
