"""PreToolUse guardrail: block edits to the protected Morse table."""

import json
import sys

PROTECTED = "morse_table.py"

data = json.load(sys.stdin)
file_path = data.get("tool_input", {}).get("file_path", "")

if file_path.replace("\\", "/").endswith(PROTECTED):
    print(
        f"Blocked: {PROTECTED} is protected. Ask the user to change it "
        "and update tests/test_morse.py.",
        file=sys.stderr,
    )
    sys.exit(2)

sys.exit(0)
