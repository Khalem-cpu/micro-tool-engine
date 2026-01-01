def run(payload):
    l = len(payload.get("text",""))
    return {"bucket": "short" if l<50 else "medium" if l<200 else "long"}
