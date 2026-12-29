"""Plain Python and LangChain pipelines with the same three steps."""
from dispatcher import dispatch

def normalize_question(question: str) -> dict:
    if not isinstance(question, str):
        raise TypeError("question must be a string")
    q = question.strip()
    if not q:
        return {"question": q, "course_id": "", "intent": "unknown"}
    lowered = q.lower()
    course_id = next((key for key in (
        "python", "ai_ml", "data_science", "cyber_security",
        "web_development", "cloud_computing"
    ) if key.replace("_", " ") in lowered or key in lowered), "")
    if "duration" in lowered or "long" in lowered or "months" in lowered:
        intent = "duration"
    elif "prerequisite" in lowered or "requirement" in lowered or "need" in lowered:
        intent = "prerequisites"
    else:
        intent = "unknown"
    return {"question": q, "course_id": course_id, "intent": intent}

def choose_tool(data: dict) -> dict:
    if data["intent"] == "duration":
        return {**data, "action": "get_course_duration"}
    if data["intent"] == "prerequisites":
        return {**data, "action": "get_course_prerequisites"}
    return {**data, "action": ""}

def format_result(data: dict) -> str:
    if not data["action"] or not data["course_id"]:
        return "I can help with course duration or prerequisites. Please name a catalog course."
    result = dispatch(data["action"], {"course_id": data["course_id"]})
    if "duration" in result:
        return f'{result["course"]} duration: {result["duration"]}.'
    return f'{result["course"]} prerequisites: {", ".join(result["prerequisites"])}.'

def run_plain_pipeline(question: str) -> str:
    # Three identical conceptual steps: normalize -> choose tool -> format result
    return format_result(choose_tool(normalize_question(question)))

def run_langchain_pipeline(question: str) -> str:
    """Same three steps composed with LangChain RunnableSequence."""
    try:
        from langchain_core.runnables import RunnableLambda
    except ImportError as exc:
        raise RuntimeError(
            "LangChain is not installed. Run: pip install -r requirements.txt"
        ) from exc
    chain = (
        RunnableLambda(normalize_question)
        | RunnableLambda(choose_tool)
        | RunnableLambda(format_result)
    )
    return chain.invoke(question)
