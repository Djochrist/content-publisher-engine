"""Offline quality checks for Markdown blog drafts."""
import re
import unicodedata
from pathlib import Path

def normalize(s):
    return " ".join(unicodedata.normalize("NFKC", s).casefold().split())

def validate(paths):
    ids, titles, bodies, errors = set(), set(), set(), []
    for path in paths:
        content = path.read_text(encoding="utf-8")
        parts = re.split(r"(?m)^## (\d+)\. (.+)$", content)
        for i in range(1, len(parts), 3):
            number, title, body = int(parts[i]), parts[i+1], parts[i+2].strip()
            for value, seen, label in [(number, ids, "ID"), (normalize(title), titles, "title"), (normalize(body), bodies, "body")]:
                if value in seen:
                    errors.append(f"Duplicate {label}: {number}")
                seen.add(value)
            if not title.strip() or len(body.split()) < 15:
                errors.append(f"Incomplete draft: {number}")
    if ids != set(range(1, 91)):
        errors.append("Expected IDs 1 through 90")
    return errors

if __name__ == "__main__":
    errors = validate(sorted(Path(__file__).parent.glob("blog-drafts*.md")))
    if errors:
        raise SystemExit("\n".join(errors))
    print("90 drafts validated; no exact duplicates. Offline only.")
