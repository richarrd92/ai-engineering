import json
from pathlib import Path

def load_loans(path):
    with Path(path).open(encoding="utf-8") as f:   # closed automatically
        return json.load(f)

def save_loans(path, loans):
    Path(path).write_text(json.dumps(loans, indent=2), encoding="utf-8")