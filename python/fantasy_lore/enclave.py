"""Orchestrator that turns a settlement type and seed into a generated settlement."""

import json
import random
from dataclasses import asdict
from typing import Any

from .city_profile import CityProfile
from .dice import DiceRoller
from .generators import GENERATORS
from .hooks import lore_text
from .i18n import Language, both_languages
from .models import Settlement, SettlementType
from .society import check_request
from .world import world_settlement_type


def settlement_to_dict(settlement: Settlement, *, players: bool = False) -> dict[str, Any]:
    """Plain-data view of a settlement, ready for ``json.dumps``.

    The type becomes its snake_case value, table results become ``{"label", "description"}``
    objects, ``lore`` is a ``{"en", "es"}`` object with the narrative in both languages and
    ``details`` is the type-specific section (``null`` for types without one). Every other
    field is canonical English data: identifiers for code, not text meant to be read.

    ``hooks`` carry each rumour with its truth; ``players`` leaves the truths out.
    """
    data = asdict(settlement)
    if players:
        _hide_secrets(data)
    _tidy_map(data)
    del data["world_set"]
    _tidy_world(data, players)
    _tidy_ties(data)
    _tidy_traditions(data, players)
    _tidy_legends(data, players)
    _tidy_prices(data)
    _tidy_trade(data, players)
    _tidy_food(data)
    _tidy_laws(data, players)
    _tidy_history(data, players)
    _tidy_notices(data, players)
    _tidy_around(data, players)
    _tidy_weather(data, players)
    _tidy_travel(data)
    _tidy_faith(data, players)
    _tidy_encounters(data, players)
    _tidy_glances(data, players)
    _tidy_later(data, players)
    if not data["coherent"]:
        del data["coherent"]
    if not data["society"]["census"]:
        del data["society"]["census"]
    if not data["place_districts"]:
        del data["place_districts"]
    for district in data["districts"]:
        if not district["buildings"]:
            del district["buildings"]
        # only read to give the places their building: the plans are on the places
        del district["public_buildings"]
    for place in data["notable_places"]:
        if place["district"] is None:
            del place["district"]
        if place["building"] is None:
            del place["building"]
            del place["plan"]
    data["settlement_type"] = settlement.settlement_type.value
    return data


def _hide_secrets(data: dict[str, Any]) -> None:
    """The players' copy: no truth of a rumour, no secret of a person, faction or tie."""
    for hook in data["hooks"]:
        del hook["truth"]
    for person in data["society"]["people"]:
        del person["secret"]
    _hide_factions(data["society"])
    for tie in data["ties"]:
        tie.pop("secret")


def _tidy_glances(data: dict[str, Any], players: bool) -> None:
    """``glance`` has a look, a voice and a habit; the players get the harmless habit."""
    society = data["society"]
    listed = list(society["people"])
    for group in [*society["families"], *society.get("census", ())]:
        listed += group["members"]
    done: set[int] = set()
    for person in listed:
        glance = person["glance"]
        if glance is None:
            del person["glance"]
        elif id(glance) not in done:
            done.add(id(glance))
            glance.pop("tone")
            plain = glance.pop("plain")
            if players and (plain["en"] or plain["es"]):
                glance["habit"] = plain


def _tidy_map(data: dict[str, Any]) -> None:
    if data["map"] is None:
        del data["map"]
        return
    if data["map"]["source"] is None:
        del data["map"]["source"]
    if not data["map"]["mapless"]:
        del data["map"]["mapless"]


def _tidy_world(data: dict[str, Any], players: bool) -> None:
    if data["world"] is None:
        del data["world"]
        return
    data["world"] = _without_none(data["world"])
    # carried from the profile; nothing is generated from the economy yet
    for key in ("goods", "market", "trade", "calendar", "history", "around", "travel", "hubs"):
        data["world"].pop(key, None)
    if not data["world"]["nearby"]:
        del data["world"]["nearby"]
    _tidy_sheet(data["world"], players)


def _tidy_ties(data: dict[str, Any]) -> None:
    if not data["ties"]:
        del data["ties"]
        return
    for tie in data["ties"]:
        if "secret" in tie and not tie["secret"]["en"]:
            del tie["secret"]


def _tidy_traditions(data: dict[str, Any], players: bool) -> None:
    """A festival without a hook has none of its hook fields; the players' copy leaves out the
    hooks that reveal a secret."""
    for key in ("festivals", "customs"):
        if not data[key]:
            del data[key]
    for festival in data.get("festivals", []):
        if not festival["leader_kind"]:
            for field in ("leader", "leader_kind", "leader_id"):
                del festival[field]
        if not festival["hook"]["en"] or (players and festival["hook_secret"]):
            del festival["hook"]
            del festival["hook_secret"]


def _tidy_legends(data: dict[str, Any], players: bool) -> None:
    """A legend that
    wanders says where else it is told, the others have no ``also``; the players' copy leaves
    out the truth and the skeleton (its last piece says what the truth is)."""
    if not data["legends"]:
        del data["legends"]
        return
    for legend in data["legends"]:
        if not legend["also"]:
            del legend["also"]
        if players:
            del legend["truth"]
            del legend["skeleton"]


def _tidy_prices(data: dict[str, Any]) -> None:
    """A price that is
    about usual has no reason and no mood; a market with nothing to say of a field leaves it out."""
    if data["prices"] is None:
        del data["prices"]
        return
    for item in data["prices"]["items"]:
        if not item["why"]["en"]:
            del item["why"]
            del item["mood"]
    market = data["prices"]["market"]
    for key in ("where", "sells", "fair"):
        if not market[key]["en"]:
            del market[key]
    if not market["fair_festival"]:
        del market["fair_festival"]


def _tidy_trade(data: dict[str, Any], players: bool) -> None:
    """A partner that
    is not a burg has no id, only what passes through has sources, a road nobody knows is left
    out and the players' copy has no secret note."""
    trade = data["trade"]
    if trade is None:
        del data["trade"]
        return
    for good in (*trade["sells"], *trade["buys"], *trade["through"]):
        for partner in (*good["partners"], *good["sources"]):
            if partner["burg"] is None:
                del partner["burg"]
        if not good["sources"]:
            del good["sources"]
        if not good["route"]:
            del good["route"]
    if players:
        trade["notes"] = [n for n in trade["notes"] if not n["secret"]]
    for note in trade["notes"]:
        if not note["secret"]:
            del note["secret"]


def _tidy_food(data: dict[str, Any]) -> None:
    """A tavern that is
    not a notable place has no ``place``; a price or a district nobody says is left out."""
    food = data["food"]
    if food is None:
        del data["food"]
        return
    for drink in food["drinks"]:
        if not drink["price"]["en"]:
            del drink["price"]
    for tavern in food["taverns"]:
        if tavern["place"] is None:
            del tavern["place"]
        for key in ("price", "district"):
            if not tavern[key]["en"]:
                del tavern[key]


def _tidy_laws(data: dict[str, Any], players: bool) -> None:
    """A penalty without money has no ``fine``, and the players' copy has no secret line."""
    laws = data["laws"]
    if laws is None:
        del data["laws"]
        return
    for penalty in laws["penalties"]:
        if not penalty["fine"]:
            del penalty["fine"]
    if players:
        laws["practice"] = [n for n in laws["practice"] if not n["secret"]]
    for note in laws["practice"]:
        if not note["secret"]:
            del note["secret"]


def _tidy_history(data: dict[str, Any], players: bool) -> None:
    """A year only when the map has a calendar, ``world`` only when true and the secret only for
    the game master."""
    history = data["history"]
    if history is None:
        del data["history"]
        return
    if history["founded_year"] is None:
        del history["founded_year"]
    for event in history["events"]:
        if event["year"] is None:
            del event["year"]
        if not event["world"]:
            del event["world"]
    if players or not history["truth"]["en"]:
        del history["truth"]


def _tidy_notices(data: dict[str, Any], players: bool) -> None:
    """Empty fields are left out; the players' copy has no truth and no word of where a notice
    comes from."""
    board = data["notices"]
    if board is None:
        del data["notices"]
        return
    for notice in board["items"]:
        for key in ("reward_text", "deadline", "truth", "seal", "place"):
            if not notice[key]["en"]:
                del notice[key]
        for key in ("poster_id", "reward", "town", "route", "tie"):
            if not notice[key]:
                del notice[key]
        if players:
            notice.pop("truth", None)
            notice.pop("tie", None)


def _tidy_around(data: dict[str, Any], players: bool) -> None:
    """Empty fields are left out; the players' copy has no secret and no note of the map."""
    for place in data["around"]:
        for key in ("hours", "distance", "unit", "marker", "tie", "note"):
            if not place[key]:
                del place[key]
        for key in ("tie_text", "secret"):
            if not place[key]["en"]:
                del place[key]
        if players:
            place.pop("secret", None)
            place.pop("note", None)


def _tidy_travel(data: dict[str, Any]) -> None:
    """Without a way to tell there is no ``travel``; empty fields of a journey are left out."""
    if not data["travel"]:
        del data["travel"]
        return
    for journey in data["travel"]:
        for key in ("state", "inn"):
            if not journey[key]:
                del journey[key]
        for key in ("passage", "lodging"):
            if not journey[key]["en"]:
                del journey[key]


def _tidy_weather(data: dict[str, Any], players: bool) -> None:
    """Empty fields are left out; the players' copy has no omen and no adventure."""
    weather = data["weather"]
    if weather is None:
        del data["weather"]
        return
    for entry in weather["seasons"]:
        for key in ("hazard", "tie"):
            if not entry[key]:
                del entry[key]
        for key in ("hazard_text", "tie_text"):
            if not entry[key]["en"]:
                del entry[key]
    if players:
        for key in ("omen", "adventure", "worst"):
            del weather[key]


def _tidy_faith(data: dict[str, Any], players: bool) -> None:
    """Empty fields are left out; the players' copy has no secret and no hook."""
    faith = data["faith"]
    if faith is None:
        del data["faith"]
        return
    if not faith["law"]:
        del faith["law"]
    for day in faith["holy_days"]:
        if not day["festival"]:
            del day["festival"]
    if players:
        del faith["secret"], faith["hook"]


def _tidy_encounters(data: dict[str, Any], players: bool) -> None:
    """Empty fields are left out; the players' copy has no table at all."""
    tables = data.pop("encounters")
    if tables is None or players:
        return
    for table in tables.values():
        for entry in table["entries"]:
            if not entry["tie"]:
                del entry["tie"], entry["about"]
            if entry["district"] is None:
                del entry["district"]
    data["encounters"] = tables


def _tidy_later(data: dict[str, Any], players: bool) -> None:
    """Only with ``--after``; the players' copy has no secret and nothing nobody knows."""
    later = data["later"]
    if later is None:
        del data["later"]
        return
    if later["year"] is None:
        del later["year"]
    if not later["era"]:
        del later["era"]
    if players:
        later["events"] = [e for e in later["events"] if e["text"]["en"]]
    for event in later["events"]:
        if players or not event["secret"]["en"]:
            del event["secret"]


def _without_none(value: Any) -> Any:
    """A decoded block without its ``None`` values (a field the world does not carry)."""
    if isinstance(value, dict):
        return {k: _without_none(v) for k, v in value.items() if v is not None}
    if isinstance(value, (list, tuple)):
        return [_without_none(v) for v in value]
    return value


def _tidy_sheet(world: dict[str, Any], players: bool) -> None:
    """Leave an empty sheet and its empty lists out; the players' copy has no note of the world's
    author and no note of a marker (they can hold secrets)."""
    sheet = world.get("sheet")
    if sheet is None:
        return
    if players:
        sheet.pop("notes", None)
        for marker in sheet.get("markers", []):
            marker.pop("note", None)
    for key in [k for k, v in sheet.items() if v == []]:
        del sheet[key]
    arms = sheet.get("arms")
    if arms is not None:
        for key in [k for k, v in arms.items() if v == []]:
            del arms[key]
    if not sheet:
        del world["sheet"]


def _hide_factions(society: dict[str, Any]) -> None:
    """Leave out of the players' copy the hidden factions, every secret relation, every relation
    that touches a hidden faction and the method of the rest: nothing is left dangling."""
    hidden = {f["id"] for f in society["factions"] if not f["public"]}
    society["factions"] = [f for f in society["factions"] if f["public"]]
    for faction in society["factions"]:
        del faction["method"]
    society["relations"] = [
        r
        for r in society["relations"]
        if r["known"] and r["source"] not in hidden and r["target"] not in hidden
    ]


def type_for_population(population: int) -> SettlementType:
    """Settlement type for a population (data/ENCLAVE_ANALYSIS.md); never a post or a fort."""
    if population <= 1000:
        return SettlementType.VILLAGE
    if population <= 15000:
        return SettlementType.VILLA
    if population <= 100000:
        return SettlementType.CITY
    return SettlementType.CAPITAL


class EnclaveGenerator:
    """Main system orchestrating settlement generation"""

    def __init__(self) -> None:
        self.generators = dict(GENERATORS)

    def generate_settlement(
        self,
        settlement_type: SettlementType | None = None,
        name: str | None = None,
        seed: int | None = None,
        profile: CityProfile | None = None,
        census: bool = False,
        coherent: bool = False,
        after: int = 0,
    ) -> Settlement:
        """Generate a settlement of given type.

        With a city ``profile`` the map wins over the dice (see ``profile_rules``). An explicit
        ``settlement_type``, ``name`` or ``seed`` beats the profile's; otherwise the name and
        seed come from the profile and the type is inferred from its population.

        ``coherent`` applies the optional coherence rules (see ``coherence``): the same rolls,
        then the fields that contradict each other are fixed. The map still wins.

        ``census`` adds every inhabitant of a village, in households, to its society; it raises
        ``CensusError`` (a ``ValueError``) for any other type and above 1,000 inhabitants.

        ``after`` gives the same settlement that many seasons later, 1 to 8 (4 is a year; see
        ``later``).
        """
        if profile is not None:
            name = name or profile.name
            seed = profile.seed if seed is None else seed
            if settlement_type is None:
                settlement_type = world_settlement_type(profile.world) or type_for_population(
                    profile.population
                )

        if settlement_type is None:
            if seed is not None:
                # Deterministic type pick so seeded calls are reproducible
                settlement_type = random.Random(seed).choice(list(self.generators.keys()))
            else:
                settlement_type = random.choice(list(self.generators.keys()))

        if settlement_type not in self.generators:
            raise NotImplementedError(f"Generator for {settlement_type} not yet implemented")

        if census:
            check_request(settlement_type, profile)
        roller = DiceRoller(seed=seed)
        generator_class = self.generators[settlement_type]
        generator = generator_class(roller)

        return generator.generate(
            name=name, profile=profile, census=census, coherent=coherent, after=after
        )

    def generate_multiple(
        self,
        count: int,
        settlement_type: SettlementType | None = None,
        seed: int | None = None,
        census: bool = False,
        coherent: bool = False,
        after: int = 0,
    ) -> list[Settlement]:
        """Generate multiple settlements.

        When ``seed`` is given, settlement ``i`` (0-based) uses seed ``seed + i``,
        so the whole batch is reproducible while settlements differ from each other.
        Without a seed each settlement is randomly seeded.
        """
        return [
            self.generate_settlement(
                settlement_type=settlement_type,
                seed=None if seed is None else seed + i,
                census=census,
                coherent=coherent,
                after=after,
            )
            for i in range(count)
        ]

    def export_to_json(self, settlement: Settlement, *, players: bool = False) -> str:
        """Export settlement to JSON (``players``: without the truths of the hooks)"""
        data = settlement_to_dict(settlement, players=players)
        return json.dumps(data, indent=2, ensure_ascii=False)

    def export_to_text(
        self, settlement: Settlement, language: Language | None = None, *, players: bool = False
    ) -> str:
        """Export the lore of a settlement as text.

        ``language`` selects English or Spanish; ``None`` (the default) returns both,
        English first, each under its own heading. The lore ends with the rumours and the
        truths for the game master; ``players`` leaves the truths out.
        """
        if language is not None:
            return lore_text(settlement, language, players=players)
        return both_languages(
            lore_text(settlement, Language.EN, players=players),
            lore_text(settlement, Language.ES, players=players),
        )

    def export_to_both(self, settlement: Settlement) -> dict[str, str]:
        """Export in both formats"""
        return {"json": self.export_to_json(settlement), "text": self.export_to_text(settlement)}
