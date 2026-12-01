#!/usr/bin/env python3
"""UserPromptSubmit hook: a prompt that is exactly "start - <name>" (any case,
dash optional) tells Claude to run the `start` skill for that profile, so the
shorthand never depends on the model recognising it."""
import json, re, sys

try:
    prompt = json.load(sys.stdin).get("prompt", "")
except ValueError:
    sys.exit(0)
m = re.fullmatch(r"\s*start\s*[-:]?\s*([A-Za-z][\w-]*)\s*", prompt, re.I)
if m:
    print(f'The user typed the start trigger for profile "{m.group(1)}". '
          f'Invoke the Skill tool now with skill "start" and args "{m.group(1)}", and follow it to the end.')
