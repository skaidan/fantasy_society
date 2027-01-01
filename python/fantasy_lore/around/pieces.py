"""The kinds of place around a settlement, their names and their lines (English and Spanish).

One piece a line, fields separated by ``||``; the first field is a head and its conditions
(``-`` means always, ``a|b`` one of them, ``!a`` not this one), read against ``around.tags_of``.
``[o|a]`` in Spanish agrees with the gender of the noun of the place. See ``docs/AROUND.md``.
All of the text is original.
"""

from __future__ import annotations

# key category level conditions || noun || nombre|gender || what is there || qué hay
KINDS = """
wolf_den lair wary forest|mountain|cold|grass !desert || Den || Guarida|f || A cleft among roots and stones, trodden bare at the mouth, where a pack raises its young. || Una grieta entre raíces y piedras, con la entrada pisoteada, donde una manada cría.
boar_wallow lair wary forest|swamp !desert || Wallow || Revolcadero|m || A churned hollow of mud and broken saplings; the big boar that made it does not like company. || Una hondonada de barro revuelto y árboles tronchados; al jabalí que la hizo no le gustan las visitas.
bear_cave lair wary forest|mountain|cold !desert || Cave || Cueva|f || A dry cave with claw marks higher than a man on the doorposts of rock. || Una cueva seca con zarpazos en la roca más altos que una persona.
wyvern_eyrie lair deadly mountain || Eyrie || Nido|m || A ledge heaped with bones and bright scraps, where something with leather wings comes back at dusk. || Una repisa llena de huesos y cosas brillantes a la que algo de alas de cuero vuelve al atardecer.
goat_ledges lair wary mountain || Ledges || Cornisa|f || Narrow shelves where a great cat waits above the goat path. || Repisas estrechas donde un gran felino acecha sobre la senda de las cabras.
crab_cove lair deadly coast || Cove || Cala|f || A shingle cove scattered with split shells the size of shields; something very broad moves under the weed. || Una cala de guijarros sembrada de caparazones partidos grandes como escudos; algo muy ancho se mueve bajo las algas.
seal_rocks lair wary coast || Rocks || Roquedal|m || Wet rocks where the bulls of the seals fight and will charge a boat. || Peñas mojadas donde los machos de las focas pelean y embisten a las barcas.
drowned_reef lair deadly coast || Reef || Arrecife|m || A reef that shows only at low water, with more masts around it than it has any right to. || Un arrecife que solo asoma con la bajamar, con más mástiles alrededor de los que debería.
eel_pool lair wary river|water|swamp !desert || Pool || Poza|f || A slow black pool where lines come up bitten through. || Una poza negra y lenta de la que los sedales salen cortados a mordiscos.
croc_shallows lair deadly swamp|wet hot !desert || Shallows || Bajío|m || Warm shallows where the floating logs have eyes. || Aguas someras y templadas donde los troncos que flotan tienen ojos.
marsh_nest lair wary swamp || Reedbed || Cañaveral|m || Head-high reeds pressed into tunnels by something that drags its belly. || Cañas más altas que una persona, abiertas en túneles por algo que arrastra el vientre.
hyena_gully lair wary desert || Gully || Barranco|m || A dry gully that stinks of old meat; laughter carries from it at night. || Un barranco seco que apesta a carne vieja; de noche se oyen risas.
viper_stones lair wary desert|hot || Stones || Pedregal|m || Flat stones that hold the warmth, and what comes to lie on them. || Piedras planas que guardan el calor, y lo que viene a tumbarse encima.
white_den lair deadly tundra|cold !desert || Drift || Ventisquero|m || A hole in the old snow, yellow at the lip, with a white bear's tracks going in. || Un agujero en la nieve vieja, amarillento en el borde, con huellas de oso blanco hacia dentro.
deep_warren lair deadly underground || Warren || Madriguera|f || Tunnels that no miner dug, smooth as the inside of a pot. || Túneles que ningún minero abrió, lisos como el interior de un cántaro.
dog_quarry lair wary - || Claypit || Barrero|m || An old clay pit where strays have gone wild and hunt together. || Un viejo pozo de arcilla donde los perros abandonados se han asilvestrado y cazan juntos.
burnt_tower ruin wary - || Tower || Torre|f || A tower burnt hollow long ago; the stair goes up to nothing and down to a locked hatch. || Una torre vaciada por un fuego antiguo; la escalera sube a ninguna parte y baja hasta una trampilla cerrada.
old_hall ruin safe - || Hall || Casona|f || The walls of a great house with no roof, where shepherds keep their lambs. || Los muros de una casa grande sin tejado donde los pastores guardan corderos.
dead_village ruin wary rural|village|post|fort|city|capital|urban || Hamlet || Aldea|f || Doorsteps, a well and hearthstones: people left in a hurry and nobody came back. || Umbrales, un pozo y piedras de hogar: la gente se fue deprisa y nadie volvió.
barrow ruin wary plains|grass|valley|cold|forest || Barrow || Túmulo|m || A long green mound with a stone door half sunk in the turf. || Un montículo verde y alargado con una puerta de piedra medio hundida en la hierba.
watch_post ruin safe mountain|border|valley|plains || Watchtower || Atalaya|f || The stump of a lookout with a fire basket still on its iron arm. || El muñón de una atalaya con el brasero todavía colgado de su brazo de hierro.
sunken_temple ruin wary swamp|wet|coast || Vault || Bóveda|f || Carved arches that the water covers and uncovers with the season. || Arcos labrados que el agua tapa y destapa según la estación.
sand_city ruin wary desert || Columns || Columnata|f || Rows of pillars in the sand; after a storm there are doors that were not there before. || Hileras de pilares en la arena; tras una tormenta aparecen puertas que antes no estaban.
old_bridge ruin safe river|water || Piers || Pilar|m || The stumps of a bridge older than the road that now crosses elsewhere. || Los restos de un puente más viejo que el camino, que ahora cruza por otra parte.
old_keep ruin wary mountain|fort|border || Keep || Torreón|m || A broken keep on a spur; its cistern still holds water, and somebody has been drawing it. || Un torreón roto en un espolón; el aljibe aún guarda agua y alguien ha estado sacándola.
wrecked_ship ruin wary coast || Wreck || Pecio|m || A hull on its side above the tide line, its hold still shut by swollen planks. || Un casco tumbado por encima de la marea, con la bodega todavía cerrada por tablas hinchadas.
old_kiln ruin safe wood|forest|craft|farm || Kiln || Horno|m || A cold kiln big enough to sleep in, with ash that is not quite old. || Un horno apagado tan grande que se puede dormir dentro, con ceniza no del todo vieja.
way_shrine shrine safe - || Shrine || Ermita|f || A niche with a worn figure, fresh flowers and a cup that travellers fill. || Una hornacina con una figura gastada, flores frescas y un vaso que llenan los caminantes.
spring_shrine shrine safe river|water|valley|mountain|forest !desert || Spring || Fuente|f || A clear spring with ribbons tied above it by people asking for children or rain. || Un manantial limpio con cintas atadas encima por quienes piden hijos o lluvia.
grove shrine safe forest || Grove || Arboleda|f || A ring of old trunks where no axe is taken and voices drop by themselves. || Un corro de troncos viejos donde no entra un hacha y la voz se baja sola.
stone_ring shrine safe plains|grass|mountain|cold|tundra|valley|desert || Ring || Círculo|m || Standing stones, one fallen, with offerings left in the hollow of the middle one. || Piedras hincadas, una de ellas caída, con ofrendas en el hueco de la del centro.
sea_chapel shrine safe coast || Oratory || Oratorio|m || A little house of prayer on the headland, hung with models of boats that came home. || Una casita de rezo en el cabo, llena de barcos en miniatura de quienes volvieron.
peak_altar shrine wary mountain || Altar || Altar|m || A flat slab near the top, black with old fires, reached by steps cut in the rock. || Una losa plana cerca de la cima, negra de hogueras viejas, a la que se sube por escalones en la roca.
oasis_cairn shrine safe desert || Cairn || Mojón|m || A heap of stones where each passer adds one and leaves a mouthful of water. || Un montón de piedras al que cada viajero añade una y deja un trago de agua.
faith_shrine shrine safe faith|worship|theocracy || Sanctuary || Santuario|m || A walled precinct kept swept, where a lamp is never let go out. || Un recinto cercado y siempre barrido donde una lámpara no se deja apagar.
hanged_oak haunted wary !desert !tundra !underground || Oak || Encina|f || A lone tree with one low limb, worn smooth; dogs will not pass under it. || Un árbol solo con una rama baja y pulida por el roce; los perros no pasan por debajo.
crying_well haunted wary - || Well || Pozo|m || A boarded well from which somebody calls by name after dark. || Un pozo tapado con tablas desde el que alguien llama por el nombre cuando anochece.
fog_hollow haunted wary forest|swamp|valley|river|coast !desert || Hollow || Hondonada|f || A dip where the mist stays past noon and sounds come from the wrong side. || Una vaguada donde la niebla aguanta hasta pasado el mediodía y los ruidos llegan por el lado que no es.
lamp_marsh haunted deadly swamp || Mere || Laguna|f || Small lights walk over the water and seem to wait for whoever follows. || Luces pequeñas andan sobre el agua y parecen esperar a quien las sigue.
singing_dunes haunted wary desert || Dune || Duna|f || The sand hums on windless evenings, and camels refuse to go on. || La arena zumba en las tardes sin viento y los animales se niegan a seguir.
frozen_company haunted wary tundra|cold !desert || Field || Campo|m || Humps under the ice in marching order. || Bultos bajo el hielo en orden de marcha.
drowned_bell haunted wary coast|water|river !desert || Deep || Hondón|m || A bell is heard under the water before bad weather. || Se oye una campana bajo el agua antes del mal tiempo.
empty_inn haunted wary travel|trade|crossroads|post || Inn || Venta|f || A closed roadside house with smoke from the chimney on some nights. || Una venta cerrada de cuya chimenea sale humo algunas noches.
black_shaft haunted deadly mine|mountain|underground || Shaft || Pozo|m || A working abandoned after a fall; knocking still answers knocking. || Una labor abandonada tras un derrumbe; a los golpes aún responden golpes.
smugglers_cave hideout wary lawless coast|river|mountain|underground || Grotto || Gruta|f || A cave with a dry floor, hooks in the roof and the rings of barrels in the dust. || Una cueva de suelo seco con ganchos en el techo y cercos de toneles en el polvo.
thieves_mill hideout wary lawless || Mill || Molino|m || A mill that grinds nothing and has a man always at the upper window. || Un molino que no muele nada y siempre tiene a alguien en la ventana alta.
outlaw_camp hideout deadly lawless|border|war forest|mountain|valley|desert|plains || Camp || Campamento|m || Cold ash pits, lean-tos and a lookout tree with footholds nailed to it. || Hogueras apagadas, chamizos y un árbol vigía con tacos clavados para subir.
poachers_hut hideout safe forest !desert || Hut || Cabaña|f || A turf-roofed hut with snares drying by the door and no questions asked. || Una choza de techo de tepes con lazos secándose junto a la puerta, donde no se hacen preguntas.
hermit_cell hermit safe - || Cell || Celda|f || A hut against a rock where someone lives on what is left at the door. || Una choza contra una roca donde alguien vive de lo que le dejan en la puerta.
herbalist hermit safe forest|swamp|valley|mountain || Cottage || Casilla|f || A low house hung with bunches of roots, whose owner trades cures for flour. || Una casa baja llena de manojos de raíces cuya dueña cambia remedios por harina.
old_soldier hermit safe war|border|fort|plains|grass || Lodge || Refugio|m || A veteran keeps bees here and a sharpened pike behind the door. || Un veterano cría aquí abejas y guarda una pica afilada tras la puerta.
anchorite_sea hermit safe coast || Lookout || Mirador|m || Somebody keeps a driftwood fire here and knows every sail by its patch. || Alguien mantiene aquí un fuego de maderos del mar y conoce cada vela por su remiendo.
old_field battlefield wary war|border|fort|plains|grass|valley|old|ancient || Field || Campo|m || Ground where the plough still turns up buckles and arrowheads. || Un terreno donde el arado todavía saca hebillas y puntas de flecha.
siege_works battlefield safe walls|fort|war || Earthworks || Trinchera|f || Grassed banks and ditches facing the town, left by someone who waited outside it. || Taludes y zanjas cubiertos de hierba que miran a la población, obra de quien esperó fuera.
mine work wary mine|mountain|underground || Mine || Mina|f || Timbered mouths, spoil heaps and a winch, worked by daylight only. || Bocas entibadas, escombreras y un torno que solo trabaja con luz.
quarry work safe mountain|valley|mine || Quarry || Cantera|f || Steps of cut stone and a few blocks nobody came to haul away. || Escalones de piedra cortada y algunos bloques que nadie vino a llevarse.
fishing work safe coast|river|water|fish !desert || Fishery || Pesquera|f || Stakes, weirs and drying racks, with a shed where the gear is kept. || Estacas, azudes y secaderos, con un cobertizo para los aparejos.
salt_pans work safe coast|desert || Saltpans || Salina|f || Shallow squares that whiten in the sun, raked by families in turn. || Balsas cuadradas que blanquean al sol, rastrilladas por familias por turnos.
woodcamp work safe wood|forest || Clearing || Claro|m || Sawpits, stacked timber and a cook fire that the woodcutters keep alive. || Fosos de aserrar, pilas de madera y un fuego de rancho que los leñadores no dejan morir.
ford crossing safe river || Ford || Vado|m || A broad shallow with marker poles; after rain the poles are all you see. || Un paso ancho y somero con estacas de señal; tras la lluvia solo se ven las estacas.
rope_bridge crossing wary mountain || Footbridge || Pasarela|f || Planks and rope over a gorge, mended with whatever was to hand. || Tablas y cuerdas sobre una garganta, remendadas con lo que había a mano.
causeway crossing wary swamp || Causeway || Calzada|f || Logs laid across the mire, some of them gone soft. || Troncos tendidos sobre el cenagal, algunos ya podridos.
tide_path crossing wary coast || Strand || Arenal|m || A short way across the sand that the sea shuts twice a day. || Un atajo por la arena que el mar cierra dos veces al día.
gallows gallows safe hangs || Gallows || Horca|f || A frame on a bare rise where the road can see it, and the crows that wait there. || Un armazón en un alto pelado, a la vista del camino, y los cuervos que aguardan allí.
plague_ground gallows wary old|ancient || Pit || Fosa|f || A walled plot with no names, where the dead of a bad year were laid together. || Un cercado sin lápidas donde enterraron juntos a los muertos de un año malo.
waterfall nature safe mountain|forest|valley|river !desert || Falls || Cascada|f || A fall loud enough to drown talk, with a dry ledge behind it. || Un salto de agua que ahoga las voces, con una repisa seca detrás.
hot_spring nature safe mountain|underground || Pools || Terma|f || Steaming pools where carters soak sore backs and trade news. || Charcas humeantes donde los carreteros alivian la espalda y cambian noticias.
great_tree nature safe forest|plains|grass|valley !desert || Tree || Árbol|m || A tree so wide that the whole of a wedding party has sheltered under it. || Un árbol tan ancho que una boda entera se ha refugiado debajo.
"""

# conditions || name pattern || patrón. {N} is the noun, {El} its article, {adj} an adjective
NAMES = """
- || The {adj} {N} || {El} {N} {adj}
- || The {N} of Crows || {El} {N} de los Cuervos
- || The {N} of the Three Sisters || {El} {N} de las Tres Hermanas
- || The {N} of the Lame Man || {El} {N} del Cojo
- || The {N} of the Widow || {El} {N} de la Viuda
- || {person}'s {N} || {El} {N} de {person}
- || Old {person}'s {N} || {El} {N} del viejo {person}
- || The {N} of the Seven || {El} {N} de los Siete
- || The {N} Without a Name || {El} {N} sin Nombre
- || The {N} of Ashes || {El} {N} de las Cenizas
- || The {N} of the Broken Wheel || {El} {N} de la Rueda Partida
- || The {N} of the White Hand || {El} {N} de la Mano Blanca
- || The {N} of the Last Candle || {El} {N} de la Última Vela
- || The {N} of the Crooked Stick || {El} {N} del Palo Torcido
- || The {N} of the Magpie || {El} {N} de la Urraca
- || The {N} of the Silent Child || {El} {N} del Niño Callado
- || The {N} of the Two Keys || {El} {N} de las Dos Llaves
- || The {N} of Saint Nobody || {El} {N} de San Nadie
- || The {N} at the Boundary Stone || {El} {N} del Mojón
- || The {N} of Noon || {El} {N} del Mediodía
- || The {N} of the Night Watch || {El} {N} de la Ronda
- || The {N} of Bitter Salt || {El} {N} de la Sal Amarga
- || The {N} of the Red Thread || {El} {N} del Hilo Rojo
- || The {N} of the Pilgrim || {El} {N} del Peregrino
- || The {N} of Small Mercies || {El} {N} de las Ánimas
- forest || The {N} of the Black Firs || {El} {N} de los Abetos Negros
- forest || The {N} Among the Ferns || {El} {N} de los Helechos
- forest || The {N} of the Hollow Beech || {El} {N} del Haya Hueca
- forest || The {N} of the Charcoal Burners || {El} {N} de los Carboneros
- mountain || The {N} Under the Horn || {El} {N} bajo el Cuerno
- mountain || The {N} of the High Scree || {El} {N} del Pedrero Alto
- mountain || The {N} of the Eagle Stair || {El} {N} de la Escalera del Águila
- mountain || The {N} of the Cold Pass || {El} {N} del Puerto Frío
- coast || The {N} of the Gulls || {El} {N} de las Gaviotas
- coast || The {N} of the Black Tide || {El} {N} de la Marea Negra
- coast || The {N} of the Lost Anchor || {El} {N} del Ancla Perdida
- river || The {N} by the Willows || {El} {N} de los Sauces
- river || The {N} of the Ferryman || {El} {N} del Barquero
- river || The {N} at the Bend || {El} {N} del Recodo
- swamp || The {N} of the Frogs || {El} {N} de las Ranas
- swamp || The {N} of the Rotten Stakes || {El} {N} de las Estacas Podridas
- desert || The {N} of the White Bones || {El} {N} de los Huesos Blancos
- desert || The {N} of the Dry Palm || {El} {N} de la Palmera Seca
- desert || The {N} of the Red Sand || {El} {N} de la Arena Roja
- tundra|cold || The {N} of the Long Frost || {El} {N} de la Helada Larga
- tundra|cold || The {N} of the North Wind || {El} {N} del Cierzo
- plains|grass || The {N} of the Tall Grass || {El} {N} de la Hierba Alta
- plains|grass || The {N} of the Lonely Elm || {El} {N} del Olmo Solo
- valley || The {N} at the Valley Head || {El} {N} de la Cabecera
- underground || The {N} of the Dripping Dark || {El} {N} de las Goteras
- farm|village || The {N} Beyond the Threshing Floor || {El} {N} de la Era
- farm|village || The {N} of the Sour Field || {El} {N} del Campo Agrio
- urban|walls || The {N} Outside the Walls || {El} {N} de Extramuros
- travel|trade|post || The {N} of the Ninth Milestone || {El} {N} de la Novena Piedra
- war|border|fort || The {N} of the Fallen Banner || {El} {N} del Pendón Caído
"""

ADJECTIVES = """
- || black || negr[o|a]
- || white || blanc[o|a]
- || red || roj[o|a]
- || grey || gris
- || old || viej[o|a]
- || crooked || torcid[o|a]
- || broken || partid[o|a]
- || silent || callad[o|a]
- || drowned || ahogad[o|a]
- || forgotten || olvidad[o|a]
- || hollow || huec[o|a]
- || bitter || amarg[o|a]
- || cursed || maldit[o|a]
- || lonely || solitari[o|a]
- || burnt || quemad[o|a]
- || sleeping || dormid[o|a]
"""

# category conditions || what is also there || qué más hay
EXTRAS = """
lair !desert !tundra || Fur and feathers catch on the branches round it. || Hay pelo y plumas enganchados en las ramas de alrededor.
lair - || No bird sings within a bowshot. || No canta un pájaro a un tiro de arco.
lair - || Shepherds count their flocks twice after passing. || Los pastores cuentan el rebaño dos veces después de pasar.
lair rural|farm|village || A goat bell lies in the mud at the entrance. || En el barro de la entrada hay un cencerro.
ruin - || Stone robbers have taken the good blocks and left the carved ones. || Los ladrones de piedra se llevaron los sillares buenos y dejaron los labrados.
ruin - || Someone has been digging by the north corner. || Alguien ha estado cavando en la esquina norte.
ruin - || Nettles stand where the floor was. || Las ortigas ocupan lo que fue el suelo.
ruin old|ancient || The writing over the door is in no hand used now. || La inscripción de la puerta está en una letra que ya no se usa.
shrine - || A coin left here is never taken by anyone local. || Nadie de la zona se lleva una moneda dejada allí.
shrine - || On the last day of the month the path is swept. || El último día del mes alguien barre el sendero.
shrine worship || The temple claims it, and the country folk were there first. || El templo lo reclama, pero la gente del campo llegó antes.
haunted - || Children are told not to go, and go. || A los niños se les prohíbe ir, y van.
haunted - || Carters whistle while they pass. || Los carreteros silban al pasar.
haunted - || A knot of rowan has been nailed there, then nailed again. || Alguien clavó allí una rama de serbal, y otra vez encima.
hideout - || A thread tied across the path tells whether someone came. || Un hilo tendido en el sendero avisa de si ha pasado alguien.
hideout - || The nearest farm sells more bread than its family could eat. || La granja más cercana vende más pan del que su familia podría comer.
hermit - || Visitors leave their weapons at a post by the path. || Las visitas dejan las armas en un poste junto a la senda.
hermit - || There is always a second bowl set out. || Siempre hay un segundo cuenco puesto.
battlefield - || A leaning stone lists names that rain has nearly taken. || Una piedra inclinada guarda nombres que la lluvia casi ha borrado.
battlefield - || The grass grows thicker in long straight lines. || La hierba crece más espesa en largas líneas rectas.
work - || On rest days it is left to the dogs. || Los días de descanso queda para los perros.
work - || A tally board shows whose turn it is. || Una tabla de muescas dice a quién le toca.
crossing - || A cairn marks where the last one to misjudge it was found. || Un montón de piedras señala dónde apareció el último que calculó mal.
gallows - || Nobody builds within sight of it. || Nadie construye a la vista del lugar.
nature - || Lovers and tax dodgers both know the way. || Se saben el camino los enamorados y los que no pagan tributo.
"""

# category level conditions || the danger || el peligro
DANGERS = """
lair wary - || Whatever lives there defends its young. || Lo que vive allí defiende a sus crías.
lair wary - || It runs from a crowd and not from one person. || Huye de un grupo, no de una persona sola.
lair wary - || It hunts at dusk; by noon the place is quiet. || Caza al atardecer; a mediodía el sitio está tranquilo.
lair deadly - || It has killed grown people, and more than once. || Ha matado a gente adulta, y más de una vez.
lair deadly - || Spears alone will not stop it. || Las lanzas solas no lo detienen.
lair deadly - || Those who went to finish it came back fewer. || Los que fueron a acabar con ello volvieron menos.
ruin safe - || Loose stones are the only danger. || El único peligro son las piedras sueltas.
ruin safe - || Safe by day; watch where you put your feet. || Seguro de día; cuidado con dónde se pisa.
ruin wary - || The floors are rotten over deep cellars. || Los suelos están podridos sobre sótanos hondos.
ruin wary - || Squatters take badly to visitors. || Quien se ha instalado allí no recibe bien las visitas.
ruin wary - || A wall comes down every winter, and not always an empty corner. || Cada invierno cae un muro, y no siempre en un rincón vacío.
shrine safe - || None, so long as nothing is taken. || Ninguno, mientras no se coja nada.
shrine safe - || Only the walk. || Solo la caminata.
shrine safe - || Pilgrims are left alone there by old custom. || Por vieja costumbre, allí no se molesta a nadie.
shrine wary - || The climb is worse than it looks, and the wind worse still. || La subida es peor de lo que parece, y el viento peor aún.
haunted wary - || People come back shaken and unable to say why. || La gente vuelve temblando y sin saber explicar por qué.
haunted wary - || Those who sleep there dream the same dream for a week. || Quien duerme allí sueña lo mismo toda la semana.
haunted wary - || It is easy to lose half a day without noticing. || Es fácil perder media jornada sin darse cuenta.
haunted deadly - || People have walked into it and not walked out. || Ha entrado gente que no ha salido.
haunted deadly - || What calls there knows how to sound like family. || Lo que llama desde allí sabe imitar la voz de los tuyos.
hideout safe - || Friendly enough to those who saw nothing. || Amables con quien no ha visto nada.
hideout wary - || Strangers are followed home. || A los forasteros se les sigue hasta casa.
hideout wary - || A knife in the ribs, if you arrive unannounced with the watch behind you. || Una navaja en las costillas para quien llegue sin avisar y con la guardia detrás.
hideout deadly - || They rob first and leave no witness who can name them. || Roban primero y no dejan a nadie que pueda nombrarlos.
hideout deadly - || Armed, hungry and too many for a patrol of four. || Van armados, tienen hambre y son demasiados para una ronda de cuatro.
hermit safe - || None; though the advice may sting. || Ninguno, aunque los consejos pueden escocer.
hermit safe - || The dog barks more than it bites. || El perro ladra más que muerde.
battlefield safe - || Nothing but twisted ankles in old ditches. || Nada más que tobillos torcidos en las zanjas.
battlefield wary - || Scavengers dig there and do not like to be seen. || Allí escarban rapiñadores que no quieren ser vistos.
battlefield wary - || Rusted points lie just under the turf. || Hay puntas oxidadas a ras de hierba.
work safe - || The usual knocks of honest work. || Los golpes corrientes del oficio.
work safe - || Foremen dislike idle visitors. || A los capataces no les gustan los mirones.
work wary - || Falls of rock and bad air in the lower galleries. || Desprendimientos y aire malo en las galerías bajas.
crossing safe - || Easy in summer, treacherous after rain. || Fácil en verano, traicionero tras la lluvia.
crossing wary - || A slip there is seldom a small one. || Un resbalón allí rara vez es poca cosa.
crossing wary - || Carts are lost there every year. || Todos los años se pierde allí algún carro.
gallows safe - || None but the smell and the company of those who come to look. || Ninguno, salvo el olor y la compañía de quienes van a mirar.
gallows wary - || Disturbing the ground is said to bring the fever back. || Se dice que remover la tierra trae de vuelta las fiebres.
nature safe - || Nothing worse than a turned ankle. || Nada peor que un tobillo torcido.
nature safe - || Quiet; the sort of place where bargains are struck. || Tranquilo; de esos sitios donde se cierran tratos.
marker safe - || Nothing that a careful traveller cannot manage. || Nada que no resuelva un viajero con cuidado.
marker safe - || Safe enough by daylight and in company. || Bastante seguro de día y en compañía.
marker wary - || Go armed, or go with somebody who knows the way. || Conviene ir armado o con quien conozca el camino.
marker wary - || Ask at the last house before going further. || Mejor preguntar en la última casa antes de seguir.
marker deadly - || People who go alone are not expected back. || A quien va solo no se le espera de vuelta.
marker deadly - || It is no place for the untrained. || No es sitio para gente sin oficio de armas.
"""

# category conditions || for the game master || para el máster
SECRETS = """
lair - || The beast is real, but the last two it is blamed for were killed by a person. || La bestia existe, pero a los dos últimos que se le achacan los mató una persona.
lair - || There are young in there, and someone in town would pay well for one alive. || Dentro hay crías, y alguien en el pueblo pagaría bien por una viva.
lair - || It is old and nearly blind; it can be driven off with noise and fire. || Es un animal viejo y casi ciego; se le puede espantar con ruido y fuego.
lair - || Under the bedding of bones lies a courier's satchel, still sealed. || Bajo el lecho de huesos hay la bolsa de un mensajero, todavía lacrada.
lair - || Nothing lives there now: a family keeps the tracks fresh to guard what they hid. || Ahí ya no vive nada: una familia renueva las huellas para guardar lo que escondió.
ruin - || The locked part was opened from inside not long ago. || La parte cerrada se abrió desde dentro no hace mucho.
ruin - || The last owners' deed is still there, and it would unsettle a good family in town. || Allí sigue la escritura de los últimos dueños, que inquietaría a una buena familia del lugar.
ruin - || It is stored with grain bought cheap and waiting for a hungry month. || Se guarda grano comprado barato a la espera de un mes de hambre.
ruin - || A stair behind the fallen chimney goes much deeper than the building ever stood high. || Una escalera tras la chimenea caída baja mucho más de lo que subió nunca el edificio.
shrine - || The figure inside is not the one people think; it was swapped two generations ago. || La figura de dentro no es la que la gente cree; la cambiaron hace dos generaciones.
shrine - || Messages are left under the offering bowl for someone who collects them at night. || Bajo el cuenco de las ofrendas se dejan recados que alguien recoge de noche.
shrine - || The keeper skims the offerings and is owed money by the wrong people. || Quien lo cuida sisa las ofrendas y le deben dinero quienes no conviene.
shrine - || The ground answers: an oath sworn there does bind. || El sitio responde: un juramento hecho allí obliga de verdad.
haunted - || The voices are two living people who want the place left alone. || Las voces son dos personas vivas que quieren que nadie se acerque.
haunted - || It is a true ghost, and it asks only for one name to be said aloud. || Es un fantasma de verdad y solo pide que se diga un nombre en voz alta.
haunted - || Bad air from the ground makes people see what they fear. || Un aire malsano que sale de la tierra hace ver a cada uno lo que teme.
haunted - || The dead there guard a child's grave that somebody means to move. || Los muertos guardan la tumba de una criatura que alguien pretende trasladar.
hideout - || A member of the watch takes a share and warns them a day ahead. || Alguien de la guardia se lleva su parte y avisa con un día de antelación.
hideout - || The chief wants out and would sell the others for a pardon. || Quien manda quiere dejarlo y vendería a los demás a cambio de un perdón.
hideout - || What they move is medicine, and half the town depends on it. || Lo que mueven son remedios, y medio pueblo depende de ello.
hermit - || The hermit held high office once and is still being looked for. || Quien vive allí tuvo un alto cargo y todavía lo están buscando.
hermit - || The quiet life is a cover: every traveller gets counted and reported. || La vida retirada es una tapadera: cuenta a cada viajero y da parte.
hermit - || The hermit knows where a lost heir went, and has promised silence. || Sabe adónde fue un heredero perdido y ha jurado callar.
battlefield - || The pay chest of the beaten side was never recovered and lies a few paces off the stone. || El arca de las pagas del bando vencido nunca apareció y está a pocos pasos de la piedra.
battlefield - || The story told of that day turns the names of the brave and the deserters about. || Lo que se cuenta de aquel día cambia los nombres de los valientes por los de los desertores.
work - || The accounts hide a second vein, or a second catch, that pays no tax. || Las cuentas ocultan otra veta, u otra pesca, que no paga tributo.
work - || Somebody is loosening what holds it up, so that the price of the place will fall. || Alguien está aflojando lo que lo sostiene para que baje el precio del lugar.
crossing - || The markers have been moved on purpose, and there is salvage to be had after each accident. || Han movido las señales a propósito, y tras cada accidente hay quien recoge la carga.
gallows - || One of those buried there left a confession that clears another, still alive. || Uno de los enterrados dejó una confesión que exculpa a otra persona que sigue viva.
nature - || Behind it there is a dry chamber where someone has been living since spring. || Detrás hay una cámara seca donde alguien vive desde la primavera.
marker - || What the common talk says is half of it; the other half is being paid for in silence. || Lo que se cuenta es la mitad; la otra mitad la están pagando para que no se sepa.
marker - || Someone in town has a map of it with a second entrance drawn in. || Alguien del pueblo tiene un plano con una segunda entrada dibujada.
marker - || The last party to go there did not report all that they found. || La última cuadrilla que fue no contó todo lo que encontró.
"""

# marker type, category, level || the line in the town's voice || la línea en la voz del pueblo
MARKERS = """
volcanoes nature deadly || A mountain that smokes, and the old people watch which way. || Una montaña que humea, y los viejos se fijan hacia dónde va el humo.
hot-springs nature safe || Warm water out of the ground, good for bones and gossip. || Agua caliente que brota del suelo, buena para los huesos y las habladurías.
water-sources nature safe || Water that people trust when other water fails. || Un agua de la que se fían cuando falla la demás.
mines work wary || Men go down there for wages and come up the colour of the rock. || Allí se baja por un jornal y se sube del color de la roca.
bridges crossing safe || The dry way over, and everyone who matters crosses it. || El paso en seco, por el que cruza todo el que importa.
inns hermit safe || A roof, a fire and more news than is good for anyone. || Techo, lumbre y más noticias de las que convienen.
lighthouses work safe || A light kept for those still at sea. || Una luz que se mantiene por los que siguen en la mar.
waterfalls nature safe || Water that falls with a noise heard before it is seen. || Un agua que cae con un estruendo que se oye antes de verla.
battlefields battlefield wary || Ground where many fell, and where the plough goes carefully. || Un suelo donde cayeron muchos y por el que el arado pasa con cuidado.
dungeons ruin deadly || Cells and stairs under the earth that somebody built to keep things in. || Celdas y escaleras bajo tierra que alguien hizo para encerrar cosas.
lake-monsters lair deadly || Something in the lake that fishermen do not name aloud. || Algo en el lago que los pescadores no nombran en voz alta.
sea-monsters lair deadly || Something in those waters that sailors pay to sail around. || Algo en esas aguas que los marineros pagan por rodear.
hill-monsters lair deadly || Something in the hills that has its own ideas about who may pass. || Algo en los cerros que tiene sus propias ideas sobre quién puede pasar.
sacred-mountains shrine wary || A height that is prayed to, and climbed with bare head. || Una altura a la que se reza y a la que se sube descubierto.
sacred-forests shrine safe || A wood where nothing is cut without asking. || Un bosque donde no se corta nada sin pedir permiso.
sacred-pineries shrine safe || Pines older than any family, left in peace. || Pinos más viejos que cualquier linaje, a los que se deja en paz.
sacred-palm-groves shrine safe || Palms that nobody strips, though the dates would sell. || Palmeras que nadie despoja, aunque los dátiles se venderían bien.
brigands hideout deadly || A band that lives off the road and knows it better than the guard. || Una cuadrilla que vive del camino y lo conoce mejor que la guardia.
pirates hideout deadly || Sails that show up where no sail should wait. || Velas que aparecen donde ninguna debería estar esperando.
statues ruin safe || A figure in stone whose name some still argue about. || Una figura de piedra por cuyo nombre aún se discute.
ruins ruin wary || What is left of walls that once thought themselves lasting. || Lo que queda de unos muros que se creyeron para siempre.
libraries shrine safe || Shelves of old writing, opened to those who ask politely. || Estantes de escritura antigua que se abren a quien lo pide con respeto.
circuses hermit safe || Tumblers and beasts in wagons, here until the money runs out. || Volatineros y fieras en carros, hasta que se acabe el dinero.
jousts work wary || Lists where lances break and purses change hands. || Una liza donde se rompen lanzas y cambian de mano las bolsas.
fairs work safe || Stalls, music and sharp dealing while it lasts. || Puestos, música y tratos afilados mientras dura.
customs-houses work safe || Where the cart is opened and the toll is counted. || Donde se abre el carro y se cuenta el portazgo.
guild-halls work safe || A hall where a trade keeps its rules and its quarrels. || Una casa donde un oficio guarda sus reglas y sus pleitos.
merchant-houses work safe || A counting house whose word is good a long way off. || Una casa de comercio cuya firma vale muy lejos.
canoes crossing safe || Boats drawn up on the bank for whoever can paddle. || Canoas varadas en la orilla para quien sepa remar.
migration nature safe || The season of the herds, when the ground itself seems to move. || El paso de los rebaños salvajes, cuando parece que se mueve la tierra.
dances shrine safe || A gathering where people dance until the old songs are done. || Una reunión donde se baila hasta que se acaban los cantos viejos.
mirage haunted wary || Water and towers that step back as you walk to them. || Agua y torres que retroceden según te acercas.
caves ruin wary || A mouth in the rock that breathes cold. || Una boca en la roca que respira frío.
portals haunted deadly || A doorway with no house, and nobody agrees where it leads. || Un umbral sin casa, y nadie se pone de acuerdo sobre adónde lleva.
rifts haunted deadly || A tear where the air looks wrong and things come through. || Un desgarrón donde el aire se ve mal y por donde salen cosas.
disturbed-burials haunted wary || Graves opened, and not by the families. || Tumbas abiertas, y no por las familias.
necropolises haunted wary || A town of the dead, larger than some towns of the living. || Una ciudad de difuntos, mayor que algunas de vivos.
encounters haunted wary || A spot where travellers keep having meetings they cannot explain. || Un paraje donde a los viajeros les siguen pasando encuentros que no se explican.
battle battlefield wary || A field that the chronicle remembers and the crows did first. || Un campo que recuerda la crónica y que antes conocieron los cuervos.
other haunted wary || A place that the neighbours point to and do not explain. || Un sitio que la gente del lugar señala sin dar explicaciones.
"""

# The lair of the beast on the notice board: {beast} is its animal
NOTICE_LAIR = (
    "Fresh tracks and dragged fleeces show that {beast} has been lying up here.",
    "Huellas frescas y vellones arrastrados delatan que aquí se ha estado echando {beast}.",
)

# How a place ties to the rest of the lore
TIE_NOTICE = (
    'This is where the notice "{title}" leads.',
    "Hasta aquí lleva el anuncio «{title}».",
)

TIE_LEGEND = (
    "They say the old story of {place} began here.",
    "Dicen que la vieja historia {de_place} empezó aquí.",
)

TIE_HISTORY = (
    "It is the ground of the fighting that the town still tells of {when}.",
    "Es el terreno de los combates que el pueblo todavía recuerda {when}.",
)

TIE_BATTLE = (
    "Here was fought {name}, in the year {year}.",
    "Aquí se libró la batalla que llaman {name}, en el año {year}.",
)

TIE_WAR = (
    "Here was fought {name}, in the year {year}, during {war}.",
    "Aquí se libró la batalla que llaman {name}, en el año {year}, durante la contienda {war}.",
)

TIE_DEITY = (
    "It is held sacred to {deity}, and the faithful of the town walk out to it on feast days.",
    "Está consagrado a {deity}, y los fieles del pueblo peregrinan hasta allí en las fiestas.",
)

TIE_FAITH = (
    "The clergy of the town look after it and lead a procession out once a year.",
    "Lo cuida el clero del pueblo, que sale en procesión hasta allí una vez al año.",
)

TIE_GOOD = (
    "This is where the town's trade in {good} begins.",
    "De aquí sale el género con el que comercia el pueblo: {good}.",
)
