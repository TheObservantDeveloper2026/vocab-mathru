# -*- coding: utf-8 -*-
"""Attach 'audio' field to each card in data.json / phrases_data.json / network_data.json
based on the relative paths in audio_index.json. Only cards whose en expression has an MP3
in the index get the field set. Law/grammar sets have no audio field (template hides speaker).
"""
import json
from pathlib import Path
from collections import Counter

BASE = Path(__file__).parent
INDEX = json.loads((BASE / "audio" / "audio_index.json").read_text(encoding="utf-8"))

def attach(name):
    p = BASE / name
    if not p.exists(): return 0, 0
    data = json.loads(p.read_text(encoding="utf-8"))
    attached, already = 0, 0
    for d in data:
        path = INDEX.get(d["en"])
        if path:
            if d.get("audio") != path:
                d["audio"] = path
                attached += 1
            else:
                already += 1
        else:
            d.pop("audio", None)  # remove stale
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return attached, already

for fname in ["data.json", "phrases_data.json"]:
    a, al = attach(fname)
    print(f"{fname}: attached {a}, already {al}")

# network_data.json is inside build_network.py's parse() output
# but also exists as a standalone file after parsing
net_path = BASE / "network_data.json"
if net_path.exists():
    a, al = attach("network_data.json")
    print(f"network_data.json: attached {a}, already {al}")
