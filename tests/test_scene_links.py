"""Tests for Shareable Scene Links (v1.1.0).

Pins the ?tube=&seed= contract between the copy control, the one-shot applier,
the tube allowlist + seed range, the delegated click wiring, the real control
IDs in public/index.html, plus the 1.1.0 release version pins.
"""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HTML = (REPO / "public" / "index.html").read_text()


def test_share_button_present_and_delegated():
    assert 'data-action="copy-scene-link"' in HTML
    assert 'aria-label="Copy shareable scene link"' in HTML
    assert "action === 'copy-scene-link'" in HTML


def test_oneshot_applier():
    assert "function applySceneFromURL()" in HTML
    assert "function copySceneLink(" in HTML
    assert "__sceneLinkConsumed" in HTML
    assert "applySceneFromURL();" in HTML


def test_values_validated():
    assert "FOUNDRY_TUBES.includes(t)" in HTML
    assert "FOUNDRY_TUBES.includes(currentTube)" in HTML
    assert "n >= 1 && n <= 1000" in HTML
    assert ".slice(0, 50)" not in HTML  # no hidden truncation games; caps are explicit


def test_serialized_ids_exist_in_html():
    assert 'id="foundryConfig"' in HTML
    assert 'id="sceneMetaLabel"' in HTML
    assert 'class="tube-chip' in HTML
    for tube in ("gold", "amber", "cyan", "emerald", "crimson"):
        assert f'data-tube="{tube}"' in HTML, f"missing tube {tube}"


def test_no_new_inline_handlers():
    assert HTML.count("onclick") == 0


def test_version_pinned():
    assert "v1.1.0" in HTML
    assert "v1.0.0" not in HTML
