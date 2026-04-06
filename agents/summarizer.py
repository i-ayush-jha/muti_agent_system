def summarize_text(text):
    sentences = text.split(".")

    # Remove empty lines
    sentences = [s.strip() for s in sentences if s.strip()]

    # Take important sentences (longer ones)
    sentences = sorted(sentences, key=len, reverse=True)

    # Return top 2 meaningful sentences
    return ". ".join(sentences[:2])