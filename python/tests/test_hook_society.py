"""Society, step 3: rumours about people and factions (catalogue, selection, secrets)."""

import dataclasses
import itertools
import json
import re
from collections import Counter

import pytest
from support import PROFILES, generate, generate_uncached, profile_of

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.factions import agreement as fa
from fantasy_lore.factions.goals import ALL_KINDS as FACTION_KINDS
from fantasy_lore.factions.goals import NEW_KINDS
from fantasy_lore.factions.relation_reasons import KINDS as RELATION_KINDS
from fantasy_lore.hooks.build import CATALOG, SOCIETY_HOOK_COUNT, generate_society_hooks, lore_text
from fantasy_lore.hooks.society_catalog import TEMPLATES
from fantasy_lore.hooks.society_rumours import Ctx, fill, neutral_key, slots_for
from fantasy_lore.i18n import LANGUAGES, Language, euphony_es
from fantasy_lore.models import Settlement
from fantasy_lore.places.build import family_of
from fantasy_lore.society.roles import FAMILY_RULES  # noqa: F401 - roles come from step 1

T = SettlementType
SEEDS = range(1, 201)
ROLES = ("ruler", "councillor", "informal_leader", "law", "officer", "worship", "keeper")
BY_NEUTRAL = {neutral_key(t.key): t for t in TEMPLATES}
BY_KEY = {t.key: t for t in TEMPLATES}
SYSTEM = EnclaveGenerator()


def cases():
    return [(t, sd) for t in T for sd in SEEDS]


def society_hooks(s: Settlement):
    return [h for h in s.hooks if h.sources == ["society"]]


# -- the catalogue -------------------------------------------------------------------------------


def test_the_catalogue_is_large_and_covers_every_kind():
    assert len(TEMPLATES) >= 40
    assert len({t.key for t in TEMPLATES}) == len(TEMPLATES)
    assert len({neutral_key(t.key) for t in TEMPLATES}) == len(TEMPLATES)
    assert all(len(t.variants) >= 2 for t in TEMPLATES)
    relations = Counter(t.predicate[1] for t in TEMPLATES if t.predicate[0] == "relation")
    assert set(relations) == set(RELATION_KINDS) and min(relations.values()) >= 2
    factions = Counter(t.predicate[1] for t in TEMPLATES if t.predicate[0] == "faction")
    assert set(factions) == set(FACTION_KINDS) and min(factions.values()) >= 2
    assert {t.predicate[1] for t in TEMPLATES if t.predicate[0] == "role"} == set(ROLES)
    assert len([t for t in TEMPLATES if t.predicate[0] == "join"]) >= 3
    assert any(t.predicate == ("faction", "criminal", False) for t in TEMPLATES)


def test_the_texts_are_complete_and_distinct():
    for t in TEMPLATES:
        for v in t.variants:
            for pair in (v.rumour, v.truth):
                assert len(pair) == 2 and all(len(x) > 25 for x in pair), t.key
                assert pair[0] != pair[1], t.key
            assert v.rumour[0].rstrip().endswith(".") and v.rumour[1].rstrip().endswith(".")


# The settlements of each type that each template is rendered for: enough names to meet the
# articles and contractions of the slots
RENDERS_PER_TEMPLATE = 8
GENDERS = list(itertools.product("fm", repeat=3))
CHUNKS = 2  # the sweeps of the society hooks are split in halves of the seeds, to spread them


def seed_chunk(chunk: int) -> range:
    step = len(SEEDS) // CHUNKS
    return SEEDS[chunk * step : (chunk + 1) * step]


def test_every_template_is_reachable():
    # seed by seed over every type, and stop at the first case that completes the set
    missing = {t.key for t in TEMPLATES}
    for sd in SEEDS:
        for t_ in T:
            ctx = Ctx(generate(t_, sd))
            missing -= {template.key for template in TEMPLATES if template.find(ctx)}
        if not missing:
            break
    assert not missing, missing


@pytest.mark.parametrize("t_", list(T), ids=lambda t: t.name)
def test_every_template_renders_in_both_languages(t_):
    rendered: Counter[str] = Counter()
    for sd in SEEDS:
        s = generate(t_, sd)
        ctx = Ctx(s)
        for template in TEMPLATES:
            subjects = template.find(ctx)
            if not subjects or rendered[template.key] >= RENDERS_PER_TEMPLATE:
                continue
            rendered[template.key] += 1
            subject = subjects[0]
            for variant in template.variants:
                for language in LANGUAGES:
                    slots = slots_for(ctx, subject, language)
                    for pair in (variant.rumour, variant.truth):
                        text = pair[0 if language is Language.EN else 1]
                        # every gender combination of the people and of the faction, and of its
                        # name (the marks of the texts)
                        readings = [fa.agreed(text, {"f": g}) for g in fa.GRAMMARS]
                        for read in dict.fromkeys(readings):
                            # without a gender mark every gender reads the same
                            marked = any(m in read for m in ("{", "[", "((", "<<"))
                            for ga, gb, gf in GENDERS if marked else GENDERS[:1]:
                                out = fill(read, slots, ga, gb, gf, language)
                                assert not re.search(r"[<>{}\[\]|]|\(\(|\)\)", out), (
                                    template.key,
                                    out,
                                )
                                if language is Language.ES:
                                    assert not re.search(r"\b(de|a) el\b", out), out
                                    assert not re.search(r"\bdel (La|Las|El|Los)\b", out), out


# -- selection -----------------------------------------------------------------------------------


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_every_settlement_gets_its_count(t):
    for sd in SEEDS:
        s = generate(t, sd)
        assert len(society_hooks(s)) == SOCIETY_HOOK_COUNT[t], (t, sd)
        assert SOCIETY_HOOK_COUNT[t] == (2 if t in (T.CITY, T.CAPITAL) else 1)
        # after the others
        flags = [h.sources == ["society"] for h in s.hooks]
        assert flags == sorted(flags)


def test_determinism_and_a_stream_of_their_own():
    for t in T:
        a, b = generate_uncached(t, 11), generate_uncached(t, 11)
        assert a.hooks == b.hooks
        existing = [h for h in a.hooks if h.sources != ["society"]]
        assert generate_society_hooks(a, existing) == society_hooks(a)


@pytest.mark.parametrize("chunk", range(CHUNKS))
@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_existing_hooks_and_every_other_field_stay_identical(monkeypatch, t, chunk):
    with_ = {(t, sd): generate(t, sd) for sd in seed_chunk(chunk)}
    monkeypatch.setattr("fantasy_lore.generators.base.generate_society_hooks", lambda s, e: [])
    for (t, sd), s in with_.items():
        plain = generate_uncached(t, sd)
        old = [h for h in s.hooks if h.sources != ["society"]]
        assert old == plain.hooks, (t, sd)
        for f in dataclasses.fields(Settlement):
            if f.name not in (
                "hooks",
                "lore",
                "notices",
                "around",
                "weather",
                "faith",
                "encounters",
            ):  # may quote a rumour
                assert getattr(plain, f.name) == getattr(s, f.name), (t, sd, f.name)
        for language, heading in ((Language.EN, "RUMOURS"), (Language.ES, "RUMORES")):
            assert (
                plain.lore.get(language).split(heading)[0] == s.lore.get(language).split(heading)[0]
            )


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
@pytest.mark.parametrize("n", PROFILES)
def test_existing_hooks_and_every_other_field_stay_identical_with_a_profile(monkeypatch, n, t):
    s = generate(t, 3, profile_of(n))
    monkeypatch.setattr("fantasy_lore.generators.base.generate_society_hooks", lambda s, e: [])
    plain = generate_uncached(t, 3, profile_of(n))
    assert [h for h in s.hooks if h.sources != ["society"]] == plain.hooks
    for f in dataclasses.fields(Settlement):
        if f.name not in (
            "hooks",
            "lore",
            "notices",
            "around",
            "weather",
            "faith",
            "encounters",
        ):  # may quote a rumour
            assert getattr(plain, f.name) == getattr(s, f.name), (n, t, f.name)


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_two_rumours_share_nothing_and_clear_the_existing_ones(t):
    by_key = {t.key: t for t in CATALOG}
    for sd in SEEDS:
        s = generate(t, sd)
        ctx = Ctx(s)
        mine = society_hooks(s)
        old = [h for h in s.hooks if h.sources != ["society"]]
        topics = {x for h in old for x in h.sources}
        families = {f for h in old if h.key in by_key for f in by_key[h.key].families}
        candidates = []  # the subjects that each rumour may be the rendering of
        used_topics: list[str] = []
        for h in mine:
            template = BY_NEUTRAL[h.key]
            assert not set(template.topics) & topics, (t, sd, template.key)
            assert not set(template.topics) & set(used_topics), (t, sd, template.key)
            used_topics += template.topics
            matching = [sub for sub in template.find(ctx) if render_is(ctx, template, sub, h)]
            assert matching, (t, sd, template.key)
            candidates.append(matching)
            for sub in matching:  # a rendering that names the same people reads the same
                if sub.place is not None and len(matching) == 1:
                    assert family_of(s.notable_places[sub.place].kind) not in families
        if len(candidates) == 2:  # some pair of subjects that read like them shares nothing
            assert any(not a.keys() & b.keys() for a in candidates[0] for b in candidates[1]), (
                t,
                sd,
            )


def render_is(ctx, template, subject, hook) -> bool:
    """Whether a hook is the rendering of a subject (by the names in its rumour)."""
    slots = slots_for(ctx, subject, Language.EN)
    keep = (
        ("a", "b", "f", "g") if template.predicate == ("join", "two_families") else ("a", "f", "g")
    )
    names = [slots[k] for k in keep if k in slots]
    return all(n in hook.rumour.en or n in hook.truth.en for n in names)


def test_what_a_rumour_implies_about_everybody_it_touches():
    """Friendly bonds are not told between people whose groups are at odds, nor hostile ones
    between members of one group (the ruler's two groups, say)."""
    for t, sd in cases():
        s = generate(t, sd)
        ctx = Ctx(s)
        for template in TEMPLATES:
            if template.predicate[0] != "relation":
                continue
            hostile = template.predicate[1] in ("rivalry", "old_grudge", "blackmail")
            for sub in template.find(ctx):
                a, b = sub.people
                assert ctx.adult(a) and ctx.adult(b)
                assert ctx.people[a].family != ctx.people[b].family
                if hostile:
                    assert not ctx.groups(a) & ctx.groups(b), (t, sd, template.key)
                else:
                    assert not ctx.at_odds(a, b, skip=sub.relation), (t, sd, template.key)
        for template in TEMPLATES:
            if template.predicate[:2] == ("join", "leader_and_ruler"):
                continue
            for sub in template.find(ctx):
                for pid in sub.people:
                    assert ctx.adult(pid)


# -- secrets -------------------------------------------------------------------------------------


def _secrets(s: Settlement, language: Language):
    hidden = [f for f in s.society.factions if not f.public]
    names = [f.name.get(language) for f in hidden]
    goals = [f.goal.get(language) for f in hidden]
    methods = [f.method.get(language) for f in s.society.factions]
    secrets = [p.secret.get(language) for p in s.society.people]
    pairs = []
    for r in s.society.relations:
        if r.known:
            continue
        ends = []
        for kind, ident in ((r.source_type, r.source), (r.target_type, r.target)):
            if kind == "person":
                ends.append(next(p.name for p in s.society.people if p.id == ident))
        pairs.append(ends)
    return names, goals, methods, secrets, pairs


def test_a_rumour_never_gives_away_a_secret():
    for t, sd in cases():
        s = generate(t, sd)
        for language in LANGUAGES:
            names, goals, methods, secrets, pairs = _secrets(s, language)
            for h in society_hooks(s):
                text = h.rumour.get(language)
                for secret in names + goals + methods + secrets:
                    assert secret not in text, (t, sd, secret)
                for ends in pairs:
                    if len(ends) == 2:
                        assert not all(n in text for n in ends), (t, sd, ends, text)
                # nobody under age is named
                for family in s.society.families:
                    for member in family.members:
                        if member.age < 18 and member.person is None:
                            assert member.name not in text, (t, sd, member.name)


def test_the_players_copies_say_nothing_of_the_hidden():
    for t, sd in list(cases())[::6]:
        s = generate(t, sd)
        data = json.loads(SYSTEM.export_to_json(s, players=True))
        hidden_ids = {f.id for f in s.society.factions if not f.public}
        for hook in data["hooks"]:
            assert "truth" not in hook
        mine = [h for h in data["hooks"] if h["sources"] == ["society"]]
        assert len(mine) == len(society_hooks(s))
        for hook in mine:
            assert re.fullmatch(r"society_[0-9a-f]{8}", hook["key"])
            blob = (hook["key"] + " ".join(hook["sources"])).lower()
            for word in ("blackmail", "hidden", "secret", "criminal", "grudge", "love"):
                assert word not in blob
            assert not any(i in blob for i in hidden_ids)
        for language in LANGUAGES:
            names, goals, methods, secrets, pairs = _secrets(s, language)
            text = lore_text(s, language, players=True)
            for secret in names + goals + methods + secrets:
                assert secret not in text, (t, sd)
            for h in society_hooks(s):
                assert h.truth.get(language) not in text


def test_the_numbers_of_rumours_and_truths_match():
    for t in T:
        for sd in (3, 7, 42):
            s = generate(t, sd)
            for language in LANGUAGES:
                full = lore_text(s, language)
                narrative = s.lore.get(language)
                for number, hook in enumerate(s.hooks, 1):
                    assert f"{number}. {hook.rumour.get(language)}" in narrative
                    assert f"{number}. {hook.truth.get(language)}" in full


def test_frequency_of_templates_is_even_enough():
    counts = Counter()
    for t, sd in cases():
        for h in society_hooks(generate(t, sd)):
            counts[BY_NEUTRAL[h.key].key] += 1

    def newer(t):
        return t.predicate[0] == "faction" and t.predicate[1] in NEW_KINDS

    old = [t for t in TEMPLATES if not newer(t)]
    assert len([k for k in counts if not newer(BY_KEY[k])]) >= len(old) - 14
    # the templates of the newer kinds of faction are rarer: most of them still come up
    new = [t for t in TEMPLATES if newer(t)]
    assert len([k for k in counts if newer(BY_KEY[k])]) >= len(new) // 2
    assert max(counts.values()) < 0.2 * sum(counts.values())


@pytest.mark.parametrize("stype", list(T))
def test_no_rumour_without_people(stype):
    s = dataclasses.replace(
        generate(stype, 5), society=dataclasses.replace(generate(stype, 5).society, people=[])
    )
    assert generate_society_hooks(s, []) == []


def test_spanish_and_before_a_name_in_i():
    assert (
        euphony_es("Davor y Ingrel, y Ilmara y Hierro y Ana")
        == "Davor e Ingrel, e Ilmara y Hierro y Ana"
    )
    for t_, sd in [(t, sd) for t in T for sd in SEEDS[:60]]:
        s = generate(t_, sd)
        texts = [x for h in s.hooks for x in (h.rumour.es, h.truth.es)]
        texts += [r.reason.es for r in s.society.relations]
        for text in texts:
            assert euphony_es(text) == text
