"""Data model shared by the generators, exporters and formatters."""

from dataclasses import dataclass, field
from enum import Enum

from .i18n import LocalizedText
from .world import ProfileWorld


class SettlementType(Enum):
    """Supported settlement types"""

    TRADING_POST = "trading_post"
    VILLAGE = "village"
    VILLA = "villa"
    CITY = "city"
    CAPITAL = "capital"
    FORTIFICATION = "fortification"


@dataclass(frozen=True)
class Entry:
    """A table result: a short ``label`` plus an optional ``description``.

    ``str(entry)`` is ``"label - description"`` (or just ``label``), the text the lore
    and the reports have always shown. Code must branch on ``label``, never on substrings.
    """

    label: str
    description: str = ""

    def __str__(self) -> str:
        return f"{self.label} - {self.description}" if self.description else self.label

    def __format__(self, format_spec: str) -> str:
        return format(str(self), format_spec)

    def __bool__(self) -> bool:
        return bool(self.label or self.description)


EMPTY = Entry("")


@dataclass(frozen=True)
class PublicBuilding:
    """A public building of a district, as the city profile lists it: its index in the map's
    building list, its type and the URL of its plan (None when the type has no plan tool)."""

    index: int
    type: str
    plan: str | None


@dataclass
class District:
    """A district of a settlement.

    ``population`` is Small / Medium / Large and ``character`` Rich / Moderate / Poor, either
    rolled or derived from a city profile. Only districts that come from a profile have
    ``id`` (the map's identifier), ``type`` (noble, merchant...) and ``inhabitants``; their
    ``name`` is a proper name from the map and is never translated. ``buildings`` counts the
    buildings of each type inside the district when the profile says so (empty otherwise).
    ``public_buildings`` is the profile's list of its public buildings, only read to give the
    notable places a building (it is not part of the exported data).
    """

    name: str
    population: str
    character: str
    id: str | None = None
    type: str | None = None
    inhabitants: int | None = None
    buildings: dict[str, int] = field(default_factory=dict)
    public_buildings: list[PublicBuilding] = field(default_factory=list)


@dataclass(frozen=True)
class MapSource:
    """Where the map came from: a watabou city-generator URL (without ``export``), the generator
    that wrote it and its version. The same URL gives the same map for the same version."""

    url: str
    generator: str
    version: str


@dataclass
class MapInfo:
    """What the city profile says about the map, as it is in the profile (phase 6).

    ``features`` are the flags ``walls``, ``river`` and ``water``; ``buildings`` the count of
    each type of building the map has (a type the map lacks is absent, which means none).
    """

    features: dict[str, bool] = field(default_factory=dict)
    buildings: dict[str, int] = field(default_factory=dict)
    # Only when the profile says where the map came from; left out of the JSON otherwise
    source: MapSource | None = None
    # True when no map was read (a burg of an Azgaar world with no watabou map): the counts are
    # then not facts. Only the flags of the sheet are (walls, river, water, a temple, a market).
    mapless: bool = False

    def count(self, building: str) -> int:
        return self.buildings.get(building, 0)


@dataclass
class VillageDetails:
    """Adversities suffered by a village."""

    adversities: list[str] = field(default_factory=list)
    adversities_count: int = 0


@dataclass
class CityDetails:
    """Landmarks of a city (its districts are in ``Settlement.districts``)."""

    landmarks: list[str] = field(default_factory=list)


@dataclass
class CapitalDetails:
    """Regional reach, government buildings and landmarks of a capital."""

    regions_influenced: int = 0
    government_buildings: list[str] = field(default_factory=list)
    landmarks: list[str] = field(default_factory=list)


@dataclass
class FortificationDetails:
    """Military data of a fortification."""

    fortification_type: Entry = EMPTY
    garrison_size: Entry = EMPTY
    garrison_soldiers: int = 0
    purpose: Entry = EMPTY
    morale: Entry = EMPTY
    military_features: list[str] = field(default_factory=list)
    support_features: list[str] = field(default_factory=list)


@dataclass
class NotablePlace:
    """A shop, service or worship place of the settlement with a proper name and a story.

    ``kind`` is the canonical entry it comes from ("Tavern") and ``group`` is ``"shop"``,
    ``"service"`` or ``"worship"``. Name, trait and story are written in both languages.
    ``district`` is the index into ``Settlement.districts`` of where it stands (None when the
    map does not say). ``building`` is the index of its building in the map's building list and
    ``plan`` the URL of that building's plan (None when its type has no plan tool); both are
    None when the profile lists no building for the place.
    """

    kind: str
    group: str
    name: LocalizedText
    trait: LocalizedText
    story: LocalizedText
    district: int | None = None
    building: int | None = None
    plan: str | None = None


@dataclass
class Glance:
    """What a game master needs to play somebody on the spot (see ``glance``). ``plain`` is a
    harmless habit for the players' copy when ``habit`` betrays a secret, else empty. ``tone`` is
    ``voice`` without its sample line (only key characters have one)."""

    look: LocalizedText
    voice: LocalizedText
    habit: LocalizedText
    tone: LocalizedText
    plain: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Person:
    """A key character of the settlement.

    ``id`` is the slug of the name. ``gender`` is ``"f"`` or ``"m"``; ``role`` is one of
    ``ruler``, ``councillor``, ``informal_leader``, ``law``, ``officer``, ``worship`` or
    ``keeper``. ``district`` and ``place`` are indexes into ``Settlement.districts`` and
    ``Settlement.notable_places`` (two districts can share a name); ``place`` is set for who
    runs a notable place. ``secret`` is for the game master and is never part of the lore.
    """

    id: str
    name: str
    gender: str
    age: int
    family: str
    profession: LocalizedText
    role: str
    trait: LocalizedText
    motivation: LocalizedText
    secret: LocalizedText
    district: int | None = None
    place: int | None = None
    glance: Glance | None = None


@dataclass
class FamilyMember:
    """A listed member of a family. ``kinship`` is the relation to the family's head
    (``head``, ``spouse``, ``child``, ``parent``, ``sibling`` or ``grandchild``); ``person`` is
    the id of the key character when the member is one."""

    name: str
    gender: str
    age: int
    kinship: str
    person: str | None = None
    glance: Glance | None = None


@dataclass
class Family:
    """A family with one to six listed members.

    ``standing`` is noble, merchant, craft, common or poor; ``head`` is a person id and
    ``district`` an index into ``Settlement.districts``. ``note`` says why the head lives
    alone, when that is the case.
    """

    id: str
    surname: str
    standing: str
    head: str
    members: list[FamilyMember] = field(default_factory=list)
    district: int | None = None
    note: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Resident:
    """One person of a household in the census (step 4 of the society).

    ``kinship`` is to the head of the household; ``occupation`` is empty for a child.
    ``person`` is the id of the key character this resident is, when they are one.
    """

    name: str
    gender: str
    age: int
    kinship: str
    occupation: LocalizedText = field(default_factory=LocalizedText)
    person: str | None = None
    glance: Glance | None = None


@dataclass
class Household:
    """A household of the census: the families of the key characters plus everybody else.

    ``id`` is the id of the family when it comes from step 1; ``district`` is an index into
    ``Settlement.districts`` and is ``None`` without districts. ``members`` start with the head.
    """

    id: str
    surname: str
    standing: str
    members: list[Resident] = field(default_factory=list)
    district: int | None = None


@dataclass
class Faction:
    """A group with a leader, a goal and a way of reaching it (step 2 of the society).

    ``leader`` and ``members`` are person ids. ``goal`` is what it wants to do soon (an
    infinitive: "buy every stall before the fair") and ``method`` how it goes about it (a
    gerund: "lending small sums that nobody can repay"). ``influence`` runs from 1 to 5.
    A faction that is not ``public`` is known only to the game master, and so is every
    ``method``.
    """

    id: str
    kind: str
    name: LocalizedText
    leader: str
    members: list[str] = field(default_factory=list)
    goal: LocalizedText = field(default_factory=LocalizedText)
    method: LocalizedText = field(default_factory=LocalizedText)
    influence: int = 1
    public: bool = True


@dataclass
class Relation:
    """A bond between two people, two factions or a faction and a person.

    ``source_type`` and ``target_type`` are ``person`` or ``faction`` and name what the ids
    refer to. A symmetric kind (alliance, rivalry, love, old_grudge, shared_secret) is stored
    once; in the others the direction counts: ``source`` owes (debt), blackmails (blackmail)
    or is loyal to (loyalty) ``target``. A relation that is not ``known`` is a secret.
    """

    source: str
    source_type: str
    target: str
    target_type: str
    kind: str
    reason: LocalizedText
    known: bool = True


@dataclass
class Society:
    """The people of the settlement, their families, factions and relations (steps 1 and 2)."""

    people: list[Person] = field(default_factory=list)
    families: list[Family] = field(default_factory=list)
    factions: list[Faction] = field(default_factory=list)
    relations: list[Relation] = field(default_factory=list)
    census: list[Household] = field(default_factory=list)

    def __bool__(self) -> bool:
        return bool(self.people)


@dataclass(frozen=True)
class Hook:
    """A rumour people tell and the truth behind it, for the game master.

    ``key`` identifies the hook in the catalogue; ``sources`` names the ``Settlement`` or
    ``details`` fields it was drawn from (empty for a general hook that needs none).
    """

    key: str
    rumour: LocalizedText
    truth: LocalizedText
    sources: list[str] = field(default_factory=list)


@dataclass
class Tie:
    """A tie of this settlement with a neighbouring one, told from this side (whole-world runs).

    ``kind`` is the key of the kind of tie; ``town`` and ``town_id`` name the other settlement
    (the name is the user's own text); ``text`` is public. ``secret`` is for the game master
    only and may be empty. ``people`` and ``factions`` are the ids of the local people and
    factions the tie is about.
    """

    kind: str
    town: str
    town_id: int
    text: LocalizedText
    secret: LocalizedText = field(default_factory=LocalizedText)
    people: list[str] = field(default_factory=list)
    factions: list[str] = field(default_factory=list)


@dataclass
class Festival:
    """A yearly festival of the settlement.

    ``key`` is the catalogue entry it was made from; ``season`` is ``spring``, ``summer``,
    ``autumn`` or ``winter`` (a calendar of months is not part of the world the lore reads).
    ``text`` is what happens. ``leader`` is who leads it, by name, when one fits: ``leader_kind``
    is ``person`` or ``faction`` and ``leader_id`` the id of that person or public faction (all
    three are empty when the whole settlement keeps it). ``hook`` is a thing that may go wrong
    this year, empty when there is none; a ``hook_secret`` hook is for the game master only.
    """

    key: str
    name: LocalizedText
    season: str
    text: LocalizedText
    leader: LocalizedText = field(default_factory=LocalizedText)
    leader_kind: str = ""
    leader_id: str = ""
    hook: LocalizedText = field(default_factory=LocalizedText)
    hook_secret: bool = False


@dataclass
class Custom:
    """A small local custom: a greeting, a taboo, a way of settling quarrels."""

    key: str
    text: LocalizedText


@dataclass
class Legend:
    """The local legend of one notable place.

    ``place`` is the index into ``Settlement.notable_places``. ``skeleton`` is the keys of the six
    pieces it was built from (origin, actor, object, outcome, saying, truth: see ``legends``).
    ``text`` is what happened, ``saying`` what people say now and ``truth`` what is really so (for
    the game master only). ``also`` is the name of another burg where the same story is told
    too (a wandering legend of a whole-world run), else empty.
    """

    place: int
    skeleton: list[str]
    text: LocalizedText
    saying: LocalizedText
    truth: LocalizedText
    also: str = ""


@dataclass
class Coin:
    """One coin of the local money.

    ``kind`` is ``gold``, ``silver`` or ``copper``; ``copper`` is what it is worth in copper
    (100, 10, 1). ``name`` and ``plural`` are the words after a number ("crown", "crowns");
    ``gender`` is the Spanish gender of ``name`` (``f`` or ``m``).
    """

    kind: str
    copper: int
    name: LocalizedText
    plural: LocalizedText
    gender: str = "m"


@dataclass
class Currency:
    """The money a settlement counts in: ``source`` says where it comes from (``map``: the world's
    own unit is the gold coin, ``state``: the three coins of the state, ``neutral``: plain gold,
    silver and copper)."""

    source: str
    coins: list[Coin] = field(default_factory=list)


@dataclass
class Price:
    """What one thing costs here: ``copper`` is the price in the internal unit, ``shown`` the
    price in coins, ``why`` the reason it is cheap or dear here (empty when it is about usual)."""

    key: str
    group: str
    name: LocalizedText
    copper: int
    shown: LocalizedText
    why: LocalizedText = field(default_factory=LocalizedText)
    mood: str = ""


@dataclass
class Market:
    """When and where the market is held (``rule``: ``daily``, ``weekly``, ``monthly`` or
    ``none``), what is sold most and the yearly great fair, tied to a festival when one fits."""

    rule: str
    when: LocalizedText
    where: LocalizedText
    sells: LocalizedText
    fair: LocalizedText = field(default_factory=LocalizedText)
    fair_festival: str = ""


@dataclass
class Prices:
    """The prices and the market of a settlement."""

    currency: Currency
    items: list[Price]
    market: Market


@dataclass
class TradePartner:
    """Who a good goes to or comes from: ``burg`` (a burg of the world, ``burg`` is its id),
    ``own`` (the settlement's own square or market) or ``place`` (a place of its land)."""

    kind: str
    name: LocalizedText
    burg: int | None = None


@dataclass
class TradeGood:
    """A good the place sells, buys or passes on, with its partners (the largest first), the
    route they share (``road``, ``trail``, ``sea``, ``river``, or empty) and the line that tells
    it. ``sources`` is only for what passes through: where it comes from."""

    good: str
    name: LocalizedText
    partners: list[TradePartner]
    route: str
    text: LocalizedText
    sources: list[TradePartner] = field(default_factory=list)


@dataclass
class TradeNote:
    """A note on the trade; a ``secret`` one is for the game master."""

    text: LocalizedText
    secret: bool = False


@dataclass
class Trade:
    """What a settlement makes, buys and sells."""

    sells: list[TradeGood]
    buys: list[TradeGood]
    through: list[TradeGood]
    notes: list[TradeNote]


@dataclass
class Dish:
    """A dish of the place: ``kind`` is ``staple``, ``rich``, ``poor`` or ``festival``."""

    name: LocalizedText
    text: LocalizedText
    kind: str


@dataclass
class DrinkServed:
    """A drink of the place; ``price`` is that of the price list, for ale and wine only."""

    name: LocalizedText
    text: LocalizedText
    price: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Eatery:
    """A tavern or an inn: its house speciality, who drinks there and what a meal costs.
    ``place`` is the index into ``notable_places`` when it is one of them."""

    name: LocalizedText
    kind: str
    speciality: LocalizedText
    text: LocalizedText
    crowd: LocalizedText
    price: LocalizedText = field(default_factory=LocalizedText)
    place: int | None = None
    district: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Food:
    """What a settlement eats and drinks; ``more`` counts the
    taverns and inns that are not listed."""

    dishes: list[Dish]
    drinks: list[DrinkServed]
    taverns: list[Eatery]
    more: int
    customs: list[LocalizedText]


@dataclass
class LawRule:
    """A local law and why it is kept; ``key`` names the piece it came from."""

    key: str
    law: LocalizedText
    why: LocalizedText


@dataclass
class Penalty:
    """A crime and its usual sentence; ``severity`` runs from 1 (petty) to 4 (the worst) and
    ``fine`` is the money in copper, 0 when the sentence has none."""

    crime: LocalizedText
    sentence: LocalizedText
    severity: int
    fine: int = 0


@dataclass
class LawNote:
    """How the law really works; a ``secret`` one (who is bought) is for the game master."""

    text: LocalizedText
    secret: bool = False


@dataclass
class Laws:
    """What is forbidden, who judges and how, the sentences and how it really works."""

    rules: list[LawRule]
    justice: list[LocalizedText]
    penalties: list[Penalty]
    practice: list[LawNote]


@dataclass
class HistoryEntry:
    """Something that happened: the kind of event (``world_...`` for one of the world's
    Chronicle, then ``world`` is true), how many years ago and, when the map has a calendar, the
    year; ``when`` says it in words."""

    key: str
    ago: int
    year: int | None
    when: LocalizedText
    text: LocalizedText
    world: bool = False


@dataclass
class History:
    """A short history (see ``history``): when the place was founded and why, what happened since
    (oldest first) and how it is remembered. ``truth`` is what really happened, for the game
    master only, and empty when nothing is hidden."""

    founded_ago: int
    founded_year: int | None
    founding: LocalizedText
    events: list[HistoryEntry]
    memory: list[LocalizedText]
    truth: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Notice:
    """A notice of the board (see ``notices``). ``category`` is job, bounty, request or odd;
    ``voice`` how it is written; ``signed`` who posted it, with ``poster_kind`` person, member
    (of the family ``poster_id``), faction, tavern, office or anon. ``reward`` is in copper (0
    when there is none or it is paid in kind). ``town`` and ``route`` are the neighbour it is
    about. ``truth`` is for the game master and ``tie`` says it comes from a rumour (``hook``) or
    the aim of a faction (``faction``). ``seal`` is what a theocracy adds."""

    key: str
    category: str
    voice: str
    title: LocalizedText
    text: LocalizedText
    signed: LocalizedText
    poster_kind: str
    poster_id: str = ""
    reward: int = 0
    reward_text: LocalizedText = field(default_factory=LocalizedText)
    deadline: LocalizedText = field(default_factory=LocalizedText)
    town: str = ""
    route: str = ""
    tie: str = ""
    truth: LocalizedText = field(default_factory=LocalizedText)
    seal: LocalizedText = field(default_factory=LocalizedText)
    # the name of the place around the town that it leads to, when it does (see ``around``)
    place: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class NoticeBoard:
    """Where the notices hang (``written`` is false when there is no board, only word of mouth)
    and the notices."""

    written: bool
    where: LocalizedText
    items: list[Notice]


@dataclass
class AroundPlace:
    """A place within a day's travel (see ``around``): ``key`` is its kind, or the type of a marker
    of the map (``marker``); ``level`` is safe, wary or deadly; ``hours`` of walking for an
    invented place, ``distance`` and ``unit`` for one of the map; ``note`` is the first sentence
    of the marker's note (the author's text) and ``secret`` is for the game master. ``tie`` says
    what of the lore it belongs to (notice, legend, history, faith or trade)."""

    key: str
    category: str
    level: str
    name: LocalizedText
    where: LocalizedText
    what: LocalizedText
    danger: LocalizedText
    direction: str
    hours: int = 0
    distance: float = 0
    unit: str = ""
    marker: bool = False
    tie: str = ""
    tie_text: LocalizedText = field(default_factory=LocalizedText)
    note: str = ""
    secret: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Journey:
    """A way to another burg along the routes of the map (see ``travel``): the days on foot and on
    horse by land (``foot_days``, ``horse_days``), the days aboard (``ship_days``), the price of
    the passage and of the nights on the road, and ``lines`` of colour. ``id`` is the burg's id
    in the world."""

    id: int
    name: str
    distance: float
    unit: str
    by: list[str]
    border: bool
    foot_days: float
    horse_days: float
    ship_days: float
    state: str = ""
    inn: str = ""
    passage: LocalizedText = field(default_factory=LocalizedText)
    lodging: LocalizedText = field(default_factory=LocalizedText)
    lines: list[LocalizedText] = field(default_factory=list)


@dataclass
class WeatherSeason:
    """What one season brings (see ``weather``): ``sky`` is what the sky and the land do, ``hazard``
    the kind of danger of the season (empty for none) and ``tie`` what of the lore it belongs to
    (festival, food, good, place or notice)."""

    season: str
    title: LocalizedText
    sky: LocalizedText
    doing: LocalizedText
    hazard: str = ""
    hazard_text: LocalizedText = field(default_factory=LocalizedText)
    tie: str = ""
    tie_text: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Weather:
    """The weather through the year: ``year_key`` is wet, dry or ordinary; ``omen`` and ``adventure``
    (of the ``worst`` season) are for the game master."""

    year_key: str
    year: LocalizedText
    seasons: list[WeatherSeason]
    omen: LocalizedText
    worst: str
    adventure: LocalizedText


@dataclass
class HolyDay:
    """A day the faith keeps: ``when`` names its season and ``festival`` is the key of the festival
    of the sheet it falls on, empty for a day of its own."""

    name: LocalizedText
    season: str
    when: LocalizedText
    text: LocalizedText
    festival: str = ""


@dataclass
class Faith:
    """The faith of a settlement (see ``faith``): ``form`` is folk, organized, cult or heresy,
    ``shape`` what it worships, ``law`` the key of the law of the sheet it forbids with, ``clergy``
    the ids of the people who serve it and ``mood`` how it gets along with the people. ``secret``
    and ``hook`` are for the game master."""

    name: LocalizedText
    form: str
    shape: str
    kind: LocalizedText
    worshipped: LocalizedText
    about: LocalizedText
    tenets: list[LocalizedText]
    forbids: LocalizedText
    holy_days: list[HolyDay]
    clergy_text: LocalizedText
    mood: str
    relations: LocalizedText
    signs: list[LocalizedText]
    others: list[LocalizedText]
    secret: LocalizedText
    hook: LocalizedText
    law: str = ""
    clergy: list[str] = field(default_factory=list)


@dataclass
class Encounter:
    """One entry of an encounter table (see ``encounters``): ``tone`` is harmless, odd, trouble or
    danger. An entry that names a thing of the sheet has ``tie`` (its kind) and ``about`` (the
    words that name it); one that happens in a district has its index in ``district``."""

    tone: str
    text: LocalizedText
    tie: str = ""
    about: LocalizedText = field(default_factory=LocalizedText)
    district: int | None = None


@dataclass
class EncounterTable:
    """A table a game master rolls on: one entry for each face of the die."""

    die: int
    entries: list[Encounter]


@dataclass
class Encounters:
    """The streets by day and by night and the roads around; for the game master only."""

    day: EncounterTable
    night: EncounterTable
    road: EncounterTable


Details = VillageDetails | CityDetails | CapitalDetails | FortificationDetails


@dataclass
class LaterEvent:
    """Something that happened as the seasons passed (see ``later``). ``season`` counts from 1,
    ``season_of_year`` is ``spring`` to ``winter``, ``text`` is what everybody knows (empty when
    nobody does) and ``secret`` is for the game master only."""

    season: int
    season_of_year: str
    kind: str
    text: LocalizedText
    secret: LocalizedText = field(default_factory=LocalizedText)


@dataclass
class Later:
    """The settlement ``seasons`` seasons later: the season it is now, the year of the world's
    calendar when there is one, and what happened."""

    seasons: int
    season: str
    year: int | None
    era: str
    events: list[LaterEvent] = field(default_factory=list)


@dataclass
class Settlement:
    """Complete settlement data"""

    settlement_type: SettlementType
    name: str = "Unnamed Settlement"
    seed: int | None = None

    # Basic information
    location: Entry = EMPTY
    age: Entry = EMPTY
    specialty: Entry = EMPTY
    visitor_flow: Entry = EMPTY
    condition: Entry = EMPTY
    size: Entry = EMPTY

    # Community
    demographics: Entry = EMPTY
    attitude: Entry = EMPTY
    population_density: Entry = EMPTY
    leadership: Entry = EMPTY
    law_enforcement: Entry = EMPTY
    crime_rate: Entry = EMPTY
    wealth: Entry = EMPTY

    # Places of interest
    shops: list[str] = field(default_factory=list)
    services: list[str] = field(default_factory=list)
    worship_places: list[str] = field(default_factory=list)

    # Generation scratch state (dice modifiers); displayed in the full report
    modifiers: dict[str, int] = field(default_factory=dict)

    # Districts: rolled for cities, taken from the map when a city profile is given
    districts: list[District] = field(default_factory=list)

    # What the map says (None without a city profile); the rolled fields were fitted to it
    map: MapInfo | None = None

    # Where the shops, services and worship places stand, when the map says what each district
    # has: {"shops" | "services" | "worship": {entry: index into ``districts``}}. Entries that
    # the map gives no district to are absent; empty without per-district building counts.
    place_districts: dict[str, dict[str, int]] = field(default_factory=dict)

    # A few of the places above, with a name, a trait and a story (own random stream)
    notable_places: list[NotablePlace] = field(default_factory=list)

    # Key characters and their families (own random stream, drawn after the places)
    society: Society = field(default_factory=Society)

    # The world around the burg (Azgaar), when the profile has it; the rolled fields were fitted
    world: ProfileWorld | None = None
    # The fields the world fixed (``location``, ``leadership``, ``specialty``): the coherence rules
    # never move them. Not part of the exported data.
    world_set: list[str] = field(default_factory=list)

    # Ties with neighbouring settlements: only a whole-world run adds them (see ``world.ties``)
    ties: list[Tie] = field(default_factory=list)

    # Yearly festivals and everyday customs
    festivals: list[Festival] = field(default_factory=list)
    customs: list[Custom] = field(default_factory=list)

    # A local legend for each notable place
    legends: list[Legend] = field(default_factory=list)

    # What things cost and when the market is held
    prices: Prices | None = None

    # What it makes, buys and sells
    trade: Trade | None = None

    # What it eats and drinks
    food: Food | None = None

    # What is forbidden, who judges and how crimes are punished
    laws: Laws | None = None

    # A short history: the founding, the events since and how they are remembered
    history: History | None = None

    # The notice board: jobs, bounties and requests
    notices: NoticeBoard | None = None
    # The dangers and places within a day's travel
    around: list[AroundPlace] = field(default_factory=list)
    # The ways to the burgs nearest along the routes of the map (only in a world)
    travel: list[Journey] = field(default_factory=list)
    # What each season brings and what people do about it
    weather: Weather | None = None
    # Its gods, holy days, clergy and how the people take them
    faith: Faith | None = None
    # What can be met in the streets and on the roads, for the game master
    encounters: Encounters | None = None
    # Only with ``--after``: the seasons that have passed
    later: Later | None = None

    # Type-specific section (None for trading posts and villas)
    details: Details | None = None
    # Narrative text in English and Spanish, written from the same dice rolls
    lore: LocalizedText = field(default_factory=LocalizedText)
    # Rumours and adventure hooks, drawn from the final data; their text is in ``lore`` (the
    # rumours) and rendered after it (the truths, see ``hooks.master_section``)
    hooks: list[Hook] = field(default_factory=list)
    # True when the coherence rules were applied (see ``coherence``); left out of the JSON when off
    coherent: bool = False
