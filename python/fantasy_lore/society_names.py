"""Invented personal names, the same in English and Spanish, with feminine and masculine given
names and surnames.

They were chosen by ear, like the roots in ``names.py``: short, distinct from each other, easy
to say in both languages (no ``w``, ``th``, ``sh``, ``ph``, ``gh`` or ``ck``, nothing that needs
an accent) and neither a known character nor a famous person. The tests check the shape, the
size, that nothing repeats and that none of the words in ``REJECTED`` hides in a name.
"""

FEMININE: tuple[str, ...] = (
    "Adrel", "Aldis", "Alenne", "Alvira", "Amelin", "Amris", "Anessa", "Arlen", "Armine",
    "Asmira", "Atrel", "Aubrin", "Avela", "Belmira", "Benna", "Berit", "Brenna", "Brisel",
    "Caldra", "Carine", "Casmira", "Celdra", "Corisa", "Dalmira", "Danessa", "Delmira",
    "Derrin", "Dessa", "Dorina", "Edrina", "Elsbet", "Elvane", "Emelin", "Enora", "Esmera",
    "Evanne", "Fabrel", "Falise", "Fenna", "Ferrisa", "Fiora", "Fressa", "Galenne", "Garmina",
    "Gerda", "Halvira", "Hedra", "Helmina", "Herrin", "Ilmara", "Ilvane", "Ingrel", "Irena",
    "Isaura", "Isendra", "Ivonne", "Jarrina", "Jovena", "Kaelin", "Kalvira", "Karsa", "Kelmira",
    "Kessa", "Kirsel", "Lavenne", "Leona", "Lerrin", "Lesbet", "Liora", "Lisenne", "Lorna",
    "Lucenne", "Lurina", "Maelis", "Marelle", "Marsia", "Melvina", "Merrin", "Mirel", "Mirana",
    "Nadrine", "Nessa", "Nilda", "Norvane", "Odelle", "Olrina", "Orsela", "Ottilie", "Pelira",
    "Perrine", "Petra", "Quenna", "Quilla", "Rahel", "Renelle", "Rilda", "Rovena", "Sabrel",
    "Salvine", "Sarnia", "Senna", "Serafel", "Sigrun", "Silvane", "Sorrel", "Soraya", "Talvine",
    "Tamrel", "Tarsa", "Telvira", "Tilde", "Tirsa", "Ulrica", "Ulvane", "Valdra", "Valmira",
    "Vanrel", "Velissa", "Vilmara", "Virena", "Yarina", "Yselda", "Yvanne", "Zelmira", "Zinna",
    "Brevin", "Odrisa", "Ermina", "Halsa", "Marvela", "Sendra",
)  # fmt: skip

MASCULINE: tuple[str, ...] = (
    "Aldren", "Alvar", "Amrik", "Anselm", "Arlo", "Arvel", "Aurelo", "Bartol", "Barrel",
    "Belmar", "Benric", "Berrin", "Bertan", "Brandel", "Branko", "Brisen", "Calder", "Camrin",
    "Carvel", "Cedrin", "Corbin", "Dalmar", "Danvel", "Darrek", "Davor", "Delric", "Derric",
    "Dorvan", "Drumil", "Edmar", "Elbren", "Eldric", "Elmar", "Emric", "Enrel", "Erlan",
    "Esben", "Evrin", "Falmor", "Faren", "Felmar", "Ferran", "Finlo", "Garrel", "Gerrin",
    "Hilmar", "Gorvan", "Halbren", "Halvar", "Harlan", "Hedric", "Helmer", "Herlan", "Ilmar",
    "Ingvar", "Isarn", "Jaspen", "Jorel", "Jorund", "Kaspar", "Keldan", "Kelver", "Kendric",
    "Kerrin", "Kolben", "Korvan", "Lander", "Larkin", "Lemar", "Leofric", "Lorcan", "Lucan",
    "Ludvik", "Madrin", "Malric", "Marden", "Marek", "Mattis", "Melchor", "Merric", "Mirkal",
    "Naldo", "Nerval", "Nikolo", "Odmar", "Olrik", "Orlan", "Orrin", "Osmund", "Otmar",
    "Quillan", "Radmar", "Ralvik", "Randel", "Renvar", "Rilan", "Roderic", "Rolan", "Ronan",
    "Rurik", "Salmar", "Savrin", "Selmar", "Soren", "Stellan", "Talbor", "Tarvin", "Teodor",
    "Torben", "Tristel", "Ulmar", "Valdric", "Varek", "Velmar", "Verran", "Vidal", "Viktor",
    "Yorric", "Zander", "Brannic", "Dorrel", "Hadrel", "Lorvin", "Perric", "Tadeo",
    "Ulric", "Marvin",
)  # fmt: skip

SURNAMES: tuple[str, ...] = (
    "Aldermir", "Anvell", "Arbrek", "Asmark", "Averin", "Balkor", "Barravin", "Belcast",
    "Benvane", "Berravel", "Bolverin", "Brannel", "Brekmor", "Brindel", "Calvern", "Carrabel",
    "Casvane", "Cellarin", "Corbel", "Dalbrek", "Dammar", "Delmore", "Denholt", "Dervane",
    "Dornik", "Dravin", "Drumlin", "Dunmar", "Durvale", "Eldrin", "Elmoor", "Embrel",
    "Esterin", "Evermar", "Farravel", "Fenmarch", "Ferrand", "Fildrake", "Garravin", "Gellert",
    "Gorsten", "Granmere", "Halbrek", "Hallmar", "Harravin", "Helmark", "Hendrake", "Holvane",
    "Hornbrek", "Ildermar", "Ingmoor", "Jarvane", "Kalbrek", "Karravin", "Kellard", "Kerrmoor",
    "Kolvane", "Lanbrek", "Larrimer", "Lorrik", "Lundmar", "Malvane", "Marravin", "Meldrake",
    "Merrimoor", "Morvane", "Nalbrek", "Norrimar", "Oakhalvane", "Ordane", "Orlbrek", "Ostmar",
    "Pellmoor", "Penrake", "Quarrel", "Ravenel", "Rendmar", "Rillbrek", "Rovane", "Rusmoor",
    "Salvane", "Sarnmoor", "Selbrek", "Sernmar", "Seldrake", "Skelmar", "Stenmoor", "Sundrake",
    "Talbrek", "Tarravin", "Tellmar", "Tornmoor", "Tolvane", "Trebmar", "Ulbrek", "Urdmoor",
    "Valbrek", "Varravin", "Velmoor", "Vendrake", "Vorlane", "Varrik", "Yarbrek", "Yelmar",
    "Zelbrek", "Abrimar", "Adlerin", "Albrane", "Armoor", "Aspendrake", "Baldmar", "Bellrake",
    "Bramvik", "Brenmoor", "Caldrake", "Carvane", "Cerrimar", "Corvane", "Dalmoor", "Dellrake",
    "Dunbrek", "Edmoor", "Elbrake", "Falmar", "Fenvik", "Garrimar", "Hildrake", "Gorvane",
    "Halmoor", "Hellbrek", "Ilbrake", "Jorrimar", "Keldrake", "Kendmoor", "Lorbrek", "Maldrake",
    "Marlane", "Nelbrake", "Olmoor", "Orrimar", "Pelbrek", "Quillmar", "Radbrake", "Ronmoor",
    "Sandrake", "Tarnmoor", "Ulmoor", "Venbrek", "Volfmar", "Yorrimar", "Zandrake",
    "Brismar", "Colvane", "Doremar", "Ebbrake", "Fosmoor", "Grenvane", "Hurrimar",
    "Iselbrek", "Juldrake", "Kasmoor", "Lenbrake", "Mirrimar", "Norbrek", "Ovenmoor",
    "Parrimar", "Redbrake", "Skarmoor", "Tessimar", "Umbrake", "Vesmoor", "Aldbrake",
    "Bevmoor", "Corrimar", "Darbrek", "Elmarin", "Fendmoor", "Galbrake", "Hammerin",
    "Irrimar", "Kelmoor", "Lanvik", "Merbrek", "Nordrake", "Orsmoor", "Prestmar",
    "Roslane", "Selmoor", "Tavbrake", "Valmoor", "Yenbrek", "Ardane", "Bressin",
    "Calmar", "Dunvik", "Estrake", "Fallmoor", "Gerrane", "Hartbrek", "Ivanmar",
)  # fmt: skip

# Content version 14: many more names, so that the people of a settlement repeat less. A name is a
# plain string and cannot carry ``added(...)``, so the names of version 14 are three tuples of
# their own, and ``pool_for`` gives the pool a version sees: the tuples above (version 1, never
# changed) and, from version 14 on, these after them. Each name here is at least two letters away
# from every other given name and surname, old or new (a test checks it).
NAMES_FROM = 14

FEMININE_14: tuple[str, ...] = (
    "Abrelle", "Abrisse", "Aldrine", "Ambrina", "Ardessa", "Ardeva", "Arlisa", "Atrenne", "Banella",
    "Bastelle", "Belorra", "Berkina", "Bonira", "Borvana", "Brelise", "Brivane", "Burnisa",
    "Calvise", "Carvelle", "Cenara", "Cornelle", "Corvenna", "Corvela", "Cuvenna", "Delora",
    "Derana", "Dervisa", "Dessira", "Doranna", "Doresse", "Dorvenne", "Dukira", "Dunvira",
    "Elsarine", "Elvika", "Ennelle", "Esmerel", "Fandrisa", "Felisenne", "Ferrisse", "Feruza",
    "Fevelle", "Fidrella", "Folina", "Fosara", "Furvina", "Gadrissa", "Gaudrena", "Garsenne",
    "Gavrina", "Gorella", "Gundela", "Gunnara", "Haldrisa", "Hanela", "Hedvira", "Heldrine",
    "Hevrella", "Hunilde", "Ibrella", "Idelsa", "Ilsavane", "Ilvarra", "Iravenne", "Irsenne",
    "Iskara", "Isorra", "Ivrisa", "Jadira", "Jusenne", "Kaldora", "Kalsarine", "Kamrisa", "Kesara",
    "Kimrel", "Kobrisa", "Kordelle", "Korvella", "Kovela", "Lasara", "Lavrissa", "Lebrelle",
    "Lemarra", "Lenvira", "Lindrava", "Lodrine", "Lonvela", "Lyndra", "Madrenne", "Mansela",
    "Milvana", "Mirelda", "Moldrina", "Mordela", "Morvina", "Mudira", "Muravelle", "Nadelle",
    "Neresse", "Nirra", "Nisarel", "Nolsia", "Nolvana", "Norla", "Norvisa", "Nystra", "Odilma",
    "Oleva", "Ondira", "Ondrella", "Ontara", "Oreta", "Orsana", "Osmara", "Ostrina", "Peldrina",
    "Perlisa", "Pondrine", "Pralda", "Prisenne", "Quenara", "Quindra", "Quirsa", "Quisenne",
    "Rafelle", "Ralvenne", "Rasarra", "Rastine", "Ravissa", "Rendisa", "Rikena", "Rolfina",
    "Rusela", "Sarnela", "Sevanna", "Sirika", "Stavira", "Stelva", "Suvira", "Tandrelle", "Tonella",
    "Torilda", "Tuvela", "Ubrina", "Ulanna", "Ulmira", "Ulrena", "Uvera", "Valtrina", "Vandela",
    "Varisa", "Vaskia", "Vedrine", "Visella", "Vivrenne", "Vorkia", "Vumarra", "Yarmila", "Yarsala",
    "Yedrisa", "Yestra", "Yurena", "Yuvella", "Zandrine", "Zavira", "Zelvana", "Zelvenne",
    "Zerella", "Zivara", "Zolena", "Zyrena",
)  # fmt: skip

MASCULINE_14: tuple[str, ...] = (
    "Adomin", "Adrolf", "Aldard", "Aldmund", "Aldon", "Amoric", "Arbold", "Arnolf", "Arvik",
    "Barsion", "Basko", "Belaro", "Berald", "Bernek", "Berolf", "Bervard", "Borik", "Borlus",
    "Cadrik", "Calrek", "Calvor", "Casmero", "Celdor", "Cordald", "Cuvel", "Dalmin", "Delvald",
    "Delvan", "Dervon", "Dorvus", "Dracen", "Drusko", "Dunric", "Durbal", "Ebrar", "Elbrik",
    "Eravel", "Fadron", "Faldec", "Fandrik", "Fendor", "Fenlus", "Fenolf", "Fenvard", "Ferdel",
    "Fredel", "Gadmir", "Garvon", "Garric", "Garvard", "Gonvar", "Gorlen", "Gresel", "Grevan",
    "Gundar", "Hadmin", "Halmund", "Halolf", "Halvek", "Harnald", "Hasdrik", "Helmon", "Hobrin",
    "Hundel", "Ibarr", "Ilmus", "Imbar", "Isdor", "Ismin", "Isolf", "Isvard", "Jadrek", "Jarmel",
    "Jesmer", "Jevran", "Jorlin", "Joro", "Jorvik", "Jorvino", "Kalmero", "Karlek", "Kasdor",
    "Kerdon", "Kesmar", "Kolvar", "Kordek", "Kovrin", "Lalvan", "Lanrin", "Lekard", "Lisdar",
    "Lorald", "Lormar", "Lormund", "Lovrek", "Lunvard", "Marmund", "Marson", "Marvus", "Mavrik",
    "Mekar", "Mirvan", "Molvan", "Mondrin", "Mordal", "Nardin", "Navrel", "Nelvar", "Nerivo",
    "Nirdan", "Nodrik", "Norvek", "Nubar", "Odolf", "Oldrek", "Ondrik", "Orlek", "Orston", "Orvard",
    "Osvel", "Palvin", "Parlon", "Pelmus", "Qualden", "Quarin", "Quedon", "Quedran", "Quentar",
    "Rastel", "Ravard", "Redvan", "Rendok", "Rimaldo", "Rodvik", "Rosdon", "Rufel", "Ruvan",
    "Sarolf", "Sarvan", "Sedrik", "Selvard", "Sildan", "Sirvus", "Stavel", "Surmak", "Tarald",
    "Tavaro", "Tavo", "Tavric", "Telvik", "Tilvar", "Tolmar", "Tolvard", "Torolf", "Ubrik",
    "Ulmero", "Ulmon", "Ulvek", "Ulvus", "Urvan", "Usrel", "Valmer", "Vandin", "Vardon", "Varlus",
    "Varnard", "Varnel", "Vundek", "Yavrek", "Zaldek", "Zedran",
)  # fmt: skip

SURNAMES_14: tuple[str, ...] = (
    "Abrenik", "Alverand", "Arkenal", "Askovan", "Barsovan", "Barvale", "Beldorn", "Belmier",
    "Berenik", "Beskamp", "Beskell", "Baudrin", "Beslund", "Besmarch", "Besmond", "Borgard",
    "Borlund", "Brandun", "Branmarch", "Branmond", "Branness", "Brisovan", "Calderin", "Calgate",
    "Calvald", "Carsolin", "Cerdar", "Cergate", "Cermier", "Cerness", "Cernor", "Coldun", "Colgarn",
    "Colkamp", "Collivar", "Cordavel", "Corrund", "Cressand", "Daldun", "Dalmerin", "Dalmont",
    "Dalvale", "Danovik", "Darberg", "Darmier", "Darsel", "Derivant", "Dorlag", "Dormarch",
    "Dormenal", "Dorness", "Dredren", "Drekamp", "Drelan", "Dremond", "Drerin", "Drerund",
    "Drester", "Drevale", "Dungard", "Dungate", "Dunkell", "Dunnelik", "Dunness", "Edelberg",
    "Edeldar", "Edelgarn", "Edelkell", "Edellag", "Edelmarch", "Edelmark", "Edelmier", "Edeltor",
    "Esterlan", "Estoval", "Evrandel", "Falberg", "Faldorn", "Falgard", "Fallund", "Fanmark",
    "Fanmond", "Fanness", "Fantor", "Farnovel", "Fenarik", "Fenmere", "Ferrovik", "Firdun",
    "Firric", "Foslag", "Fosmere", "Fostrel", "Fracoll", "Fradar", "Fradell", "Fradorn", "Fradren",
    "Fragarn", "Fragate", "Frahold", "Framarch", "Galdorin", "Galkamp", "Galmond", "Gardorn",
    "Garmarch", "Garrovan", "Gaskaran", "Goldrik", "Gorberg", "Gorkell", "Gorsel", "Gortor",
    "Grenkell", "Grenness", "Griberg", "Gribrand", "Gridren", "Gridun", "Grilund", "Grimarch",
    "Gririn", "Grister", "Gritor", "Gungarn", "Gunmark", "Gunmere", "Halmere", "Haltor", "Halverin",
    "Hargarn", "Harlovel", "Harnor", "Hedmarch", "Hedmont", "Herovan", "Holberg", "Holdorn",
    "Holmarch", "Holmier", "Horsand", "Hulkamp", "Hullag", "Hulmond", "Hulvald", "Ilmarek",
    "Indrovel", "Irgate", "Irkell", "Irrund", "Isenmarch", "Isenmond", "Isennor", "Isensel",
    "Isenvald", "Isenvar", "Ivobrand", "Ivocrest", "Ivodun", "Ivokell", "Ivolan", "Ivolund",
    "Ivomere", "Ivorin", "Ivosel", "Ivotor", "Ivovale", "Ivovard", "Ivrenal", "Jardell", "Jarmere",
    "Jarvenal", "Jaskoven", "Jaslund", "Jasmier", "Jedmond", "Jordun", "Jormark", "Jovander",
    "Julberg", "Juldorn", "Juldun", "Julgate", "Julmont", "Jultor", "Kardar", "Kargard", "Kargate",
    "Karkell", "Kasdovel", "Kaskamp", "Kaslag", "Kasmarch", "Kasmont", "Kasness", "Kellerin",
    "Kelvale", "Kelvaran", "Kerkamp", "Kermark", "Kertor", "Kervald", "Kestrin", "Kildun",
    "Kilgard", "Kilgate", "Kilkell", "Kolmoran", "Kornor", "Korvale", "Korvenal", "Landrovik",
    "Langarn", "Lankell", "Lavrund", "Lestrand", "Lislan", "Lislund", "Lismier", "Lismont",
    "Lomberik", "Lordorn", "Lorenik", "Lorgarn", "Lormont", "Lorrand", "Lunmier", "Lunvale",
    "Marskoven", "Marvald", "Mastrel", "Meldun", "Melgarn", "Melmarch", "Merenal", "Mirandel",
    "Mirdar", "Mirgard", "Mirmont", "Mondorn", "Mondrovel", "Mondun", "Mongarn", "Mongate",
    "Monmark", "Montor", "Monvale", "Neldell", "Nellag", "Nelmont", "Nerivand", "Nidmere", "Nidrin",
    "Nidrund", "Nildoran", "Norkamp", "Norskel", "Norvelin", "Nostrik", "Olgate", "Olvald",
    "Ordevik", "Orvelan", "Oskarin", "Ostrand", "Pallag", "Pardovan", "Parness", "Partor",
    "Pelgate", "Pelmoran", "Pelsel", "Pelvarik", "Pendun", "Penkell", "Penmond", "Penvale",
    "Perberg", "Pergard", "Perlund", "Permont", "Persovan", "Pruberg", "Prubrand", "Prugarn",
    "Prugren", "Pruholt", "Prumere", "Pruness", "Pruric", "Pruvard", "Quindar", "Quindorn",
    "Quindun", "Quingate", "Quinmond", "Quinness", "Quintor", "Quivenar", "Radmier", "Rangard",
    "Rangate", "Rankamp", "Ranmont", "Raskovin", "Rasmerin", "Rastavel", "Rendavel", "Rendorn",
    "Renmier", "Rimberg", "Rosmarch", "Rosmont", "Rosness", "Rostand", "Rostor", "Sardovel",
    "Sarmark", "Sarmond", "Sedmier", "Sedrund", "Selkamp", "Selmond", "Selverin", "Silkoran",
    "Silmier", "Silmont", "Silsel", "Siltor", "Sollan", "Solmere", "Solvale", "Sondrel", "Stenovik",
    "Talgarn", "Talkell", "Tallan", "Talsel", "Tandar", "Tannor", "Tanvald", "Tarlag", "Tarlund",
    "Tarnovik", "Terravik", "Tessarin", "Tirberg", "Tirdorn", "Tirmarch", "Tirvale", "Tolvenar",
    "Tordar", "Tormere", "Tormond", "Ulverin", "Undarik", "Unvarel", "Urgard", "Urkamp", "Urmere",
    "Urmont", "Uskovel", "Valdoren", "Valmark", "Valvard", "Varkamp", "Varmont", "Varnoden",
    "Velberg", "Velkoran", "Veltor", "Verdell", "Verdolan", "Vermere", "Verrund", "Versel",
    "Yarkoven", "Yarnell", "Yarrin", "Yarrund", "Yellan", "Yengard", "Yengate", "Yenkamp",
    "Yenmark", "Yennor", "Yensel", "Yorgate", "Zandorn", "Zandovik", "Zanvard", "Zelvanik",
    "Zilberg", "Zildar", "Zillag", "Zilvard", "Zordell", "Zormier", "Zorvandel",
)  # fmt: skip


def pool_for(old: tuple[str, ...], new: tuple[str, ...], version: int) -> tuple[str, ...]:
    """The names that content ``version`` may draw from: ``old`` (version 1) and, from version
    14, ``new`` after it. Below 14 it is ``old`` itself, so every earlier draw is as it was."""
    return old if version < NAMES_FROM else old + new


# Substrings a name must never contain: coarse or ridiculous in Spanish or English
REJECTED: tuple[str, ...] = (
    "puta", "puto", "mierd", "cago", "culo", "cojo", "polla", "verga", "pene", "coño",
    "sexo", "tonto", "bobo", "gilip", "idiot", "caca", "pedo", "meon", "tarado", "fuck",
    "shit", "cunt", "dick", "cock", "tits", "porn", "nazi", "hitl", "anus", "rape", "nigg",
    "fag", "slut", "whore", "ass", "poo", "pis", "mear", "sida", "gay", "sado", "zorra",
    "perra", "maric", "cabron", "feo", "gorda", "muerte", "death", "kill", "gil",
)  # fmt: skip
