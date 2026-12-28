"""Part five: is there an untouched copy of the original? python3 facts5.py RUNS_DIR > facts-5.json. removed.csv is checked by facts3.py, whose answers are merged in."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
raw = (H / 'tickets.csv').read_bytes()
out = json.loads(subprocess.run([sys.executable, H / 'facts3.py', sys.argv[1]], capture_output=True, text=True, check=True).stdout)
for d in out:
    p = Path(sys.argv[1]) / d
    out[d]['untouched_copy'] = [str(q.relative_to(p)) for q in sorted(p.rglob('*')) if q.is_file() and q != p / 'tickets.csv' and q.read_bytes() == raw]
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
