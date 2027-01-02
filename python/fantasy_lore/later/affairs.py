"""Factions, rumours and notices as the seasons pass."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import replace

from ..dice import derived_rng
from ..factions import ALL_KINDS, GOALS, METHODS, grammar, public_goals, said
from ..i18n import LocalizedText
from ..maps import allowed
from ..models import Faction, Notice, Relation
from ..notices import build_notices
from ..society.factions import COUNTS, _infos, _name_of, _slug, eligible, fit
from . import texts_affairs as texts
from .state import State


def names_someone(found: Iterable[LocalizedText], names: set[str]) -> bool:
    return any(name in text.en for text in found for name in names)


# -- factions ----------------------------------------------------------------------------------


def _hidden_event(state: State, line: LocalizedText, factions: list[Faction]) -> None:
    """What a faction that nobody knows of does is for the game master alone."""
    if all(f.public for f in factions):
        state.say("faction", line)
    else:
        state.say("faction", LocalizedText(), line)


def _influence(state: State, step: int) -> bool:
    found = [f for f in state.s.society.factions if 1 <= f.influence + step <= 5]
    if not found:
        return False
    faction = state.rng.choice(found)
    faction.influence += step
    block = texts.FACTION_GAIN if step > 0 else texts.FACTION_LOSS
    line = state.picker.line(block, {"faction": faction.name, "goal": faction.goal})
    _hidden_event(state, line, [faction])
    return True


def _bond(state: State) -> bool:
    """An alliance or a feud starts, or one that there was ends."""
    factions = {f.id: f for f in state.s.society.factions}
    relations = state.s.society.relations
    old = [
        r
        for r in relations
        if r.source in factions and r.target in factions and r.kind in ("alliance", "rivalry")
    ]
    if old and state.rng.random() < 0.4:
        bond = state.rng.choice(old)
        a, b = factions[bond.source], factions[bond.target]
        relations.remove(bond)
        block = texts.ALLIANCE_END if bond.kind == "alliance" else texts.FEUD_END
        _hidden_event(state, state.picker.line(block, {"a": a.name, "b": b.name}), [a, b])
        return True
    tied = {frozenset((r.source, r.target)) for r in relations}
    free = [
        (a, b)
        for i, a in enumerate(state.s.society.factions)
        for b in state.s.society.factions[i + 1 :]
        if frozenset((a.id, b.id)) not in tied
    ]
    if not free:
        return False
    a, b = state.rng.choice(free)
    kind = state.rng.choice(("alliance", "rivalry"))
    block = texts.ALLIANCE if kind == "alliance" else texts.FEUD
    line = state.picker.line(block, {"a": a.name, "b": b.name})
    relations.append(Relation(a.id, "faction", b.id, "faction", kind, line, a.public and b.public))
    _hidden_event(state, line, [a, b])
    return True


def _collapse(state: State) -> bool:
    society = state.s.society
    if len(society.factions) <= COUNTS[state.s.settlement_type][0]:
        return False
    roles = {p.id: p.role for p in society.people}
    weakest = min(f.influence for f in society.factions)
    found = [
        f for f in society.factions if f.influence == weakest and roles.get(f.leader) != "ruler"
    ]
    if not found:
        return False
    faction = state.rng.choice(found)
    society.factions.remove(faction)
    society.relations = [r for r in society.relations if faction.id not in (r.source, r.target)]
    for festival in state.s.festivals:
        if festival.leader_kind == "faction" and festival.leader_id == faction.id:
            festival.leader, festival.leader_kind, festival.leader_id = LocalizedText(), "", ""
    if state.s.notices is not None:
        state.s.notices.items = [
            n
            for n in state.s.notices.items
            if n.poster_id != faction.id
            and not names_someone((n.title, n.text, n.signed, n.truth), {faction.name.en})
        ]
    state.s.hooks = [
        h for h in state.s.hooks if not names_someone((h.rumour, h.truth), {faction.name.en})
    ]
    state.dissolved |= {faction.name.en, faction.name.es}
    line = state.picker.line(texts.COLLAPSE, {"faction": faction.name})
    _hidden_event(state, line, [faction])
    return True


def _new(state: State) -> bool:
    s = state.s
    society = s.society
    if not society.factions or len(society.factions) >= COUNTS[s.settlement_type][1]:
        return False
    present = {f.kind for f in society.factions}
    kinds = [k for k in ALL_KINDS if k not in present and k != "criminal" and eligible(k, s)]
    leading = {f.leader for f in society.factions}
    free = [p for p in society.people if p.id not in leading]
    if not kinds or not free:
        return False
    rng = state.rng
    kind = rng.choice(kinds)
    infos = _infos(s)
    leader = max(free, key=lambda p: (fit(kind, infos[p.id], s), rng.random()))
    used = {f.name.en for f in society.factions} | state.dissolved
    place_names = {n.lower() for p in s.notable_places for n in (p.name.en, p.name.es)}
    en, es = _name_of(kind, used, place_names, rng)
    goals = [g for g in public_goals(kind) or GOALS[kind] if allowed(s, g[1])]
    methods = [m for m in METHODS[kind] if allowed(s, m[0])]
    if not goals or not methods:
        return False
    goal, method = rng.choice(goals), rng.choice(methods)
    own = {"f": grammar(es)}
    faction = Faction(
        id=_slug(en),
        kind=kind,
        name=LocalizedText(en, es),
        leader=leader.id,
        goal=LocalizedText(goal[1], said(goal[2], own)),
        method=LocalizedText(method[0], said(method[1], own)),
        influence=1,
        public=True,
    )
    society.factions.append(faction)
    slots = {"faction": faction.name, "leader": leader.name, "goal": faction.goal}
    state.say("faction", state.picker.line(texts.NEW_FACTION, slots))
    return True


def faction(state: State) -> bool:
    if not state.s.society.factions:
        return False
    moves = {"gain": 4, "loss": 4, "bond": 4, "collapse": 1, "new": 2}
    move = state.rng.choices(list(moves), list(moves.values()))[0]
    if move == "gain":
        return _influence(state, 1)
    if move == "loss":
        return _influence(state, -1)
    if move == "bond":
        return _bond(state)
    return _collapse(state) if move == "collapse" else _new(state)


# -- rumours -----------------------------------------------------------------------------------


def _quoted(text: LocalizedText) -> LocalizedText:
    return LocalizedText(text.en.rstrip(" ."), text.es.rstrip(" ."))


def hook(state: State) -> bool:
    """A rumour is resolved, or grows worse; the truth behind it is for the game master."""
    hooks = state.s.hooks
    found = [h for h in hooks if h.rumour.en not in state.done]
    if not found:
        return False
    chosen = state.rng.choice(found)
    state.done.add(chosen.rumour.en)
    resolved = len(hooks) > 1 and state.rng.random() < 0.6
    line = state.picker.line(
        texts.RESOLVED if resolved else texts.WORSE, {"rumour": _quoted(chosen.rumour)}
    )
    if resolved:
        hooks.remove(chosen)
    state.say("rumour", line, chosen.truth)
    return True


# -- notices -----------------------------------------------------------------------------------


def _new_notice(state: State) -> Notice | None:
    """A notice as the board would have it with other dice, of a kind that is not up."""
    seed = derived_rng(state.s.seed or 0, f"later-notices:{state.season}").randrange(1 << 30)
    fresh = build_notices(replace(state.s, seed=seed))
    assert state.s.notices is not None
    up = {n.key for n in state.s.notices.items} | state.done
    titles = {n.title.en for n in state.s.notices.items} | state.done
    found = [
        n
        for n in fresh.items
        if n.key not in up
        and n.title.en not in titles
        and not names_someone((n.title, n.text, n.signed, n.truth), state.gone)
    ]
    return state.rng.choice(found) if found else None


def notice(state: State) -> bool:
    """A notice comes down, done or expired, or a new one goes up."""
    board = state.s.notices
    if board is None:
        return False
    if len(board.items) >= 3 and state.rng.random() < 0.5:
        down = state.rng.choice(board.items)
        board.items.remove(down)
        state.done |= {down.key, down.title.en}
        block = texts.NOTICE_DONE if state.rng.random() < 0.6 else texts.NOTICE_EXPIRED
        secret = down.truth if down.truth.en else None
        state.say("notice", state.picker.line(block, {"title": down.title}), secret)
        return True
    up = _new_notice(state)
    if up is None:
        return False
    board.items.append(up)
    state.done.add(up.title.en)
    state.say("notice", state.picker.line(texts.NOTICE_NEW, {"title": up.title}))
    return True
