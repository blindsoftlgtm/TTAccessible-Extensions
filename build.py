import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).parent
for source in ("moderator.py", "discussion.py"):
    subprocess.run([sys.executable, "-B", str(root / source)], check=True)
items = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(root.glob("*.ttx"))]
(root / "extensions.json").write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
