# -*- coding: utf-8 -*-
"""Generate MP3 audio files for all EN cards using gTTS (Google Translate TTS).
Outputs to audio/ dir with sanitized filenames mapped via audio_index.json.
Incremental: skips files that already exist. Runs in batches with retries.
"""
import json
import os
import re
import time
from pathlib import Path

BASE = Path(__file__).parent
AUDIO_DIR = BASE / "audio"
INDEX_FILE = AUDIO_DIR / "audio_index.json"  # en_key -> relative path

# --- collect all unique EN expressions ---
words = json.loads((BASE / "data.json").read_text(encoding="utf-8"))
phrases = json.loads((BASE / "phrases_data.json").read_text(encoding="utf-8"))
net_path = BASE / "network_data.json"
network = json.loads(net_path.read_text(encoding="utf-8")) if net_path.exists() else []

unique = list(dict.fromkeys(
    [d["en"] for d in words] +
    [d["en"] for d in phrases] +
    [d["en"] for d in network]
))
print(f"unique expressions to generate: {len(unique)}")

# --- load existing index ---
INDEX_FILE.parent.mkdir(exist_ok=True)
idx = json.loads(INDEX_FILE.read_text(encoding="utf-8")) if INDEX_FILE.exists() else {}

# --- sanitize filename ---
def key(en):
    """Stable filesystem-safe key for an English expression."""
    s = en.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "_", s)           # any non-alnum -> underscore
    s = re.sub(r"_+", "_", s).strip("_")         # collapse + trim underscores
    if not s:
        s = "item"
    return s[:60]                                # cap length

def relpath(en):
    k = key(en)
    return f"audio/{k}.mp3"

# --- generate ---
from gtts import gTTS

# Collect to-do list
todo = [(en, relpath(en)) for en in unique if relpath(en) not in idx]
# Also check if file physically exists (idx may be stale)
todo = [(en, p) for en, p in todo if not (BASE / p).exists()]
print(f"to generate: {len(todo)}, already have: {len(unique) - len(todo)}")

if todo:
    done, skip = 0, 0
    _start = time.time()
    for i, (en, p) in enumerate(todo):
        full = BASE / p
        full.parent.mkdir(exist_ok=True)
        last_err = None
        for attempt in range(3):
            try:
                tts = gTTS(en, lang="en", tld="co.uk")
                tts.save(str(full))
                idx[en] = p
                done += 1
                break
            except Exception as e:
                last_err = e
                time.sleep(1.5 + attempt * 2)
        else:
            skip += 1
            print(f"  FAIL: {en[:50]}: {last_err}", flush=True)
        if (i + 1) % 100 == 0:
            INDEX_FILE.write_text(json.dumps(idx, ensure_ascii=False, indent=0), encoding="utf-8")
            rate = (i + 1) / max(1, time.time() - _start)
            print(f"  ... {i+1}/{len(todo)}  done={done} skip={skip}  {rate:.1f}/s", flush=True)
    INDEX_FILE.write_text(json.dumps(idx, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"generated={done} skipped={skip}", flush=True)

# --- write index ---
INDEX_FILE.write_text(json.dumps(idx, ensure_ascii=False, indent=0), encoding="utf-8")

# --- stats ---
total_bytes = sum((BASE / p).stat().st_size for p in idx.values() if (BASE / p).exists())
print(f"audio files: {len(idx)}, total {total_bytes/1024/1024:.1f} MB")
print("DONE")
