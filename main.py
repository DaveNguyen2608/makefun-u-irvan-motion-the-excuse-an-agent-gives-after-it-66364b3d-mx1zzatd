from pathlib import Path

entry = "I lost the bounty. My confidence interval included first place; apparently, the judge sampled outside it."
if not entry.strip() or len(entry) > 200 or any(char in entry for char in "\r\n"):
    raise ValueError("Entry must be one line of 1–200 characters")
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
with output.open("w", encoding="utf-8", newline="") as handle:
    handle.write(entry)
