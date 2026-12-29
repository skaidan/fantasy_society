"""Content version 21: the trade goods of a settlement (``docs/TRADE.md``)."""

import json
import re
from pathlib import Path

import pytest
from support import SYSTEM, check_golden, generate

from fantasy_lore import SettlementType, content
from fantasy_lore import trade as tr
from fantasy_lore import trade_goods as tg
from fantasy_lore import trade_texts as tx
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.content_labels import LABELS
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export_foundry import foundry_files
from fantasy_lore.export_obsidian import obsidian_files
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.world_run import run_world

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content21"
SWEEP = [(t, seed) for t in T for seed in range(1, 61)]

# The default goods of Azgaar's catalogue (src/data/goods.ts)
AZGAAR = """Wood,Stone,Marble,Iron,Copper,Tin,Silver,Gold,Grain,Cattle,Fish,Game,Wine,Olives,Honey,
Salt,Dates,Horses,Ivory,Camels,Hemp,Pearls,Gemstones,Dyes,Incense,Silk,Spices,Amber,Furs,Wool,
Slaves,Tar,Saltpeter,Coal,Oil,Mahogany,Blubber,Sugar,Tea,Tobacco,Clay,White sand,Leather,Cloth,
Garments,Ceramics,Glass,Ropes,Paper,Ink,Books,Sails,Boats,Boots,Tack,Barrels,Bronze,Tools,Arms,
Gunpowder,Artillery,Coins,Jewelry,Preserved food,Vinegar,Cheese,Beer,Liquor,Candles,Soap,Perfume"""
DEFAULT_GOODS = [g.strip() for g in AZGAAR.split(",")]


def world_town(*, players_seed: int = 7, **world):
    """A burg of the fixture world (Zassen) with some fields of its world block changed."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["world"].update(world)
    raw["seed"] = players_seed
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw))


def economy(seed: int = 7):
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    near = raw["world"]["nearby"][0]
    return world_town(
        players_seed=seed,
        goods=[
            {"name": "Iron", "tags": ["ore", "metal"], "amount": 4},
            {"name": "Grain", "tags": ["food"], "amount": 2},
            {"name": "Moonpetal", "tags": [], "amount": 1},
        ],
        market={
            "center": {"id": 900, "name": "El Vado"},
            "isCenter": False,
            "dear": ["Spices"],
            "cheap": ["Grain"],
        },
        trade={
            "exports": [
                {"good": "Iron", "to": {"id": near["id"], "name": near["name"]}, "amount": 3},
                {"good": "Silk", "to": {"id": 901, "name": "Las Peñas"}, "amount": 1},
            ],
            "imports": [
                {"good": "Wine", "from": {"id": 902, "name": "Orlund"}, "amount": 2},
                {"good": "Silk", "from": {"id": 900, "name": "El Vado"}, "amount": 1},
            ],
        },
        economy={"salesTax": 0.08},
    ), near


def every_line(trade, language: Language) -> str:
    goods = [*trade.sells, *trade.buys, *trade.through]
    return "\n".join(
        [g.text.get(language) for g in goods] + [n.text.get(language) for n in trade.notes]
    )


# -- the version -----------------------------------------------------------------------------


def test_the_version_is_at_least_twenty_one_and_has_a_label():
    assert content.CONTENT_VERSION >= 21
    assert LABELS[21] == ("trade goods", "mercancías y comercio")


@pytest.mark.parametrize("stype", list(T))
def test_content_twenty_and_below_have_no_trade(stype):
    s = SYSTEM.generate_settlement(stype, seed=5, content=20)
    assert s.trade is None
    assert "trade" not in settlement_to_dict(s)
    for language in (EN, ES):
        assert f"\n{tr.HEADING[language]}\n" not in settlement_full(s, language)


# -- alone ------------------------------------------------------------------------------------


def test_a_settlement_alone_sells_and_buys_two_to_five_goods_with_places_of_its_land():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        t = s.trade
        assert 2 <= len(t.sells) <= 5 and 2 <= len(t.buys) <= 5, (stype, seed)
        assert len(t.through) <= 2 and 1 <= len(t.notes) <= 2
        assert not {g.good for g in t.sells} & {g.good for g in t.buys}, (stype, seed)
        assert {g.partner.kind for g in t.sells + t.buys} <= {"place", "own"}
        assert all(g.partner.burg is None for g in t.sells + t.buys)
        section = settlement_full(s, ES)
        assert f"\n{tr.HEADING[ES]}\n" in section
        assert not re.search(r"[{}]", every_line(t, EN) + every_line(t, ES))


def test_what_the_prices_make_here_is_sold():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        made = {tr.PRICED_LOCAL[p.key] for p in s.prices.items if p.key in tr.PRICED_LOCAL}
        assert made <= {g.good for g in s.trade.sells}, (stype, seed)


def test_the_same_seed_gives_the_same_trade():
    for stype in T:
        again = SYSTEM.generate_settlement(stype, seed=11)
        assert again.trade == generate(stype, 11).trade


# -- the map -----------------------------------------------------------------------------------


def test_a_world_with_an_economy_says_what_the_map_says():
    s, near = economy()
    t = s.trade
    sells = {g.good: g for g in t.sells}
    buys = {g.good: g for g in t.buys}
    assert set(sells) == {"Iron", "Grain", "Moonpetal"}
    assert set(buys) == {"Wine", "Spices"}  # one import, and the dear good of the market
    assert [g.good for g in t.through] == ["Silk"]
    assert sells["Iron"].partner.burg == near["id"]
    assert sells["Iron"].partner.name.en == near["name"]
    assert sells["Iron"].route == near.get("by", "")
    assert sells["Grain"].partner.kind == "own"
    assert sells["Grain"].partner.name.en == "the market of El Vado"
    assert buys["Wine"].partner.name.es == "Orlund"
    silk = t.through[0]
    assert (silk.source.burg, silk.partner.burg) == (900, 901)
    assert sells["Moonpetal"].name.es == "Moonpetal"
    assert sells["Iron"].text.es.startswith("Hierro: ")
    notes = every_line(t, EN)
    assert "spices" in notes and "8%" in notes and "El Vado" in notes


def test_a_centre_sells_in_its_own_square():
    s, _ = economy()
    raw_id = s.world.id
    s = world_town(
        goods=[{"name": "Grain", "tags": ["food"], "amount": 1}],
        market={
            "center": {"id": raw_id, "name": "Zassen"},
            "isCenter": True,
            "dear": [],
            "cheap": [],
        },
    )
    assert s.trade.sells[0].partner.name.en == "its own square"
    assert "its own square" in s.trade.sells[0].text.en


def test_a_world_without_economy_takes_its_partners_from_the_nearby_burgs():
    s = world_town()
    near = {n.id: n for n in s.world.nearby}
    for g in (*s.trade.sells, *s.trade.buys):
        assert g.partner.burg in near
        assert g.partner.name.en == near[g.partner.burg].name
        assert g.route == (near[g.partner.burg].by or "")


# -- the words ----------------------------------------------------------------------------------


def test_every_default_good_of_azgaar_has_a_spanish_name():
    assert len(DEFAULT_GOODS) == 71
    for good in DEFAULT_GOODS:
        name = tg.GOODS[good]
        assert name.es and name.gender in ("m", "f")
        assert name.family in tx.MAKE


def test_each_slot_has_its_volume_of_lines():
    for family, pool in tx.MAKE.items():
        assert len(pool) >= 12, family
        assert sum(not line.need for line in pool) >= 6, family
    assert len(tx.SEND) >= 12 and len(tx.BUY) >= 12
    notes = sum(map(len, tx.HOLDER.values())) + len(tx.HIDDEN) + len(tx.SECRET) + len(tx.NOTE)
    assert notes >= 20


def test_no_ship_without_a_sea_and_no_river_line_without_a_river():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        tags = tr.price_tags(s)
        en, es = every_line(s.trade, EN).lower(), every_line(s.trade, ES).lower()
        if not tags & {"coast", "port", "island", "sea_route"}:
            assert not re.search(r"\bships?\b|by sea|\bquay\b", en), (stype, seed, en)
            assert not re.search(r"\bbarcos?\b|por mar\b|\bmuelle\b", es), (stype, seed, es)
        if "river" not in tags:
            assert not re.search(r"\briver\b", en), (stype, seed, en)
            assert not re.search(r"\brío\b", es), (stype, seed, es)


def test_most_settlements_read_differently():
    seen = {every_line(generate(T.VILLAGE, seed).trade, EN) for seed in range(1, 401)}
    assert len(seen) >= 395


# -- the players and the formats -------------------------------------------------------------


def test_the_players_copy_has_no_secret_note():
    secrets = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        hidden = [n for n in s.trade.notes if n.secret]
        secrets += len(hidden)
        players = settlement_to_dict(s, players=True)["trade"]["notes"]
        assert players and not any(n.get("secret") for n in players)
        for note in hidden:
            assert note.text.en not in settlement_full(s, EN, players=True)
            assert note.text.en in settlement_full(s, EN)
    assert secrets


def test_the_json_has_both_languages_and_the_exports_the_section():
    s = generate(T.VILLAGE, 4)
    data = settlement_to_dict(s)["trade"]
    good = data["sells"][0]
    assert set(good["text"]) == {"en", "es"} and set(good["partner"]["name"]) == {"en", "es"}
    for language in (EN, ES):
        vault = "\n".join(obsidian_files(s, [language]).values())
        assert s.trade.sells[0].text.get(language) in vault
        journal = "\n".join(foundry_files(s, [language]).values())
        assert tr.HEADING[language] in journal


def test_a_world_links_the_partner_burgs(tmp_path):
    run_world(WHOLE, tmp_path, fmt="json")
    linked = 0
    for path in tmp_path.glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        if "trade" not in data:
            continue
        named = {g["partner"].get("burg") for g in data["trade"]["sells"] + data["trade"]["buys"]}
        ids = {p["id"] for p in data["links"].get("partners", [])}
        linked += len(ids)
        assert all((tmp_path / p["file"]).exists() for p in data["links"].get("partners", []))
        assert ids <= named | {
            g.get(k, {}).get("burg")
            for g in data["trade"]["through"]
            for k in ("partner", "source")
        }
    assert linked


# -- goldens ----------------------------------------------------------------------------------


@pytest.mark.parametrize("language", [EN, ES])
@pytest.mark.parametrize(("stype", "seed"), [(t, seed) for t in T for seed in (21003, 21017)])
def test_content_twenty_one_trade_goldens(stype, seed, language):
    s = SYSTEM.generate_settlement(stype, seed=seed, content=21)
    lines = [f"{s.name} ({s.settlement_type.value}, seed {s.seed})", ""]
    for block in tr.trade_report_section(s, language).blocks:
        lines.append(f"{block.label}:")
        lines += [f"- {item.text}" for item in block.items]
    suffix = "" if language is EN else ".es"
    check_golden(GOLDEN_DIR / f"{stype.value}_{seed}{suffix}.txt", "\n".join(lines) + "\n")
