"""The Spanish texts of the faction paragraph corrected from content version 16.

Version 15 made the opening of the paragraph, and the goals, methods, reasons, rumours and ties,
agree with the name of the faction. The sentences after the opening still kept the verbs and the
pronouns of a masculine singular faction ("Los Guardas de Stern ... Espera mantener oculto ...",
"La Chusma Melodiosa ... Tiene su peso", "Es fácil no reparar en él"). From version 16 each of
them agrees with the name too.

A line is ``text => marked text``. The text is what version 15 gives (the option as it was written,
or its marked text of ``agreement_texts_15``), the marked text is read with the marks of
``faction_agreement``. The text of a strength keeps the ``{masculine|feminine}`` marks of its
kind, which are read for the kind in versions up to 15; the marked text has none, because from
version 16 the faction is read by its name. A marked text says the same as the text: no list
changes length or order, so no draw moves.

One line a text; ``#`` lines and blank lines are skipped.
"""

# the strengths of the faction (``STRENGTH_ES`` of ``faction_lore``): what it weighs in the place
STRENGTHS_16 = """
Apenas cuenta en el lugar. => Apenas <f:cuenta|cuentan> en el lugar.
Pocos fuera de sus puertas piensan en {él|ella}. => Pocos fuera de sus puertas piensan en <f:él|ella|ellos|ellas>.
Es una de las voces más pequeñas del lugar. => <f:Es|Son> una de las voces más pequeñas del lugar.
Apenas se hace notar en el lugar. => Apenas se <f:hace|hacen> notar en el lugar.
Pocos han oído hablar de {él|ella}, y menos aún {lo|la} toman en serio. => Pocos han oído hablar de <f:él|ella|ellos|ellas>, y menos aún <f:lo|la|los|las> toman en serio.
Cuenta poco en las calles. => <f:Cuenta|Cuentan> poco en las calles.
Es fácil no reparar en {él|ella}. => Es fácil no reparar en <f:él|ella|ellos|ellas>.
Tiene poco peso, aunque hay quien le hace caso. => <f:Tiene|Tienen> poco peso, aunque hay quien <f:le|les> hace caso.
Es {pequeño|pequeña}, pero no pasa {inadvertido|inadvertida}. => <f:Es pequeño|Es pequeña|Son pequeños|Son pequeñas>, pero no <f:pasa inadvertido|pasa inadvertida|pasan inadvertidos|pasan inadvertidas>.
Se {le|la} oye de vez en cuando y pocas veces se {le|la} obedece. => Se <f:le|la|los|las> oye de vez en cuando y pocas veces se <f:le|la|los|las> obedece.
Pocos {lo|la} temen, y unos cuantos cuentan con {él|ella}. => Pocos <f:lo|la|los|las> temen, y unos cuantos cuentan con <f:él|ella|ellos|ellas>.
Tiene algo de influencia, lo bastante para hacerse notar. => <f:Tiene|Tienen> algo de influencia, lo bastante para hacerse notar.
Algunos escuchan cuando habla, aunque la mayoría no. => Algunos escuchan cuando <f:habla|hablan>, aunque la mayoría no.
No es un gran poder, pero tampoco es nada. => <f:No es|No son> un gran poder, pero tampoco <f:es|son> nada.
Se le abren algunas puertas, y otras siguen cerradas. => Se <f:le|les> abren algunas puertas, y otras siguen cerradas.
Se hace oír, aunque sin alzar mucho la voz. => Se <f:hace|hacen> oír, aunque sin alzar mucho la voz.
Tiene su peso en el lugar. => <f:Tiene|Tienen> su peso en el lugar.
No es la voz más fuerte ni la más débil. => <f:No es|No son> la voz más fuerte ni la más débil.
Pesa lo bastante para inclinar una decisión reñida. => <f:Pesa|Pesan> lo bastante para inclinar una decisión reñida.
Es una de las voces que cuentan. => <f:Es|Son> una de las voces que cuentan.
Tiene su parte de voz en el lugar. => <f:Tiene|Tienen> su parte de voz en el lugar.
No se le puede dejar fuera, aunque no lleve la voz cantante. => No se <f:le|la|los|las> puede dejar fuera, aunque no <f:lleve|lleven> la voz cantante.
Importa en el lugar sin llegar a mandar. => <f:Importa|Importan> en el lugar sin llegar a mandar.
Es una de las voces más fuertes del lugar. => <f:Es|Son> una de las voces más fuertes del lugar.
Se {le|la} escucha en casi todas las calles. => Se <f:le|la|los|las> escucha en casi todas las calles.
Pocos se atreven a plantarle cara. => Pocos se atreven a plantar<f:le|les> cara.
Muchos esperan a saber qué opina antes de actuar. => Muchos esperan a saber qué <f:opina|opinan> antes de actuar.
Es una fuerza con la que hay que contar en el lugar. => <f:Es|Son> una fuerza con la que hay que contar en el lugar.
Todo el mundo tiene que contar con {él|ella} tarde o temprano. => Todo el mundo tiene que contar con <f:él|ella|ellos|ellas> tarde o temprano.
Tiene la última palabra en casi todo lo que importa. => <f:Tiene|Tienen> la última palabra en casi todo lo que importa.
Tiene más peso aquí que nadie. => <f:Tiene|Tienen> más peso aquí que nadie.
"""

# what the faction wants openly (``GOAL_ES``)
GOALS_16 = """
Quiere <goal>. => <f:Quiere|Quieren> <goal>.
Por ahora trabaja para <goal>. => Por ahora <f:trabaja|trabajan> para <goal>.
Se ha propuesto <goal>. => Se <f:ha|han> propuesto <goal>.
Lo que busca es <goal>. => Lo que <f:busca|buscan> es <goal>.
Pretende <goal>. => <f:Pretende|Pretenden> <goal>.
Espera <goal>. => <f:Espera|Esperan> <goal>.
No oculta que quiere <goal>. => No <f:oculta que quiere|ocultan que quieren> <goal>.
A las claras, intenta <goal>. => A las claras, <f:intenta|intentan> <goal>.
Estos días se afana en <goal>. => Estos días se <f:afana|afanan> en <goal>.
"""

# who is in the faction (``MEMBERS_ES`` and ``MEMBERS_ONE_ES``)
MEMBERS_16 = """
Cuenta con <list> entre sus miembros. => <f:Cuenta|Cuentan> con <list> entre sus miembros.
Puede contar con <list>. => <f:Puede|Pueden> contar con <list>.
Tiene entre los suyos a <list>. => <f:Tiene|Tienen> entre los suyos a <list>.
Cuenta a <list> entre los suyos. => <f:Cuenta|Cuentan> a <list> entre los suyos.
"""
