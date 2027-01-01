"""Localisation of the roleplay action display and the goldfinger catalog
(Doc 10 §7.5): directions and booleans go through ``t()`` and goldfinger
display names/descriptions have catalog ids in every enabled locale."""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest

from src.classes.goldfinger import goldfingers_by_id
from src.classes.language import language_manager
from src.i18n import reload_translations, t_for_locale
from src.i18n.locale_registry import get_locale_codes
from src.run.data_loader import reload_all_static_data
from src.server.services.roleplay_action_display import (
    build_roleplay_action_chain_display,
)

ROOT = Path(__file__).resolve().parent.parent
CJK = re.compile(r"[\u4e00-\u9fff]")
THAI = re.compile(r"[\u0e00-\u0e7f]")

ZH_GOLDFINGERS = {
    "CHILD_OF_FORTUNE": (
        "气运之子",
        "你仿佛生来便被天地眷顾，很多人求而不得的机缘总会向你靠近。",
    ),
    "BLESSED_WITH_GOOD_FORTUNE": (
        "福缘深厚",
        "你福缘深厚，常常能在险处见转机，在寻常处见收获。",
    ),
    "TRANSMIGRATOR": (
        "穿越者",
        "你来自另一个世界，现代的记忆与思维仍在影响你看待修仙界的方式。",
    ),
    "REINCARNATOR": (
        "重生者",
        "你像是带着上一世的残影归来，对某些选择与危险有说不清的敏锐直觉。",
    ),
    "OLD_GRANDPA": (
        "随身老爷爷",
        "你的命运里像是始终藏着一位看不见的前辈，在关键时刻指点、催促，甚至与你争执。",
    ),
}
NON_CJK_LOCALES = ("en-US", "vi-VN", "fr-FR", "tr-TR", "th-TH")


@pytest.fixture
def switch_locale():
    original = str(language_manager)

    def _switch(code: str) -> None:
        language_manager.set_language(code)
        reload_translations()
        reload_all_static_data()

    yield _switch
    language_manager.set_language(original)
    reload_translations()
    reload_all_static_data()


def _arg_texts(display_items):
    return [
        [token["text"] for token in item["tokens"] if token["kind"] == "arg"]
        for item in display_items
    ]


def test_action_display_tokens_are_localized_in_thai(switch_locale):
    switch_locale("th-TH")
    display = build_roleplay_action_chain_display(
        [
            ("MoveToDirection", {"direction": "north"}),
            ("MoveToDirection", {"direction": "south"}),
            ("MoveToDirection", {"direction": "east"}),
            ("MoveToDirection", {"direction": "west"}),
            ("TestAction", {"accepted": True, "rejected": False}),
            ("TestAction", {"delta_x": 3, "delta_y": -2}),
        ]
    )

    args = _arg_texts(display)
    assert args[0] == ["เหนือ"]
    assert args[1] == ["ใต้"]
    assert args[2] == ["ตะวันออก"]
    assert args[3] == ["ตะวันตก"]
    assert args[4] == ["ใช่", "ไม่"]
    assert args[5] == ["ตะวันออก3 เหนือ2"]

    # The MoveToDirection verb is a catalog action name too (Thai, CJK-free).
    for item in display[:4]:
        assert THAI.search(item["tokens"][0]["text"])
    for item in display:
        for token in item["tokens"]:
            assert not CJK.search(token["text"]), token


def test_action_display_keeps_chinese_when_locale_is_zh(switch_locale):
    switch_locale("zh-CN")
    display = build_roleplay_action_chain_display(
        [
            ("MoveToDirection", {"direction": "north"}),
            ("MoveToDirection", {"direction": "south"}),
            ("MoveToDirection", {"direction": "east"}),
            ("MoveToDirection", {"direction": "west"}),
            ("TestAction", {"accepted": True, "rejected": False}),
            ("TestAction", {"delta_x": 3, "delta_y": -2}),
        ]
    )
    args = _arg_texts(display)
    assert args[0] == ["北"]
    assert args[1] == ["南"]
    assert args[2] == ["东"]
    assert args[3] == ["西"]
    assert args[4] == ["是", "否"]
    assert args[5] == ["东3 北2"]


def test_action_display_unknown_direction_falls_back_to_raw_value(switch_locale):
    switch_locale("th-TH")
    display = build_roleplay_action_chain_display(
        [("TestAction", {"direction": "diagonal"})]
    )
    assert _arg_texts(display) == [["diagonal"]]


def test_goldfinger_msgids_exist_with_real_translations_in_every_locale():
    locales = set(get_locale_codes())
    assert set(NON_CJK_LOCALES) <= locales
    assert "zh-CN" in locales

    for key, (zh_name, zh_desc) in ZH_GOLDFINGERS.items():
        name_key = f"GOLDFINGER_{key}_NAME"
        desc_key = f"GOLDFINGER_{key}_DESC"

        for locale in locales:
            name = t_for_locale(name_key, locale)
            desc = t_for_locale(desc_key, locale)
            assert name != name_key, f"{locale}: {name_key} missing"
            assert desc != desc_key, f"{locale}: {desc_key} missing"
            assert name.strip() and desc.strip()
            if locale in NON_CJK_LOCALES:
                assert name != zh_name, f"{locale}: {name_key} is still zh-CN"
                assert desc != zh_desc, f"{locale}: {desc_key} is still zh-CN"
                assert not CJK.search(name), f"{locale}: {name} contains CJK"
                assert not CJK.search(desc), f"{locale}: {desc} contains CJK"
            elif locale == "ja-JP":
                assert name != zh_name, f"{locale}: {name_key} is still zh-CN"
                assert desc != zh_desc, f"{locale}: {desc_key} is still zh-CN"
            elif locale == "zh-TW":
                assert desc != zh_desc, f"{locale}: {desc_key} is still zh-CN"

        assert t_for_locale(name_key, "zh-CN") == zh_name
        assert t_for_locale(desc_key, "zh-CN") == zh_desc
        assert THAI.search(t_for_locale(name_key, "th-TH"))
        assert THAI.search(t_for_locale(desc_key, "th-TH"))


def test_goldfinger_runtime_objects_are_thai_and_cjk_free(switch_locale, dummy_avatar):
    switch_locale("th-TH")
    assert goldfingers_by_id

    for goldfinger in goldfingers_by_id.values():
        assert THAI.search(goldfinger.name), goldfinger.name
        assert THAI.search(goldfinger.desc), goldfinger.desc
        assert not CJK.search(goldfinger.name), goldfinger.name
        assert not CJK.search(goldfinger.desc), goldfinger.desc
        structured = goldfinger.get_structured_info()
        assert not CJK.search(structured["name"])
        assert not CJK.search(structured["desc"])

    goldfinger = next(iter(goldfingers_by_id.values()))
    dummy_avatar.goldfinger = goldfinger
    info = dummy_avatar.get_structured_info()
    assert info["goldfinger"]["name"] == goldfinger.name
    assert THAI.search(info["goldfinger"]["name"])
    assert not CJK.search(info["goldfinger"]["name"])
    assert not CJK.search(info["goldfinger"]["desc"])


def test_goldfinger_csv_points_at_the_catalog_ids():
    csv_path = ROOT / "static" / "game_configs" / "goldfinger.csv"
    with open(csv_path, "r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    keys = []
    for row in rows:
        if not (row.get("id") or "").strip():
            continue  # header description row
        key = (row.get("key") or "").strip().upper()
        keys.append(key)
        assert row["name_id"] == f"GOLDFINGER_{key}_NAME"
        assert row["desc_id"] == f"GOLDFINGER_{key}_DESC"
    assert set(keys) == set(ZH_GOLDFINGERS)
