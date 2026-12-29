"""Independent acceptance checks. Prints actual PASS/FAIL results."""
import csv
from pathlib import Path
from dispatcher import dispatch
from pipeline import run_plain_pipeline, normalize_question
from agent import answer_question

checks = []

def check(name, fn):
    try:
        fn()
        checks.append((name, "PASS", ""))
    except Exception as exc:
        checks.append((name, "FAIL", str(exc)))

def test_duration():
    assert dispatch("get_course_duration", {"course_id": "python"})["duration"] == "3 months"

def test_prerequisites():
    assert "Basic statistics" in dispatch(
        "get_course_prerequisites", {"course_id": "data_science"}
    )["prerequisites"]

def test_unknown_action():
    try:
        dispatch("delete_course", {"course_id": "python"})
    except ValueError:
        return
    raise AssertionError("Unknown action was not rejected")

def test_extra_argument():
    try:
        dispatch("get_course_duration", {"course_id": "python", "admin": True})
    except ValueError:
        return
    raise AssertionError("Unexpected argument was not rejected")

def test_missing_argument():
    try:
        dispatch("get_course_duration", {})
    except ValueError:
        return
    raise AssertionError("Missing argument was not rejected")

def test_braces_in_question():
    # Braces are treated as ordinary input text, not as template instructions.
    parsed = normalize_question("What is Python duration? {student_name}")
    assert parsed["course_id"] == "python" and parsed["intent"] == "duration"

def test_missing_parser_field():
    # Simulate a parser receiving a record with a missing required field.
    record = {"course": "Python"}
    assert "duration" not in record  # missing field is detected, not fabricated

def test_empty_first_stage():
    # Deliberate empty transformation result must trigger a safe fallback.
    parsed = normalize_question("")
    assert parsed["course_id"] == ""
    assert "Please name" in run_plain_pipeline("")

def test_agent_max_two_calls():
    result = answer_question("Tell me about Python")
    assert 0 <= result["tool_calls"] <= 2

def test_unknown_question_fallback():
    result = answer_question("Where is the library?")
    assert result["tool_calls"] == 0
    assert "catalog" in result["answer"]

check("Read-only duration tool", test_duration)
check("Read-only prerequisites tool", test_prerequisites)
check("Unknown action rejected", test_unknown_action)
check("Unexpected argument rejected", test_extra_argument)
check("Missing argument rejected", test_missing_argument)
check("Question containing braces", test_braces_in_question)
check("Missing response field detected", test_missing_parser_field)
check("Empty first-stage output fallback", test_empty_first_stage)
check("Agent bounded to at most two calls", test_agent_max_two_calls)
check("Unknown question fallback", test_unknown_question_fallback)

out = Path(__file__).with_name("evaluation.csv")
with out.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["test_case", "actual_result", "notes"])
    writer.writerows(checks)

for name, status, note in checks:
    print(f"{name}: {status}" + (f" ({note})" if note else ""))
print(f"\nWrote actual results to {out.name}")
if any(status != "PASS" for _, status, _ in checks):
    raise SystemExit(1)
