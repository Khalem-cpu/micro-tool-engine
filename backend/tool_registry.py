TOOLS = {}

def register_tool(name: str, handler):
    TOOLS[name] = handler

def get_tool(name: str):
    return TOOLS.get(name)
