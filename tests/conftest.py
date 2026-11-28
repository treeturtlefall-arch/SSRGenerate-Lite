"""pytest 共通設定: scripts/ と agent/ をインポートパスへ追加する。"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
for sub in ("scripts", "agent"):
    p = str(ROOT_DIR / sub)
    if p not in sys.path:
        sys.path.insert(0, p)
