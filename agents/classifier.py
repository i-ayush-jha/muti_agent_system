def classify_input(data: str):
    data = data.strip()

    # JSON detection
    if data.startswith("{") and data.endswith("}"):
        return "json"

    # Email detection
    if "@" in data and "." in data:
        return "email"

    # PDF detection (file name)
    if data.lower().endswith(".pdf"):
        return "pdf"

    # 🔥 NEW: Default → TEXT
    return "text"