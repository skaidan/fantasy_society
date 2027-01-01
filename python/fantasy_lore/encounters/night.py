"""Streets by night. The rows are written as in ``day``."""

NIGHT = """
h - || A baker works by one lamp and trades a warm crust for help with the sacks. || Un panadero trabaja a la luz de un candil y cambia un currusco caliente por ayuda con los sacos.
h - || A midwife in a hurry asks the characters to carry her bag and keep pace. || Una partera con prisa pide a los personajes que le lleven el bolso y no se queden atrás.
h - || Someone locked out in a nightshirt asks for a leg up to a window. || Alguien que se ha quedado fuera en camisón pide que le aúpen hasta una ventana.
h - || A lullaby comes through a shutter, stops, and a tired voice asks whoever is there to take over. || Una nana se oye tras un postigo, se corta y una voz cansada pide relevo a quien ande fuera.
h - || Old friends saying goodbye for the fifth time ask the characters to settle where each one lives. || Dos viejos amigos que se despiden por quinta vez piden que alguien decida dónde vive cada cual.
h - || A lantern bearer offers to light the way and knows which streets to skip. || Un farolero se ofrece a alumbrar el camino y sabe qué calles evitar.
h - || A young man practises a serenade under the wrong window and wants an honest opinion first. || Un joven ensaya una serenata bajo la ventana equivocada y pide antes una opinión sincera.
h - || A wake spills into the street, and the mourners press a cup on every passer-by. || Un velatorio se desborda a la calle y los dolientes ponen un vaso en la mano a quien pasa.
h - || A cat cries from inside a wall. Its owner will wake the whole street unless someone helps. || Un gato maúlla dentro de una pared. Su dueña despertará a toda la calle si nadie la ayuda.
h !underground || A woman watches the stars from a stool and asks someone with better eyes to count one cluster. || Una mujer mira las estrellas desde un taburete y pide a alguien con mejor vista que le cuente un grupo.
h tavern || A landlord pushes out his last guest and asks the characters to see him home. || Un tabernero echa al último parroquiano y pide a los personajes que lo acompañen a casa.
o tavern || Through a tavern shutter comes a toast to somebody who was buried last month. || Por el postigo de una taberna llega un brindis por alguien que enterraron el mes pasado.
t tavern || A dice game on a barrel turns sour, and each side wants the characters to swear what fell. || Una partida de dados sobre un barril se tuerce y cada bando quiere que los personajes juren lo que salió.
d tavern || A tavern brawl bursts through the door, benches first. || Una pelea de taberna revienta la puerta, con los bancos por delante.
o worship || A lamp burns in the closed house of worship, and the keeper says nobody has the key but him. || Arde una luz en el templo cerrado y el guardián asegura que solo él tiene la llave.
h worship || A night watcher at the shrine offers shelter and asks only that the flame not go out. || Quien vela el santuario ofrece cobijo y solo pide que no se apague la llama.
h watch || The night watch calls the hour, gets it wrong and argues with a window about it. || El sereno canta la hora, se equivoca y discute con una ventana.
h watch || A young watchman on his first night asks the characters to walk the dark stretch with him. || Un guardia en su primera noche pide a los personajes que recorran con él el tramo oscuro.
t watch || The watch wants to know why strangers are out, and the answer had better agree. || La guardia quiere saber qué hacen fuera unos forasteros, y más vale que las respuestas coincidan.
t watch lawless || A patrol offers to forget a curfew nobody has heard of, for a price. || Una ronda ofrece olvidar un toque de queda del que nadie ha oído hablar, a cambio de algo.
d watch || The watch charges down the street after a running figure and does not look closely at who it grabs. || La guardia carga calle abajo tras una sombra que corre y no mira bien a quién agarra.
t noenf || Neighbours keep their own rounds with sticks and stop the characters for a good look. || Los vecinos hacen sus propias rondas con garrotes y paran a los personajes para verles bien la cara.
d noenf || Screams from a yard, and every shutter around it stays shut. || Gritos en un patio, y todos los postigos de alrededor siguen cerrados.
t lawless || A figure asks for a light and uses the glow to count the characters. || Una sombra pide lumbre y aprovecha el resplandor para contar a los personajes.
t lawless || Burglars on a low roof whisper to the passers-by to keep walking, with a coin thrown down. || Unos ladrones en un tejado bajo susurran a quien pasa que siga andando, y le tiran una moneda.
d lawless || Three hooded shapes close the ends of an alley and ask politely for everything. || Tres encapuchados cierran las salidas de un callejón y piden amablemente todo lo que lleven.
d lawless || A man stumbles out of the dark bleeding and says the ones who did it are behind him. || Un hombre sale de la oscuridad sangrando y dice que quienes lo hicieron vienen detrás.
t lawless || A fence sets out wares on a blanket and snatches them up at every footstep. || Un perista extiende su género sobre una manta y lo recoge a cada paso que oye.
d lawless || A rope stretched at shin height waits across the darkest stretch, with company behind it. || Una cuerda tensada a la altura de la espinilla aguarda en el tramo más oscuro, y no está sola.
h quiet || The street is so still that a single snore carries from end to end, and a neighbour asks for help waking its author. || La calle está tan callada que un ronquido la cruza entera, y un vecino pide ayuda para despertar a su autor.
o quiet || Nothing ever happens at night here, and yet a crowd stands silently round an empty handcart. || Aquí nunca pasa nada de noche y, sin embargo, un corro mira en silencio una carretilla vacía.
h rural !urban || Every dog in the place barks at once until somebody walks out to see the cause. || Todos los perros del lugar ladran a la vez hasta que alguien sale a ver el motivo.
t rural || A fox is in the hen house and the owner hands out brooms. || Hay un zorro en el gallinero y el dueño reparte escobas.
o rural || A lantern moves along a field at the edge of the houses, and everyone indoors says they are all at home. || Un farol recorre un campo al borde de las casas, y en todas juran que no falta nadie.
d rural !desert !underground || Wild boar come down among the vegetable plots and do not care to be driven off. || Los jabalíes bajan a las huertas y no se dejan espantar.
h village|post || A family sits up with a sick cow and welcomes any company and any advice. || Una familia vela a una vaca enferma y agradece cualquier compañía y cualquier consejo.
h farm || Reapers who missed the light are still bringing in sheaves and offer supper for an hour's work. || Unos segadores aún acarrean gavillas a oscuras y ofrecen la cena por una hora de trabajo.
t herd || Somebody has opened the pens, and sheep are everywhere in the dark. Who, and why? || Alguien ha abierto los rediles y hay ovejas por todas partes a oscuras. ¿Quién y para qué?
o mine || Tapping comes from under the paving, in the rhythm the miners use to call for help. || Bajo el empedrado suenan golpes con el ritmo que usan los mineros para pedir auxilio.
h mine || The night shift comes off singing and insists on buying a round. || El turno de noche sale cantando y se empeña en pagar una ronda.
t craft || A workshop shows light at a forbidden hour, and its master begs that nobody mention it. || Un taller tiene luz a deshora y el maestro suplica que nadie lo comente.
h fish water || Boats put out with lamps, and one crew is a hand short. || Las barcas salen con faroles y a una tripulación le falta un remero.
t trade || Goods move by night past the place where tolls are paid, and a porter asks the characters to look elsewhere. || Unos fardos esquivan de noche el puesto del peaje y un porteador pide a los personajes que miren a otro lado.
h post || Late arrivals hammer at a full inn and offer to share their food for a corner of anyone's floor. || Unos viajeros rezagados aporrean una posada llena y comparten su cena a cambio de un rincón.
t post || A guest is slipping out of a stable with a horse that may not be his. || Un huésped saca a hurtadillas de la cuadra un caballo que quizá no sea suyo.
h fort || Sentries change guard and swap the password loudly enough for the whole street. || Los centinelas se relevan y se dicen el santo y seña tan alto que lo oye toda la calle.
t fort || A soldier absent without leave asks to walk back among the characters as one of their party. || Un soldado ausente sin permiso quiere volver escondido entre los personajes.
d fort || The alarm bell rings, and an officer arms whoever stands nearest before saying why. || Suena la campana de alarma y un oficial arma a quien tiene más cerca antes de explicar por qué.
o fort|walls || A rope hangs from the wall, still swaying. || Una soga cuelga de la muralla y todavía se mece.
t walls|fort || The gates are barred, and a voice outside swears it is a neighbour caught late. || Las puertas están atrancadas y una voz desde fuera jura ser un vecino que llega tarde.
h urban || Lamplighters quarrel over whose street this is, leaving both sides dark. || Dos faroleros riñen sobre a quién toca la calle y la dejan a oscuras por los dos lados.
t urban || A sedan of curtains stops, and a voice inside offers money to have someone followed. || Una silla de manos se detiene y una voz tras las cortinas ofrece dinero por seguir a alguien.
o urban || Posters go up by night, and by the time the paste dries someone is tearing them down. || De noche pegan carteles y antes de que seque el engrudo alguien los está arrancando.
h rich || A late feast sends out leftovers by the basket to whoever waits at the kitchen door. || Un banquete tardío saca las sobras en cestas a quien aguarde en la puerta de la cocina.
h poor || People who share beds by turns sit on steps waiting for theirs and trade stories. || Quienes comparten cama por turnos esperan el suyo en los escalones y se cuentan historias.
t poor || A family is carrying everything it owns away before rent day and asks for a hand and silence. || Una familia se lleva todo antes de que venza el alquiler y pide ayuda y silencio.
d - || A house fire takes hold while the street sleeps, and only the characters have seen it. || Prende una casa mientras la calle duerme y solo los personajes lo han visto.
d - || A sleepwalker steps calmly toward an open well. || Un sonámbulo camina tan tranquilo hacia un pozo abierto.
d - || Something large has knocked over the refuse and is still there in the dark. || Algo grande ha volcado las basuras y sigue ahí, en la oscuridad.
d - || A jealous man with a blade has mistaken one of the characters for a rival. || Un celoso con un cuchillo ha tomado a un personaje por su rival.
d - || A cellar door gives way underfoot, and something below is awake. || Cede la trampilla de un sótano bajo sus pies, y abajo hay algo despierto.
o - || Someone knocks at doors, asks for a person who never lived there and writes something down. || Alguien llama a las puertas, pregunta por quien nunca vivió allí y apunta algo.
o - || A child in day clothes sits on a step and says she is waiting for the other one. || Una niña vestida de calle espera en un escalón y dice que aguarda a la otra.
o - || The same tune is whistled from one end of the street and answered from the other. || Alguien silba una tonada en un extremo de la calle y le contestan desde el otro.
o - || A man digs under a doorstep and offers a third of whatever he finds for a lookout. || Un hombre cava bajo un umbral y ofrece un tercio de lo que salga a quien vigile.
o - || Wet footprints lead up to a door and none lead away, though nobody answers. || Unas huellas mojadas llegan hasta una puerta, ninguna se va y nadie contesta.
o !underground || The moon shows a figure on a ridge tile, sitting quite still with a bundle. || La luna descubre una figura sentada en un caballete de tejado, muy quieta, con un hato.
o - || A well-dressed stranger asks the date, then the year, and seems upset by the answer. || Un desconocido bien vestido pregunta el día, luego el año, y la respuesta lo altera.
h hot !underground || The heat keeps people out late, with mattresses in the street and gossip from bed to bed. || El calor retiene a la gente fuera: colchones en la calle y chismes de cama a cama.
d desert !underground || A sand-coloured scorpion rides out on someone's shoe into a crowded doorway. || Un escorpión del color de la arena entra en un portal concurrido subido a un zapato.
t desert !underground || The night wind drives grit so thick that a stranger begs to be let into whatever door the characters have. || El viento nocturno arrastra tanta arena que un desconocido suplica entrar por la puerta que tengan los personajes.
h snowy !desert !underground || A brazier at a corner gathers all who cannot sleep for the cold, with room for a few more. || Un brasero en una esquina reúne a quienes no duermen de frío, y aún caben algunos.
d snowy !desert !underground || A man asleep in a drift will not wake, and the nearest door is not keen to open. || Un hombre dormido en la nieve no despierta, y la puerta más cercana no quiere abrirse.
t swamp !underground || The mist is so thick that two households have each brought home the other's donkey. || La niebla es tan espesa que dos casas se han llevado cada una el burro de la otra.
h forest !underground || Charcoal men come in late with black faces and frighten a child, who needs convincing. || Unos carboneros llegan tarde con la cara negra y asustan a una niña a la que hay que convencer.
t coast|port || Sailors on their last night ashore want company, and will not hear of going to bed. || Unos marineros en su última noche en tierra quieren compañía y no aceptan irse a dormir.
o water || A light out on the water blinks three times, and someone ashore answers. || Una luz sobre el agua parpadea tres veces y alguien contesta desde la orilla.
d river || The water is rising against the lower doors, and the people there are still asleep. || El agua sube contra las puertas bajas y sus habitantes siguen dormidos.
h underground || With no dawn to go by, a crier sells the hour and admits his candle clock is broken. || Sin amanecer que valga, un pregonero vende la hora y confiesa que su vela marcada se ha roto.
o underground || Along a closed gallery a fresh lamp burns where the air is said to be foul. || En una galería cegada arde un candil recién puesto donde dicen que el aire está viciado.
d underground || The lamps gutter one after another down the passage, coming this way. || Los candiles del pasadizo se apagan uno tras otro, cada vez más cerca.
h d:noble || {In_d}, musicians leaving a ball unpaid play loudly under the host's window and invite support. || {In_d}, unos músicos sin cobrar tocan a todo volumen bajo la ventana del anfitrión y piden apoyo.
t d:noble || {In_d}, an heir who has climbed the garden wall wants an escort past his own family's servants. || {In_d}, un heredero que ha saltado la tapia quiere escolta para burlar a los criados de su propia casa.
o d:noble || {In_d}, every window of one great house is lit and no sound comes from it. || {In_d}, una casa grande tiene todas las ventanas encendidas y no sale de ella ni un ruido.
t d:merchant || {In_d}, a watch dog is silent, a warehouse door is ajar and the owner's clerk says not to worry. || {In_d}, el perro no ladra, un almacén está entornado y el empleado dice que no hay de qué preocuparse.
h d:merchant || {In_d}, a trader who cannot sleep pays for someone to check her sums aloud. || {In_d}, una mercader desvelada paga a quien le repase las cuentas en voz alta.
o d:craftsman || {In_d}, a hammer rings in a workshop whose owner stands outside in the street. || {In_d}, suena un martillo en un taller cuyo dueño está fuera, en la calle.
h d:craftsman || {In_d}, journeymen celebrate a finished masterpiece and want it admired at once. || {In_d}, unos oficiales celebran una obra maestra terminada y exigen que la admiren ya.
h d:residential || {In_d}, neighbours sit up on the stairs with a crying baby and take it in turns. || {In_d}, los vecinos velan por turnos en la escalera a un crío que no deja de llorar.
t d:residential || {In_d}, a husband finds himself barred out and half the street has an opinion. || {In_d}, un marido se ha quedado fuera porque le han atrancado la puerta, y media calle opina.
t d:mixed || {In_d}, a night stall and a sleeping lodger come to blows over the noise. || {In_d}, un puesto nocturno y un huésped que quiere dormir llegan a las manos por el ruido.
d d:industrial || {In_d}, a banked furnace has caught the shed around it. || {In_d}, un horno mal apagado ha prendido el cobertizo.
t d:industrial || {In_d}, men with a handcart are stripping lead from a roof and offer a share. || {In_d}, unos hombres con carretilla arrancan el plomo de un tejado y ofrecen parte.
o d:temple || {In_d}, chanting rises from under a chapel floor at an hour with no office. || {In_d}, suben cánticos de debajo de una capilla a una hora sin oficio.
h d:temple || {In_d}, a sister ladles broth to the sleepless and asks for help with the pot. || {In_d}, una hermana reparte caldo a los desvelados y pide ayuda con el caldero.
t d:administrative || {In_d}, a clerk sneaks out with rolls under his cloak and drops one. || {In_d}, un escribano sale a escondidas con rollos bajo la capa y se le cae uno.
h d:harbor || {In_d}, the late unloading runs on by torchlight and pays double until dawn. || {In_d}, la descarga sigue a la luz de las antorchas y paga doble hasta el alba.
d d:harbor water || {In_d}, crimps with a sack and a cudgel are making up a crew the quick way. || {In_d}, unos enganchadores con saco y porra completan una tripulación por las bravas.
t d:military || {In_d}, soldiers turned out of a wine shop look for someone else to blame. || {In_d}, unos soldados echados de una bodega buscan a quien echar la culpa.
d d:poor lawless || {In_d}, the only lamp is put out just as the characters pass. || {In_d}, apagan la única luz justo cuando pasan los personajes.
h d:poor || {In_d}, a storyteller works a cold yard for crusts and stops at the best part. || {In_d}, una cuentacuentos entretiene un patio frío por mendrugos y se calla en lo mejor.
o d:poor || {In_d}, someone has left bread on every step, and the hungry are afraid to touch it. || {In_d}, alguien ha dejado pan en cada escalón y los hambrientos no se atreven a tocarlo.
t d:rich || {In_d}, private guards hired for one door decide that the whole street is theirs. || {In_d}, unos guardias pagados para una puerta deciden que la calle entera es suya.
h - || A cooper hooping a barrel late asks someone to hold it steady for the last blows. || Un tonelero que remata un barril a deshora pide que se lo sujeten para los últimos golpes.
h - || A woman waiting up for her son describes him to every passer-by. || Una mujer que espera despierta a su hijo se lo describe a todo el que pasa.
h - || Two sisters cannot agree which of them locked the house, and neither has a key. || Dos hermanas no se ponen de acuerdo en quién cerró la casa, y ninguna tiene llave.
h - || An old man with a jar of glowing coals asks to borrow kindling to save his fire. || Un anciano con un puchero de brasas pide algo de leña menuda para que no se le apague.
h - || Someone has left a ladder against a lit window, and a voice inside asks for it to be moved, quietly. || Hay una escalera apoyada en una ventana con luz, y desde dentro piden que la quiten sin ruido.
o - || A goat wearing somebody's hat walks the empty street with great purpose. || Una cabra con el sombrero de alguien recorre la calle vacía con mucha decisión.
o - || A row of shoes stands neatly outside a house where one person lives. || Hay una fila de zapatos bien puestos a la puerta de una casa donde vive una sola persona.
o - || A voice from a drain asks politely what street this is. || Una voz desde un sumidero pregunta con educación qué calle es esta.
o - || Someone is sweeping the street with great care and will not stop at any greeting. || Alguien barre la calle con todo cuidado y no se detiene ante ningún saludo.
t - || A messenger hands a character a note, says the reply is wanted by dawn and runs. || Un recadero entrega una nota a un personaje, dice que quieren respuesta antes del alba y echa a correr.
t - || A creditor with two large friends mistakes the door and begins to break it. || Un acreedor con dos amigos corpulentos se equivoca de puerta y empieza a echarla abajo.
t - || A quarrel through a wall stops very suddenly with a thud. || Una discusión al otro lado de la pared se corta de golpe con un ruido sordo.
t - || A man with a covered basket offers to pay well if the characters take it across town unopened. || Un hombre con una cesta tapada ofrece buena paga por llevarla al otro extremo sin abrirla.
d - || A lamp is knocked over in a straw store and the flames find the roof. || Un candil volcado en un pajar prende la paja y las llamas buscan el techo.
d - || A loose bull has found its way in and stands breathing at the end of the street. || Un toro suelto se ha colado y resopla al final de la calle.
h !desert !underground || An old couple on a bench say it will rain before morning and bet a sausage on it. || Un matrimonio anciano sentado en un banco dice que lloverá antes del amanecer y se juega un chorizo.
o !underground || Smoke rises from the chimney of a house that has been boarded up for a year. || Sale humo de la chimenea de una casa que lleva un año tapiada.
h worship || Bell ringers practising softly ask whether the low bell can be heard from here. || Unos campaneros que ensayan en sordina preguntan si desde aquí se oye la campana grave.
t lawless || A limping beggar straightens up once the street is empty and makes for the characters. || Un mendigo cojo endereza la espalda al quedar la calle vacía y va derecho a los personajes.
h quiet || A householder leaves soup on the sill for whoever is out late and calls them to it. || Una vecina deja sopa en el alféizar para quien ande fuera a esas horas y lo llama para que se acerque.
h d:mixed || {In_d}, the cobbler, the cook and the lodger above share one brazier and make room. || {In_d}, el zapatero, la cocinera y el huésped de arriba comparten brasero y hacen sitio.
o d:administrative || {In_d}, one window of the record house is lit on the night of rest. || {In_d}, hay luz en una ventana del archivo en la noche de descanso.
h d:military || {In_d}, a homesick sentry asks a stranger to read him a letter by his lamp. || {In_d}, un centinela con morriña pide a un forastero que le lea una carta a la luz de su farol.
"""
