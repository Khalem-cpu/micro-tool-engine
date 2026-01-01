from collections import Counter
def run(payload):
    words = payload.get("text","").lower().split()
    return {"word": Counter(words).most_common(1)[0][0] if words else ""}
