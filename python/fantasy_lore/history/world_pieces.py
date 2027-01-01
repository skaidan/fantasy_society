"""How a town tells the events of its world's Chronicle: original texts in English and Spanish.

One line, ``case conditions || English || Spanish``; the conditions are those of
``history.pieces``. The case says what happened to the town's state (or near the town). The marks
are ``{town}``, ``{state}`` (the state of the town), ``{foe}`` (the other states), ``{allies}``,
``{name}`` (the name the Chronicle gives the event, in quotes) and, in ``PEACE``, ``{end}`` (the
year or how long ago).
"""

from __future__ import annotations

WORLD_LINES = """
# the state attacked
war_attacker - || {state} went to war on {foe}, and the town was told how many men it had to send. || {state} fue a la guerra contra {foe}, y al pueblo le dijeron cuántos hombres tenía que mandar.
war_attacker - || War with {foe} began with drums in the square and a tax to pay for them. || La guerra contra {foe} empezó con tambores en la plaza y un impuesto para pagarlos.
war_attacker - || The officers of {state} took the carts and the best horses for the march on {foe}. || Los oficiales {de_state} se llevaron los carros y los mejores caballos para marchar contra {foe}.
war_attacker - || {town} cheered the columns that left for {foe}; fewer voices greeted them on the way back. || El pueblo vitoreó a las columnas que partían contra {foe}; a la vuelta hubo menos voces.
war_attacker - || Levies from {town} marched under the banner of {state} against {foe}. || La leva del lugar marchó contra {foe} bajo la enseña {de_state}.
war_attacker farm|herd|rural || The harvest was brought in by women and old people while the men were away fighting {foe}. || La cosecha la recogieron mujeres y ancianos mientras los hombres peleaban contra {foe}.
war_attacker trade|craft || Smiths and saddlers did well from the war on {foe}, and are still reminded of it. || Herreros y talabarteros hicieron negocio con la guerra contra {foe}, y todavía se lo recuerdan.
war_attacker port|coast || The boats were requisitioned to carry soldiers against {foe}, and not all came back. || Requisaron las barcas para llevar tropas contra {foe}, y no todas volvieron.
# the state was attacked
war_defender - || {foe} made war on {state}, and every household was counted for the levy. || {foe} hizo la guerra {a_state}, y se contaron todas las casas para la leva.
war_defender - || News came that {foe} had crossed the border, and people slept dressed for a month. || Llegó la noticia de que {foe} había cruzado la frontera, y la gente durmió vestida un mes entero.
war_defender - || The war that {foe} brought filled the town with refugees and emptied the barns. || La guerra que trajo {foe} llenó el lugar de refugiados y vació los graneros.
war_defender - || To hold off {foe}, {state} took one sack in every four. || Para contener a {foe}, {state} se llevó un saco de cada cuatro.
war_defender walls || The gates were shut against {foe}, and the wall was patched with whatever lay at hand. || Se cerraron las puertas ante {foe}, y la muralla se remendó con lo que hubo a mano.
war_defender walls || Watch was kept on the walls night after night for fear of {foe}. || Se hizo guardia en la muralla noche tras noche por miedo a {foe}.
war_defender !walls || With no wall to hide behind, people drove their beasts to the hills at every rumour of {foe}. || Sin muralla tras la que meterse, la gente subía el ganado al monte a cada rumor sobre {foe}.
war_defender temple || The temple bells rang for every bad report of the war with {foe}. || Las campanas del templo sonaban con cada mala noticia de la guerra contra {foe}.
war_defender port|coast || Ships of {foe} were watched for from the shore, and the fishing stopped. || Se vigilaba desde la orilla por si aparecían naves de {foe}, y se dejó de pescar.
# a campaign, which the Chronicle names as one
campaign - || The campaign against {foe} took the young men of the town for longer than anyone had promised. || La campaña contra {foe} retuvo a los jóvenes del lugar mucho más de lo prometido.
campaign - || Soldiers on their way to the front against {foe} were billeted on every family. || Cada familia tuvo que alojar soldados que iban al frente contra {foe}.
campaign - || What the town remembers of the campaign with {foe} is the requisition of the mules. || De la campaña contra {foe} lo que aquí se recuerda es la requisa de las mulas.
campaign - || A list of the dead from the campaign with {foe} was read out in the square. || En la plaza se leyó la lista de los muertos de la campaña contra {foe}.
# a war still going on
war_ongoing - || The war with {foe} is still going, and every letter from the front is read aloud. || La guerra contra {foe} sigue abierta, y cada carta del frente se lee en voz alta.
war_ongoing - || {state} is still at war with {foe}; prices have not come down since it began. || {state} sigue en guerra con {foe}; los precios no han bajado desde que empezó.
war_ongoing - || The war against {foe} drags on, and the young think it has always been there. || La guerra contra {foe} se alarga, y los jóvenes creen que siempre ha existido.
war_ongoing walls || With {foe} still unbeaten, the gates are shut early and strangers are questioned. || Mientras {foe} no sea vencido, las puertas se cierran temprano y se interroga a los forasteros.
# a war with allies
war_allies - || {state} fought {foe} beside {allies}, whose soldiers are remembered less kindly than the enemy's. || {state} combatió a {foe} junto a {allies}, cuyos soldados se recuerdan con menos cariño que los enemigos.
# a battle near the town where its state fought
battle_own - || The armies of {state} and {foe} met near enough to be heard from the doorsteps: {name}. || Los ejércitos {de_state} y los de {foe} chocaron tan cerca que se oía desde los portales: {name}.
battle_own - || What the Chronicle calls {name} was fought on these fields against {foe}. || Lo que la crónica llama {name} se libró en estos campos contra {foe}.
battle_own - || After {name}, the wounded of both {state} and {foe} were laid out in the barns. || Tras {name}, los heridos {de_state} y los de {foe} acabaron tendidos en los graneros.
battle_own - || Scavengers from {town} went out after {name} and came back with boots and worse. || Gente del lugar salió a rebuscar después de {name} y volvió con botas y cosas peores.
# a battle near the town, whoever fought it
battle_near - || Strangers fought {name} within sight of the town, and left the burying to others. || Gente extraña libró {name} a la vista del pueblo, y dejó a otros la tarea de enterrar.
battle_near - || The noise of {name}, between {foe}, sent people to hide in the cellars. || El estruendo de {name}, entre {foe}, mandó a la gente a esconderse en los sótanos.
battle_near - || Ploughs still turn up buckles and bones from {name}. || Los arados todavía sacan hebillas y huesos de {name}.
# the town's state became a vassal
vassal_vassal - || {state} bowed to {foe}, and a new tax came with the news. || {state} se sometió a {foe}, y con la noticia llegó un impuesto nuevo.
vassal_vassal - || The old banner was taken down and that of {foe} raised over the gate. || Se arrió la vieja enseña y se izó la {de_foe} sobre la puerta.
vassal_vassal - || Stewards from {foe} came to count the houses, since {state} now owed them homage. || Vinieron mayordomos {de_foe} a contar las casas, pues {state} les debía ya vasallaje.
vassal_vassal - || From that year the tribute to {foe} has been collected here like any other debt. || Desde aquel año el tributo a {foe} se cobra aquí como una deuda más.
vassal_vassal - || People learned that their lords now had a lord: {foe}. || La gente supo que sus señores tenían ahora un señor: {foe}.
# the town's state took a vassal
vassal_suzerain - || {foe} bowed to {state}, and a share of its tribute paid for a feast here. || {foe} se sometió {a_state}, y parte del tributo pagó aquí una fiesta.
vassal_suzerain - || Envoys of {foe} passed through on their way to do homage to {state}. || Los enviados de {foe} pasaron camino de rendir vasallaje {a_state}.
vassal_suzerain - || Since {foe} became a vassal of {state}, some have gone there to make their fortune. || Desde que {foe} es vasallo {de_state}, hay quien se ha ido allí a hacer fortuna.
vassal_suzerain - || The news that {state} now ruled over {foe} was cried twice in the market. || La noticia de que {state} mandaba ya sobre {foe} se pregonó dos veces en el mercado.
# an alliance
ally - || {state} swore friendship with {foe}, and their traders were let in without paying at the gate. || {state} juró amistad con {foe}, y a sus mercaderes se les dejó entrar sin pagar puerta.
ally - || The alliance with {foe} was sealed, and for a while their songs were in fashion. || Se selló la alianza con {foe}, y durante un tiempo sus canciones estuvieron de moda.
ally - || Soldiers of {foe} began to pass through as friends, which was not always comfortable. || Empezaron a pasar soldados de {foe} como amigos, lo que no siempre fue cómodo.
# the town's state broke away from another
independence_first - || {state} broke away from {foe}, and the people had to say whose side they were on. || {state} rompió con {foe}, y cada cual tuvo que decir de qué lado estaba.
independence_first - || The day {state} stopped answering to {foe}, the old seals were thrown in the fire. || El día en que {state} dejó de obedecer a {foe}, los viejos sellos fueron al fuego.
independence_first - || Independence from {foe} brought new coins, new officers and much the same taxes. || La independencia frente a {foe} trajo monedas nuevas, oficiales nuevos y los mismos impuestos.
# a part of the town's state broke away
independence_other - || {foe} broke away from {state}, and families were left on both sides of a new border. || {foe} se separó {de_state}, y hubo familias que quedaron a ambos lados de la nueva frontera.
independence_other - || News that {foe} had gone its own way was taken here as a loss and a warning. || La noticia de que {foe} iba por su cuenta se tomó aquí como una pérdida y un aviso.
# land changed hands
cession_first - || Land of {state} was handed over to {foe}, and some here lost fields by it. || Tierras {de_state} pasaron a {foe}, y hubo aquí quien perdió campos con ello.
cession_first - || A province was signed away to {foe}; the grumbling has not stopped. || Se firmó la entrega de una provincia a {foe}, y todavía se rezonga.
cession_other - || {state} gained land from {foe}, and officials arrived to measure everything. || {state} ganó tierras a {foe}, y llegaron funcionarios a medirlo todo.
cession_other - || A province passed from {foe} to {state}, with all its quarrels included. || Una provincia pasó de {foe} {a_state}, con todos sus pleitos incluidos.
# the capital moved
capital - || The capital of {state} was moved, and the roads and the taxes moved with it. || Se trasladó la capital {de_state}, y con ella se mudaron los caminos y los impuestos.
capital - || When the seat of {state} changed, half the clerks packed their bags. || Cuando la sede {de_state} cambió de lugar, la mitad de los escribanos hizo el equipaje.
# one state swallowed others
annexation_first - || {state} took {foe} into its own lands, and newcomers soon appeared in the market. || {state} incorporó {a_foe} a sus tierras, y pronto se vieron caras nuevas en el mercado.
annexation_other - || {state} became part of {foe}, and everything had to be sworn again. || {state} pasó a formar parte {de_foe}, y hubo que volver a jurarlo todo.
# anything else the Chronicle says of the state or the place
other - || Those who were alive then still speak of what the chronicles call {name}. || Quienes vivían entonces aún hablan de lo que las crónicas llaman {name}.
other - || Word of {name} reached the town and changed what people dared to hope. || La noticia de {name} llegó al pueblo y cambió lo que la gente se atrevía a esperar.
other - || The year of {name} is one that every household dates things by. || El año de {name} es de los que en cada casa se usan para fechar las cosas.
other - || Here, {name} is remembered mostly for what it did to prices. || Aquí {name} se recuerda sobre todo por lo que hizo con los precios.
"""

# A war that ended. case conditions || English || Spanish
PEACE = """
- || The peace came {end}. || La paz llegó {end}.
- || It was over {end}. || Todo acabó {end}.
- || Those who survived were home {end}. || Los supervivientes estaban de vuelta {end}.
- || A truce put an end to it {end}. || Una tregua le puso fin {end}.
- || The bells rang for peace {end}. || Las campanas tocaron a paz {end}.
"""
