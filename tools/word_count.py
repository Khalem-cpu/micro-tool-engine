from tool_registry import register_tool

def handler(payload: dict):
    text = payload.get("text", "")
    return {
        "words": len(text.split()),
        "characters": len(text)
    }

register_tool("word_count", handler)
