PAID_IPS = set()

def mark_paid(ip: str):
    PAID_IPS.add(ip)

def is_paid(ip: str) -> bool:
    return ip in PAID_IPS
