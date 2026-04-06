import json
import re
from agents.text_agent import process_text
from agents.pdf_agent import process_pdf

# ============================
# 🔹 EMAIL CHECK (STRICT)
# ============================
def is_email(text: str):
    return re.fullmatch(r"[^@ \n]+@[^@ \n]+\.[^@ \n]+", text.strip())


# ============================
# 🔹 TYPE DETECTION
# ============================
def detect_type(data: str):
    data = data.strip()

    # PDF file path check
    if data.lower().endswith(".pdf"):
        return "pdf"

    # JSON check
    try:
        json.loads(data)
        return "json"
    except:
        pass

    # Email check (STRICT)
    if is_email(data):
        return "email"

    # Default = text
    return "text"


# ============================
# 🔹 ROUTER
# ============================
def route_task(task_type, data):
    print(f"[Router] Routing to {task_type} agent")

    # PDF
    if task_type == "pdf":
        return process_pdf(data)

    # JSON
    elif task_type == "json":
        parsed = json.loads(data)
        return {
            "type": "json",
            "result": {
                "keys": list(parsed.keys()),
                "summary": f"JSON contains {len(parsed)} fields."
            }
        }

    # EMAIL
    elif task_type == "email":
        return process_text(data)

    # TEXT
    elif task_type == "text":
        return process_text(data)

    # UNKNOWN
    return {
        "type": "unknown",
        "result": {
            "error": "Unknown task"
        }
    }