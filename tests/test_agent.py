"""agent/ssr_agent.py の決定論シード・リクエスト正規化・capabilities テスト。"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import ssr_agent


def test_compute_deterministic_seed():
    root = Path(__file__).resolve().parents[1]
    photo = root / "assets" / "photo.jpg"
    s1 = ssr_agent.compute_deterministic_seed(photo, "Title A")
    s2 = ssr_agent.compute_deterministic_seed(photo, "Title A")
    s3 = ssr_agent.compute_deterministic_seed(photo, "Title B")
    assert s1 == s2
    assert s1 != s3
    assert isinstance(s1, int)


def test_validate_and_normalize_request_example():
    root = Path(__file__).resolve().parents[1]
    example_path = root / "agent" / "examples" / "sheet_cute_portrait.json"
    raw = json.loads(example_path.read_text(encoding="utf-8"))
    raw["photo"] = str(root / "assets" / "photo.jpg")
    normalized, resolved_meta, warnings = ssr_agent.validate_and_normalize_request(raw)
    assert normalized["orientation"] == "portrait"
    assert normalized["title"] == raw["title"]
    assert "seed" in normalized
    assert isinstance(resolved_meta, dict)
    assert isinstance(warnings, list)


def test_cli_capabilities_json():
    root = Path(__file__).resolve().parents[1]
    res = subprocess.run(
        [sys.executable, str(root / "agent" / "ssr_agent.py"), "capabilities", "--json"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    payload = json.loads(res.stdout)
    assert payload["repository"] == "SSRGenerate-Lite"
    assert payload["profile"] == "lite"
    assert payload["defaultOutput"]["fps"] == 24
