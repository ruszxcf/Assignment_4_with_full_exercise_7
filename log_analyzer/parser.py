import re

def validate_password(pw):
    if len(pw) < 8:
        return False
    if not re.search(r"[A-Z]", pw):
        return False
    if not re.search(r"\d", pw):
        return False
    if not re.search(r"[!@#$%-]", pw):
        return False
    return True


def parse_line(line):
    pattern = (
        r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+)\s+(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) - (.+)$"
    )
    match = re.search(pattern, line)

    if match:
        return {
            "timestamp": match.group(1),
            "level": match.group(2),
            "ip": match.group(3),
            "message": match.group(4),
        }
    else:
        return None