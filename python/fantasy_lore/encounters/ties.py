"""Entries that name something of the sheet. A row is written as in ``day``; ``day``, ``night``
and ``road`` blocks go by what they name.

Slots: ``{x}`` is the thing itself; ``{de_x}`` and ``{a_x}`` are "of x" / "to x" in English and
"de", "a" with their contraction in Spanish. ``{job}`` is the trade of a person.
"""

DAY = {
    "person": """
h - || {x}, {job}, is in the street asking after a lost dog and will remember who helped. || {x}, {job}, anda por la calle preguntando por un perro perdido y se acordará de quien ayude.
o - || {x}, {job}, asks the characters quietly whether anyone has been watching the door. || {x}, {job}, pregunta en voz baja a los personajes si alguien ha estado vigilando la puerta.
t - || {x}, {job}, is in a loud quarrel and calls on the characters as witnesses. || {x}, {job}, discute a gritos y pone a los personajes por testigos.
""",
    "faction": """
h - || People {de_x} are handing out bread and asking nothing yet in return. || Gente {de_x} reparte pan y, de momento, no pide nada a cambio.
o - || Someone {de_x} offers a coin to learn whom the characters spoke with this morning. || Alguien {de_x} ofrece una moneda por saber con quién han hablado los personajes esta mañana.
t - || Two members {de_x} corner a shopkeeper over something owed. Do the characters step in? || Dos miembros {de_x} acorralan a un tendero por algo que debe. ¿Intervienen los personajes?
""",
    "place": """
h - || A delivery for {x} has spilled across the way, and the porter wants help before it is noticed. || Un porte para {x} se ha desparramado por la calle y el mozo quiere ayuda antes de que se enteren.
o - || A stranger asks the way to {x} for the third time this morning, each time with another name. || Un forastero pregunta por tercera vez cómo llegar {a_x}, cada vez dando un nombre distinto.
t - || An angry customer stands outside {x} telling everyone not to go in. || Un cliente furioso, plantado ante {x}, dice a todos que no entren.
""",
    "notice": """
h - || Passers-by argue over the notice “{x}”. One of them claims to know more than it says. || La gente discute sobre el anuncio «{x}». Alguien dice saber más de lo que pone.
t - || A man tears down the notice “{x}” and hurries off with it. Who wants it unread? || Un hombre arranca el anuncio «{x}» y se marcha a toda prisa. ¿Quién no quiere que se lea?
o - || A woman asks the characters to answer the notice “{x}” in her name and split the gain. || Una mujer pide a los personajes que respondan en su nombre al anuncio «{x}» y repartan la ganancia.
""",
    "word": """
h - || Passers-by argue over the word going round, “{x}”. One claims to know the rest. || La gente discute sobre lo que corre de boca en boca, «{x}». Alguien dice saber el resto.
t - || A man threatens a boy for repeating the word about town, “{x}”. || Un hombre amenaza a un muchacho por repetir lo que se comenta: «{x}».
""",
    "law": """
t watch || The watch has stopped a visitor under this rule: “{x}” The visitor begs the characters to speak up. || La guardia ha parado a un forastero por esta norma: «{x}» El hombre suplica a los personajes que hablen por él.
o - || Neighbours are arguing whether a case counts under the rule “{x}” They want a judge with no cousins here. || Los vecinos discuten si cierto caso entra en la norma «{x}» Quieren un juez sin primos en el lugar.
h - || Someone kindly warns the characters, as newcomers, of one rule: “{x}” || Alguien advierte amablemente a los personajes, que son de fuera, de una norma: «{x}»
""",
    "food": """
h - || A street seller cries {x} and offers a taste to whoever looks undecided. || Un vendedor ambulante pregona {x} y da a probar a quien parece indeciso.
t - || A buyer swears the {x} from a stall has made him ill, and the seller looks to the characters. || Un comprador jura que lo que le han vendido como {x} le ha sentado mal, y la vendedora mira a los personajes.
""",
    "good": """
h trade|market|post|city|capital|villa|village|fort || A cart loaded with {x} is stuck in the way, and its owner pays for shoulders. || Un carro cargado de {x} está atascado en mitad del paso y su dueño paga por hombros.
o - || Someone offers {x} at half the usual price and wants to be paid before sunset. || Alguien ofrece {x} a mitad de lo habitual y quiere cobrar antes de que caiga el sol.
""",
    "faith": """
h - || A collector for {x} works the street and blesses even those who give nothing. || Un limosnero {de_x} recorre la calle y bendice hasta a quien no da nada.
t - || A preacher of a minor faith mocks {x} at a corner, and stones are being picked up. || Un predicador de una fe menor se burla {de_x} en una esquina y ya hay quien recoge piedras.
""",
    "holyday": """
h - || A procession rehearses for {x} and needs two more to carry the litter. || Ensayan la procesión para {x} y faltan dos que carguen las andas.
o - || An old man insists that {x} will go badly this year, and says which sign told him. || Un anciano asegura que {x} saldrá mal este año y explica qué señal se lo ha dicho.
""",
    "festival": """
h - || Garlands are going up for {x}, and whoever is tall is put to work. || Cuelgan adornos para {x} y ponen a trabajar a quien sea alto.
t - || The money gathered for {x} has gone missing, and neighbours look hard at outsiders. || Ha desaparecido lo recaudado para {x} y los vecinos miran mal a los de fuera.
""",
    "history": """
h - || An old woman tells a ring of children what happened long ago: “{x}” Another says it was not so. || Una anciana cuenta a un corro de niños lo que pasó hace mucho: «{x}» Otra dice que no fue así.
o - || A digger turns up a relic he ties to the old story: “{x}” He wants it valued. || Un cavador desentierra un objeto que relaciona con la vieja historia: «{x}» Quiere que se lo tasen.
""",
}

NIGHT = {
    "person": """
h - || {x}, {job}, cannot sleep and invites whoever is about to share a jug. || {x}, {job}, no puede dormir e invita a compartir una jarra a quien ande cerca.
o - || {x}, {job}, slips by with a covered lamp and asks not to have been seen. || {x}, {job}, pasa con un farol tapado y pide que nadie diga haber coincidido.
t - || {x}, {job}, hammers on doors looking for help and will not say for what until inside. || {x}, {job}, aporrea puertas buscando ayuda y no dice para qué hasta estar bajo techo.
""",
    "faction": """
o - || A meeting {de_x} breaks up, and one member leaves a satchel on a step. || Se disuelve una reunión {de_x} y alguien olvida un morral en un escalón.
t - || A lookout {de_x} takes the characters for spies and whistles for company. || Un vigía {de_x} toma a los personajes por espías y silba pidiendo compañía.
h - || Members {de_x} stagger home singing and insist the characters learn the chorus. || Gente {de_x} vuelve a casa cantando y se empeña en que los personajes aprendan el estribillo.
""",
    "place": """
o - || A light moves inside {x}, long after it closed. || Una luz se mueve dentro {de_x}, mucho después del cierre.
t - || Someone is forcing a shutter at the back of {x} and offers a share for silence. || Alguien fuerza un postigo por detrás {de_x} y ofrece parte por el silencio.
h - || The people of {x} are shutting up late and offer leftovers for help with the benches. || En {x} están cerrando tarde y ofrecen las sobras a quien ayude con los bancos.
""",
    "notice": """
o - || By candlelight someone is writing an answer under the notice “{x}” || A la luz de una vela, alguien escribe una respuesta bajo el anuncio «{x}»
t - || A meeting set for tonight about the notice “{x}” has gone wrong, and one side runs this way. || La cita de esta noche por el anuncio «{x}» se ha torcido y una de las partes huye hacia aquí.
""",
    "word": """
o - || Two voices behind a shutter discuss the word going round, “{x}”, and one names a price. || Dos voces tras un postigo hablan de lo que corre por ahí, «{x}», y una pone precio.
h - || A sleepless gossip offers what she knows about the talk of the day, “{x}”. || Una cotilla desvelada ofrece lo que sabe sobre el tema del día: «{x}».
""",
    "law": """
t watch || The night watch accuses the characters of breaking this rule: “{x}” Pay, argue or run? || La ronda acusa a los personajes de saltarse esta norma: «{x}» ¿Pagan, discuten o corren?
o - || Someone is plainly breaking the rule “{x}” under cover of dark and asks the characters to keep watch. || Alguien se salta sin disimulo la norma «{x}» amparado en la oscuridad y pide que vigilen.
""",
    "food": """
h - || A night stall still ladles {x} and gives credit to honest faces. || Un puesto nocturno aún despacha {x} y fía a las caras honradas.
o - || Somebody has left a covered dish of {x} at a crossing of lanes, with two spoons. || Alguien ha dejado en un cruce un plato tapado de {x} con dos cucharas.
""",
    "good": """
t - || Handcarts of {x} are being moved in the dark, and the men pushing them do not want to be counted. || Mueven a oscuras carretillas de {x}, y quienes las empujan no quieren que nadie las cuente.
h - || A watcher over a load of {x} pays a stranger to sit up while he dozes. || El que vela una carga de {x} paga a un forastero para que vigile mientras da una cabezada.
""",
    "faith": """
o - || Followers {de_x} walk barefoot in silence and beckon the characters to join. || Fieles {de_x} caminan descalzos en silencio y hacen señas a los personajes para que se unan.
t - || Someone has daubed an insult to {x} on a wall, and the paint is on a passer-by's hands. || Han pintado en un muro un insulto contra {x}, y quien pasa tiene las manos manchadas.
""",
    "holyday": """
o - || On the eve of {x}, lamps are set out on the sills, and one keeps being put out. || En la víspera {de_x} ponen candiles en los alféizares, y uno se apaga una y otra vez.
h - || Women baking for {x} through the night want somebody to taste and be blunt. || Quienes hornean de noche para {x} quieren un catador sincero.
""",
    "festival": """
o - || Masked figures rehearse in secret for {x}, and one has one mask too many. || Unos enmascarados ensayan en secreto para {x} y sobra una máscara.
t - || A rival crew is about to spoil what has been built for {x}. || Una cuadrilla rival se dispone a estropear lo que se ha montado para {x}.
""",
    "history": """
o - || A drinker on a doorstep swears his family knows the truth behind “{x}” || Un bebedor sentado en un umbral jura que su familia sabe la verdad sobre aquello de «{x}»
h - || A night nurse keeps a child awake with the old tale: “{x}” || Una niñera entretiene a un crío desvelado con la vieja historia: «{x}»
""",
}

ROAD = {
    "around": """
h - || A traveller who has just come from {x} tells what is new there, for a price in food. || Un caminante que viene {de_x} cuenta las novedades a cambio de algo de comer.
o - || A shepherd warns that the way to {x} has been different of late, and cannot say how. || Un pastor avisa de que el camino {a_x} está distinto últimamente y no sabe explicar cómo.
t - || Someone hurrying away from {x} begs the characters not to go there today. || Alguien que huye {de_x} ruega a los personajes que hoy no vayan allí.
""",
    "danger": """
d - || Fresh tracks and a broken pack lie on the side path that leads to {x}. || En la vereda que lleva {a_x} hay huellas recientes y un fardo destripado.
d - || Whatever troubles {x} has come down to the road at dusk. || Lo que ronda {x} ha bajado al camino con el crepúsculo.
""",
    "shrine": """
h - || Pilgrims bound for {x} ask the characters to guard their bundles while they pray at a way stone. || Unos peregrinos que van {a_x} piden que les guarden los hatos mientras rezan ante un mojón.
o - || Pilgrims coming back from {x} no longer agree on what they saw. || Unos peregrinos que vuelven {de_x} ya no se ponen de acuerdo sobre lo que vieron.
""",
    "good": """
h - || A caravan carrying {x} offers a seat and supper to anyone who will stand a watch. || Una caravana que transporta {x} ofrece asiento y cena a quien haga una guardia.
t - || A wagon of {x} lies overturned, and people from the fields are helping themselves. || Un carromato de {x} ha volcado y la gente de los campos se sirve a manos llenas.
""",
    "notice": """
t - || A party out to answer the notice “{x}” has got into difficulty and shouts for help. || Un grupo que salió a cumplir el anuncio «{x}» está en apuros y pide auxilio a voces.
o - || A stranger on the road already knows of the notice “{x}” and offers more to leave it alone. || Un desconocido del camino ya sabe del anuncio «{x}» y ofrece más por dejarlo estar.
""",
    "word": """
t - || A party following up the word going round, “{x}”, has got into difficulty. || Un grupo que salió tras lo que se comenta, «{x}», está en apuros.
o - || A stranger on the road has heard the talk, “{x}”, and offers money to leave it alone. || Un desconocido del camino ha oído lo de «{x}» y ofrece dinero por dejarlo estar.
""",
    "weather": """
t - || A carter repeats the warning for the season ({y}): “{x}” Wait, or push on? || Un carretero repite el aviso de la temporada ({y}): «{x}» ¿Esperar o seguir?
o - || A hermit by the road insists the signs for the season ({y}) are early: “{x}” || Un ermitaño al borde del camino insiste en que este año se adelanta lo de la temporada ({y}): «{x}»
""",
    "person": """
h - || {x}, {job}, is walking back to {town} and is glad of company. || {x}, {job}, vuelve a pie hacia {town} y agradece la compañía.
o - || {x}, {job}, is met far from any errand and offers a poor reason for being there. || Se cruzan con {x}, {job}, sin recado que lo explique, y la excusa es floja.
""",
    "faction": """
t - || People {de_x} are stopping travellers on the road and searching the loads. || Gente {de_x} para a los viajeros en el camino y registra la carga.
h - || A small band {de_x} shares a fire and sounds the characters out. || Una partida {de_x} comparte su fuego y tantea a los personajes.
""",
    "festival": """
h - || Neighbours are out gathering what {x} will need, and recruit passing hands. || Los vecinos salen a recoger lo necesario para {x} y reclutan a quien pasa.
""",
}
