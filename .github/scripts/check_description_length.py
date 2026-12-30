import re
import sys

MAX_DESCRIPTION_LENGTH = 300

ENTRY_RE = re.compile(r"^[-*]\s+\[([^\]]+)\]\(https?://[^\s)]+\)\s+[-–—]{1,2}\s+(.+)$")


def find_long_descriptions(lines, limit=MAX_DESCRIPTION_LENGTH):
    violations = []
    for number, line in enumerate(lines, start=1):
        match = ENTRY_RE.match(line.strip())
        if match and len(match.group(2)) > limit:
            violations.append((number, match.group(1), len(match.group(2))))
    return violations


def main(path="README.md"):
    with open(path, encoding="utf-8") as f:
        violations = find_long_descriptions(f.read().splitlines())
    for number, name, length in violations:
        print(
            f"::error file={path},line={number}::{name}: description is {length} characters "
            f"(limit {MAX_DESCRIPTION_LENGTH})"
        )
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
