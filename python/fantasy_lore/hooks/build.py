"""Rumours and adventure hooks: choose them from the final data and write their sections.

``generate_hooks`` runs once all fields are final (after the city profile) with a random stream
of its own, ``derived_rng(seed, "hooks")``, so it moves no other field. A hook is available
only when the conditions of its template hold (see ``hooks.templates``); the catalogue lives in
``hooks.general``, ``hooks.people``, ``hooks.world`` and ``hooks.places``.

The rumours are part of ``Settlement.lore``. The truths are not: they live in ``Hook.truth`` and
``master_section`` renders them for the game master, so a copy for the players is simply the
lore without that section (``lore_text(..., players=True)``).
"""

import hashlib
from functools import cache
from random import Random

from ..around import MASTER_NOTE as AROUND_NOTE
from ..around import around_master
from ..dice import derived_rng
from ..factions import master_blocks
from ..faith import MASTER_NOTE as FAITH_NOTE
from ..faith import faith_master
from ..festivals import HOOKS_NOTE, festivals_master
from ..history import SECRET_NOTE as HISTORY_NOTE
from ..history import history_master
from ..i18n import LANGUAGES, Language, LocalizedText
from ..later import MASTER_NOTE as LATER_NOTE
from ..later import later_master
from ..laws import SECRET_NOTE as LAW_NOTE
from ..laws import laws_master
from ..legends import TRUTH_NOTE, legends_master
from ..models import Hook, Settlement, SettlementType
from ..notices import MASTER_NOTE as NOTICE_NOTE
from ..notices import notices_master
from ..places import family_of
from ..society import secrets_section
from ..trade import SECRET_NOTE, trade_master
from ..weather import MASTER_NOTE as WEATHER_NOTE
from ..weather import weather_master
from ..world import NOTES_NOTE, world_notes_block
from .diplomacy import DIPLOMACY
from .general import GENERAL
from .notable import NOTABLE
from .people import PEOPLE
from .places import PLACES
from .society_catalog import TEMPLATES as SOCIETY_CATALOG
from .society_rumours import Ctx, SocietyTemplate, render
from .templates import HookTemplate, Slots, Variant, usable_variants
from .world import WORLD

CATALOG: tuple[HookTemplate, ...] = (*GENERAL, *PEOPLE, *WORLD, *PLACES, *NOTABLE, *DIPLOMACY)

# Hooks per settlement
HOOK_COUNT = {
    SettlementType.VILLAGE: 2,
    SettlementType.TRADING_POST: 2,
    SettlementType.VILLA: 2,
    SettlementType.FORTIFICATION: 2,
    SettlementType.CITY: 3,
    SettlementType.CAPITAL: 3,
}

# A hook tied to the data is this many times more likely than a general one
SPECIFIC_WEIGHT = 5

# Hooks that name a notable place: at most this many per settlement, and each is this many
# times more likely than a general hook (the places of a settlement make the best rumours)
PLACE_LIMIT = {
    SettlementType.VILLAGE: 1,
    SettlementType.TRADING_POST: 1,
    SettlementType.VILLA: 1,
    SettlementType.FORTIFICATION: 1,
    SettlementType.CITY: 2,
    SettlementType.CAPITAL: 2,
}

PLACE_WEIGHT = 25

# Rumours about the society, after the others
SOCIETY_HOOK_COUNT = {
    SettlementType.VILLAGE: 1,
    SettlementType.TRADING_POST: 1,
    SettlementType.VILLA: 1,
    SettlementType.FORTIFICATION: 1,
    SettlementType.CITY: 2,
    SettlementType.CAPITAL: 2,
}

RUMOURS_HEADING = {Language.EN: "RUMOURS", Language.ES: "RUMORES"}

MASTER_HEADING = {Language.EN: "FOR THE GAME MASTER", Language.ES: "PARA EL MÁSTER"}

MASTER_NOTE = {
    Language.EN: "the truth behind each rumour, with the same number",
    Language.ES: "la verdad tras cada rumor, con el mismo número",
}


def generate_hooks(settlement: Settlement) -> list[Hook]:
    """The hooks of a settlement, in order; the same data and seed always give the same ones.

    At least one is tied to the data when any is available; no two share a key or the same
    main source field (the hooks that name a notable place are capped by ``PLACE_LIMIT``
    instead, and never come with another hook about the same kind of place). Every settlement gets its full count: the general hooks fill what the
    data cannot.
    """
    rng = derived_rng(settlement.seed or 0, "hooks")
    chosen = _choose(settlement, _available(settlement), rng)
    hooks = []
    for template, sources in chosen:
        variant = rng.choice(template.usable_variants(settlement))
        slots = template.slots(settlement, rng) if template.slots else None
        hooks.append(_render(template, variant, slots, sources))
    return hooks


def _available(settlement: Settlement) -> list[tuple[HookTemplate, list[str]]]:
    """The templates that fit the settlement, with their sources; the seed plays no part."""
    available = []
    for template in sorted(CATALOG, key=lambda t: _order(settlement.settlement_type, t.key)):
        sources = template.matched_sources(settlement)
        if sources is not None:
            available.append((template, sources))
    return available


def _choose(
    settlement: Settlement, available: list[tuple[HookTemplate, list[str]]], rng: Random
) -> list[tuple[HookTemplate, list[str]]]:
    """The templates of the hooks, drawn from the available ones."""
    chosen: list[tuple[HookTemplate, list[str]]] = []
    used_sources: set[str] = set()
    limit = PLACE_LIMIT[settlement.settlement_type]
    for _ in range(HOOK_COUNT[settlement.settlement_type]):
        places = sum(1 for c, _ in chosen if c.place_family)
        families = {f for c, _ in chosen for f in c.families}
        pool = [
            (t, s)
            for t, s in available
            if all(t is not c for c, _ in chosen)
            and not (s and s[0] in used_sources and not t.place_family)
            and not (t.place_family and places >= limit)
            and not families & set(t.families)
        ]
        specific = [(t, s) for t, s in pool if t.sources]
        if not chosen and specific:
            pool = specific
        weights = [_weight(t) for t, _ in pool]
        template, sources = rng.choices(pool, weights)[0]
        chosen.append((template, sources))
        if not template.place_family:
            used_sources.update(sources[:1])
    return chosen


def generate_society_hooks(settlement: Settlement, existing: list[Hook]) -> list[Hook]:
    """The rumours about the people and factions, from the final society.

    Own stream, ``derived_rng(seed, "society-hooks")``. Two of them never share a person, a
    faction, a relation, a field or a notable place, and none concerns the field or the place of
    an ``existing`` hook. Nothing without key characters.
    """
    if not settlement.society.people:
        return []
    ctx = Ctx(settlement)
    rng = derived_rng(settlement.seed or 0, "society-hooks")
    by_key = {t.key: t for t in CATALOG}
    topics = {s for h in existing for s in h.sources}
    families = {f for h in existing if h.key in by_key for f in by_key[h.key].families}

    def family(subject) -> str:
        if subject.place is None:
            return ""
        return family_of(settlement.notable_places[subject.place].kind)

    found = []
    for template in sorted(
        SOCIETY_CATALOG, key=lambda t: _order(settlement.settlement_type, t.key)
    ):
        if settlement.settlement_type not in template.types or set(template.topics) & topics:
            continue
        if not _usable(template, settlement):
            continue
        subjects = [s for s in template.find(ctx) if family(s) not in families]
        if subjects:
            found.append((template, subjects))

    chosen: list[tuple[SocietyTemplate, object]] = []
    taken: set[str] = set()
    used_topics: set[str] = set()
    used_families: set[str] = set()
    for _ in range(SOCIETY_HOOK_COUNT[settlement.settlement_type]):
        pool = []
        for template, subjects in found:
            if any(template is c for c, _ in chosen) or set(template.topics) & used_topics:
                continue
            free = [s for s in subjects if not s.keys() & taken and family(s) not in used_families]
            if free:
                pool.append((template, free))
        if not pool:
            break
        template, free = rng.choice(pool)
        subject = rng.choice(free)
        chosen.append((template, subject))
        taken |= subject.keys()
        used_topics |= set(template.topics)
        used_families |= {family(subject)} - {""}
    return [
        render(ctx, template, rng.choice(_usable(template, settlement)), subject)  # type: ignore[arg-type]
        for template, subject in chosen
    ]


def _usable(template: SocietyTemplate, settlement: Settlement) -> tuple[Variant, ...]:
    """The variants of a society rumour that say nothing the map denies."""
    return usable_variants(template.variants, settlement)


def _weight(template: HookTemplate) -> int:
    if template.place_family:
        return PLACE_WEIGHT
    return SPECIFIC_WEIGHT if template.sources else 1


@cache
def _order(settlement_type: SettlementType, key: str) -> str:
    """A fixed order of the catalogue per type, so one seed does not pick the same hook everywhere."""
    return hashlib.sha256(f"{settlement_type.value}:{key}".encode()).hexdigest()


def _render(
    template: HookTemplate, variant: Variant, slots: Slots | None, sources: list[str]
) -> Hook:
    def text(pair: tuple[str, str], language: Language) -> str:
        raw = pair[0] if language is Language.EN else pair[1]
        return raw.format(**slots[language]) if slots else raw

    return Hook(
        key=template.key,
        rumour=LocalizedText(*(text(variant.rumour, lang) for lang in LANGUAGES)),
        truth=LocalizedText(*(text(variant.truth, lang) for lang in LANGUAGES)),
        sources=list(sources),
    )


def _numbered(texts: list[str]) -> str:
    return "\n".join(f"{i}. {text}" for i, text in enumerate(texts, 1))


def rumours_section(hooks: list[Hook], language: Language) -> str:
    """The rumours, numbered, under their heading; empty without hooks."""
    if not hooks:
        return ""
    body = _numbered([h.rumour.get(language) for h in hooks])
    return f"{RUMOURS_HEADING[language]}:\n{body}"


SECRETS_NOTE = {
    Language.EN: "the secrets of the people, by name, and how the factions work and what ties them",
    Language.ES: "los secretos de la gente, con su nombre, y cómo actúan las facciones y qué las une",
}


def master_section(
    hooks: list[Hook],
    language: Language,
    secrets: str = "",
    world_notes: str = "",
    festival_hooks: str = "",
    legend_truths: str = "",
    trade_secrets: str = "",
    law_secrets: str = "",
    history_secrets: str = "",
    notice_secrets: str = "",
    around_secrets: str = "",
    weather_lore: str = "",
    faith_lore: str = "",
    later_secrets: str = "",
) -> str:
    """The truths for the game master, numbered like the rumours, then ``secrets`` (the
    people's, already under their own subheading), ``festival_hooks`` (what may go wrong at the
    festivals), ``legend_truths`` (what is really behind the local legends), ``trade_secrets`` (who
    moves what out of sight), ``law_secrets`` (who is bought), ``history_secrets``
    (what really happened), ``notice_secrets`` (what is behind the notices) and ``world_notes`` (what the world's author wrote, with its own
    heading); empty without any."""
    extras = (
        secrets,
        world_notes,
        festival_hooks,
        legend_truths,
        trade_secrets,
        law_secrets,
        history_secrets,
        notice_secrets,
        around_secrets,
        weather_lore,
        faith_lore,
        later_secrets,
    )
    if not hooks and not any(extras):
        return ""
    notes = [MASTER_NOTE[language]] if hooks else []
    if secrets:
        notes.append(SECRETS_NOTE[language])
    if festival_hooks:
        notes.append(HOOKS_NOTE[language])
    if legend_truths:
        notes.append(TRUTH_NOTE[language])
    if trade_secrets:
        notes.append(SECRET_NOTE[language])
    if law_secrets:
        notes.append(LAW_NOTE[language])
    if history_secrets:
        notes.append(HISTORY_NOTE[language])
    if notice_secrets:
        notes.append(NOTICE_NOTE[language])
    if around_secrets:
        notes.append(AROUND_NOTE[language])
    if weather_lore:
        notes.append(WEATHER_NOTE[language])
    if faith_lore:
        notes.append(FAITH_NOTE[language])
    if later_secrets:
        notes.append(LATER_NOTE[language])
    if world_notes:
        notes.append(NOTES_NOTE[language])
    body = [_numbered([h.truth.get(language) for h in hooks])] if hooks else []
    if secrets:
        body.append(secrets)
    if festival_hooks:
        body.append(festival_hooks)
    if legend_truths:
        body.append(legend_truths)
    if trade_secrets:
        body.append(trade_secrets)
    if law_secrets:
        body.append(law_secrets)
    if history_secrets:
        body.append(history_secrets)
    if notice_secrets:
        body.append(notice_secrets)
    if around_secrets:
        body.append(around_secrets)
    if weather_lore:
        body.append(weather_lore)
    if faith_lore:
        body.append(faith_lore)
    if later_secrets:
        body.append(later_secrets)
    if world_notes:
        body.append(world_notes)
    return f"{MASTER_HEADING[language]} ({'; '.join(notes)}):\n" + "\n\n".join(body)


def with_rumours(lore: LocalizedText, hooks: list[Hook]) -> LocalizedText:
    """The narrative followed by the rumours section, in both languages."""
    if not hooks:
        return lore
    en, es = (f"{lore.get(lang)}\n\n{rumours_section(hooks, lang)}" for lang in LANGUAGES)
    return LocalizedText(en=en, es=es)


def master_for(settlement: Settlement, language: Language) -> str:
    """The whole section for the game master: the truths, the secrets of the people and the
    factions at work."""
    secrets = secrets_section(settlement, language)
    if secrets:
        blocks = master_blocks(settlement, language)
        secrets = f"{secrets}\n\n{blocks}" if blocks else secrets
    notes = world_notes_block(settlement, language)
    return master_section(
        settlement.hooks,
        language,
        secrets,
        notes,
        festivals_master(settlement, language),
        legends_master(settlement, language),
        trade_master(settlement, language),
        laws_master(settlement, language),
        history_master(settlement, language),
        notices_master(settlement, language),
        around_master(settlement, language),
        weather_master(settlement, language),
        faith_master(settlement, language),
        later_master(settlement, language),
    )


def lore_text(settlement: Settlement, language: Language, *, players: bool = False) -> str:
    """The full lore of a settlement: the narrative with the rumours, then the truths.

    With ``players`` the truths are left out; nothing else changes.
    """
    lore = settlement.lore.get(language)
    master = "" if players else master_for(settlement, language)
    return f"{lore}\n\n{master}" if master else lore
