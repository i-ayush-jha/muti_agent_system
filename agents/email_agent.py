def process_email(data: str):
    try:
        domain = data.split("@")[-1]

        return {
            "email": data,
            "summary": f"This is an email address belonging to domain '{domain}'."
        }

    except:
        return {
            "error": "Invalid email format"
        }