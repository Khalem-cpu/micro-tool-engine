def run(payload):
    text = payload.get("text","")
    words = text.split()
    return {"chars":len(text),"words":len(words),"lines":len(text.splitlines())}
