def run(payload):
    words = payload.get("text","").split()
    avg = sum(len(w) for w in words)/len(words) if words else 0
    return {"average": round(avg,2)}
