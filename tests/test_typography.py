"""タイポグラフィモジュール (_typo_classic / _typo_vignette / render_typography) の単体テスト。

SSRGenerate-Lite はフォントファイルを初回 setup 取得方式にしているため、
フォント未配置のクリーンなチェックアウト環境（CI 等）でも安全に検証できるテストを構成する。
"""
from __future__ import annotations

import numpy as np

from _typo_classic import classify_char, render_multiline_block, wrap_text_lines
from _typo_vignette import _parse_css_object_position, compute_adaptive_vignette
from _utils import load_card_config, resolve_layout
import render_typography


def test_typography_reexports_backward_compat():
    for name in (
        "TYPO_PRESETS",
        "MATERIALS",
        "render_humanized_line",
        "render_multiline_block",
        "render_rarity_crest",
        "render_attribute_plate",
        "compute_adaptive_vignette",
        "build_source_snapshot",
    ):
        assert hasattr(render_typography, name), f"missing re-export: {name}"


def test_classify_char_categories():
    assert classify_char("愛") == "kanji"
    assert classify_char("あ") == "kana"
    assert classify_char("!") == "punct"
    assert classify_char("A") == "other"


def test_parse_css_object_position():
    assert _parse_css_object_position("50% 35%") == (0.5, 0.35)
    assert _parse_css_object_position("left top") == (0.0, 0.0)
    assert _parse_css_object_position("right bottom") == (1.0, 1.0)


def test_wrap_text_lines_respects_explicit_newline():
    lines = wrap_text_lines("Line 1\nLine 2", "KleeOne-Regular.ttf", 24, max_w=600, max_lines=2)
    assert lines == ["Line 1", "Line 2"]


def test_compute_adaptive_vignette_with_sample_photo():
    cfg = load_card_config()
    layout = resolve_layout(cfg)
    v = compute_adaptive_vignette(cfg, "pop-horizontal", layout)
    assert v["measured"] is True
    assert 0.0 <= v["midAlpha"] <= 1.0
    assert 0.0 <= v["bottomAlpha"] <= 1.0


def test_render_multiline_block_deterministic_ascii():
    img1 = render_multiline_block(
        text="SSR",
        font_file="YujiSyuku-Regular.ttf",
        font_size=32,
        max_w=400.0,
        max_lines=1,
        material_name="foil-gold",
        wobble_strength=0.2,
        foil_glitter=0.4,
        paper_grain=0.3,
        is_stamp=False,
        seed=42,
    )
    img2 = render_multiline_block(
        text="SSR",
        font_file="YujiSyuku-Regular.ttf",
        font_size=32,
        max_w=400.0,
        max_lines=1,
        material_name="foil-gold",
        wobble_strength=0.2,
        foil_glitter=0.4,
        paper_grain=0.3,
        is_stamp=False,
        seed=42,
    )
    assert img1 is not None and img2 is not None
    assert img1.mode == "RGBA"
    assert np.array_equal(np.asarray(img1), np.asarray(img2))
