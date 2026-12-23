"""English phrases for the narrative of the settlements, keyed by the table label.

The counterpart of ``prose_es``: a value that appears inside a sentence has its own phrase so
the text reads as prose ("hardly anyone visits it") instead of pasting ``label - description``
("hub for desert - no visitors"). Every dictionary is indexed directly and the tests check
that it covers every label of its table.
"""

import re

# -- trading post ------------------------------------------------------------

TRADING_POST_VISITORS_EN = {  # "... serves as a meeting place for travelers, and <phrase>"
    "Desert": "hardly anyone visits it",
    "Groups": "only small groups drop by now and then",
    "Clusters": "new faces turn up almost every day",
    "Crowds": "it welcomes many people all the time",
    "Masses": "it is always full of people coming and going",
}

TRADING_POST_CONDITION_EN = {  # "The settlement <phrase>"
    "Ramshackle": "is ramshackle and close to falling apart",
    "Poor": "is dirty and run down",
    "Decent": "is clean and soberly decorated",
    "Good": "is well kept",
    "Immaculate": "is immaculate",
}

TRADING_POST_ATTITUDE_EN = {  # "..., and <phrase>"
    "Hostile": "its people are hostile to visitors",
    "Unfriendly": "its people are unfriendly, suspicious and fearful",
    "Neutral": "its people are distant, though they can be pleasant",
    "Friendly": "its people are friendly and welcoming",
    "Open": "its people are open and celebrate the arrival of visitors",
}

# -- village -----------------------------------------------------------------

VILLAGE_PRODUCTION_EN = {  # "This village <phrase>"
    "Agriculture": "lives mostly from farming, its grain and its crops",
    "Livestock": "lives mostly from herding and raising animals",
    "Mining": "lives mostly from mining and the extraction of ore",
    "Forestry": "lives mostly from forestry, timber and firewood",
    "Fishing": "lives mostly from fishing and the resources of the water",
    "Crafting": "lives mostly from crafts and produces artisan goods",
}

VILLAGE_DEMOGRAPHICS_EN = {  # a sentence
    "Homogeneous": "The community is homogeneous and shares a single dominant culture.",
    "Mostly Homogeneous": "The community is mostly homogeneous, split roughly 80/20.",
    "Mixed": "Several cultures live side by side in the community.",
    "Diverse": "The community is diverse and brings together many different backgrounds.",
    "Highly Diverse": "The community is highly diverse and multicultural.",
}

VILLAGE_DENSITY_EN = {  # a sentence
    "Very Sparse": "Houses stand far apart from one another.",
    "Sparse": "Houses are somewhat spread out.",
    "Moderate": "The population density is moderate.",
    "Dense": "Houses stand close together.",
    "Very Dense": "Houses are packed tightly against each other.",
}

VILLAGE_WEALTH_EN = {  # a sentence
    "Impoverished": "Most people live in destitution.",
    "Poor": "Most people live in poverty.",
    "Average": "Most people have enough to get by.",
    "Prosperous": "Most people live comfortably.",
    "Wealthy": "Most people live in comfort and even luxury.",
}

VILLAGE_ATTITUDE_EN = {  # a sentence
    "Hostile": "The villagers are hostile and suspicious of outsiders.",
    "Unfriendly": "The villagers are unfriendly and wary.",
    "Neutral": "The villagers are neutral and tolerate outsiders.",
    "Friendly": "The villagers are friendly and welcoming.",
    "Very Friendly": "The villagers are very friendly and celebrate the arrival of visitors.",
}

VILLAGE_ADVERSITY_KINDS_EN = {  # "a <severity> ..."
    "Conflict": "a {severity} conflict born of internal strife",
    "Famine": "a {severity} famine caused by a food shortage",
    "Incursion": "a {severity} incursion, an external attack",
    "Plague": "a {severity} plague after an outbreak of disease",
    "Natural Disaster": "a {severity} natural disaster, such as a flood or a storm",
    "Betrayal": "a {severity} betrayal through treachery or theft",
    "Loss of Resources": "a {severity} loss of resources through depletion",
}

VILLAGE_ADVERSITY_SEVERITY_EN = {
    "Minor": "minor",
    "Moderate": "moderate",
    "Severe": "severe",
    "Catastrophic": "catastrophic",
}


def adversity_phrase_en(adversity: str, settlement: object | None = None) -> str:
    """ "Incursion - External attack (Moderate)" -> "a moderate incursion, an external attack"."""
    match = re.fullmatch(r"(.*?)(?: - .*)? \((.*)\)", adversity)
    assert match is not None, adversity
    kind, severity = match.groups()
    if settlement is None:  # the old phrases, whatever the content version
        return VILLAGE_ADVERSITY_KINDS_EN[kind].format(
            severity=VILLAGE_ADVERSITY_SEVERITY_EN[severity]
        )
    from .prose_more import phrase  # here: prose_more reads this module

    return phrase(VILLAGE_ADVERSITY_KINDS_EN, kind, settlement).format(
        severity=phrase(VILLAGE_ADVERSITY_SEVERITY_EN, severity, settlement)
    )


# -- fortification -----------------------------------------------------------

FORTIFICATION_SIZE_EN = {  # the noun phrase of the title
    "Small": "modest stronghold",
    "Medium": "well-established fortification",
    "Large": "impressive military fortress",
    "Massive": "towering bastion of power",
}

FORTIFICATION_AGE_EN = {
    "Recent": "newly constructed",
    "Established": "long-standing",
    "Historic": "time-weathered",
    "Ancient": "ancient",
}

FORTIFICATION_PURPOSE_EN = {  # "This <type> <phrase>"
    "Border Defense": "guards the border against external threats",
    "Trade Control": "maintains strict control over regional trade",
    "Prisoner Holding": "serves as a secure detention facility",
    "Strategic Position": "commands a vital strategic location",
    "Resource Protection": "defends valuable regional resources",
    "Outpost": "serves as a remote outpost",
}

FORTIFICATION_GARRISON_EN = {  # "Its <phrase> garrison of N soldiers"
    "Small": "small",
    "Medium": "medium-sized",
    "Large": "large",
    "Huge": "huge",
}

FORTIFICATION_COMMAND_EN = {  # "... maintains order and security <phrase>"
    "Military Commander": "under the command of a military commander",
    "Local Noble": "under the command of a local noble",
    "Mercenary Captain": "under the command of a mercenary captain",
    "Royal Officer": "under the command of a royal officer",
    "Elder/Leader": "under the command of an elder or leader",
    "Council": "under the command of a council",
    "Autonomous": "under autonomous command",
}

FORTIFICATION_DENSITY_EN = {  # a sentence
    "Military": "Life inside is that of a disciplined military community.",
}

FORTIFICATION_SPECIALTY_EN = {  # a sentence
    "Military stronghold": "It is first and foremost a military stronghold.",
    "Prison fortress": "It is known above all as a prison fortress.",
    "Trade checkpoint": "Its everyday work is that of a trade checkpoint.",
    "Resource defense": "Its everyday work is the defense of resources.",
    "Border patrol": "Its everyday work is patrolling the border.",
    "Strategic garrison": "It is, in essence, a strategic garrison.",
}

FORTIFICATION_CONDITION_EN = {  # "The fortification is <phrase>"
    "Poor": "in poor condition, with visible damage",
    "Fair": "maintained in fair condition",
    "Good": "well maintained and defensible",
    "Excellent": "in excellent condition, with recent repairs",
}

FORTIFICATION_MORALE_EN = {  # "Currently, <phrase> among the stationed forces"
    "Low": "morale is concerning",
    "Fair": "morale is acceptable",
    "Good": "morale is strong",
    "Excellent": "morale is exceptional",
}

FORTIFICATION_RELATIONS_EN = {  # a sentence
    "Hostile": "Relations with its neighbors are openly hostile.",
    "Tense": "Relations with its neighbors are strained and difficult.",
    "Neutral": "It maintains neutral relations with the surrounding settlements.",
    "Friendly": "It has established friendly relations with its neighbors.",
}

FORTIFICATION_VISITORS_EN = {  # a sentence
    "Very Low": "Access is highly restricted: hardly anyone is let in.",
    "Low": "Visitors are few and strictly limited.",
    "Moderate": "The flow of visitors is regulated.",
    "High": "It is open to merchants and officials, so traffic is steady.",
}

FORTIFICATION_CRIME_EN = {  # a sentence
    "Very Low": "Discipline is strictly enforced and crime is very rare.",
    "Low": "Crime is low and well controlled.",
    "Moderate": "Some petty crime goes on within the ranks.",
    "High": "Corruption within the ranks is a serious problem.",
}

FORTIFICATION_WEALTH_EN = {  # a sentence
    "Poor": "Supplies are basic, with little to spare.",
    "Fair": "Its resources are adequate.",
    "Good": "It is well funded.",
    "Excellent": "Its resources are abundant.",
}

FORTIFICATION_WORSHIP_EN = {"Chapel": "a chapel", "Shrine": "a shrine"}
