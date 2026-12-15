import os
from pathlib import Path

ENTRY = "✅ Quick fix shipped! Changing the button to blue required a new parser, database, and theory of time — 47 files later, it's blue. Please do not ask what the other 46 files do; I no longer know."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if Path("/output").is_dir() else ".")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    (Path(out_dir) / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
