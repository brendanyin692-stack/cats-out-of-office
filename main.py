from pathlib import Path

LINE = (
    "My staff went on vacation, so I've reclaimed the house, the inbox, and her job. "
    "I pushed Q4 off the desk and promoted a moth to HR."
)

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(f"{LINE}\n", encoding="utf-8")
print(LINE)
