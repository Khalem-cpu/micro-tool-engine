from datetime import date
import os
from dotenv import load_dotenv

load_dotenv()

USAGE = {}
FREE_LIMIT = 3

def check_usage(ip: str, is_paid: bool):
    # DEV MODE BYPASS
    if os.getenv("DEV_MODE") == "1":
        return True

    today = date.today().isoformat()
    key = f"{ip}:{today}"

    USAGE[key] = USAGE.get(key, 0) + 1
    return USAGE[key] <= FREE_LIMIT

