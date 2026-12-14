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

# Substrings a name must never contain: coarse or ridiculous in Spanish or English
REJECTED: tuple[str, ...] = (
    "puta", "puto", "mierd", "cago", "culo", "cojo", "polla", "verga", "pene", "coño",
    "sexo", "tonto", "bobo", "gilip", "idiot", "caca", "pedo", "meon", "tarado", "fuck",
    "shit", "cunt", "dick", "cock", "tits", "porn", "nazi", "hitl", "anus", "rape", "nigg",
    "fag", "slut", "whore", "ass", "poo", "pis", "mear", "sida", "gay", "sado", "zorra",
    "perra", "maric", "cabron", "feo", "gorda", "muerte", "death", "kill", "gil",
)  # fmt: skip
