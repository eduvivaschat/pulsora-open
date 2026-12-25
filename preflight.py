"""Validate a media production brief before human-reviewed export.

This checks metadata only. It cannot establish copyright ownership or inspect
media files. No network operations or publication actions are performed.
"""
import json
import sys


def validate(brief):
    if not isinstance(brief, dict):
        return ["Brief must be an object"]
    errors = []
    for key in ("title", "source", "rights_basis"):
        if not isinstance(brief.get(key), str) or not brief[key].strip():
            errors.append(f"Missing {key}")
    for key in ("width", "height"):
        if type(brief.get(key)) is not int or brief[key] <= 0:
            errors.append(f"Invalid {key}")
    if brief.get("human_approved") is not True:
        errors.append("Human approval required")
    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python preflight.py <brief.json>", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            brief = json.load(file)
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 2
    errors = validate(brief)
    print(json.dumps({"ready": not errors, "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
