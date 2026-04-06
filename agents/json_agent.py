import json

def process_json(data: str):
    try:
        parsed = json.loads(data)

        keys = list(parsed.keys())

        summary = f"This JSON contains {len(keys)} fields: {', '.join(keys)}."

        return {
            "keys": keys,
            "summary": summary
        }

    except:
        return {
            "error": "Invalid JSON"
        }