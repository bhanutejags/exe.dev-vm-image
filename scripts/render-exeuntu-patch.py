import difflib
import json
import sys
from pathlib import Path

repair_dir, response = map(Path, sys.argv[1:])
files = ("Dockerfile", "motd-snippet.bash")

try:
    with response.open(encoding="utf-8") as stream:
        proposal = json.load(stream)
except (UnicodeError, json.JSONDecodeError):
    sys.exit("Sol did not return a JSON object.")

if not isinstance(proposal, dict) or proposal.keys() != set(files):
    sys.exit("Expected only Dockerfile and motd-snippet.bash in the response.")


def lines(text):
    return [line + "\n" for line in text.split("\n")[:-1]]


patch = []
for name in files:
    after = proposal[name]
    if (
        not isinstance(after, str)
        or not after.endswith("\n")
        or "\r" in after
        or "\0" in after
        or len(after) > 131072
    ):
        sys.exit(f"Invalid text for {name}.")
    before = (repair_dir / "upstream" / name).read_text(encoding="utf-8")
    if not before.endswith("\n"):
        sys.exit(f"Upstream {name} has no final newline.")
    patch.extend(difflib.unified_diff(lines(before), lines(after), f"a/{name}", f"b/{name}"))

if not patch:
    sys.exit("The proposed patch is empty.")

(repair_dir / "artifact" / "exeuntu-slim.patch").write_text("".join(patch), encoding="utf-8")
