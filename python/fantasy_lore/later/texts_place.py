"""Lines about the place itself: festivals, what lies around, laws, buildings, prices."""

# {festival}
FESTIVAL = """
{festival} is held in fine weather, and more come than last year. || {festival}: se celebra con buen tiempo y acude más gente que el año pasado.
{festival} ends in a brawl that everyone calls traditional. || {festival}: acaba en una trifulca que todos llaman tradicional.
{festival} is held quietly; money is short. || {festival}: se celebra sin alardes, porque no hay dinero.
{festival} runs two days over. || {festival}: la fiesta se alarga dos días más de la cuenta.
Rain soaks {festival}, and they dance anyway. || {festival}: llueve a cántaros y se baila igual.
{festival} brings a match or two and one lost child, found asleep. || {festival}: deja un par de noviazgos y un niño perdido que aparece dormido.
A quarrel over who leads {festival} is settled by drawing lots. || {festival}: la pelea por quién la encabeza se resuelve a suertes.
{festival} draws traders from far off. || {festival}: atrae a mercaderes de lejos.
The food runs out halfway through {festival}. || {festival}: la comida se acaba a la mitad.
{festival} goes off without a single mishap, which worries the old. || {festival}: transcurre sin un solo percance, y eso inquieta a los viejos.
Something is stolen during {festival}, and later returned. || {festival}: desaparece algo durante la fiesta y luego lo devuelven.
{festival} is remembered for a speech that nobody could stop. || {festival}: se recordará por un discurso que no había quien parara.
"""

# {place}
CLEARED = """
{place} is searched and found empty; the road is easier. || Registran {place} y lo encuentran vacío; el camino queda más tranquilo.
A band goes out to {place} and comes back with the danger ended. || Una cuadrilla va hasta {place} y vuelve con el peligro resuelto.
Diggers open up {place} and carry off what was worth carrying. || Unos cavadores revuelven {place} y se llevan lo que valía la pena.
Nothing has stirred at {place} for weeks, and shepherds return. || En {place} no se mueve nada desde hace semanas, y vuelven los pastores.
Fire and hard work clear {place}. || A base de fuego y sudor queda limpio {place}.
A hermit settles at {place} and whatever was there moves off. || Un ermitaño se instala en {place} y lo que hubiera allí se marcha.
{place} is walled off and declared safe. || Tapian {place} y lo dan por seguro.
Strangers pass a night at {place} and report no harm. || Unos forasteros pasan la noche en {place} y cuentan que no hay peligro.
"""

CLEARED_NOTE = """
It has been quiet here since {season}. || Aquí hay calma desde {season}.
"""

# {law}
LAW_PASSED = """
A new rule is proclaimed: “{law}” || Se pregona una norma nueva: «{law}»
After complaints, it is now law: “{law}” || Tras las quejas, ya es ley: «{law}»
Those who rule add to the laws: “{law}” || Quienes mandan añaden una ley: «{law}»
From this season it is ordered: “{law}” || Desde esta estación queda mandado: «{law}»
A notice with a seal announces: “{law}” || Un bando con sello anuncia: «{law}»
Over loud objections, this passes: “{law}” || Con muchas protestas, queda aprobado: «{law}»
"""

LAW_REPEALED = """
An old rule is dropped: “{law}” || Se deroga una vieja norma: «{law}»
Nobody enforced it, and now it is struck out: “{law}” || Nadie la hacía cumplir y ahora la borran: «{law}»
After petitions, this is no longer law: “{law}” || Tras varias peticiones, esto deja de ser ley: «{law}»
The rulers quietly withdraw a ban: “{law}” || Los que mandan retiran con discreción una prohibición: «{law}»
This rule is abolished, with applause from some: “{law}” || Suprimen esta norma, con aplausos de algunos: «{law}»
It is declared void: “{law}” || Queda sin efecto: «{law}»
"""

# {place}; the second line is added to the description of the place
BURNED = """
Fire damages {place}. || Un incendio daña {place}.
A storm tears the roof off {place}. || Un vendaval arranca el tejado de {place}.
Part of {place} collapses in the night. || Una parte de {place} se derrumba de noche.
Water gets into {place} and ruins the floor. || El agua entra en {place} y echa a perder el suelo.
"""

BURNED_MARK = """
The marks of recent damage are still there to see. || Todavía se ven las huellas de un daño reciente.
"""

REPAIRED = """
{place} gets a new roof, paid by subscription. || Estrenan tejado en {place}, pagado entre vecinos.
Masons spend the season repairing {place}. || Los albañiles pasan la estación arreglando {place}.
{place} is repainted and reopens the shutters. || Repintan {place} y vuelven a abrir los postigos.
New timber goes into {place}, which had been sagging. || Ponen madera nueva en {place}, que ya se vencía.
"""

REPAIRED_MARK = """
It has lately been put in good repair. || Hace poco lo dejaron bien arreglado.
"""

# prices: the marks agree with nothing
DROUGHT = """
The dry year bites: grain and bread are dear. || El año seco aprieta: el grano y el pan se encarecen.
Wells run low and food prices climb. || Los pozos bajan y la comida sube de precio.
A poor harvest after the drought makes every loaf cost more. || Tras la sequía la cosecha es pobre y cada hogaza cuesta más.
Dust on the fields, and the price of food goes up. || Polvo en los campos y precios al alza en la comida.
The millers have little to grind, and charge for it. || Los molineros tienen poco que moler y lo cobran.
"""

FLOOD = """
The wet year rots the grain in the field: food is dear. || El año lluvioso pudre el grano en el campo: la comida se encarece.
Mould in the barns pushes up the price of bread. || El moho en los graneros dispara el precio del pan.
Carts bog down and food arrives late and costly. || Los carros se atascan y la comida llega tarde y cara.
Floodwater takes part of the harvest; prices rise. || La riada se lleva parte de la cosecha y los precios suben.
Too much rain, too little flour: everyone pays more. || Mucha lluvia y poca harina: todos pagan más.
"""

HARVEST = """
A generous harvest makes food cheaper. || Una cosecha generosa abarata la comida.
The barns are full and bread costs less. || Los graneros están llenos y el pan cuesta menos.
Good weather all year: food prices ease. || Buen tiempo todo el año: bajan los precios de la comida.
There is more fruit than hands to pick it, and it sells cheap. || Hay más fruta que manos para cogerla y se vende barata.
Traders complain that plenty has spoiled the price of grain. || Los tratantes se quejan de que la abundancia ha hundido el precio del grano.
"""

LEAN = """
A middling harvest and greedy middlemen raise the price of food. || Cosecha regular e intermediarios avariciosos: la comida sube.
A blight on one crop makes the rest dearer. || Una plaga en un cultivo encarece todos los demás.
Buyers from outside carry off the surplus, and food costs more at home. || Compradores de fuera se llevan el sobrante y aquí la comida cuesta más.
New tolls on the road are paid for at the food stalls. || Los nuevos peajes del camino acaban pagándose en los puestos de comida.
Salt is short, so preserved food is dear. || Escasea la sal y las conservas se ponen caras.
"""
