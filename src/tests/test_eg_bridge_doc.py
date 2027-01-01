"""Keeps ``Docs/EG_BRIDGE.md`` honest: every documented endpoint must exist in
the router with the documented HTTP method."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from src.server import main


DOC_PATH = Path(__file__).resolve().parents[2] / "Docs" / "EG_BRIDGE.md"

METHOD_PATH_PATTERN = re.compile(r"`(GET|POST|PATCH|PUT|DELETE)\s+(/api/[^`\s]+)`")


def _documented_endpoints() -> list[tuple[str, str]]:
    text = DOC_PATH.read_text(encoding="utf-8")
    found = METHOD_PATH_PATTERN.findall(text)
    # de-duplicate while keeping order
    seen: set[tuple[str, str]] = set()
    ordered: list[tuple[str, str]] = []
    for method, path in found:
        key = (method.upper(), path)
        if key not in seen:
            seen.add(key)
            ordered.append(key)
    return ordered


def _router_endpoints() -> set[tuple[str, str]]:
    endpoints: set[tuple[str, str]] = set()

    def walk(routes) -> None:
        for route in routes:
            path = getattr(route, "path", None)
            methods = getattr(route, "methods", None)
            if path and methods:
                for method in methods:
                    endpoints.add((str(method).upper(), str(path)))
                continue
            # FastAPI groups included routers; the underlying router holds the routes.
            inner = getattr(route, "original_router", None)
            if inner is not None and getattr(inner, "routes", None):
                walk(inner.routes)

    walk(main.app.routes)
    return endpoints


def test_doc_exists_and_documents_the_bridge_endpoints():
    assert DOC_PATH.exists(), f"missing {DOC_PATH}"
    pairs = set(_documented_endpoints())
    required = {
        ("POST", "/api/v1/command/bridge/advance"),
        ("POST", "/api/v1/command/bridge/set-hero"),
        ("GET", "/api/health"),
        ("PATCH", "/api/settings"),
        ("POST", "/api/v1/command/game/start"),
        ("GET", "/api/v1/query/runtime/status"),
        ("POST", "/api/v1/command/roleplay/start"),
        ("POST", "/api/v1/command/avatar/create"),
        ("POST", "/api/v1/command/game/save"),
        ("POST", "/api/v1/command/game/load"),
    }
    missing_docs = required - pairs
    assert not missing_docs, f"EG_BRIDGE.md no longer documents: {sorted(missing_docs)}"


def test_every_documented_endpoint_exists_in_the_router():
    documented = _documented_endpoints()
    assert documented, "no method + path pairs parsed from EG_BRIDGE.md"
    router = _router_endpoints()
    missing = [pair for pair in documented if pair not in router]
    assert not missing, f"EG_BRIDGE.md documents routes that do not exist: {missing}"


@pytest.mark.parametrize(
    "model_name, field_names",
    [
        (
            "BridgeAdvanceRequest",
            {"months"},
        ),
        (
            "BridgeSetHeroRequest",
            {"avatar_id", "patch"},
        ),
        (
            "BridgeHeroPatch",
            {
                "level",
                "exp",
                "exp_required",
                "hp",
                "max_hp",
                "magic_stone",
                "age",
                "lifespan",
                "sect_id",
                "technique_id",
                "weapon_id",
                "auxiliary_id",
                "persona_ids",
                "race",
                "root",
            },
        ),
    ],
)
def test_documented_bridge_request_fields_match_models(model_name, field_names):
    from src.server.api.public_v1 import command as command_module

    model = getattr(command_module, model_name)
    assert set(model.model_fields.keys()) == field_names
    doc_text = DOC_PATH.read_text(encoding="utf-8")
    for field_name in field_names - {"patch"}:
        assert f"`{field_name}`" in doc_text, f"{field_name} is not mentioned in EG_BRIDGE.md"
