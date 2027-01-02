"""Lines about people: births, deaths, marriages, departures, arrivals and who takes over."""

# {child} {mother} {father} {family}; the marks agree with the child
BIRTHS = """
{child} is born to {mother} and {father}. || Nace {child}, hij{o|a} de {mother} y {father}.
{mother} and {father} have a {son|daughter}, {child}. || {mother} y {father} tienen un{|a} niñ{o|a}: {child}.
The {family} house grows by one: {child}, child of {mother}. || La casa {family} gana un miembro: {child}, hij{o|a} de {mother}.
{child} arrives in the night, and {mother} is well. || {child} llega de madrugada y {mother} está bien.
{mother} gives birth to {child}; {father} tells the whole street. || {mother} da a luz a {child}; {father} se lo cuenta a toda la calle.
A {boy|girl} for {mother} and {father}: {child}. || Un{| a} niñ{o|a} para {mother} y {father}: {child}.
{child} is born small and loud, to the relief of {father}. || {child} nace pequeñ{o|a} y chillón{|a}, para alivio de {father}.
The midwife leaves the {family} house smiling; the baby is {child}. || La comadrona sale sonriendo de casa de los {family}: es {child}.
{father} buys a round to welcome {child}. || {father} paga una ronda para recibir a {child}.
{mother} names the new baby {child}, after nobody in particular. || {mother} llama {child} a la criatura, sin homenajear a nadie en particular.
A cradle is borrowed for {child}, newest of the {family}. || Piden prestada una cuna para {child}, lo más nuevo de los {family}.
{child} is born on a market day and the stalls hear of it first. || {child} nace un día de mercado y en los puestos se enteran antes que nadie.
Neighbours bring broth to {mother} and coins for {child}. || Las vecinas llevan caldo a {mother} y unas monedas para {child}.
{child} joins the {family}, with {father}'s chin already. || {child} llega a la familia {family}, ya con la barbilla de {father}.
After a hard labour, {mother} holds {child}. || Tras un parto difícil, {mother} sostiene a {child}.
{child}, a {son|daughter} of {mother} and {father}, is shown to the neighbours. || {mother} y {father} enseñan al vecindario a {child}, su hij{o|a}.
The {family} hang a ribbon on the door for {child}. || Los {family} cuelgan una cinta en la puerta por {child}.
{mother} was not expecting so quick a birth; {child} did not wait. || {mother} no esperaba un parto tan rápido: {child} no quiso esperar.
Old women count the months and approve of {child}. || Las viejas cuentan los meses y dan por buen{o|a} a {child}.
{child} is born, and {father} has not slept since. || Nace {child}, y {father} no ha dormido desde entonces.
A new voice in the {family} house: {child}. || Una voz nueva en casa de los {family}: {child}.
{mother} and {father} present {child} at the threshold, as is proper. || {mother} y {father} presentan a {child} en el umbral, como manda la costumbre.
{child} is born under a clear sky, which {mother} takes as a sign. || {child} nace con el cielo raso, y {mother} lo toma como buena señal.
The {family} have a {son|daughter} at last: {child}. || Los {family} tienen por fin un{| a} hij{o|a}: {child}.
{child} is born weak but gets stronger every week. || {child} nace débil, pero cada semana está más fuerte.
{father} carves a toy for {child} before the child can see it. || {father} talla un juguete para {child} antes de que pueda verlo.
{mother} sends word to distant kin: {child} is here. || {mother} avisa a los parientes lejanos: ya ha llegado {child}.
A bet on the sex of the {family} baby is settled: {child}. || Queda resuelta la apuesta sobre la criatura de los {family}: es {child}.
{child} is born while {father} is still running for help. || {child} nace mientras {father} todavía corre a buscar ayuda.
The first of the season's babies is {child}, of the {family}. || La primera criatura de la estación es {child}, de los {family}.
{child} cries through the whole first night, and the street knows it. || {child} llora toda la primera noche, y la calle entera lo sabe.
{mother} keeps to the house with {child} until the forty days are out. || {mother} no sale de casa con {child} hasta que pasa la cuarentena.
Gifts of linen reach the {family} for {child}. || A los {family} les llegan paños de regalo para {child}.
{child} is blessed at the door with water and salt. || Bendicen a {child} en la puerta con agua y sal.
{child} comes into the world with a full head of hair. || {child} viene al mundo con todo el pelo puesto.
{father} plants a sapling for {child} behind the house. || {father} planta un árbol detrás de casa por {child}.
{mother} recovers slowly; {child} thrives. || {mother} se recupera despacio; {child} crece san{o|a}.
The {family} table needs one more bowl, for {child}. || En la mesa de los {family} habrá que poner un cuenco más, para {child}.
{child} is born a month early and fools everyone by thriving. || {child} nace un mes antes de tiempo y sorprende a todos saliendo adelante.
{mother} and {father} quarrel about the name and settle on {child}. || {mother} y {father} discuten por el nombre y se quedan con {child}.
A songbird nests over the window the day {child} is born. || El día que nace {child}, un pájaro anida sobre la ventana.
{child} is born, and the {family} debts are forgotten for a day. || Nace {child}, y por un día nadie se acuerda de las deudas de los {family}.
"""

# {name} {age}; the marks agree with the dead person
DEATH_OLD = """
{name} dies of old age at {age}, asleep. || {name} muere de vejez a los {age} años, mientras dormía.
{name}, {age}, sits down after supper and does not get up. || {name}, de {age} años, se sienta después de cenar y ya no se levanta.
Age takes {name} at {age}. || La edad se lleva a {name} a los {age} años.
{name} dies at {age}, having outlived most of {his|her} friends. || {name} muere a los {age} años, después de sobrevivir a casi todos sus amigos.
After a slow season of weakness, {name} dies at {age}. || Tras una estación de debilidad, {name} muere a los {age} años.
{name} passes quietly at {age}, with the family around. || {name} se apaga en paz a los {age} años, rodead{o|a} de los suyos.
The heart of {name} gives out at {age}. || A {name} le falla el corazón a los {age} años.
{name}, {age}, says goodnight for the last time. || {name}, de {age} años, da las buenas noches por última vez.
{name} is found at the window, dead at {age}. || Encuentran a {name} muert{o|a} junto a la ventana, a los {age} años.
{name} dies at {age} still giving orders. || {name} muere a los {age} años sin dejar de dar órdenes.
Nobody is surprised, and everybody is sorry: {name} dies at {age}. || A nadie le sorprende y a todos les duele: muere {name}, con {age} años.
{name} is buried at {age}, with more mourners than expected. || Entierran a {name}, de {age} años, con más gente de la esperada.
{name} takes to bed in the morning and is gone by night, aged {age}. || {name} se acuesta por la mañana y por la noche ya no está; tenía {age} años.
"""

DEATH_ILLNESS = """
A fever takes {name}, {age}, in four days. || Unas fiebres se llevan a {name}, de {age} años, en cuatro días.
{name} dies of a wasting cough at {age}. || {name} muere a los {age} años de una tos que l{o|a} fue consumiendo.
A wound turns bad and kills {name}, {age}. || Una herida se infecta y mata a {name}, de {age} años.
{name} dies of the flux at {age}, despite every remedy. || {name} muere de disentería a los {age} años, a pesar de todos los remedios.
The healer can do nothing; {name} dies at {age}. || El curandero no puede hacer nada: {name} muere a los {age} años.
A swelling in the throat carries off {name}, {age}. || Un mal de garganta se lleva a {name}, de {age} años.
{name}, {age}, dies after a long sickness nobody could name. || {name}, de {age} años, muere tras una larga enfermedad que nadie supo nombrar.
The spotted sickness kills {name} at {age}. || Las manchas rojas matan a {name} a los {age} años.
{name} catches a chill, mocks it, and dies of it at {age}. || {name} coge frío, se ríe de ello y muere de lo mismo a los {age} años.
Lung fever takes {name} at {age}. || Una pulmonía se lleva a {name} a los {age} años.
{name} weakens through the weeks and dies at {age}. || {name} se debilita semana tras semana y muere a los {age} años.
Something eaten, or so it is said, kills {name}, {age}. || Algo que comió, o eso dicen, mata a {name}, de {age} años.
A sudden seizure leaves {name} dead at {age}. || Un ataque repentino deja muert{o|a} a {name} a los {age} años.
"""

DEATH_ACCIDENT = """
{name}, {age}, falls from a ladder and does not recover. || {name}, de {age} años, cae de una escalera y no se recupera.
A cart overturns and kills {name}, {age}. || Un carro vuelca y mata a {name}, de {age} años.
{name} drowns at {age} in water everyone thought shallow. || {name} se ahoga a los {age} años en un agua que todos creían poco honda.
A roof beam gives way on {name}, {age}. || Una viga se viene abajo encima de {name}, de {age} años.
A kicking mule ends the life of {name} at {age}. || La coz de una mula acaba con {name} a los {age} años.
{name} is lost on the stairs in the dark, at {age}. || {name} se mata a los {age} años al caer por las escaleras a oscuras.
Fire in the kitchen takes {name}, {age}. || Un fuego en la cocina se lleva a {name}, de {age} años.
{name}, {age}, is crushed while loading timber. || {name}, de {age} años, muere aplastad{o|a} mientras cargaba madera.
A well without a lid claims {name}, {age}. || Un pozo sin tapa se cobra la vida de {name}, de {age} años.
{name} goes to mend a wall and the wall comes down; {age} years old. || {name} va a arreglar un muro y el muro se le viene encima; tenía {age} años.
A blade slips at work and {name}, {age}, bleeds to death. || Una hoja resbala en el trabajo y {name}, de {age} años, muere desangrad{o|a}.
{name} is thrown by a horse at {age}. || Un caballo derriba a {name}, que muere a los {age} años.
A rope snaps at the worst moment and {name}, {age}, dies. || Una cuerda se rompe en el peor momento y muere {name}, de {age} años.
"""

DEATH_VIOLENCE = """
{name}, {age}, is found knifed in an alley. || {name}, de {age} años, aparece apuñalad{o|a} en un callejón.
A fight nobody will describe leaves {name} dead at {age}. || Una pelea que nadie quiere contar deja muert{o|a} a {name} a los {age} años.
Robbers on the way home kill {name}, {age}. || Unos ladrones matan a {name}, de {age} años, cuando volvía a casa.
{name} is beaten at night and dies at {age}. || Apalean a {name} de noche y muere a los {age} años.
Somebody settles a score: {name}, {age}, is dead. || Alguien ajusta cuentas: {name}, de {age} años, ha muerto.
{name} is pulled from the ditch with a broken skull, at {age}. || Sacan a {name} de la zanja con la cabeza rota; tenía {age} años.
A door is forced in the night and {name}, {age}, does not survive it. || Fuerzan una puerta de noche y {name}, de {age} años, no sobrevive.
A quarrel over money ends with {name} dead at {age}. || Una riña por dinero termina con {name} muert{o|a} a los {age} años.
{name}, {age}, is poisoned, or everyone says so. || A {name}, de {age} años, l{o|a} han envenenado, o eso dice todo el mundo.
"""

# {name} {age}, keyed by the hazard of the season (see ``weather``); "any" fits the rest
DEATH_HAZARD = """
The hazard of the season takes {name}, {age}. || El peligro de la estación se lleva a {name}, de {age} años.
{name}, {age}, is caught out when the weather turns and does not come back. || El mal tiempo pilla a {name}, de {age} años, a la intemperie, y no vuelve.
Searchers find {name}, {age}, too late, after the worst of the weather. || Encuentran a {name}, de {age} años, demasiado tarde, cuando pasa lo peor del tiempo.
The season is cruel this year, and {name} dies of it at {age}. || La estación viene cruel este año y {name} muere por ella a los {age} años.
{name} goes out against advice in bad weather and dies at {age}. || {name} sale con mal tiempo sin hacer caso a nadie y muere a los {age} años.
What the old folk warn of every year comes for {name}, {age}. || Lo que los viejos anuncian cada año alcanza a {name}, de {age} años.
{name} dies at {age} helping others through the danger of the season. || {name} muere a los {age} años ayudando a otros en el peligro de la estación.
The sky and the land are against {name}, {age}, who is buried within the week. || El cielo y la tierra se ponen en contra de {name}, de {age} años, a quien entierran esa semana.
"""

# {heir} {name} {prof}; the marks agree with the heir
SUCCESSION = """
{heir} takes over as {prof}. || {heir} queda como {prof}.
{heir} is named {prof} in that place. || Nombran a {heir} {prof} en su lugar.
{heir} steps in as {prof}. || {heir} ocupa el puesto como {prof}.
The work of {prof} passes to {heir}. || El oficio de {prof} pasa a {heir}.
{heir} now answers as {prof}. || Ahora responde {heir} como {prof}.
After some argument, {heir} becomes {prof}. || Tras algo de discusión, {heir} pasa a ser {prof}.
{heir} takes the keys, and the title of {prof}. || {heir} recoge las llaves y el título de {prof}.
{heir}, {prof} from that day, says little about it. || {heir}, {prof} desde ese día, habla poco del asunto.
"""

# {a} {b} {family} (the family of b, where they go to live)
MARRIAGES = """
{a} and {b} marry. || {a} y {b} se casan.
{a} marries {b} and moves into the {family} house. || {a} se casa con {b} y se muda a casa de los {family}.
A small wedding: {a} and {b}. || Boda sencilla: {a} y {b}.
{a} and {b} exchange vows before both families. || {a} y {b} se prometen ante las dos familias.
{b} and {a} say yes to each other, and the {family} table grows. || {b} y {a} se dan el sí, y la mesa de los {family} crece.
After a long courtship, {a} marries {b}. || Tras un largo noviazgo, {a} se casa con {b}.
{a} marries {b} sooner than anyone expected. || {a} se casa con {b} antes de lo que nadie esperaba.
The {family} open their door to {a}, who weds {b}. || Los {family} abren su puerta a {a}, que se casa con {b}.
{a} and {b} marry with borrowed rings. || {a} y {b} se casan con anillos prestados.
Three days of feasting for {a} and {b}. || Tres días de fiesta por {a} y {b}.
{a} and {b} marry, and the dowry is argued over for a week. || {a} y {b} se casan, y la dote se discute una semana entera.
{b} marries {a}, to the visible joy of the {family}. || {b} se casa con {a}, para visible alegría de los {family}.
{a} and {b} are wed at dawn, to save the cost of a feast. || {a} y {b} se casan al amanecer para ahorrarse el banquete.
The match of {a} and {b} is sealed with bread and wine. || El enlace de {a} y {b} se sella con pan y vino.
{a} carries {a}'s chest across town to {b}, and they marry. || {a} cruza el pueblo con su arcón hasta casa de {b}, y se casan.
{a} marries {b}; half the neighbours claim to have arranged it. || {a} se casa con {b}; medio vecindario asegura haberlo apañado.
Rain on the day does not stop {a} marrying {b}. || Ni la lluvia impide que {a} se case con {b}.
{a} and {b} marry quietly and announce it afterwards. || {a} y {b} se casan en silencio y lo anuncian después.
{a} and {b} join their lots, with the {family} as witnesses. || {a} y {b} unen su suerte, con los {family} por testigos.
The promise made years ago is kept: {a} marries {b}. || Se cumple la promesa de hace años: {a} se casa con {b}.
{a} weds {b}, and one disappointed suitor leaves the feast early. || {a} se casa con {b}, y un pretendiente chasqueado se va pronto de la fiesta.
{a} and {b} marry under a garland at the {family} door. || {a} y {b} se casan bajo una guirnalda en la puerta de los {family}.
Nobody can say they saw it coming: {a} and {b} are married. || Nadie puede decir que lo viera venir: {a} y {b} están casados.
{a} marries into the {family} by taking the hand of {b}. || {a} entra en la familia {family} al casarse con {b}.
{a} and {b} make it official after living as good as married. || {a} y {b} lo hacen oficial después de vivir casi como casados.
Music until late: {a} and {b} have married. || Música hasta tarde: {a} y {b} se han casado.
{b} and {a} marry, and the {family} give up a room for them. || {b} y {a} se casan, y los {family} les ceden un cuarto.
{a} marries {b} for love, which the gossips find suspicious. || {a} se casa con {b} por amor, cosa que a los chismosos les parece sospechosa.
{a} and {b} marry, and two quarrelling houses must share a bench. || {a} y {b} se casan, y dos casas reñidas tienen que compartir banco.
{a} takes {b} by the hand in front of everyone; the wedding follows. || {a} toma de la mano a {b} delante de todos; la boda viene después.
{a} and {b} are married with more flowers than money. || {a} y {b} se casan con más flores que dinero.
"""

# {name}; the marks agree with who leaves
LEAVING = """
{name} leaves for the south and gives no date of return. || {name} se marcha hacia el sur sin fecha de vuelta.
{name} packs at night and is gone by morning. || {name} hace el equipaje de noche y por la mañana ya no está.
{name} goes to seek work elsewhere. || {name} se va a buscar trabajo a otra parte.
{name} follows a caravan out of town. || {name} se va detrás de una caravana.
{name} takes vows far away and says goodbye for good. || {name} toma los votos muy lejos y se despide para siempre.
{name} leaves after a quarrel at home. || {name} se va tras una discusión en casa.
{name} is called to tend a sick relative in another valley. || Reclaman a {name} en otro valle para cuidar de un pariente enfermo.
{name} joins a company of hired swords and marches off. || {name} se alista en una compañía de mercenarios y se va.
{name} sails, or walks, to somewhere with a better name. || {name} se marcha, en barco o a pie, a un sitio con mejor fama.
{name} leaves owing a little money to several people. || {name} se va debiendo un poco de dinero a varios.
{name} sets off to learn a trade from a master far away. || {name} parte a aprender un oficio con un maestro lejano.
{name} slips away and leaves a note under a cup. || {name} se escabulle y deja una nota debajo de una taza.
{name} departs with a stranger nobody liked. || {name} se marcha con un forastero que no gustaba a nadie.
{name} takes the road, tired of the same faces. || {name} coge el camino, hart{o|a} de ver las mismas caras.
{name} moves to the city, promising letters. || {name} se muda a la ciudad y promete escribir.
{name} goes on pilgrimage and is not back yet. || {name} sale en peregrinación y todavía no ha vuelto.
"""

# {name} {head} {kin}; the marks agree with who arrives
ARRIVALS = """
{name}, {kin} of {head}, comes home after years away. || {name}, {kin} de {head}, vuelve a casa después de años fuera.
{head} takes in {name}, a {kin} with nowhere else to go. || {head} acoge a {name}, su {kin}, que no tiene adónde ir.
{name} arrives with one bag and turns out to be {head}'s {kin}. || {name} llega con un solo fardo y resulta ser {kin} de {head}.
{name}, long given up for lost, knocks at the door of {head}. || {name}, a quien daban por perdid{o|a}, llama a la puerta de {head}.
{head}'s {kin}, {name}, moves in for a week that has no end. || {name}, {kin} de {head}, se instala para una semana que no acaba nunca.
{name} comes up the road to live with {head}, {his|her} own kin. || {name} llega por el camino para vivir con {head}, su pariente.
Widowed far away, {name} returns to {head}'s house. || Viud{o|a} lejos de aquí, {name} regresa a casa de {head}.
{name} comes back from service abroad and sleeps by {head}'s fire. || {name} vuelve de servir fuera y duerme junto al fuego de {head}.
{head} vouches for {name}, a {kin} nobody remembered. || {head} responde por {name}, un{| a} {kin} de quien nadie se acordaba.
{name} settles in with {head} and soon knows everyone. || {name} se queda con {head} y pronto conoce a todo el mundo.
{name}, {head}'s {kin}, arrives with stories nobody can check. || {name}, {kin} de {head}, llega con historias que nadie puede comprobar.
Bad times elsewhere send {name} to {head}'s door. || Las malas épocas en otra parte traen a {name} hasta la puerta de {head}.
{name} comes for the wedding of a cousin and stays on with {head}. || {name} viene a la boda de un primo y se queda con {head}.
{head} gains a lodger: {name}, {his|her} own {kin}. || {head} gana un huésped: {name}, su {kin}.
A new face at {head}'s table: {name}. || Una cara nueva en la mesa de {head}: {name}.
{name} returns richer in scars than in coin, to {head}. || {name} vuelve junto a {head} con más cicatrices que monedas.
"""

ALONE_NOTE = """
{He|She} lives alone now. || Ahora vive sol{o|a}.
"""
