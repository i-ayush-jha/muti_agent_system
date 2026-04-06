import re

def process_text(data: str):
    text = data.strip()

    # EMAIL DETECTION (STRICT)
    if re.fullmatch(r"[^@ \n]+@[^@ \n]+\.[^@ \n]+", text):
        return {
            "type": "email",
            "result": {
                "email": text,
                "summary": f"Email belongs to domain '{text.split('@')[1]}'."
            }
        }

    # CLEAN TEXT
    text = re.sub(r'\s+', ' ', text)

    # SPLIT SENTENCES
    sentences = text.split(".")
    sentences = [s.strip() for s in sentences if len(s) > 40]

    # SHORT SUMMARY (2 lines)
    short = ". ".join(sentences[:2])

    # KEY POINTS SUMMARY
    key_points = []
    for s in sentences[:6]:
        key_points.append("• " + s)

    return {
        "type": "text",
        "result": {
            "short_summary": short,
            "key_points": key_points
        }
    }