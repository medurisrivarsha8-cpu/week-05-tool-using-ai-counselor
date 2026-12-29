"""Bounded counselor agent: no more than two read-only tool calls."""
from dispatcher import dispatch
from pipeline import normalize_question

def answer_question(question: str) -> dict:
    parsed = normalize_question(question)
    course_id, intent = parsed["course_id"], parsed["intent"]
    if not course_id:
        return {"answer": "I can answer questions about the courses in my catalog. Please name a course.", "tool_calls": 0}
    if intent == "duration":
        result = dispatch("get_course_duration", {"course_id": course_id})
        return {"answer": f'{result["course"]} takes {result["duration"]}.', "tool_calls": 1}
    if intent == "prerequisites":
        result = dispatch("get_course_prerequisites", {"course_id": course_id})
        return {"answer": f'{result["course"]} requires: {", ".join(result["prerequisites"])}.', "tool_calls": 1}
    # A broad course question may use both permitted tools, capped at two calls.
    duration = dispatch("get_course_duration", {"course_id": course_id})
    prereqs = dispatch("get_course_prerequisites", {"course_id": course_id})
    return {
        "answer": f'{duration["course"]}: {duration["duration"]}. Prerequisites: {", ".join(prereqs["prerequisites"])}.',
        "tool_calls": 2,
    }
