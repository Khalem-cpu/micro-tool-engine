import string

def run(payload):
    text = payload.get("text", "")
    return {"result": text.translate(str.maketrans("", "", string.punctuation))}
