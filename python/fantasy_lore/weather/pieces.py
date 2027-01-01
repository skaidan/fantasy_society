"""The pieces of the weather through the year: original text in English and Spanish.

Every row is ``seasons conditions || English || Spanish``. ``seasons`` is a comma list of
``spring``, ``summer``, ``autumn`` and ``winter`` (the temperate year) or ``rains`` and ``drys``
(the two halves of a tropical year). The conditions are those of ``weather.tags_of``: a token must
hold (``a|b``: one of them), ``!a`` must not and ``-`` means none. The hazards, the omens and the
adventure uses add their own first field (see ``weather``). ``{town}``, ``{de_town}`` and
``{a_town}`` are the town's name.
"""

from __future__ import annotations

# What the sky does.
SKY = """
spring frozen || The sun comes back slowly and hangs low over {town}, bright and without much warmth. || El sol vuelve despacio y se queda bajo sobre {town}, brillante y sin apenas calor.
spring frozen || Nights still bite hard, though the days grow long enough to work by. || Las noches todavía muerden, aunque los días ya alargan lo bastante para trabajar.
spring frozen || White squalls blow through without warning and are gone before the kettle boils. || Pasan chubascos blancos sin avisar y se van antes de que hierva la olla.
spring frozen|cold || A thin, glaring light fills the mornings, and the wind still smells of winter. || Una luz fina y cegadora llena las mañanas, y el viento aún huele a invierno.
spring cold !dry || Showers of sleet and rain take turns, sometimes both before noon. || Se turnan el aguanieve y la lluvia, a veces las dos antes del mediodía.
spring cold !desert || The clouds break in the afternoons and the first mild wind arrives from the south. || Las nubes se abren por las tardes y llega del sur el primer viento templado.
spring cold || Bright mornings turn to grey, raw evenings with little notice. || Las mañanas claras se tuercen sin aviso en tardes grises y crudas.
spring cold || The frost holds on in the shaded corners long after the sunny side has dried. || La escarcha aguanta en los rincones de sombra mucho después de secarse la solana.
spring mild !desert !dry || Quick showers cross the sky one after another, with clear spells between them. || Chubascos rápidos cruzan el cielo uno tras otro, con claros entre medias.
spring mild || The mornings are cool and soft, and by noon a coat is too much. || Las mañanas son frescas y suaves, y a mediodía ya sobra el abrigo.
spring mild !desert || Warm days are broken by sudden cold snaps that catch the careless. || Los días templados se rompen con vueltas de frío que pillan a los confiados.
spring mild || A restless wind changes its mind twice a day. || Un viento inquieto cambia de opinión dos veces al día.
spring mild !desert !dry || The air smells of wet earth, and rainbows are common enough to go unremarked. || El aire huele a tierra mojada, y los arcoíris son tan corrientes que nadie los comenta.
spring hot || The heat arrives early and the mornings are already warm at first light. || El calor llega pronto y las mañanas ya son tibias al amanecer.
spring hot || A dry wind rises each afternoon and lays a film of grit over everything. || Cada tarde se levanta un viento seco que deja una capa de arenilla sobre todo.
spring hot || The sky is a hard blue, with only a rare high cloud to look at. || El cielo es de un azul duro, y apenas alguna nube alta que mirar.
spring hot || Warm nights settle in and shutters are left open until dawn. || Se instalan las noches cálidas y los postigos quedan abiertos hasta el alba.
summer frozen || The brief warm weeks have almost no night, and the sun only dips to the ground and rises again. || Las pocas semanas templadas casi no tienen noche: el sol apenas roza el suelo y vuelve a subir.
summer frozen || Cool, clear days alternate with low grey cloud that sits on the land for a week. || Días frescos y despejados se alternan con una nube baja y gris que se posa una semana entera.
summer frozen || Even at its kindest the wind keeps an edge, and nobody leaves the house without wool. || Hasta en su mejor cara el viento corta, y nadie sale de casa sin lana.
summer cold || The days are long and mild, with showers that come and go over an afternoon. || Los días son largos y suaves, con lluvias que van y vienen en una tarde.
summer cold || Clear spells last for days, and the nights stay cool enough for a blanket. || Los claros duran días, y las noches siguen pidiendo manta.
summer cold !desert || Short thunderstorms build up in the heat of the day and break before supper. || Tormentas cortas se forman con el calor del día y descargan antes de la cena.
summer cold || The air is sharp and clean, and far hills look close enough to touch. || El aire es limpio y afilado, y los montes lejanos parecen al alcance de la mano.
summer mild || Long, warm days run one into another, with the evenings the best part. || Los días largos y cálidos se encadenan, y lo mejor llega al atardecer.
summer mild !desert !dry || Heavy clouds pile up in the afternoons and now and then burst all at once. || Por las tardes se amontonan nubes pesadas que de vez en cuando revientan de golpe.
summer mild || The sun is strong by late morning, and the shade is where people talk. || A media mañana el sol ya aprieta, y la gente conversa a la sombra.
summer mild || Mild winds keep the heat bearable, except for a few still, sticky days. || Los vientos suaves hacen llevadero el calor, salvo unos pocos días quietos y pegajosos.
summer hot || The sun presses down from early morning and the stones give back the heat all night. || El sol aplasta desde temprano y las piedras devuelven el calor toda la noche.
summer hot || The sky turns white with glare and no cloud shows for weeks on end. || El cielo se vuelve blanco de tanto brillo y no asoma una nube en semanas.
summer hot || Midday is so hot that metal left outside cannot be touched. || El mediodía quema tanto que no se puede tocar el hierro que se ha quedado fuera.
summer hot || A furnace wind blows in off the open land and dries the washing in minutes. || Un viento de horno llega desde campo abierto y seca la colada en minutos.
autumn frozen || The sun gives up early, and the first hard snow comes before anyone is quite ready. || El sol se rinde pronto, y la primera nevada seria llega antes de que nadie esté del todo preparado.
autumn frozen || Iron-grey skies settle in, and the days shorten by the width of a hand each week. || Se instalan cielos de color hierro, y cada semana los días encogen un palmo.
autumn frozen || The wind turns north and stays there, and the water barrels crust over by night. || El viento rola al norte y ahí se queda, y los barriles de agua amanecen con costra.
autumn cold || Fog lies in the low places each morning and lifts late, if at all. || La niebla se tumba cada mañana en las hondonadas y tarda en levantar, si levanta.
autumn cold !dry || Cold rain settles over {town} for days together, thin and stubborn. || La lluvia fría se instala sobre {town} durante días, fina y tozuda.
autumn cold || The first frosts come early, and clear nights are the coldest of all. || Las primeras heladas llegan pronto, y las noches despejadas son las más frías.
autumn cold || Gusts strip the branches and send the smoke from every chimney sideways. || Las rachas desnudan las ramas y tumban el humo de todas las chimeneas.
autumn mild !desert !dry || Soft grey days give way to spells of steady rain. || Los días grises y suaves dan paso a rachas de lluvia constante.
autumn mild || Golden afternoons linger, and the evenings ask for a fire again. || Las tardes doradas se alargan, y las noches vuelven a pedir lumbre.
autumn mild !desert || Morning mist hangs over the low ground until the sun burns it off. || La bruma de la mañana cubre las partes bajas hasta que el sol la quema.
autumn mild || The winds grow bolder and the weather turns twice in a day. || Los vientos se envalentonan y el tiempo cambia dos veces en un día.
autumn hot || The worst of the heat breaks at last, and the nights become pleasant again. || Por fin afloja lo peor del calor, y las noches vuelven a ser agradables.
autumn hot || The days stay warm and still, with a haze along the horizon. || Los días siguen cálidos y quietos, con una calima pegada al horizonte.
autumn hot !dry || The first clouds in months gather and tease the town for days before giving anything. || Las primeras nubes en meses se juntan y tientan al pueblo varios días antes de soltar algo.
autumn hot || Evenings turn gentle, and people sleep indoors again without a fight. || Las tardes se suavizan y se vuelve a dormir bajo techo sin pelearse con el calor.
winter frozen || The sun is gone or nearly so, and lamps burn at midday. || El sol se ha ido o casi, y a mediodía arden los candiles.
winter frozen || The cold is so deep that breath freezes on a scarf within a few steps. || El frío es tan hondo que a los pocos pasos el aliento se hiela en la bufanda.
winter frozen || Blowing snow fills the air on windy days until the far end of a street disappears. || En los días de viento la nieve arrastrada llena el aire y borra el final de la calle.
winter frozen || Still, clear nights bring the hardest frost, with the stars very sharp overhead. || Las noches quietas y despejadas traen la peor helada, con las estrellas muy nítidas.
winter cold || Snow falls in long quiet spells and then thaws to slush and freezes again. || La nieve cae en largas rachas silenciosas, se vuelve barrizal y vuelve a helar.
winter cold || Grey cloud sits low for weeks, and daylight is short and dim. || La nube gris se queda baja durante semanas, y la luz del día es corta y apagada.
winter cold || Hard frosts whiten the roofs most mornings. || Casi todas las mañanas una helada fuerte blanquea los tejados.
winter cold || A biting wind finds every gap in doors and coats alike. || Un viento cortante encuentra todas las rendijas, en las puertas y en los abrigos.
winter mild !desert !dry || Dull, damp days follow one another, with more drizzle than anything worse. || Se suceden días apagados y húmedos, con más llovizna que otra cosa.
winter mild || The frost comes on clear nights and is gone by the middle of the morning. || La escarcha cae en las noches despejadas y a media mañana ya no queda.
winter mild !desert !dry || Blustery spells bring rain sideways, then leave a pale and quiet sky. || Las rachas traen la lluvia de costado y dejan después un cielo pálido y en calma.
winter mild || The sun stays low and gives a short, welcome warmth at noon. || El sol anda bajo y regala al mediodía un calor corto que se agradece.
winter hot || The days are bright and kind, the best of the year for walking anywhere. || Los días son claros y amables, los mejores del año para caminar a donde sea.
winter hot || Nights turn sharp enough for a cloak, though noon is still warm. || Las noches refrescan hasta pedir capa, aunque el mediodía sigue tibio.
winter hot || A cool wind from far off brings relief and, with it, a great deal of dust. || Un viento fresco venido de lejos trae alivio y, con él, mucho polvo.
winter hot || Now and then a cloud wanders past and everyone looks up. || De vez en cuando pasa una nube y todo el mundo levanta la cabeza.
spring coast !hot || Gales off the sea alternate with mornings of flat, shining water. || Los temporales del mar se alternan con mañanas de agua lisa y brillante.
summer coast || A sea breeze springs up before noon and saves the afternoons. || Antes del mediodía se levanta la brisa del mar y salva las tardes.
autumn coast || Big tides and hard winds off the sea set the boats tugging at their ropes. || Las mareas vivas y el viento de mar hacen que las barcas tiren de las amarras.
winter coast || Salt spray flies over the front and crusts every window facing the water. || El agua salada salta por encima del frente y encostra las ventanas que dan al mar.
winter,autumn mountain !hot || Cloud swallows the heights and the weather on the slopes is nothing like that below. || La nube se traga las cumbres, y arriba hace un tiempo que no se parece en nada al de abajo.
summer mountain !hot || The peaks keep their own weather: sun in the town, thunder among the rocks. || Las cumbres tienen su propio tiempo: sol en el pueblo y truenos entre las peñas.
spring mountain !hot || Warm winds pour down the slopes and the high snow begins to give. || Vientos templados bajan por las laderas y la nieve de arriba empieza a ceder.
spring,summer forest wet || Steam rises off the trees after each downpour and hides the tops. || Después de cada aguacero los árboles echan vapor y las copas desaparecen.
summer desert || Whirls of dust walk across the flats in the worst of the afternoon. || En lo peor de la tarde caminan remolinos de polvo por los llanos.
winter desert || The cold of the night surprises every stranger, and the stones ring with it. || El frío de la noche sorprende a cualquier forastero y las piedras crujen.
spring,autumn swamp !hot || Thick mists rise off the marsh and may not clear for days. || Del pantano suben nieblas espesas que pueden tardar días en irse.
summer,autumn grass !hot || The wind has nothing to stop it and the sky is all there is to watch. || El viento no encuentra nada que lo frene y no hay más que cielo que mirar.
rains || The clouds build through the morning and burst every afternoon with a roar on the roofs. || Las nubes crecen por la mañana y revientan cada tarde con estruendo sobre los tejados.
rains || The air is heavy and warm, and nothing left out ever quite dries. || El aire es pesado y caliente, y nada de lo que queda fuera llega a secarse.
rains || Rain falls in sheets for days, with thunder rolling somewhere all night. || Llueve a mantas durante días, con truenos rodando en algún sitio toda la noche.
rains || Between the downpours the sun comes out fierce and the ground steams. || Entre chaparrones sale un sol feroz y el suelo humea.
rains coast || Squalls come in from the sea in grey walls that blot out the harbour. || Del mar llegan turbonadas como paredes grises que borran la orilla.
rains forest || The canopy drips for hours after the sky has cleared. || La arboleda sigue goteando horas después de que escampe.
drys || Day after day the sky is clear, and the sun bakes the ground hard. || Día tras día el cielo está raso y el sol cuece la tierra hasta endurecerla.
drys || The mornings are hazy with smoke and dust, and the sunsets turn red. || Las mañanas amanecen turbias de humo y polvo, y los ocasos salen rojos.
drys || A steady warm wind blows from one quarter for weeks. || Un viento cálido y constante sopla semanas enteras del mismo lado.
drys || The nights cool just enough to sleep, and dew is the only water from above. || Las noches refrescan lo justo para dormir, y el rocío es la única agua del cielo.
"""

# What the land does.
LAND = """
spring frozen || The ground stays hard a hand below the surface and only the top turns to mire. || La tierra sigue dura a un palmo de la superficie y solo la capa de arriba se vuelve cieno.
spring frozen || Birds come back in great noisy flocks and the ice starts to groan. || Las aves regresan en bandadas ruidosas y el hielo empieza a quejarse.
spring frozen|cold !desert !dry || Meltwater runs in every rut and the paths are soft and brown. || El agua del deshielo corre por cada surco y los senderos quedan blandos y pardos.
spring cold !desert !tundra || Buds swell late and the first green shows on the sunny slopes. || Las yemas tardan en hincharse y el primer verde asoma en la solana.
spring cold !desert !dry || Streams run loud and high, carrying sticks and last year's leaves. || Los arroyos bajan ruidosos y crecidos, arrastrando ramas y hojas del año pasado.
spring cold || Animals come out thin and hungry and roam nearer the houses than usual. || Los animales salen flacos y hambrientos y se acercan a las casas más de lo normal.
spring mild !desert || The hedges and verges turn green almost overnight. || Setos y cunetas verdean casi de un día para otro.
spring mild !desert || The ground is soft and dark, ready for seed and hard on cart wheels. || La tierra está blanda y oscura, buena para la siembra y mala para las ruedas.
spring mild !desert || Blossom comes out in a rush and the bees are busy from dawn. || La flor sale de golpe y las abejas trabajan desde el alba.
spring mild || Young animals are born everywhere and the nights are full of their noise. || Nacen crías por todas partes y las noches se llenan de su ruido.
spring hot || What green the season brought is already turning pale. || El verde que trajo la estación ya empieza a palidecer.
spring hot || Snakes and lizards come out to bask on the warm stones. || Culebras y lagartijas salen a tomar el sol en las piedras calientes.
spring hot desert || For a few days the sands carry small bright flowers where nothing seemed to live. || Durante unos días la arena se llena de florecillas donde no parecía vivir nada.
spring hot !desert || The grasses stand tall for a short while and seed fast. || La hierba se alza un tiempo breve y grana deprisa.
summer frozen || The bare ground turns to bog and hums with biting flies. || El suelo descubierto se vuelve turbera y zumba de moscas que pican.
summer frozen || Moss and small flowers cover the open land in a rush of colour. || Musgo y florecillas cubren el campo abierto en un estallido de color.
summer frozen|cold || The high tracks are at last clear and everything that has to move, moves now. || Los pasos altos quedan por fin despejados y todo lo que tiene que moverse se mueve ahora.
summer cold !desert || The meadows grow thick and the hay is cut as fast as hands can manage. || Los prados se espesan y el heno se siega tan deprisa como dan las manos.
summer cold !desert !tundra || Berries ripen in the woods and along every wall. || Las bayas maduran en el monte y junto a cada tapia.
summer mild !desert !tundra || The crops stand high and the lanes are narrow between them. || Las mieses están altas y los caminos se estrechan entre ellas.
summer mild !desert || Wells drop a little and the ground cracks where the cattle tread. || Los pozos bajan algo y la tierra se agrieta donde pisa el ganado.
summer mild !desert || Insects drone over every puddle and the evenings are loud with frogs. || Los insectos zumban sobre cada charco y las tardes se llenan de ranas.
spring mild desert || Thorn bushes put out a little green wherever the last rain collected. || Los espinos sacan algo de verde donde se juntó la última lluvia.
summer mild desert || The ground radiates warmth long after dusk and the shadows are sharp. || El suelo devuelve calor mucho después del ocaso y las sombras son nítidas.
autumn mild desert || Seed husks and dry stems skitter across the open ground. || Cáscaras de semillas y tallos secos corretean por el campo abierto.
spring,autumn mild|cold desert || The sands are firm after the cool nights and easy to cross early in the day. || La arena amanece firme tras las noches frescas y se cruza bien a primera hora.
winter mild desert || The dry beds of old streams hold the night cold well into the morning. || Los cauces secos guardan el frío de la noche hasta bien entrada la mañana.
summer mild|cold desert || The few springs draw every creature for a day's walk around. || Los pocos manantiales atraen a todo bicho en una jornada a la redonda.
summer mild|cold desert || Dry thorn and loose stones are all there is between one water and the next. || Entre un agua y la siguiente no hay más que espino seco y piedra suelta.
summer hot || Streams shrink to stones and the dust lies ankle deep on the tracks. || Los arroyos se quedan en piedras y el polvo de las sendas llega al tobillo.
summer hot || Beasts crowd into any patch of shade and refuse to be moved before evening. || Las bestias se apiñan en cualquier sombra y no hay quien las mueva antes de la tarde.
summer hot || The grass is straw and a dropped spark would travel fast. || La hierba es paja y una chispa caída correría deprisa.
autumn frozen || The bogs freeze solid and open up routes that were closed all summer. || Las turberas se hielan y abren rutas que estuvieron cerradas todo el verano.
autumn frozen || The animals put on their winter coats and the great herds drift away. || Los animales visten su pelaje de invierno y las grandes manadas se alejan.
autumn frozen|cold || Ice skins the puddles by morning and the ground begins to ring underfoot. || Por la mañana los charcos tienen una piel de hielo y el suelo ya suena al pisar.
autumn cold !desert !tundra || Leaves turn and fall thick, and the woods smell of fungus. || Las hojas cambian y caen en abundancia, y el monte huele a setas.
autumn cold !desert !dry || The tracks turn to deep mud where the carts pass. || Por donde pasan los carros las sendas se vuelven barro hondo.
autumn mild !desert !tundra || Orchards and fields give up the last of the year and stubble takes their place. || Huertos y campos entregan lo último del año y el rastrojo ocupa su sitio.
autumn mild !desert || Mushrooms push up in every shady hollow. || Brotan setas en cada hondonada umbrosa.
autumn mild || Flocks of birds gather on the roofs and leave all together. || Las bandadas se juntan en los tejados y se marchan a la vez.
autumn hot || Dates, gourds or whatever the land bears come ripe all at once. || Dátiles, calabazas o lo que dé la tierra maduran todos a la vez.
autumn hot || The thirsty ground drinks whatever falls and gives nothing back for days. || La tierra sedienta se bebe lo que caiga y tarda días en devolver algo.
autumn hot !desert || The trees drop their leaves from thirst more than from cold. || Los árboles sueltan la hoja más por sed que por frío.
winter frozen || Lakes and streams are stone hard, and sledges go where boats once did. || Lagos y arroyos están duros como piedra, y los trineos van por donde antes iban las barcas.
winter frozen || Nothing grows and tracks of foxes are the only news on the white land. || Nada crece, y las huellas de zorro son la única novedad sobre la blancura.
winter frozen|cold !desert || Drifts pile against the north walls and bury the lower shutters. || La ventisca amontona nieve contra las paredes del norte y entierra los postigos bajos.
winter cold !desert || The fields lie bare and hard, and crows own them. || Los campos quedan pelados y duros, y son de los cuervos.
winter cold || Wild beasts come down looking for food and leave their prints by the middens. || Las fieras bajan a buscar comida y dejan sus huellas junto a los estercoleros.
winter mild !desert !dry || The low ground is waterlogged and the ditches run full. || Las tierras bajas se encharcan y las acequias van llenas.
winter mild !desert || Bare branches open views that the leaves hid all year. || Las ramas desnudas abren vistas que las hojas tapaban todo el año.
winter mild || The land rests, and the only green is what grows on old walls. || La tierra descansa, y el único verde es el de las tapias viejas.
winter hot || The grazing recovers a little and the flocks spread out again. || Los pastos se rehacen algo y los rebaños vuelven a desperdigarse.
winter hot || Caravans and herds take to the open ground while it can be crossed by day. || Recuas y rebaños salen a campo abierto mientras se puede cruzar de día.
winter hot !desert || Dry leaves rattle and the water holes are the busiest places for miles. || Las hojas secas crujen y las charcas son el sitio más concurrido en leguas.
winter desert !frozen || Nothing stirs on the flats but the wind and the things that hunt by night. || En los llanos no se mueve más que el viento y lo que caza de noche.
spring,summer river !dry || The river runs broad and quick and changes the shape of its banks. || El río baja ancho y rápido y cambia el dibujo de las orillas.
summer,autumn river dry || The river shows mud banks that no living person remembers. || El río enseña bancos de barro que nadie recuerda haber visto.
winter river cold|frozen || The river skins over at the edges and thickens toward the middle. || El río se cierra por las orillas y el hielo avanza hacia el centro.
autumn,winter coast || Weed and wreckage pile up on the shore after every blow. || Tras cada temporal la orilla amanece llena de algas y restos.
spring,summer coast || Fish come close inshore and the gulls follow them in. || Los peces se acercan a la costa y las gaviotas van detrás.
spring,summer forest !hot || The woods close in with new leaf and paths vanish under bracken. || El bosque se cierra de hoja nueva y los senderos desaparecen bajo los helechos.
spring,autumn swamp !hot || The marsh swallows the old stakes that mark the safe way. || El pantano se traga las estacas que marcan el paso seguro.
summer,autumn grass dry !hot || The grass goes pale and rustles like paper. || La hierba palidece y cruje como papel.
rains || Every path is a stream and the low ground goes under water. || Cada sendero es un arroyo y las tierras bajas quedan anegadas.
rains || Things grow while you watch, and the clearings close again within weeks. || Todo crece a ojos vistas, y los claros vuelven a cerrarse en semanas.
rains || Frogs, mosquitoes and leeches take over every wet corner. || Ranas, mosquitos y sanguijuelas se adueñan de cada rincón mojado.
rains river || The river spills out of its bed and carries whole trees with it. || El río se sale de madre y arrastra árboles enteros.
drys || The water shrinks back into a few pools where everything comes to drink. || El agua se retira a unas pocas pozas donde todos van a beber.
drys || The ground cracks into plates and the tracks are as hard as brick. || La tierra se cuartea en placas y las sendas quedan duras como ladrillo.
drys !desert || Leaves droop and fall, and the undergrowth can be crossed at last. || Las hojas se mustian y caen, y por fin se puede cruzar la maleza.
"""

# What people do about it: work, clothes, food, roads and building.
DOING = """
spring frozen|cold || Households air the furs and bedding on poles while the sun allows. || Las casas orean pieles y ropa de cama en pértigas mientras el sol lo permite.
spring frozen|cold || The last of the salted stores is eaten up before it turns. || Se acaba lo que queda de las conservas en sal antes de que se estropee.
spring frozen|cold !desert !dry || Planks are laid over the worst of the mud so that people can cross the street. || Se tienden tablones sobre lo peor del barro para poder cruzar la calle.
spring frozen|cold || Roofs are checked for what the weight of winter broke. || Se revisan los tejados para ver qué rompió el peso del invierno.
spring frozen || Hunters go out early while the crust of the snow will still bear them. || Los cazadores salen temprano mientras la costra de nieve aún los sostiene.
spring cold !desert !dry || Ditches are cleared by hand so the meltwater has somewhere to go. || Las acequias se limpian a mano para que el deshielo tenga por dónde salir.
spring mild !desert !tundra || Sowing starts as soon as a clod crumbles in the hand. || La siembra empieza en cuanto un terrón se deshace en la mano.
spring mild || Winter cloaks are washed, patched and put away with sprigs against moth. || Se lavan y remiendan las capas de invierno y se guardan con hierbas contra la polilla.
spring mild !desert !dry || Carters wait a few days after heavy rain before trusting the roads. || Los carreteros esperan unos días tras las lluvias fuertes antes de fiarse de los caminos.
spring mild || Doors are left open to air the houses and the smoke of the winter. || Las puertas se quedan abiertas para ventilar el humo del invierno.
spring mild !desert !tundra || Children are sent to gather the first greens for the pot. || Se manda a los niños a recoger los primeros brotes para el puchero.
spring hot || Walls get a fresh coat of lime or clay to throw back the sun. || Las paredes reciben una mano de cal o barro para rechazar el sol.
spring hot || Cisterns and jars are scrubbed and filled to the brim while there is water. || Se friegan aljibes y tinajas y se llenan hasta arriba mientras hay agua.
spring hot || Loose pale cloth comes out and heads are covered before leaving the door. || Salen las telas claras y holgadas, y nadie cruza la puerta sin cubrirse la cabeza.
summer frozen|cold || Fuel for the next winter is cut and stacked while the days are long. || Se corta y apila la leña del invierno próximo mientras los días son largos.
summer frozen|cold || Fish and meat are hung to dry in every breeze. || El pescado y la carne se cuelgan a secar donde corra el aire.
summer frozen|cold || Building and repairs are crammed into these weeks, and hammering lasts until late. || Las obras y los arreglos se apretujan en estas semanas, y se martillea hasta tarde.
summer frozen || Smoky fires are kept by the doors to hold off the flies. || Junto a las puertas se mantienen fuegos humeantes para espantar las moscas.
summer mild !desert !tundra || Every hand that can be spared goes to the fields, and shops open late. || Toda mano libre va al campo, y las tiendas abren tarde.
summer mild || Water is fetched early and the heaviest work is done before noon. || El agua se acarrea temprano y lo más pesado se hace antes del mediodía.
summer mild || Meals move outdoors, and neighbours share a table in the evening air. || Las comidas salen a la calle y los vecinos comparten mesa al fresco.
summer mild || Fire buckets are filled and set by the doors. || Se llenan cubos contra incendios y se dejan junto a las puertas.
summer hot || Work stops in the middle of the day and starts again when the shadows lengthen. || El trabajo se para a mediodía y se reanuda cuando las sombras se alargan.
summer hot || People sleep on the roofs and wet the floors before going to bed. || La gente duerme en las azoteas y riega los suelos antes de acostarse.
summer hot || Cold food, sour drinks and plenty of salt keep people on their feet. || La comida fría, las bebidas agrias y mucha sal mantienen a la gente en pie.
summer hot || Journeys are made by night, with lanterns and someone who knows the stars. || Los viajes se hacen de noche, con faroles y alguien que conozca las estrellas.
summer hot || Awnings are strung from wall to wall over the busiest lanes. || Se tienden toldos de pared a pared sobre las calles más concurridas.
autumn frozen|cold || Cracks are stuffed with moss and clay before the real cold comes. || Las rendijas se tapan con musgo y barro antes de que llegue el frío de verdad.
autumn frozen|cold || Beasts that cannot be fed until spring are slaughtered and salted. || Las reses que no se podrán alimentar hasta la primavera se matan y se salan.
autumn frozen|cold || Stakes are set along the road so that it can still be followed under snow. || Se clavan estacas a lo largo del camino para poder seguirlo bajo la nieve.
autumn frozen || Sledges and snowshoes are brought down from the rafters and mended. || Se bajan de las vigas los trineos y las raquetas de nieve para repararlos.
autumn cold !desert !tundra || Roots go into straw and cellars, and apples are laid out so that none touch. || Las raíces van a la paja y a las bodegas, y las manzanas se colocan sin que se toquen.
autumn mild !desert !tundra || The harvest is carried in and the gleaners are let onto the stubble. || Se recoge la cosecha y se deja entrar a los espigadores en el rastrojo.
autumn mild || Firewood is stacked under every eave and counted twice. || La leña se apila bajo cada alero y se cuenta dos veces.
autumn mild !desert !dry || Thatch and tiles are made tight before the long wet spells. || Se aseguran paja y tejas antes de las largas rachas de lluvia.
autumn mild || Fruit is dried, brined or boiled down in every kitchen. || En cada cocina se seca, se encurte o se cuece la fruta.
autumn hot || Repairs put off all summer are begun now that hands can bear the tools. || Se emprenden los arreglos aplazados todo el verano, ahora que las herramientas no queman.
autumn hot || Drains and roofs are cleared in case the clouds keep their promise. || Se despejan desagües y tejados por si las nubes cumplen su promesa.
autumn hot || The markets stay open late into the pleasant evenings. || Los mercados siguen abiertos hasta bien entrada la tarde fresca.
winter frozen || Nobody walks out alone, and a lamp burns in a window for whoever is late. || Nadie sale solo, y en una ventana arde un candil para quien se retrasa.
winter frozen || Work moves indoors: nets, harness and tools are mended by the fire. || El trabajo se mete en casa: redes, arreos y herramientas se arreglan junto al fuego.
winter frozen || Fat is eaten with everything and nobody is ashamed of a second helping. || Se come grasa con todo y nadie se avergüenza de repetir.
winter frozen|cold || Neighbours take turns to clear the paths to the well. || Los vecinos se turnan para abrir paso hasta el pozo.
winter frozen|cold || Several households gather under one roof to save fuel. || Varias familias se juntan bajo un mismo techo para ahorrar leña.
winter cold || Thick soups stay on the hob all day for whoever comes in chilled. || Las sopas espesas pasan el día al fuego para quien entre aterido.
winter cold || Wool is worn in layers and boots are greased each night. || La lana se viste en capas y las botas se engrasan cada noche.
winter mild !desert || Hedging, ditching and timber cutting fill the quiet months. || Los meses tranquilos se van en podar setos, abrir zanjas y cortar madera.
winter mild || Spinning and mending bring people together in the evenings. || El hilado y los remiendos reúnen a la gente por las noches.
winter mild !dry || Carters carry chains and a spare plank for the soft stretches. || Los carreteros llevan cadenas y un tablón de repuesto para los tramos blandos.
winter hot || This is when long journeys are made and big stones are moved. || Es la época de los viajes largos y de mover las piedras grandes.
winter hot || Woollen cloaks come out at dusk and are put away again by mid-morning. || Las capas de lana salen al anochecer y vuelven al arcón a media mañana.
winter hot || Wells are dug deeper while the air is cool enough to swing a pick. || Los pozos se ahondan mientras el aire permite dar con el pico.
spring,autumn coast || Boats are hauled higher up the shore and lashed two by two. || Las barcas se suben más arriba en la orilla y se amarran de dos en dos.
summer coast || Boats stay out from before dawn to make the most of the calm. || Las barcas salen antes del alba para aprovechar la calma.
winter coast || Nets are tarred and sails patched while the sea is too rough to trust. || Se embrean redes y se remiendan velas mientras la mar no es de fiar.
spring,autumn river || The ferry rope is tested and a pole is marked to read the height of the water. || Se prueba la maroma del paso y se marca un poste para medir la altura del agua.
spring,autumn,winter mountain !hot || Flocks and herders move down or up the slopes by the old rule of dates. || Rebaños y pastores bajan o suben por las laderas según las viejas fechas.
summer mountain !hot || The high pastures fill with herds and with the huts of those who mind them. || Los pastos altos se llenan de rebaños y de las cabañas de quienes los cuidan.
spring,summer,autumn forest || Charcoal burners watch their mounds day and night and warn strangers off. || Los carboneros vigilan sus pilas día y noche y apartan a los forasteros.
spring,summer,autumn swamp || Smudge pots are lit at dusk and beds are hung with cloth against the bites. || Al anochecer se encienden sahumerios y las camas se cubren con telas contra las picaduras.
rains || Houses stand their stores on shelves and stilts, well above the floor. || Las provisiones se guardan en baldas y zancos, bien lejos del suelo.
rains || People go barefoot or in wooden soles and hang a dry shirt by the fire. || La gente anda descalza o con suelas de madera y tiene una camisa seca junto al fuego.
rains || Heavy carriage waits, and what has to travel goes by canoe or on someone's back. || Las cargas pesadas esperan, y lo que tiene que viajar va en canoa o a la espalda.
rains || Roofs of leaf and thatch are patched the same hour they start to drip. || Las cubiertas de hoja y paja se remiendan a la misma hora en que gotean.
rains || Bitter bark is boiled against the fevers that come with the water. || Se cuece corteza amarga contra las fiebres que trae el agua.
drys || This is the season for clearing, burning off and building. || Es la temporada de desbrozar, quemar rastrojos y construir.
drys || Water is shared out by a crier, jar by jar. || El agua se reparte a voz de pregonero, cántaro a cántaro.
drys || Traders bring their loads through now, while the fords are shallow. || Los mercaderes pasan ahora sus cargas, con los vados bajos.
drys || Grain is sunned on mats and turned with long rakes. || El grano se asolea en esteras y se voltea con rastrillos largos.
"""

# seasons kind conditions || English || Spanish. The text says what the hazard does to the town.
HAZARDS = """
winter snow cold|frozen || Snow closes the ways into {town} for days, and whatever was not stored has to be done without. || La nieve cierra durante días las entradas {de_town}, y lo que no se guardó no se tiene.
winter snow mountain !hot || The pass fills with snow and {town} is on its own until a crew digs it open. || El puerto se llena de nieve y {town} queda a su suerte hasta que una cuadrilla lo abre.
winter,spring snow frozen || A white storm blows for three days, and people go between houses holding a rope. || Una ventisca sopla tres días y la gente va de casa en casa agarrada a una cuerda.
winter frost cold|frozen || A killing frost splits water jars and well stones and takes the weakest beasts. || Una helada mortal raja cántaros y brocales y se lleva a las reses más débiles.
spring frost cold|mild !desert !tundra || A late frost blackens the blossom in one night, and the year's fruit with it. || Una helada tardía quema la flor en una noche, y con ella la fruta del año.
winter ice river freeze || The river freezes unevenly, and someone who trusts it goes through every year. || El río se hiela de forma desigual, y cada año se hunde alguien que se fía.
winter ice coast frozen || Pack ice grinds into the shore and locks the boats in until it breaks. || El hielo del mar empuja contra la orilla y deja las barcas presas hasta que se rompe.
winter fever cold|frozen || A coughing fever goes from hearth to hearth, and there are fewer hands for every task. || Una calentura con tos va de hogar en hogar, y faltan manos para todo.
spring flood river !desert snowy || The thaw sends the river over its banks and into cellars and low streets. || El deshielo desborda el río, que se mete en bodegas y calles bajas.
spring,autumn flood river wet || Days of rain lift the river until the crossings are lost and the low houses are emptied. || Días de lluvia hinchan el río hasta que se pierden los pasos y hay que vaciar las casas bajas.
spring,autumn flood !river wet !desert !coast || The ground can hold no more, and brown water stands in the lanes for a week. || La tierra no admite más y el agua parda se queda una semana en las calles.
spring,autumn mud !desert !hot !dry || The roads turn to a trough of mud that swallows wheels to the hub. || Los caminos se vuelven una artesa de barro que traga las ruedas hasta el cubo.
spring avalanche mountain snowy || Wet snow slides off the slopes and buries whatever was in its way, sheds and all. || La nieve húmeda resbala de las laderas y sepulta lo que pilla, cobertizos incluidos.
spring,autumn landslide mountain wet || A slope gives way after long rain and blocks the road with earth and boulders. || Tras mucha lluvia cede una ladera y corta el camino con tierra y peñascos.
autumn,winter storm coast || A great gale off the sea stoves in boats, strips roofs and throws the shore into the streets. || Un gran temporal de mar destroza barcas, arranca tejados y mete la playa en las calles.
spring,autumn fog coast|river|swamp !hot || A fog comes down that lasts for days, and carts, boats and travellers lose their way in it. || Baja una niebla que dura días, y en ella se pierden carros, barcas y caminantes.
autumn,winter fog !desert !hot !coast !river !swamp || Thick fog sits on the country until the bell has to be rung to bring people home. || Una niebla espesa se asienta en los contornos hasta que hay que tocar la campana para guiar a la gente.
summer,autumn storm !desert !hot || A thunderstorm with hail flattens the gardens and breaks tiles across the town. || Una tormenta con granizo aplasta los huertos y rompe tejas por todo el pueblo.
autumn,spring storm grass|plains !hot || A gale with nothing to stop it unroofs barns and topples carts on the road. || Un vendaval sin freno destecha graneros y vuelca carros en el camino.
autumn,winter storm forest !hot || The wind brings down old trees across the paths and now and then onto a roof. || El viento tumba árboles viejos sobre las sendas y de vez en cuando sobre algún tejado.
autumn,winter storm mountain !desert || A mountain gale screams down the valley and takes shutters and chimney pots with it. || Un vendaval de montaña baja aullando y se lleva postigos y chimeneas.
summer drought dry !wet || No rain comes, the wells sink, and neighbours quarrel over every bucket. || No llueve, los pozos bajan y los vecinos riñen por cada cubo.
summer drought dry !wet !desert !tundra || The crops wither on the stalk and grain is already being bought dear. || Las mieses se secan en pie y el grano ya se compra caro.
summer,autumn drought dry !wet herd|farm|grass || The grazing fails, and beasts are sold cheap before they starve. || Se acaban los pastos y las reses se malvenden antes de que mueran de hambre.
summer heat hot || The heat lays out the old and the very young, and work stops for days. || El calor tumba a viejos y niños, y el trabajo se para varios días.
summer heat mild !desert || A spell of heavy heat spoils the meat and milk and shortens every temper. || Unos días de bochorno echan a perder carne y leche y acortan la paciencia de todos.
summer,autumn fire forest !wet !frozen || Fire gets into the woods, and the whole town turns out with axes and wet sacks. || El fuego entra en el bosque y todo el pueblo sale con hachas y sacos mojados.
summer,autumn fire grass|plains dry !frozen || A grass fire runs before the wind faster than a person can walk. || Un incendio de pasto corre con el viento más deprisa que una persona a pie.
summer locusts hot|mild dry !forest !tundra !swamp !desert || Locusts come in a brown cloud and eat the fields to the stalk in an afternoon. || Llega una nube parda de langosta y deja los campos en el tallo en una tarde.
summer flies frozen|cold tundra|swamp|forest || Flies and midges come in such numbers that beasts stampede and people work veiled. || Las moscas y mosquitos son tantos que las bestias se desbocan y se trabaja con velo.
summer fever swamp !frozen !hot || Marsh fever rises with the warm water and half a street may be abed at once. || La fiebre de los pantanos sube con el agua tibia y media calle puede caer en cama a la vez.
spring,summer sandstorm desert || A wall of sand hides the sun for a day and fills wells, lungs and stores. || Un muro de arena tapa el sol un día entero y ciega pozos, pulmones y despensas.
autumn,winter sandstorm desert !frozen || The wind drives sand until landmarks vanish and caravans wait it out where they are. || El viento arrastra arena hasta borrar las señales y las recuas aguardan donde estén.
summer,autumn flood desert || A rare cloudburst sends a wall of water down the dry gullies, with no warning at all. || Un aguacero rarísimo lanza una riada por las ramblas secas, sin aviso ninguno.
winter cold desert !frozen !hot || A bitter night wind off the flats takes anyone caught without shelter. || El viento helado de la noche en los llanos acaba con quien no tenga refugio.
winter wind hot desert || A dust wind blows for a week, and eyes, bread and tempers all suffer. || Un viento polvoriento sopla una semana y sufren los ojos, el pan y el genio.
rains flood river || The river rises in a night and takes the footbridges and whatever was tied at the bank. || El río crece en una noche y se lleva las pasarelas y cuanto estaba amarrado en la orilla.
rains flood !river !coast || Standing water floods the floors and spoils the stores that were left low. || El agua estancada inunda los suelos y echa a perder lo que se guardó a ras de tierra.
rains storm coast || A whirling storm comes off the sea, flattening houses and driving boats inland. || Un huracán llega del mar, tumba casas y arrastra las barcas tierra adentro.
rains storm !coast || Lightning and wind tear off roofs, and a fallen tree or two blocks the way out. || El rayo y el viento arrancan techos, y algún árbol caído corta la salida.
rains fever - || Fevers follow the standing water, and the healers run out of bark. || Las fiebres siguen al agua estancada y a los curanderos se les acaba la corteza.
rains mud - || The tracks dissolve and no loaded beast can get in or out for weeks. || Las sendas se deshacen y durante semanas no entra ni sale una bestia cargada.
drys fire forest|grass !wet || A fire set to clear ground gets away and circles the town. || Un fuego de desbroce se escapa y rodea el pueblo.
drys drought !wet dry || The pools dry up one by one and water has to be carried from far off. || Las pozas se secan una a una y hay que traer agua de muy lejos.
drys heat - || The heat builds week on week until nobody sleeps and fights break out over nothing. || El calor se acumula semana tras semana hasta que nadie duerme y se riñe por nada.
drys dust - || Dust gets into everything and a dry cough goes round the houses. || El polvo se mete en todo y una tos seca recorre las casas.
summer,autumn storm wet !desert !hot !frozen || A cloudburst turns the main street into a torrent and washes out the road beyond. || Un aguacero convierte la calle principal en torrente y se lleva el camino de salida.
winter,autumn flood coast !hot wet || A spring tide and a gale arrive together and the sea comes up into the lower houses. || Una marea viva coincide con el temporal y el mar entra en las casas bajas.
winter storm cold|mild !desert || An ice-cold gale rips at thatch and shutters and keeps everyone indoors. || Un temporal helador arranca paja y postigos y encierra a todos en casa.
"""

HAZARD_NAMES = {
    "snow": ("Snow", "Nevadas"),
    "frost": ("Hard frost", "Helada"),
    "ice": ("Ice", "Hielo"),
    "cold": ("Bitter cold", "Frío cruel"),
    "fever": ("Fever", "Fiebres"),
    "flood": ("Flood", "Riada"),
    "mud": ("Mud", "Barrizales"),
    "avalanche": ("Avalanche", "Aludes"),
    "landslide": ("Landslide", "Desprendimientos"),
    "storm": ("Storm", "Temporal"),
    "fog": ("Fog", "Niebla"),
    "drought": ("Drought", "Sequía"),
    "heat": ("Heat", "Calor extremo"),
    "fire": ("Fire", "Incendio"),
    "locusts": ("Locusts", "Langosta"),
    "flies": ("Swarms", "Plaga de moscas"),
    "sandstorm": ("Sandstorm", "Tormenta de arena"),
    "wind": ("Dust wind", "Viento de polvo"),
    "dust": ("Dust", "Polvareda"),
    "rockfall": ("Rockfall", "Derrumbes"),
    "badair": ("Foul air", "Aire viciado"),
}

# conditions || English || Spanish
OMENS = """
- || When the smoke creeps along the ground, they say, a change is coming within two days. || Dicen que, cuando el humo se arrastra por el suelo, el tiempo cambia en dos días.
- || A cat washing behind both ears is taken as a promise of bad weather. || Si el gato se lava detrás de las dos orejas, se da por seguro que vendrá mal tiempo.
- || A ring round the moon means that someone should fetch in the washing and the children. || Un cerco en la luna significa que conviene recoger la colada y a los niños.
- || The old say that a year which begins with a lost shoe will end with a lean winter or a lean summer. || Los viejos dicen que un año que empieza con un zapato perdido acaba con meses flacos.
- || Nobody in {town} whistles after dusk, for fear of calling up the wind. || En {town} nadie silba después del anochecer, por miedo a llamar al viento.
- || If the first bird heard on the turn of the season calls from the left, plans are put off. || Si el primer pájaro de la estación canta por la izquierda, se aplazan los planes.
- || A red dawn is answered by touching iron, which keeps the worst of the sky away. || Ante un amanecer rojo se toca hierro, que aleja lo peor del cielo.
- || They hold that the oldest knee in the house is never wrong about the weather. || Sostienen que la rodilla más vieja de la casa nunca se equivoca con el tiempo.
- || Salt that clumps in the box is read as a warning to stay near home. || La sal que se apelmaza en el salero se toma como aviso de no alejarse de casa.
- || Three sneezes from the same dog before noon are said to turn the weather. || Tres estornudos seguidos de un mismo perro antes del mediodía cambian el tiempo, según dicen.
- || A spider that mends its web in the evening promises a fair morning. || La araña que remienda su tela al atardecer promete una mañana buena.
- || Whoever dreams of a dry bucket is sent to say so at the well. || Quien sueña con un cubo seco tiene que ir a contarlo al pozo.
- !desert !dry || When the frogs fall silent all at once, roofs are looked to. || Cuando las ranas callan de golpe, se miran los tejados.
- !desert || Ants carrying their young uphill are thought to know a flood is near. || Se cree que las hormigas que suben con sus crías saben que viene una crecida.
- !desert !tundra || A heavy crop of red berries foretells a hard year to come. || Una cosecha abundante de bayas rojas anuncia un año duro.
- !desert !tundra || Onions with thick skins are laid on the table as proof that a rough season is on its way. || Las cebollas de piel gruesa se ponen en la mesa como prueba de que viene una mala temporada.
- cold|frozen || If the wood hisses and spits in the hearth, snow is on its way. || Si la leña silba y chisporrotea en el hogar, la nieve está en camino.
- cold|frozen || A winter fox seen at noon is said to mean the thaw will be late. || Un zorro visto a mediodía en invierno significa, dicen, que el deshielo tardará.
- frozen || Lights that dance in the night sky are greeted with silence, so they do not bring a worse freeze. || A las luces que bailan en el cielo de noche se las recibe en silencio, para que no traigan una helada peor.
- frozen|cold || Children are told never to count icicles, or the winter will add one more week for each. || A los niños se les prohíbe contar carámbanos, o el invierno alargará una semana por cada uno.
- hot || A dust devil that circles a house three times is paid off with a cup of water. || Al remolino que rodea tres veces una casa se le paga con un vaso de agua.
- hot || Camphor smell on the wind, say the grandmothers, comes a week before the sky breaks. || Las abuelas aseguran que el olor a alcanfor en el viento llega una semana antes de que se rompa el cielo.
- desert || The sand that sings at night is warning travellers to wait a day. || La arena que canta de noche avisa a los viajeros de que esperen un día.
- desert || A bird seen drinking at noon means water will run short before the year is out. || Un pájaro visto bebiendo a mediodía significa que faltará agua antes de que acabe el año.
- coast || Gulls walking in the streets mean a blow is on its way from the sea. || Si las gaviotas pasean por las calles, viene temporal del mar.
- coast || A bell heard from under the water keeps every boat ashore that day. || Quien oye una campana bajo el agua no saca la barca ese día, ni él ni nadie.
- river || When eels lie belly up in the shallows, the river is said to be about to change its mind. || Cuando las anguilas flotan panza arriba en los remansos, dicen que el río va a cambiar de humor.
- river || A heron standing on a doorstep is a sign to move the stores upstairs. || Una garza parada en un umbral es señal de subir las provisiones.
- mountain || If the highest peak wears a cap of cloud at dawn, nobody starts for the pass. || Si la cumbre más alta amanece con boina de nube, nadie sale hacia el puerto.
- forest || When the oldest trees creak on a still day, the woodcutters go home early. || Cuando los árboles viejos crujen sin viento, los leñadores vuelven pronto a casa.
- swamp || A marsh light seen before the moon rises is taken to mean a season of fevers. || Un fuego del pantano visto antes de que salga la luna anuncia temporada de fiebres.
- grass|plains || A horse that will not turn its tail to the wind is said to smell lightning. || Del caballo que no quiere dar la grupa al viento se dice que huele el rayo.
- farm|village || The first furrow is always cut crooked, so that the hail cannot find the field. || El primer surco se traza siempre torcido, para que el granizo no encuentre el campo.
- worship || A candle that gutters in the temple with the doors shut is read by the clergy as word of the season to come. || El clero lee en una vela que tiembla en el templo a puerta cerrada lo que traerá la estación.
- tundra || The herds turning south early are believed to have been told something that people were not. || Si las manadas tiran al sur antes de tiempo, se cree que alguien les ha dicho algo que a la gente no.
"""

# kind conditions || English || Spanish: an adventure for the worst season ("any": any hazard)
ADVENTURES = """
snow - || A sledge carrying the winter's medicines is overdue somewhere under the snow, and its driver was not travelling alone. || Un trineo con las medicinas del invierno se ha perdido bajo la nieve, y quien lo guiaba no viajaba solo.
snow,frost,cold - || The woodpile of the whole quarter is vanishing by night, and the tracks in the white lead out, not in. || La leña de todo el barrio desaparece de noche, y las huellas en la nieve salen hacia fuera, no hacia dentro.
ice - || Something is moving under the frozen water and knocking at the place where a child fell through. || Algo se mueve bajo el agua helada y golpea donde se hundió una criatura.
flood - || The high water has opened an old vault, and several people want to reach it before it drains. || La crecida ha abierto una cripta antigua, y varios quieren llegar antes de que se vacíe.
flood - || A family is stranded on a roof across the water, and the only boat belongs to someone who hates them. || Una familia está aislada en un tejado al otro lado del agua, y la única barca es de alguien que la odia.
storm - || After the storm a wreck lies in the open with its cargo, and its crew is not as dead as it looks. || Tras el temporal hay un naufragio a la vista con su carga, y su tripulación no está tan muerta como parece.
storm,mud,landslide,avalanche - || The way out is cut with an important guest on the wrong side of it, and someone wants it to stay cut. || La salida está cortada con un huésped importante al otro lado, y alguien quiere que siga así.
landslide,avalanche - || The slide has laid bare a doorway in the hill that no one living has seen open. || El derrumbe ha dejado al aire una puerta en la ladera que nadie vivo ha visto abierta.
mud - || A paymaster's cart is sunk to the axles a mile out, and word of it is already spreading. || El carro de un pagador está hundido hasta los ejes a una legua, y ya corre la noticia.
fog - || Travellers keep arriving out of the fog who say they set out years ago. || De la niebla no dejan de llegar caminantes que dicen haber salido hace años.
drought - || Someone is selling water at night, and no well in {town} should still have that much. || Alguien vende agua de noche, y ningún pozo {de_town} debería tener ya tanta.
drought - || The shrinking water has uncovered a sunken shrine, and the rain stopped the week it was sealed. || El agua al retirarse ha descubierto un santuario sumergido, y dejó de llover la semana en que lo sellaron.
heat - || The one cold cellar in town has been locked from inside, and the ice trader is not answering. || La única bodega fresca del pueblo está cerrada por dentro y quien guarda el hielo o el agua no contesta.
fire - || The fire is being lit again each time it is put out, always on the side of one particular house. || El fuego vuelve a prender cada vez que lo apagan, siempre por el lado de una casa concreta.
locusts,flies - || A stranger offers to drive off the swarm for a price, and the swarm arrived the day the stranger did. || Un forastero se ofrece a espantar la plaga por un precio, y la plaga llegó el mismo día que él.
sandstorm,wind,dust - || The wind has stripped a dune from a buried caravan whose bales are still sealed. || El viento ha destapado una caravana enterrada cuyos fardos siguen precintados.
fever - || The cure grows in one place only, and this year something has made its home there. || El remedio solo crece en un sitio, y este año algo ha anidado allí.
any - || The council will pay for someone to escort the season's last supplies before the way closes. || El concejo paga a quien escolte las últimas provisiones antes de que se cierre el camino.
any - || The weather-reader of {town} has foretold disaster, and somebody is paying to have the forecast changed. || Quien lee el tiempo en {town} ha anunciado un desastre, y alguien paga para que cambie el pronóstico.
any - || People say the season has turned unnatural, and an old offering that used to be made has been quietly stopped. || La gente dice que la estación se ha torcido, y resulta que han dejado de hacer a escondidas una vieja ofrenda.
any - || Beasts driven from their usual ground by the weather have taken to hunting the outlying houses. || Bestias expulsadas de sus querencias por el tiempo han empezado a rondar las casas apartadas.
any - || Two neighbours each claim the only dry, sheltered store, and by morning one of them has vanished. || Dos vecinos reclaman el único almacén resguardado, y por la mañana uno de ellos ha desaparecido.
any coast || A boat that was given up for lost appears in the worst of it, sailing with no hand at the helm. || En lo peor aparece una barca dada por perdida, navegando sin nadie al timón.
any mountain || A shepherd's horn sounds from the heights in weather no one could survive. || En las alturas suena el cuerno de un pastor con un tiempo al que nadie sobreviviría.
any forest || A woodcutter's family did not come in, and their fire was seen deep among the trees two nights later. || La familia de un leñador no volvió, y dos noches después se vio su hoguera en lo hondo del bosque.
any river || A message in a sealed jar comes down the water asking for help from a place that is not on any path. || Por el agua baja un mensaje en una vasija lacrada que pide ayuda desde un sitio al que no lleva ningún camino.
"""

# The ties. conditions || English || Spanish; {F} is a festival, {x} a dish or a drink,
# {good} a good of trade and {place} a place around the town.
TIE_FESTIVAL = """
- || These are the weeks of {F_lower}, and nobody plans anything without looking at the sky first. || Estas son las semanas {de_F}, y nadie hace planes sin mirar antes al cielo.
- || This is the season of {F_lower}, weather permitting or not. || Es la estación {de_F}, lo permita el tiempo o no.
- || People count on {F_lower} to mark the middle of the season. || Se cuenta con {F_lower} para señalar la mitad de la estación.
cold|frozen || The cold brings {F_lower} with it, and the fires lit then are very welcome. || El frío trae consigo {F_lower}, y las hogueras de esos días se agradecen mucho.
hot || For {F_lower}, everyone waits for the cool of the evening. || Para {F_lower} se espera al fresco de la tarde.
wet|rains || So much rain has fallen on {F_lower} that a cover for the tables is part of the custom. || Tanto ha llovido sobre {F_lower} que poner toldo a las mesas ya es parte de la costumbre.
dry|drys || More years than not, the sky is clear for {F_lower}. || Casi todos los años el cielo está raso para {F_lower}.
coast !hot || If the wind off the sea gets up, everything to do with {F_lower} moves indoors. || Si arrecia el viento del mar, se mete bajo techo todo lo {de_F}.
"""

TIE_FOOD = """
- || The taste of the season here: {x}. || El sabor de la estación aquí: {x}.
- || What people ask for in these weeks: {x}. || Lo que se pide en estas semanas: {x}.
- || No table goes without its turn of {x} now. || En estas fechas no hay mesa donde no aparezca {x}.
cold|frozen || Against the chill there is {x}. || Contra el frío está {x}.
hot || When the heat lets up, out comes {x}. || Cuando afloja el calor, sale a la mesa {x}.
"""

# Goods: closed by the hazard of the season, or the season that moves them.
TIE_GOOD_STOPS = """
- || While it lasts, the {good} trade of {town} stands still. || Mientras dura, el comercio de {good} {de_town} se detiene.
- || It holds up every load of {good}. || Deja en espera cualquier carga de {good}.
- || Prices for {good} creep up until it is over. || Los precios de {good} van subiendo hasta que pasa.
"""

TIE_GOOD_MOVES = """
- || It is a busy season for {good}, while the ways are open. || Es temporada de mucho trajín con {good}, mientras los caminos están abiertos.
- || The loads of {good} are counted and sent on now. || Las cargas de {good} se cuentan y salen ahora.
- || Dealers in {good} make their plans by this weather. || Los tratantes de {good} hacen sus cuentas según este tiempo.
"""

# Places around: closed by the hazard, or easier to reach and see.
TIE_PLACE_CLOSED = """
- || Until it passes, nobody sets out for {place}. || Hasta que pasa, nadie se pone en marcha hacia {place}.
- || It cuts the way to {place}. || Corta el paso hacia {place}.
- || Anyone bound for {place} has to wait. || Quien vaya hacia {place} tiene que esperar.
"""

TIE_PLACE_SEEN = """
- || This is the easiest time of year to reach {place}. || Es la época del año en que se llega más fácil hasta {place}.
- || Curious folk pick these weeks to go and look at {place}. || Los curiosos aprovechan estas semanas para acercarse a ver {place}.
drys|dry|hot || With the ground bare, {place} can be made out from much farther off. || Con el terreno pelado, {place} se distingue desde mucho más lejos.
winter !hot !forest !desert !tundra || With the leaves down, {place} shows from the road. || Sin hojas en los árboles, {place} se deja ver desde el camino.
"""

# A notice of the board, before the hazard.
TIE_NOTICE = """
- || The notice "{title}" on the board will not wait: better done before this comes. || El aviso «{title}» del tablón no admite demora: mejor hacerlo antes de que llegue esto.
- || Hands answering "{title}" on the board are wanted before it starts. || Hacen falta manos para «{title}», el aviso del tablón, antes de que empiece.
"""

TIE_WORD = """
- || Word goes round for hands: "{title}", and soon. || Corre de boca en boca que hacen falta manos para «{title}», y pronto.
"""

# -- underground: a family of its own -------------------------------------------------------------
# A settlement under the ground takes every row from these blocks and none from the surface ones.
# A row is written for life below, or says that it happens above ("Above, ..." / "Arriba, ...").
# ``all`` stands for every season, temperate and tropical.

UNDER_SKY = """
all || The air in the deep chambers holds the same weight all season, and people judge the weather by their lamps. || El aire de las salas hondas pesa igual toda la estación, y la gente juzga el tiempo por los candiles.
all || Draughts run down the shafts and change direction whenever the weather above does. || Las corrientes bajan por los pozos y cambian de sentido cada vez que cambia el tiempo arriba.
all wet|rains || Above, rain falls often, and below the air grows so damp that bread turns soft in a day. || Arriba llueve a menudo, y abajo el aire se carga tanto de humedad que el pan se ablanda en un día.
all dry|drys || Above, not a drop falls for weeks, and below the dust hangs in the passages. || Arriba no cae una gota en semanas, y abajo el polvo se queda flotando en las galerías.
spring || Above, the days grow longer, and the light at the cave mouths reaches a little farther in. || Arriba los días alargan, y la luz de las bocas de la cueva llega un poco más adentro.
spring frozen|cold || The cold stored in the rock all winter is slow to leave the passages. || El frío que la roca guardó todo el invierno tarda en irse de las galerías.
spring mild|hot || The upper passages warm first, and a smell of green drifts down the entrance stairs. || Las galerías altas se templan primero, y por las escaleras de la entrada baja un olor a verde.
rains || Above, it pours every afternoon, and the roar of it comes down the shafts. || Arriba diluvia cada tarde, y el estruendo baja por los pozos.
drys || Above, the sky stays clear and the ground bakes, while below the shade holds. || Arriba el cielo sigue raso y la tierra se cuece, mientras abajo aguanta la sombra.
summer frozen|cold || Below it stays cool, and the entrances are the only warm places anyone knows. || Abajo hace fresco, y las entradas son los únicos sitios templados que se conocen.
summer mild || Above, summer is at its height, but the deep chambers still ask for a shawl. || Arriba es pleno verano, pero las salas hondas siguen pidiendo un chal.
summer hot || Above, the heat is fierce, and the cool of the lower galleries is worth more than coin. || Arriba el calor aprieta con saña, y el fresco de las galerías bajas vale más que el dinero.
autumn || Above, the evenings close in, and the lamps at the entrances are lit earlier. || Arriba anochece antes, y los faroles de las entradas se encienden más temprano.
autumn frozen|cold || A sharp draught finds its way down the shafts and reaches the sleeping chambers. || Una corriente afilada se cuela por los pozos y llega hasta las alcobas.
autumn mild|hot || The rock still gives back the warmth of summer, most of all near the vents. || La roca todavía devuelve el calor del verano, sobre todo junto a los respiraderos.
winter frozen|cold || Above, the cold is bitter, and below the deep chambers feel almost kind by comparison. || Arriba el frío es cruel, y en comparación las salas hondas de abajo resultan casi amables.
winter mild || Above, the days are short and grey, and few bother to climb up and look. || Arriba los días son cortos y grises, y pocos se molestan en subir a verlos.
winter hot || Above, the kindest weeks of the year have come, and the entrances are crowded at dusk. || Arriba llegan las semanas más amables del año, y al anochecer las entradas se llenan.
"""

UNDER_LAND = """
all || The walls sweat more or less with what happens above, and the old marks on the rock tell how much. || Las paredes sudan más o menos según lo que pase arriba, y las marcas viejas en la roca dicen cuánto.
all || Pale fungus and moss spread wherever a lamp burns near damp stone. || Hongos pálidos y musgo se extienden allí donde arde un candil junto a la piedra húmeda.
spring snowy || Meltwater from above seeps through the cracks and drips without rest into every basin. || El agua del deshielo de arriba se cuela por las grietas y gotea sin descanso en cada pila.
spring,summer !frozen || Bats wake and pour out of the upper shafts at dusk. || Los murciélagos despiertan y salen en tropel por los pozos altos al anochecer.
spring,autumn wet || The underground streams rise and grow loud behind the walls. || Los arroyos subterráneos crecen y se oyen con fuerza tras las paredes.
spring mild|hot !desert || Roots push through the roof of the shallow tunnels. || Las raíces se abren paso por el techo de los túneles someros.
spring frozen|cold || Loose stone cracked by the winter drops from the roof of the outer passages. || La piedra suelta que rajó el invierno cae del techo de las galerías de fuera.
rains || Water runs down every stair and the lowest galleries fill to the ankle. || El agua baja por todas las escaleras y las galerías más hondas se llenan hasta el tobillo.
drys || The drip pools shrink, each leaving a white ring on the rock. || Las pozas de goteo menguan y van dejando cercos blancos en la roca.
summer dry || The seeps slow to a bead of water now and then on the stone. || Las filtraciones se quedan en una gota de vez en cuando sobre la piedra.
summer frozen|cold || Above, the ground has softened, and mud is tracked down every stair. || Arriba el suelo se ha ablandado, y el barro baja pegado a cada escalera.
summer mild|hot !desert !tundra || Above, the grass stands dry or high according to the year, and its seed drifts down the shafts. || Arriba la hierba está seca o crecida según el año, y sus semillas bajan por los pozos.
autumn !desert !tundra || Dead leaves blow in through the entrances and rot in drifts on the top steps. || Las hojas secas se cuelan por las entradas y se pudren a montones en los primeros escalones.
autumn wet || New trickles find their way through the roof in places that were dry all summer. || Nuevos hilos de agua se abren camino por el techo donde todo el verano estuvo seco.
autumn frozen|cold || Creatures from above creep into the outer caves to sleep out the cold. || Los animales de arriba se meten en las cuevas de fuera para pasar el frío dormidos.
winter frozen|cold || Icicles close in around the cave mouths like teeth. || Los carámbanos van cerrando las bocas de la cueva como dientes.
winter snowy || Above, snow buries the vents, and small holes must be kept open through it. || Arriba la nieve entierra los respiraderos, y hay que mantener abiertos pequeños huecos.
winter mild|hot || The rock gives off a faint warmth, and beetles and crickets gather on it. || La roca desprende un calor leve, y en ella se juntan grillos y escarabajos.
winter,autumn coast || The sea booms somewhere under the floor when the big swells come in. || El mar retumba bajo el suelo cuando llega el oleaje grande.
spring,summer river || The river that runs past the entrances can be heard through the rock. || El río que pasa junto a las entradas se oye a través de la roca.
"""

UNDER_DOING = """
all || Doors and shafts to the surface are opened or shut by rota to keep the air sweet. || Las puertas y chimeneas que dan arriba se abren o cierran por turnos para renovar el aire.
all || Lamp oil and wicks are counted with care, since nothing below can be done without them. || El aceite y las mechas se cuentan con cuidado, porque abajo nada se hace sin ellos.
spring || The gutters cut into the floor are cleared before the water from above finds them blocked. || Se limpian las canaletas del suelo antes de que el agua de arriba las encuentre atascadas.
spring || Masons walk every passage tapping the roof and listening for a hollow note. || Los canteros recorren cada galería golpeando el techo para oír si suena a hueco.
spring,summer mild|hot || Bedding is carried up to the entrances to air in the sun. || La ropa de cama se sube a las entradas para orearla al sol.
rains || Stores are moved to the upper shelves cut in the rock. || Las provisiones se suben a las repisas altas talladas en la roca.
rains || Everyone takes a turn at the pumps and buckets in the lowest galleries. || Todos hacen turno con bombas y cubos en las galerías más hondas.
drys || Drip water is caught in every jar and shared out by measure. || El agua de goteo se recoge en cada tinaja y se reparte con medida.
drys || The dry weeks are used to dig new chambers and haul the rubble up. || Las semanas secas se aprovechan para excavar salas nuevas y subir los escombros.
summer || Those who work above go up at first light and come down with what they gathered. || Quienes trabajan arriba suben al alba y bajan con lo que han recogido.
summer hot || Whoever can stays in the lower galleries until the sun has left the entrances. || Quien puede se queda en las galerías bajas hasta que el sol deja las entradas.
summer frozen|cold || Fuel for the winter is lowered down the shafts while the ways above are open. || La leña del invierno se baja por los pozos mientras arriba los caminos están abiertos.
summer,autumn || Mushroom beds are turned and fed in the dark chambers. || Se remueven y abonan los criaderos de setas en las salas oscuras.
autumn || Food from above is bargained for and stacked in the coldest chambers. || La comida de arriba se regatea y se apila en las salas más frías.
autumn frozen|cold || Hides and heavy curtains are hung across the passages that lead out. || Se cuelgan pieles y cortinas gruesas en las galerías que dan afuera.
autumn wet|dry|mild|hot || Vent shafts are swept of leaves and nests before they choke. || Se limpian de hojas y nidos las chimeneas de ventilación antes de que se cieguen.
winter || People gather in the deepest chambers and pass the evenings with work by the lamps. || La gente se junta en las salas más hondas y pasa las veladas trabajando junto a los candiles.
winter snowy || A crew climbs each morning to knock the ice and snow out of the vents. || Una cuadrilla sube cada mañana a quitar el hielo y la nieve de los respiraderos.
winter mild|hot || Trade is done at the cave mouths while the weather above allows. || Se comercia en las bocas de la cueva mientras arriba el tiempo lo permite.
winter frozen|cold || Every household in the deep chambers takes in a neighbour from the draughty upper ones. || Cada casa de las salas hondas acoge a algún vecino de las altas, donde se cuela el aire.
"""

UNDER_HAZARDS = """
spring flood snowy || The thaw above pours down through the rock and floods the lowest chambers of {town}. || El deshielo de arriba se filtra por la roca e inunda las salas más hondas {de_town}.
spring,autumn flood wet || Long rain above swells the hidden streams until whole galleries have to be abandoned. || Las largas lluvias de arriba hinchan los arroyos ocultos hasta que hay que abandonar galerías enteras.
rains flood - || The downpours come in through shafts and stairs, and the lower town moves up in a night. || Los aguaceros entran por pozos y escaleras, y la parte baja se muda arriba en una noche.
summer,autumn flood dry|desert|drys || A sudden cloudburst above sends water racing down the entrance stairs with no warning. || Un aguacero repentino arriba lanza el agua escaleras abajo sin aviso.
spring rockfall - || Rock loosened by the water comes away from the roof and seals a passage. || La roca que aflojó el agua se desprende del techo y ciega una galería.
summer,autumn,winter,drys rockfall - || The rock shifts without warning, and a fall of stone cuts one part of {town} from the rest. || La roca se mueve sin avisar, y un derrumbe aísla una parte {de_town} del resto.
summer,autumn badair - || The air stops moving in the vents, and lamps gutter in the deep chambers. || El aire se detiene en los respiraderos y los candiles se ahogan en las salas hondas.
drys,rains badair - || Foul air pools in the low galleries, and nobody may sleep down there until it clears. || El aire viciado se estanca en las galerías bajas, y nadie puede dormir allí hasta que se va.
winter snow cold|frozen || Above, snow buries the entrances, and {town} lives on its stores until they are dug out. || Arriba la nieve sepulta las entradas, y {town} vive de lo guardado hasta que se despejan.
winter frost cold|frozen || Ice sheathes the entrance stairs, and nothing heavy can be brought down without a fall. || El hielo forra las escaleras de entrada, y no se puede bajar nada pesado sin una caída.
winter fever - || A damp fever passes from chamber to chamber where the air hardly moves. || Una calentura de humedad pasa de sala en sala allí donde el aire apenas se mueve.
autumn,rains fever wet|rains || Mould spreads over walls and stores, and a hard cough follows it through every household. || El moho cubre paredes y despensas, y tras él una tos recia recorre todas las casas.
summer drought dry !wet || The seeps die one after another, and water must be carried down from far off. || Las filtraciones se secan una tras otra, y hay que bajar el agua desde muy lejos.
drys drought dry !wet || The cistern under the rock drops to mud, and water is guarded day and night. || El aljibe de la roca baja hasta el barro, y el agua se vigila día y noche.
summer heat hot || Above, the heat is so great that hot air sinks into the upper galleries and drives people deeper. || Arriba hace tanto calor que el aire ardiente se cuela en las galerías altas y empuja a la gente más abajo.
autumn,winter storm - || Above, a great storm rages, and it sends water, branches and rubble down the shafts. || Arriba ruge un gran temporal que arroja agua, ramas y cascotes por los pozos.
"""

UNDER_OMENS = """
- || When the lamps burn blue below, they say the sky above is about to turn. || Cuando abajo los candiles arden azules, dicen que arriba va a cambiar el cielo.
- || A drip that changes its rhythm is taken to announce a change of season. || Si una gotera cambia de compás, se da por hecho que cambia la estación.
- || Crickets that climb toward the entrances are said to know that water is coming from above. || Dicen que, si los grillos suben hacia las entradas, es que viene agua de arriba.
- || Nobody in {town} whistles in the deep galleries, for fear the rock will answer. || En {town} nadie silba en las galerías hondas, por miedo a que la roca conteste.
- || A lamp that goes out with no draught means that someone should count who is still below. || Un candil que se apaga sin corriente avisa de que hay que contar quién sigue abajo.
- || The old say that rock which groans three nights running means a lean season. || Los viejos dicen que tres noches seguidas de quejidos en la roca anuncian una mala temporada.
- || If the bats leave early, the entrances are shored up before anyone argues. || Si los murciélagos se van antes de tiempo, se apuntalan las entradas sin discutir.
"""

UNDER_ADVENTURES = """
flood - || The water has drained from a flooded gallery and left a sealed door that no map shows. || El agua se ha retirado de una galería inundada y ha dejado a la vista una puerta sellada que no sale en ningún plano.
rockfall - || Knocking comes from behind the fallen rock, in a passage where nobody is missing. || Se oyen golpes tras el derrumbe, en una galería donde no falta nadie.
badair - || Something has stopped up the oldest vent from inside, and the air has days left. || Algo ha tapado desde dentro el respiradero más viejo, y queda aire para pocos días.
snow,frost - || The entrances are blocked from outside, and the marks on the ice were not made by weather. || Las entradas están cegadas desde fuera, y las marcas en el hielo no las ha hecho el tiempo.
fever - || The mould that brings the sickness grows from one chamber that was walled up for a reason. || El moho que trae la enfermedad sale de una sala que alguien tapió por algún motivo.
drought - || The water has gone, and fresh digging shows that someone below is leading it elsewhere. || El agua ha desaparecido, y unas excavaciones recientes muestran que alguien la desvía bajo tierra.
heat - || The people driven deeper by the heat have reached chambers that were already furnished. || Quienes bajaron huyendo del calor han llegado a salas que ya estaban amuebladas.
storm - || The storm has washed down a shaft something that the people above are now looking for. || El temporal ha arrastrado por un pozo algo que ahora los de arriba andan buscando.
any - || A lamp-lighter has not come back from the round, and the lamps beyond are still being lit. || Quien enciende los candiles no ha vuelto de la ronda, y los candiles de más allá siguen encendiéndose.
any - || Someone is selling a map of passages under {town} that its builders never dug. || Alguien vende un plano de galerías bajo {town} que sus constructores nunca excavaron.
"""

UNDER_TIE_FESTIVAL = """
- || These are the weeks of {F_lower}, and nobody plans anything without asking what it is doing above. || Estas son las semanas {de_F}, y nadie hace planes sin preguntar qué tiempo hace arriba.
- || This is the season of {F_lower}, whatever happens above. || Es la estación {de_F}, pase arriba lo que pase.
- || People count on {F_lower} to mark the middle of the season, which is hard to tell below. || Se cuenta con {F_lower} para señalar la mitad de la estación, que abajo cuesta distinguir.
"""

UNDER_TIE_PLACE_SEEN = """
- || This is the easiest time of year to go up and make for {place}. || Es la época del año en que resulta más fácil subir y llegarse hasta {place}.
- || Curious folk pick these weeks to climb out and go to look at {place}. || Los curiosos aprovechan estas semanas para salir arriba y acercarse a ver {place}.
"""
