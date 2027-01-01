"""Bulk calendar fast-forward for long spans that exceed the bridge tick cap.

``bridge/advance`` runs at most ``maxTicksPerSync`` real simulator steps.  Any
remaining months are applied here: aging, births, celestial phenomena, city
population growth and passive recovery are processed month by month *without*
running the action-driven phases (decisions, actions, opportunities, wars,
story events).  Nothing in this module calls an LLM.
"""

from __future__ import annotations

from typing import Any

from src.classes.birth import process_births
from src.classes.death import handle_death
from src.classes.death_reason import DeathReason, DeathType
from src.classes.environment.region import CityRegion
from src.classes.event import Event


def _living_avatars(world: Any) -> list[Any]:
    getter = getattr(getattr(world, "avatar_manager", None), "get_living_avatars", None)
    if callable(getter):
        return list(getter())
    avatars = getattr(getattr(world, "avatar_manager", None), "avatars", {}) or {}
    return list(avatars.values())


def fast_forward_calendar(world: Any, months: int) -> list[Event]:
    """Advance ``world.month_stamp`` by ``months`` without action phases.

    Each skipped month applies, in order: aging (``Avatar.update_age``),
    mortal cleanup, births (``process_births``), passive recovery
    (``Avatar.process_elixir_expiration`` + ``Avatar.update_time_effect``),
    city population growth, old-age deaths through ``handle_death``, the
    celestial-phenomenon check, and finally the clock increment.  Every event
    produced is written to the world event manager so the bridge digest can
    report it; action-driven events are skipped by design.
    """
    events: list[Event] = []
    total_months = int(months or 0)
    if total_months <= 0:
        return events

    from src.sim.simulator_engine.phases.world import phase_update_celestial_phenomenon

    for _ in range(total_months):
        stamp = world.month_stamp

        for avatar in _living_avatars(world):
            avatar.update_age(stamp)
        mortal_manager = getattr(world, "mortal_manager", None)
        if mortal_manager is not None and hasattr(mortal_manager, "cleanup_dead_mortals"):
            mortal_manager.cleanup_dead_mortals(stamp)

        birth_events = process_births(world)
        if birth_events:
            events.extend(birth_events)

        for avatar in _living_avatars(world):
            avatar.process_elixir_expiration(int(stamp))
            avatar.update_time_effect()

        regions = getattr(getattr(world, "map", None), "regions", {}) or {}
        for region in regions.values():
            if isinstance(region, CityRegion):
                region.update_population_monthly()

        for avatar in _living_avatars(world):
            age = getattr(avatar, "age", None)
            is_elderly = getattr(age, "is_elderly", None)
            if not callable(is_elderly) or not is_elderly():
                continue
            reason = DeathReason(DeathType.OLD_AGE)
            events.append(
                Event(
                    stamp,
                    f"{avatar.name}{reason}",
                    related_avatars=[avatar.id],
                    is_major=True,
                    event_type="death",
                    render_params={"subject_name": avatar.name},
                )
            )
            handle_death(world, avatar, reason)

        events.extend(phase_update_celestial_phenomenon(world))
        world.month_stamp = stamp + 1

    event_manager = getattr(world, "event_manager", None)
    if event_manager is not None:
        for event in events:
            event_manager.add_event(event)
    return events
