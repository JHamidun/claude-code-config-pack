#!/usr/bin/env python3
"""Template timeline for talking-head / B-roll reel editing.

Populate BEATS with your own project clips:
  (clip_id, duration_sec, pan_dir, cut_type, caption_override)
"""
from __future__ import annotations

import os
from pathlib import Path

# Replace with your own project media paths
BGM_PATH = os.environ.get("REEL_BGM_PATH", "assets/bgm.mp3")

BEATS: list[tuple[str, float, str, str, str | None]] = [
    # ("clip_01", 2.0, "in", "hard", None),
    # ("clip_02", 1.8, "left", "hard", None),
]

if __name__ == "__main__":
    print(f"Template ready: {len(BEATS)} beats configured (bgm={BGM_PATH})")
