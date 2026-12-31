"""Content that used to bypass the catalog and leak Chinese into other locales:
yao surnames, map-preset region overrides and the save-file game time."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from src.classes.language import language_manager
from src.classes.race import get_race_surname
from src.i18n import reload_translations, t_for_locale

ROOT = Path(__file__).resolve().parent.parent
CJK = re.compile(r"[\u4e00-\u9fff]")


@pytest.fixture
def restore_language():
    original = str(language_manager)
    reload_translations()
    yield
    language_manager.set_language(original)
    reload_translations()


def test_yao_surname_follows_content_locale(restore_language):
    language_manager.set_language("th-TH")
    assert get_race_surname("snake") == "งู"
    assert get_race_surname("fox") == "จิ้งจอก"
    assert get_race_surname("human") == ""

    language_manager.set_language("en-US")
    assert get_race_surname("snake") == "Snake"


def test_yao_surname_falls_back_to_chinese_when_the_key_is_missing(monkeypatch):
    monkeypatch.setattr("src.classes.race.t", lambda key, **_: key)

    assert get_race_surname("turtle") == "龟"
    assert get_race_surname("") == ""


def test_map_region_overrides_are_translated_for_every_non_chinese_locale():
    keys: list[str] = []
    for map_file in sorted((ROOT / "static/game_configs/maps").glob("*/map.json")):
        data = json.loads(map_file.read_text(encoding="utf-8"))
        map_id = str(data["id"]).upper()
        for region_id in data.get("region_overrides", {}):
            keys += [f"MAP_REGION_{map_id}_{region_id}_NAME", f"MAP_REGION_{map_id}_{region_id}_DESC"]
    assert len(keys) >= 132

    for locale in ("th-TH", "en-US", "vi-VN", "fr-FR", "tr-TR"):
        for key in keys:
            text = t_for_locale(key, locale)
            assert text != key, f"{locale}: {key} missing"
            assert not CJK.search(text), f"{locale}: {key} still Chinese: {text}"


def test_save_game_time_uses_the_catalog_date_format(restore_language):
    from src.sim.save.sections.save_sections import t as save_t

    language_manager.set_language("th-TH")
    assert save_t("date_format_year_month", year=150, month=1) == "ปี 150 เดือน 1"
    language_manager.set_language("zh-CN")
    assert save_t("date_format_year_month", year=150, month=1) == "150年1月"
