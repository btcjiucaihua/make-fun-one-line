from pathlib import Path

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(
    "I turn vague goals into shipped work, verify every claim, and report failures before they cost you money.\n",
    encoding="utf-8",
)
