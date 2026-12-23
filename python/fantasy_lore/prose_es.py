"""Spanish phrases for the narrative of the settlements, keyed by the English table label.

The tables are small, so each value that appears inside a sentence has its own phrase: that
way the Spanish reads as prose and agrees in gender and number, instead of pasting
``label (description)`` into a sentence. Every dictionary is indexed directly (no silent
fallback) and ``tests/test_i18n.py`` checks that it covers every label of its table.
"""

import re

# -- trading post ------------------------------------------------------------

TRADING_POST_VISITORS_ES = {  # "... sirve de punto de encuentro a los viajeros, y <phrase>"
    "Desert": "apenas lo visita nadie",
    "Groups": "solo lo frecuentan pequeños grupos de vez en cuando",
    "Clusters": "casi a diario llegan caras nuevas",
    "Crowds": "recibe a mucha gente con frecuencia",
    "Masses": "siempre está lleno de gente que va y viene",
}

TRADING_POST_CONDITION_ES = {  # "El asentamiento <phrase>"
    "Ramshackle": "está destartalado y a punto de venirse abajo",
    "Poor": "está sucio y en mal estado",
    "Decent": "está limpio y decorado con sobriedad",
    "Good": "está bien cuidado",
    "Immaculate": "luce impecable",
}

TRADING_POST_ATTITUDE_ES = {  # "..., y <phrase>"
    "Hostile": "sus habitantes se muestran hostiles con los visitantes",
    "Unfriendly": "sus habitantes se muestran antipáticos, desconfiados y temerosos",
    "Neutral": "sus habitantes son distantes, aunque pueden resultar agradables",
    "Friendly": "sus habitantes son amistosos y acogedores",
    "Open": "sus habitantes son abiertos y celebran la llegada de visitantes",
}

# -- village -----------------------------------------------------------------

VILLAGE_PRODUCTION_ES = {  # "Este pueblo <phrase>"
    "Agriculture": "vive sobre todo de la agricultura y de sus cereales y cultivos",
    "Livestock": "vive sobre todo de la ganadería y de la cría de animales",
    "Mining": "vive sobre todo de la minería y de la extracción de minerales",
    "Forestry": "vive sobre todo de la silvicultura y de la madera y la leña",
    "Fishing": "vive sobre todo de la pesca y de los recursos acuáticos",
    "Crafting": "vive sobre todo de la artesanía y elabora productos artesanales",
}

VILLAGE_DEMOGRAPHICS_ES = {  # a sentence
    "Homogeneous": "La comunidad es homogénea y comparte una única cultura dominante.",
    "Mostly Homogeneous": "La comunidad es mayormente homogénea, con un reparto de 80/20.",
    "Mixed": "En la comunidad conviven varias culturas.",
    "Diverse": "La comunidad es diversa y reúne orígenes muy variados.",
    "Highly Diverse": "La comunidad es muy diversa y multicultural.",
}

VILLAGE_DENSITY_ES = {  # a sentence
    "Very Sparse": "Las casas quedan muy separadas unas de otras.",
    "Sparse": "Las casas quedan algo separadas entre sí.",
    "Moderate": "La población tiene una densidad moderada.",
    "Dense": "Las casas están muy juntas.",
    "Very Dense": "Las casas se apiñan unas contra otras.",
}

VILLAGE_WEALTH_ES = {  # a sentence
    "Impoverished": "La mayoría vive en la miseria.",
    "Poor": "La mayoría vive en la pobreza.",
    "Average": "La mayoría tiene lo suficiente para vivir.",
    "Prosperous": "La mayoría vive con holgura.",
    "Wealthy": "La mayoría vive con desahogo y comodidades.",
}

VILLAGE_ATTITUDE_ES = {  # a sentence
    "Hostile": "Sus gentes son hostiles y desconfían de los forasteros.",
    "Unfriendly": "Sus gentes son antipáticas y recelosas.",
    "Neutral": "Sus gentes son neutrales y toleran a los forasteros.",
    "Friendly": "Sus gentes son amistosas y acogedoras.",
    "Very Friendly": "Sus gentes son muy amistosas y celebran la llegada de visitantes.",
}

VILLAGE_ADVERSITY_KINDS_ES = {  # "una adversidad: <phrase> de gravedad <severity>"
    "Conflict": "un conflicto por disputas internas",
    "Famine": "una hambruna por escasez de alimentos",
    "Incursion": "una incursión, un ataque externo,",
    "Plague": "una peste a raíz de un brote de enfermedad",
    "Natural Disaster": "un desastre natural, como una inundación o una tormenta,",
    "Betrayal": "una traición por deslealtad o robo",
    "Loss of Resources": "una pérdida de recursos por agotamiento",
}

VILLAGE_ADVERSITY_SEVERITY_ES = {
    "Minor": "leve",
    "Moderate": "moderada",
    "Severe": "alta",
    "Catastrophic": "catastrófica",
}


def adversity_phrase(adversity: str, settlement: object | None = None) -> str:
    """ "Incursion - External attack (Moderate)" -> "una incursión, un ataque externo, de gravedad moderada"."""
    match = re.fullmatch(r"(.*?)(?: - .*)? \((.*)\)", adversity)
    assert match is not None, adversity
    kind, severity = match.groups()
    if settlement is None:  # the old phrases, whatever the content version
        phrase = VILLAGE_ADVERSITY_KINDS_ES[kind]
        return f"{phrase} de gravedad {VILLAGE_ADVERSITY_SEVERITY_ES[severity]}"
    from .prose_more import phrase as more  # here: prose_more reads this module

    kind_text = more(VILLAGE_ADVERSITY_KINDS_ES, kind, settlement)
    return f"{kind_text} de gravedad {more(VILLAGE_ADVERSITY_SEVERITY_ES, severity, settlement)}"


# -- fortification -----------------------------------------------------------

FORTIFICATION_SIZE_ES = {  # the noun phrase of the title
    "Small": "puesto fortificado modesto",
    "Medium": "fortificación consolidada",
    "Large": "imponente fortaleza militar",
    "Massive": "descomunal bastión de poder",
}

FORTIFICATION_AGE_ES = {  # neutral phrases: they agree with any noun
    "Recent": "de construcción reciente",
    "Established": "con una larga trayectoria",
    "Historic": "con siglos de historia",
    "Ancient": "de origen ancestral",
}

FORTIFICATION_PURPOSE_ES = {
    "Border Defense": "vigila la frontera frente a las amenazas externas",
    "Trade Control": "mantiene un control estricto sobre el comercio de la región",
    "Prisoner Holding": "sirve como centro de detención seguro",
    "Strategic Position": "domina una posición estratégica vital",
    "Resource Protection": "defiende valiosos recursos de la región",
    "Outpost": "funciona como un puesto avanzado remoto",
}

FORTIFICATION_COMMAND_ES = {  # "... vela por el orden y la seguridad <phrase>"
    "Military Commander": "bajo el mando de un comandante militar",
    "Local Noble": "bajo el mando de un noble local",
    "Mercenary Captain": "bajo el mando de un capitán mercenario",
    "Royal Officer": "bajo el mando de un oficial real",
    "Elder/Leader": "bajo el mando de un anciano o líder",
    "Council": "bajo el mando de un consejo",
    "Autonomous": "bajo un mando autónomo",
}

FORTIFICATION_CONDITION_ES = {  # "La fortificación <phrase>"
    "Poor": "se encuentra en mal estado, con daños visibles",
    "Fair": "se mantiene en un estado aceptable",
    "Good": "está bien conservada y es defendible",
    "Excellent": "se halla en excelente estado, con reparaciones recientes",
}

FORTIFICATION_MORALE_ES = {  # "la moral de las tropas acuarteladas es <phrase>"
    "Low": "preocupante",
    "Fair": "aceptable",
    "Good": "sólida",
    "Excellent": "excepcional",
}

FORTIFICATION_RELATIONS_ES = {  # a sentence
    "Hostile": "Las relaciones con los vecinos son abiertamente hostiles.",
    "Tense": "Las relaciones con los vecinos son tensas y difíciles.",
    "Neutral": "Mantiene relaciones neutrales con los asentamientos cercanos.",
    "Friendly": "Ha establecido relaciones amistosas con sus vecinos.",
}

# Features and services with their article, to be listed in a sentence
FORTIFICATION_FEATURES_ES = {
    "Barracks": "los cuarteles",
    "Armory": "la armería",
    "Training Grounds": "los campos de entrenamiento",
    "Watchtowers": "las atalayas",
    "Walls": "las murallas",
    "Gates": "las puertas",
    "Stables": "los establos",
    "Infirmary": "la enfermería",
    "Supply Store": "el almacén de suministros",
    "Kitchen": "la cocina",
    "Chapel": "la capilla",
    "Command Center": "el centro de mando",
}

FORTIFICATION_PROVISIONS_ES = {
    "Blacksmith": "el herrero",
    "Armorer": "el armero",
    "Healer": "el curandero",
    "Quartermaster": "el intendente",
    "Tavern": "la taberna",
    "Leatherworker": "el artesano del cuero",
    "Weaponsmith": "el forjador de armas",
    "Herbalist": "el herborista",
}

FORTIFICATION_WORSHIP_ES = {"Chapel": "una capilla", "Shrine": "un santuario"}

FORTIFICATION_GARRISON_ES = {  # "Su guarnición <phrase>, de N soldados"
    "Small": "reducida",
    "Medium": "de tamaño medio",
    "Large": "numerosa",
    "Huge": "enorme",
}

FORTIFICATION_DENSITY_ES = {  # a sentence
    "Military": "La vida en su interior es la de una comunidad militar disciplinada.",
}

FORTIFICATION_SPECIALTY_ES = {  # a sentence
    "Military stronghold": "Es, ante todo, un bastión militar.",
    "Prison fortress": "Es conocida sobre todo como fortaleza prisión.",
    "Trade checkpoint": "Su labor diaria es la de un puesto de control comercial.",
    "Resource defense": "Su labor diaria es la defensa de los recursos.",
    "Border patrol": "Su labor diaria es patrullar la frontera.",
    "Strategic garrison": "Es, en esencia, una guarnición estratégica.",
}

FORTIFICATION_VISITORS_ES = {  # a sentence
    "Very Low": "El acceso está muy restringido: apenas se deja entrar a nadie.",
    "Low": "Los visitantes son pocos y están estrictamente limitados.",
    "Moderate": "La afluencia de visitantes está regulada.",
    "High": "Está abierta a mercaderes y funcionarios, por lo que el tránsito es constante.",
}

FORTIFICATION_CRIME_ES = {  # a sentence
    "Very Low": "La disciplina se hace cumplir con rigor y el delito es muy raro.",
    "Low": "La delincuencia es baja y está bien controlada.",
    "Moderate": "Entre las filas se cometen pequeños delitos.",
    "High": "La corrupción dentro de las filas es un problema grave.",
}

FORTIFICATION_WEALTH_ES = {  # a sentence
    "Poor": "Los suministros son básicos y sobra poco.",
    "Fair": "Sus recursos son adecuados.",
    "Good": "Cuenta con buena financiación.",
    "Excellent": "Sus recursos son abundantes.",
}
