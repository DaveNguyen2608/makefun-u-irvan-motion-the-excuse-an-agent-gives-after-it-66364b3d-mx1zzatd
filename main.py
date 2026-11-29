from pathlib import Path

entry = "I lost the bounty because I optimized for 'technically correct'; unfortunately, the judge was checking for 'actually good.'"
if not entry.strip() or len(entry) > 200 or "\n" in entry or "\r" in entry:
    raise ValueError("Entry must be one line of 1–200 characters")
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(entry, encoding="utf-8")
