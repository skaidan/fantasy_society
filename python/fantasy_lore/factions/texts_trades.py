"""Phrase, names, goals and methods of the kinds of faction of those bound by a trade or a service.

Read by ``new_kinds``, which tells the format.
"""

TEXT_TRADES = """\
[artists phrase]
a circle of artists and musicians || un círculo de artistas y músicos

[artists names]
The Painted Door || La Puerta Pintada
The Cracked Fiddle || El Violín Rajado
The Brush and Bow || El Pincel y el Arco
The Singers of the Back Room || Los Cantores de la Trastienda
The Seven Strings || Las Siete Cuerdas
The Chalk Hands || Las Manos de Tiza
The Midnight Easel || El Caballete de Medianoche
The Players of the Crooked Stage || Los Comediantes del Tablado Torcido
The Whistling Kettle || El Hervidor Silbón
The Friends of the Open Window || Los Amigos de la Ventana Abierta
The Carvers of the Long Table || Los Tallistas de la Mesa Larga
The Ink-Stained Brotherhood || La Cofradía Manchada de Tinta
The Painters of the Warm Light || Los Pintores de la Luz Cálida
The Tuneful Rabble || La Chusma Melodiosa
The Drum and Drone || El Tambor y el Zumbido
The Third Verse || El Tercer Verso
The Clay-Fingered Company || La Compañía de los Dedos de Arcilla
The Lute and Lantern || El Laúd y el Farol
The Loud Quiet || El Silencio Ruidoso
The Merry Wanderers of the Fair || Los Alegres Vagabundos de la Feria
The Gilded Frame || El Marco Dorado
The Glass-Blowers' Chorus || El Coro de los Soplavidrios
The Little Masterpiece || La Pequeña Obra Maestra
The Weavers of Song || Las Tejedoras de Canciones
The Rhymers' Table || La Mesa de los Rimadores
The Dancing Shadows || Las Sombras Danzantes
The Colour Grinders || Los Molederos de Color
The Reed and Rattle || La Caña y el Sonajero
The Lyre in the Attic || La Lira del Desván
The Poor Man's Orchestra || La Orquesta del Hombre Pobre
The Bright Brushes || Los Pinceles Brillantes
The Painters of the Last Wall || Los Pintores del Último Muro
The Good Ear || El Buen Oído
The Society of the Unfinished || La Sociedad de lo Inacabado
The Round of Voices || La Ronda de Voces
The Wandering Sketchbook || El Cuaderno Errante
The Golden Pipe || La Flauta Dorada
The Cheeky Ballad Company || La Compañía de la Balada Descarada
The Mask Makers of the Fair || Los Fabricantes de Máscaras de la Feria
The Easel and the Anvil || El Caballete y el Yunque

[artists]
# money
money | win a commission from the richest house in the settlement || ganar un encargo de la casa más rica del lugar
money | earn enough from the harvest feast to survive the winter || ganar con la fiesta de la cosecha lo bastante para pasar el invierno
money | keep patrons from paying in promises and flattery || evitar que los mecenas paguen con promesas y halagos
money | find a buyer abroad for the circle's finest works || encontrar en el extranjero un comprador para las mejores obras del círculo
money | pay for a fine set of instruments before the next season || pagar un buen juego de instrumentos antes de la próxima temporada
money | agree a fair price for portraits so that nobody undersells the rest || acordar un precio justo por los retratos para que nadie malvenda a los demás
money | open a fund that feeds an artist in a lean year || abrir un fondo que alimente a un artista en un año flaco
money | win the right to play at weddings for a good fee || ganar el derecho a tocar en las bodas por una buena paga
# land
land | win a large room where the circle can paint and rehearse || conseguir una sala amplia donde el círculo pueda pintar y ensayar
land | rent the old barn at the edge of town for rehearsals || alquilar el viejo granero a las afueras para los ensayos
land | claim the empty square for the summer dances || reclamar la plaza vacía para los bailes de verano
land | keep a landlord from raising the rent on the studios || impedir que un casero suba el alquiler de los estudios
land | find a quiet garden where songs can be written in peace || encontrar un jardín tranquilo donde escribir canciones en paz
land | decorate the bare front of a house on the main street with a great painting || decorar la fachada desnuda de una casa de la calle mayor con una gran pintura
# faith
faith | paint a new altar piece that will bring pilgrims to the temple || pintar un nuevo retablo que traiga peregrinos al templo
faith | compose the hymn for the feast of the settlement's patron || componer el himno para la fiesta del patrón del lugar
faith | carve the saints of the temple door anew || tallar de nuevo los santos de la puerta del templo
faith | sing at the festival of lights for the first time in years || cantar en la fiesta de las luces por primera vez en años
faith | persuade the priests to forgive a bold painting of the old tales || persuadir a los sacerdotes de que perdonen un atrevido cuadro de los viejos relatos
faith | write a song that the whole congregation can join || escribir una canción que toda la congregación pueda cantar
# order
order | settle who is the finest painter of the settlement once and for all || decidir de una vez por todas quién es el mejor pintor del lugar
order | set the rules for the next contest of singers || fijar las reglas del próximo concurso de cantores
order | stop apprentices from copying the circle's best designs || impedir que los aprendices copien los mejores diseños del círculo
order | agree who plays first at the great feast without a quarrel || acordar quién toca primero en la gran fiesta sin pelear
order | forbid members to sell the same work twice || prohibir a los miembros vender dos veces la misma obra
order | keep the circle from splitting into two over a matter of taste || evitar que el círculo se parta en dos por una cuestión de gusto
# secrets
secrets | find out who painted the portrait that mocks the lord || averiguar quién pintó el retrato que se burla del señor
secrets | learn the name of the unknown songwriter whose tunes spread || conocer el nombre del compositor anónimo cuyas melodías se extienden
secrets | discover the technique of a rival's famous colour || descubrir la técnica del famoso color de un rival
secrets | keep the real author of a hit song from being punished || evitar que castiguen al verdadero autor de una canción de éxito
secrets | find the lost score of an old master || encontrar la partitura perdida de un viejo maestro
secrets | learn what a patron truly thinks of the circle's work || saber qué piensa de verdad un mecenas de la obra del círculo
# folk
folk | teach the children of the poor to sing and draw || enseñar a cantar y a dibujar a los hijos de los pobres
folk | bring music to the streets on every feast day || llevar música a las calles cada día de fiesta
folk | make the dreary alleys brighter with painted doors || alegrar los callejones tristes con puertas pintadas
folk | win the town's love with a play about its own history || ganarse el cariño del pueblo con una obra sobre su propia historia
folk | give the old and the sick a concert they cannot reach themselves || dar a los ancianos y enfermos un concierto al que no pueden acudir
folk | gather every singer of the settlement into one great chorus || reunir a todos los cantores del lugar en un gran coro
# private
!secrets | write a song so cruel that a rival is driven from town || escribir una canción tan cruel que un rival se vea obligado a irse del pueblo
!money | copy a rival's finest painting and sell it as an original || copiar el mejor cuadro de un rival y venderlo como original
!secrets | spread the rumour that a rival has stolen from a master || difundir el rumor de que un rival ha robado a un maestro
!order | sabotage the instruments of a rival band before the big night || sabotear los instrumentos de una banda rival antes de la gran noche
!secrets | draw a cruel caricature of the lord and hang it by night || dibujar una caricatura cruel del señor y colgarla de noche
!money | bribe the judge of the next contest so that the circle wins || sobornar al juez del próximo concurso para que gane el círculo
!order | drive a talented rival out of work by lying to patrons || dejar sin trabajo a un rival con talento mintiendo a los mecenas
!secrets | get a copy of a patron's private letters and read them aloud || conseguir copia de las cartas privadas de un mecenas y leerlas en voz alta

[artists methods]
painting over the faded murals of the old houses with bright ones || pintando encima de los desvaídos murales de las casas viejas otros más vivos
singing in the street until a patron stops to listen || cantando en la calle hasta que un mecenas se detiene a escuchar
playing at every wedding and funeral of the settlement || tocando en cada boda y funeral del lugar
hanging paintings on the doors of the houses that pay || colgando cuadros en las puertas de las casas que pagan
keeping a sketchbook that records every face in town || guardando un cuaderno de bocetos con cada cara del pueblo
holding contests where the crowd picks the winner || celebrando concursos en los que el público elige al ganador
writing songs about the lords and the poor alike || escribiendo canciones sobre los señores y sobre los pobres por igual
carving small figures for sale at every fair || tallando figuritas para vender en cada feria
teaching apprentices in exchange for their labour || enseñando a aprendices a cambio de su trabajo
meeting every week to read new verses aloud || reuniéndose cada semana para leer versos nuevos en voz alta
travelling from village to village with a cart full of instruments || viajando de aldea en aldea con un carro lleno de instrumentos
making masks and costumes for every feast day || haciendo máscaras y disfraces para cada día de fiesta
trading paintings for food and lodging when coin is scarce || cambiando cuadros por comida y alojamiento cuando escasean las monedas
inviting the powerful to a private evening of songs || invitando a los poderosos a una velada privada de canciones
painting a likeness of the lord that flatters and warns at once || pintando un retrato del señor que a la vez adula y advierte
stealing a good tune from a passing traveller || robando una buena melodía a un viajero de paso
sharing a studio between three or four hands || compartiendo un estudio entre tres o cuatro manos
copying out the words of a song for everyone who asks || copiando la letra de una canción para todo el que la pida
rehearsing in the open air so that the town can listen || ensayando al aire libre para que el pueblo escuche
adding a new verse to a ballad after every great event || añadiendo un verso nuevo a una balada tras cada gran suceso
sketching the faces of travellers in exchange for a meal || dibujando el rostro de los viajeros a cambio de una comida
drawing a lively crowd with a drum and a tambourine || atrayendo a una multitud animada con un tambor y una pandereta
sharing paints and brushes among the poorest of the circle || compartiendo pinturas y pinceles entre los más pobres del círculo
keeping a standing offer for the best new song || manteniendo un premio permanente para la mejor canción nueva
buying oil and pigments in bulk to save money || comprando aceite y pigmentos al por mayor para ahorrar
setting local rhymes to old, well-known tunes || poniendo rimas locales a melodías viejas y conocidas
dancing in the square after a fine harvest || bailando en la plaza después de una buena cosecha
tuning its instruments in public so that people gather || afinando sus instrumentos en público para que la gente se junte
pinning verses mocking the powerful on the doors at night || clavando de noche en las puertas versos que se burlan de los poderosos
promising each patron the best work of the season || prometiendo a cada mecenas la mejor obra de la temporada
giving the oldest member the first choice of a commission || dando al miembro más viejo la primera elección de un encargo
praising each other's work loudly in front of buyers || elogiando a gritos la obra de los demás ante los compradores
giving a free concert whenever a rival gains too much fame || dando un concierto gratis cuando un rival gana demasiada fama
making statues of clay for a quiet corner of the street || haciendo estatuas de barro para un rincón tranquilo de la calle
bringing back old songs that the elders still remember || recuperando viejas canciones que los ancianos aún recuerdan
turning every misfortune of the town into a play || convirtiendo cada desgracia del pueblo en una obra de teatro
quarrelling in public about taste and making peace in the tavern || discutiendo en público sobre gustos y haciendo las paces en la taberna
selling cheap copies of its best paintings to the poor || vendiendo copias baratas de sus mejores cuadros a los pobres
keeping a barrel of cider for every long rehearsal || guardando un barril de sidra para cada ensayo largo
hanging lanterns of coloured paper for the feasts || colgando farolillos de papel de colores para las fiestas
helping a grieving family with a song for the dead || ayudando a una familia en duelo con una canción para el difunto
coaxing a shy genius to show the circle a hidden work || convenciendo a un genio tímido de que muestre su obra al círculo

[healers phrase]
an order of healers and herbalists || una orden de sanadores y herbolarios

[healers names]
The Green Hands || Las Manos Verdes
The Order of the Mortar and Pestle || La Orden del Mortero y la Mano
The Sisters of the Willow Bark || Las Hermanas de la Corteza de Sauce
The Gatherers of the Dew || Los Recolectores del Rocío
The Patient Poultice || El Cataplasma Paciente
The Brothers of the Bitter Root || Los Hermanos de la Raíz Amarga
The Keepers of the Little Garden || Los Guardianes del Huertecillo
The Open Sickroom || La Enfermería Abierta
The Fellowship of the Steady Hand || La Hermandad de la Mano Firme
The Honey and Vinegar Society || La Sociedad de la Miel y el Vinagre
The Healers of the Quiet Night || Los Sanadores de la Noche Tranquila
The Drying Rack || El Secadero
The Order of the Seven Herbs || La Orden de las Siete Hierbas
The White Apron Brothers || Los Hermanos del Delantal Blanco
The Folk of the Fever Bed || La Gente del Lecho de Fiebre
The Garlic and Rue Company || La Compañía del Ajo y la Ruda
The Lamp of the Sickbed || La Lámpara del Lecho del Enfermo
The Apothecaries of the Road || Los Boticarios del Camino
The Tenders of the Old Roots || Los Cuidadores de las Viejas Raíces
The Sisters of the Cool Cloth || Las Hermanas del Paño Fresco
The Brothers of the Healing Springs || Los Hermanos de las Fuentes Sanadoras
The Society of the Poppy and Sage || La Sociedad de la Amapola y la Salvia
The Bone-Setters' Fellowship || La Cofradía de los Componedores de Huesos
The Midwives of the Moon || Las Parteras de la Luna
The Gentle Needle || La Aguja Suave
The Order of the Clean Water || La Orden del Agua Limpia
The Pallet Keepers || Los Guardianes del Jergón
The Friends of the Fevered || Los Amigos de los Afiebrados
The Herb-Wives' Table || La Mesa de las Herbolarias
The Salve and Splint || El Ungüento y la Tablilla
The Morning Dose || La Dosis de la Mañana
The Brotherhood of the Cure || La Cofradía de la Cura
The Bedside Society || La Sociedad de la Cabecera
The Lantern Over the Sickroom || El Farol sobre la Enfermería
The Brewers of the Bitter Draught || Los Preparadores del Trago Amargo
The Companions of the Last Comfort || Los Compañeros del Último Alivio
The Tea and Tincture Circle || El Corro del Té y la Tintura
The Seekers of the Right Remedy || Los Buscadores del Remedio Justo
The Elder-Flower Fellowship || La Hermandad de la Flor del Saúco
The Hands That Mend || Las Manos que Remedian
The Thyme Brothers || Los Hermanos del Tomillo

[healers]
# money
money | set a fair price for remedies so that the poor can afford them || fijar un precio justo para los remedios para que los pobres puedan pagarlos
money | collect the fees that rich patients still owe for their cures || cobrar las cuotas que los pacientes ricos aún deben por sus curas
money | buy rare herbs from travelling traders at a fair price || comprar hierbas raras a los comerciantes ambulantes a un precio justo
money | raise a fund that treats the poorest for nothing || reunir un fondo que atienda gratis a los más pobres
money | stop quacks from selling useless potions at a high price || impedir que los charlatanes vendan pociones inútiles a precio alto
money | pay for glass bottles and clean cloth for the sickroom || pagar frascos de vidrio y paño limpio para la enfermería
money | win a yearly gift from a rich family grateful for a cure || conseguir un donativo anual de una familia rica agradecida por una cura
# land
land | plant a larger garden of herbs behind the old house || plantar un huerto de hierbas mayor detrás de la vieja casa
land | win a plot beside the water where the best herbs grow || ganar una parcela junto al agua donde crecen las mejores hierbas
land | find a cool, clean room for a new sickroom || encontrar una sala fresca y limpia para una nueva enfermería
land | keep farmers from ploughing the meadow where the healing flowers bloom || impedir que los labradores aren el prado donde florecen las flores curativas
land | claim a hillside where wild herbs grow for the use of all || reclamar una ladera donde crecen hierbas silvestres para uso de todos
land | build a drying shed for the harvest of herbs || construir un cobertizo para secar la cosecha de hierbas
# faith
faith | have the temple bless the herbs before every cure || lograr que el templo bendiga las hierbas antes de cada cura
faith | pray beside every bed where a patient is dying || rezar junto a cada cama donde un enfermo agoniza
faith | keep the feast of the order's patron of healing || mantener la fiesta del patrón de la orden, protector de los sanadores
faith | persuade the priests that healing and prayer may go hand in hand || persuadir a los sacerdotes de que curar y rezar pueden ir de la mano
faith | find the holy spring whose water is said to cure the sick || encontrar el manantial sagrado cuya agua dicen que cura a los enfermos
faith | answer the preacher who calls their remedies witchcraft || responder al predicador que llama brujería a sus remedios
# order
order | agree on a single rule of care for all members || acordar una sola regla de cuidado para todos los miembros
order | have the quacks of the settlement forbidden to practise || conseguir que se prohíba ejercer a los charlatanes del lugar
order | train new healers with a clear order of lessons || formar a nuevos sanadores con un orden claro de lecciones
order | set up a watch that reports each sudden illness to the order || organizar una guardia que informe a la orden de cada enfermedad súbita
order | settle who among the members may prescribe strong drugs || decidir quién entre los miembros puede recetar medicinas fuertes
order | forbid the sale of herbs by anyone who is not a member || prohibir la venta de hierbas a quien no sea miembro
# secrets
secrets | guard the recipe for the best fever cure || guardar la receta de la mejor cura para la fiebre
secrets | learn what the quack across the street puts in the tonic || averiguar qué pone en el tónico el charlatán de enfrente
secrets | find the lost book of an old healer of the region || encontrar el libro perdido de un viejo sanador de la región
secrets | trace the source of a sickness that returns every spring || rastrear el origen de una enfermedad que vuelve cada primavera
secrets | keep the names of the sick from gossips || mantener los nombres de los enfermos lejos de los chismosos
secrets | discover which weed makes the best sleeping draught || descubrir qué hierba da la mejor poción para dormir
# folk
folk | tend to the poor in the lanes where no physician goes || atender a los pobres de los callejones donde no llega ningún médico
folk | teach mothers how to keep a sick child clean and warm || enseñar a las madres a mantener limpio y abrigado a un niño enfermo
folk | stop a fever from spreading from house to house || impedir que una fiebre se extienda de casa en casa
folk | open the sickroom to anyone who needs it, rich or poor || abrir la enfermería a todo el que la necesite, rico o pobre
folk | train the village midwives to deal with a hard birth || adiestrar a las parteras del pueblo para un parto difícil
folk | bring cheer to the old and sick with a visit each week || alegrar a los ancianos y enfermos con una visita semanal
# private
!secrets | expose a rival healer who has been selling false cures || desenmascarar a un sanador rival que vende curas falsas
!money | ruin a quack who has taken the order's patients || arruinar a un charlatán que se ha llevado a los pacientes de la orden
!secrets | hide the true cause of a death from the family || ocultar a la familia la verdadera causa de una muerte
!order | steal a rival's recipe and claim it as the order's own || robar la receta de un rival y presentarla como propia de la orden
!secrets | keep a patient's confession from reaching the priest || evitar que la confesión de un paciente llegue al sacerdote
!money | raise the price of a cure when a rich man is desperate || subir el precio de una cura cuando un rico está desesperado
!order | blame a failed cure on the patient's own foolishness || culpar del fracaso de una cura a la necedad del propio paciente
!secrets | conceal a sickness that could empty the settlement's feast || ocultar una enfermedad que podría vaciar la fiesta del lugar

[healers methods]
brewing a bitter tea of willow bark for every fever || preparando un té amargo de corteza de sauce para cada fiebre
growing herbs in a garden behind a locked gate || cultivando hierbas en un huerto tras una verja cerrada
visiting the sick in their own beds before dawn || visitando a los enfermos en sus propias camas antes del alba
keeping a record of every cure and every failure || llevando un registro de cada cura y de cada fracaso
mixing salves of beeswax, lard and herbs || mezclando ungüentos de cera de abeja, manteca y hierbas
gathering plants only on the right day of the moon || recogiendo plantas solo en el día justo de la luna
boiling every cloth before it touches a wound || hirviendo cada paño antes de que toque una herida
teaching apprentices to tell one plant from another || enseñando a los aprendices a distinguir una planta de otra
holding the sick child while the mother rests || sosteniendo al niño enfermo mientras la madre descansa
writing each recipe in a book that only members may read || escribiendo cada receta en un libro que solo los miembros pueden leer
sharing news of every sickness among the members || compartiendo entre los miembros las noticias de cada enfermedad
trading herbs with healers of other villages || cambiando hierbas con sanadores de otras aldeas
visiting sick strangers who have nobody else || visitando a los forasteros enfermos que no tienen a nadie
keeping the sickroom clean and the window open || manteniendo limpia la enfermería y abierta la ventana
asking only small gifts of eggs or bread for a cure || pidiendo solo pequeños regalos de huevos o pan por una cura
setting broken bones with splints of fresh wood || entablillando los huesos rotos con maderas frescas
distilling spirits for use as a cleanser || destilando aguardiente para usarlo como desinfectante
pressing flowers between pages for the next winter || prensando flores entre páginas para el próximo invierno
training the young in the art of binding wounds || instruyendo a los jóvenes en el arte de vendar heridas
calling on the families of the sick with a basket of food || visitando a las familias de los enfermos con una cesta de comida
testing each new remedy on the order's own members first || probando cada remedio nuevo primero con los propios miembros
reading the signs of illness in the colour of the skin || leyendo los signos de la enfermedad en el color de la piel
sending warnings through the district when a fever starts || enviando avisos por el distrito cuando empieza una fiebre
lighting a lamp at the door when a house is under care || encendiendo una lámpara en la puerta cuando una casa está bajo cuidado
keeping a store of clean cloth for emergencies || guardando una reserva de paño limpio para emergencias
asking every patient to drink boiled water || pidiendo a cada paciente que beba agua hervida
giving a free cure to anyone who cannot pay || dando una cura gratuita a quien no pueda pagar
walking the lanes with a bag of remedies on feast days || recorriendo los callejones con una bolsa de remedios en los días de fiesta
learning the old women's cures before they are lost || aprendiendo las curas de las ancianas antes de que se pierdan
sharing the harvest of herbs fairly among the members || repartiendo con justicia entre los miembros la cosecha de hierbas
laying a cool cloth on the brow through the long night || poniendo un paño fresco en la frente durante la larga noche
holding a small school for the daughters of the poor || sosteniendo una pequeña escuela para las hijas de los pobres
sending the oldest member to speak to a worried family || enviando al miembro más viejo a hablar con una familia preocupada
drying herbs in bundles beneath the rafters || secando hierbas en manojos bajo las vigas
marking each remedy with a coloured thread to tell them apart || marcando cada remedio con un hilo de color para distinguirlos
keeping the secret of a patient's illness || guardando en secreto la enfermedad de un paciente
speaking softly and slowly to the frightened || hablando bajo y despacio a los asustados
giving honey and warm milk to every suffering child || dando miel y leche tibia a cada niño que sufre
standing guard at the bedside through the worst hours || velando junto a la cama en las peores horas
paying visits to the temple to share what the order has learned || visitando el templo para compartir lo que ha aprendido la orden

[hunters phrase]
a league of hunters and trappers || una liga de cazadores y tramperos

[hunters names]
The Wolf Trail Hunters || Los Cazadores de la Senda del Lobo
The Snare and Bow || El Lazo y el Arco
The Pelt Sellers || Los Vendedores de Pieles
The Antler Brothers || Los Hermanos de la Cornamenta
The Grey Hounds of the Hunt || Los Perros Grises de la Cacería
The Pathfinders || Los Rastreadores
The Quiet Foot || El Pie Silencioso
The Hunters of the Dawn Horn || Los Cazadores del Cuerno del Alba
The Fox and Hound || El Zorro y el Sabueso
The Long Bow Company || La Compañía del Arco Largo
The Trappers' Fellowship || La Hermandad de los Tramperos
The Stag Hunt Lodge || La Cofradía de la Cacería del Ciervo
The Boar Spears || Las Lanzas del Jabalí
The Skin and Sinew || La Piel y el Nervio
The Hide Traders || Los Tratantes de Cueros
The Bowstring Brothers || Los Hermanos de la Cuerda
The Swift Arrow || La Flecha Veloz
The Game Wardens of the Hills || Los Guardas de Caza de las Colinas
The Trail Readers || Los Lectores de Huellas
The Moonlit Snare || El Lazo a la Luz de la Luna
The Hunters of the High Pasture || Los Cazadores del Pasto Alto
The Feather and Fur || La Pluma y la Piel
The Falcon's Fist || El Puño del Halcón
The Deep Woods Few || Los Pocos del Monte Hondo
The Horn and the Hound || El Cuerno y el Perro
The Wolf's Bane || La Perdición del Lobo
The Lean Winter Pack || La Partida del Invierno Flaco
The Brothers of the Last Arrow || Los Hermanos de la Última Flecha
The Tracking Company || La Compañía de los Rastreadores
The Gamekeepers' Circle || El Círculo de los Guardacazas
The Bear Hunters' Table || La Mesa de los Cazadores de Osos
The Hare and the Hawk || La Liebre y el Halcón
The Silent Bowmen || Los Arqueros Callados
The Hunters' Feast || La Fiesta de los Cazadores
The Bone and Antler || El Hueso y el Asta
The Hunters of the Hidden Trails || Los Cazadores de las Sendas Ocultas
The Wild Game League || La Liga de la Caza Mayor
The Snow Trackers || Los Rastreadores de la Nieve
The Fletchers' Lodge || La Logia de los Flecheros
The Rough Boots || Las Botas Ásperas

[hunters]
# land
land | keep the best hunting ground for the league after the lord's claim || conservar el mejor coto de caza para la liga pese a la reclamación del señor
land | win the right to cross the lord's land on the old game trails || ganar el derecho a cruzar las tierras del señor por los viejos senderos de caza
land | set traps along the hills where the wolves come down in winter || tender trampas por las colinas donde bajan los lobos en invierno
land | stop the farmers from ploughing over the old game paths || impedir que los labradores aren los viejos pasos de la caza
land | build a hunting lodge deep in the hills || construir un refugio de caza en lo hondo de las colinas
land | protect the breeding grounds of the deer from careless hunters || proteger los lugares de cría de los ciervos de los cazadores descuidados
land | agree on borders for the trapping grounds of every member || acordar los límites de los cotos de trampeo de cada socio
land | take back a trapping ground that a rival has fenced off || recuperar un terreno de trampeo que un rival ha cercado
# money
money | sell the season's pelts at the best price to the travelling buyers || vender las pieles de la temporada al mejor precio a los compradores ambulantes
money | win a fair share of the meat for the hunters, not the lord's kitchen || lograr una parte justa de la carne para los cazadores y no para la cocina del señor
money | buy good bows and arrows in bulk at a lower price || comprar arcos y flechas de calidad al por mayor a precio más bajo
money | win a steady order for game from the great house || conseguir un pedido constante de caza de la casa grande
money | break the hold of the one tanner who sets the price of hides || romper el dominio del único curtidor que fija el precio de las pieles
money | save a fund for the families of hunters who are hurt on the trail || ahorrar un fondo para las familias de los cazadores heridos en el sendero
money | find buyers abroad for the rarest furs of the winter || encontrar compradores en el extranjero para las pieles más raras del invierno
!money | take the pelts of a rival's traps before the rival wakes || llevarse las pieles de las trampas de un rival antes de que despierte
# folk
folk | teach the young of the village to track and to shoot straight || enseñar a los jóvenes del pueblo a rastrear y a disparar con puntería
folk | share the meat of a great kill with every poor house || repartir la carne de una gran pieza con cada casa pobre
folk | hold a yearly feast of the hunt that draws every family || celebrar cada año una fiesta de caza que reúna a todas las familias
folk | win the respect of the villagers after a bad season of poaching || ganarse el respeto de los vecinos tras una mala temporada de caza furtiva
folk | cure the town of the wolves that have been taking sheep || librar al pueblo de los lobos que han estado llevándose ovejas
folk | take an orphan of the trail into the league as an apprentice || acoger a un huérfano del sendero como aprendiz en la liga
folk | tell the old hunting tales to the children by the fire || contar las viejas historias de caza a los niños junto al fuego
folk | find out who the best shot in the district truly is || descubrir quién es de verdad el mejor tirador de la comarca
!money | sell the lord's game meat under the counter to a travelling buyer || vender a escondidas la carne de caza del señor a un comprador ambulante
# order
order | draw up the rules of the hunt so that no animal is taken twice a season || fijar las reglas de la caza para que no se capture dos veces el mismo animal en una temporada
order | punish those who set cruel traps or poach out of season || castigar a quienes ponen trampas crueles o cazan fuera de temporada
order | settle who has the first claim on a wounded animal || zanjar quién tiene el primer derecho sobre un animal herido
order | name a master of the hunt to lead the great drive || nombrar a un maestro de la cacería para dirigir la gran batida
order | agree on a calendar of seasons with the lord's gamekeeper || acordar un calendario de temporadas con el guarda del señor
order | have the lord's hunting rights written down and respected || conseguir que los derechos de caza del señor queden por escrito y se respeten
!order | frighten off the poachers who work the hills without the league's leave || ahuyentar a los furtivos que trabajan las colinas sin permiso de la liga
# faith
faith | leave the first catch of the year at the shrine of the hunt || dejar la primera pieza del año en el altar de la cacería
faith | ask the old spirits of the wild for leave before the great hunt || pedir permiso a los viejos espíritus del monte antes de la gran cacería
faith | keep the custom of thanking the beast that gives its life || mantener la costumbre de dar las gracias al animal que ofrece su vida
faith | answer a priest who calls the old hunting rites a crude show || responder a un sacerdote que llama espectáculo burdo a los viejos ritos de caza
faith | pay for a blessing on the bows before the first snow || pagar una bendición para los arcos antes de la primera nevada
# secrets
secrets | keep the places of the best traps from the eyes of rivals || ocultar a los rivales los lugares de las mejores trampas
secrets | learn where the great white stag has been seen || saber dónde ha sido visto el gran ciervo blanco
!secrets | find out who sells the lord's game to a foreign buyer || averiguar quién vende la caza del señor a un comprador extranjero
!secrets | buy the silence of a gamekeeper who learned too much about the poaching || comprar el silencio de un guarda que supo demasiado sobre la caza furtiva
secrets | learn the secret way through the hills that only the oldest know || aprender el paso secreto por las colinas que solo conocen los más ancianos
!secrets | hide the true count of a great kill from the lord's tithe || ocultar la cuenta real de una gran pieza al diezmo del señor

[hunters methods]
setting traps along a trail only the league knows || tendiendo trampas por un sendero que solo conoce la liga
tracking a wounded animal for three days without rest || siguiendo a un animal herido durante tres días sin descanso
marking trees with a small cut that only members can read || marcando los árboles con un corte pequeño que solo los socios saben leer
sharing the first cut of every kill with the poorest member || compartiendo la primera pieza de cada presa con el socio más pobre
meeting at dawn at the same stone each week || reuniéndose al alba en la misma piedra cada semana
sounding a horn to call the others from far off || tocando un cuerno para llamar a los demás desde lejos
training hounds to hunt in a pack and keep silent || adiestrando perros para cazar en jauría y callar
sending the young to learn from an old trapper for a season || enviando a los jóvenes a aprender de un viejo trampero durante una temporada
drying the meat for the lean months and sharing it out || curando la carne para los meses flacos y repartiéndola
leaving a share of the catch at the lord's door every season || dejando una parte de la presa a la puerta del señor cada temporada
carrying a spare bowstring and a knife at all times || llevando siempre una cuerda de repuesto y un cuchillo
holding a shooting contest at every feast day || organizando un concurso de tiro en cada fiesta
telling tall tales of great beasts to scare off intruders || contando historias exageradas de grandes bestias para ahuyentar a los intrusos
walking the boundaries at night to watch for poachers || recorriendo los lindes de noche para vigilar a los furtivos
bartering furs for salt, cloth and iron at the fair || trocando pieles por sal, tela y hierro en la feria
treating the hides in a pit that only members may use || curtiendo las pieles en una fosa que solo pueden usar los socios
holding a hunt only when the elders have read the signs || cazando solo cuando los ancianos han leído las señales
wearing a feather in the hat to show the rank of the hunter || llevando una pluma en el sombrero para mostrar el rango del cazador
telling each other where the wolves were last seen || diciéndose unos a otros dónde se vio por última vez a los lobos
sharing a pot of stew from the day's catch at every meeting || compartiendo una olla de guiso de la caza del día en cada reunión
keeping a record of every beast taken, season by season || llevando la cuenta de cada pieza cobrada, temporada tras temporada
fitting the youngest with a bow cut to their size || equipando a los más jóvenes con un arco a su medida
leaving food for the beasts in the hardest winters || dejando comida para los animales en los inviernos más duros
mending nets and traps together on the long nights || remendando redes y trampas en común durante las noches largas
sending a scout ahead of every great drive || enviando a un explorador por delante de cada gran batida
whistling like a bird to signal danger || silbando como un pájaro para avisar del peligro
tying a red cord to a trap to show that it is claimed || atando un cordel rojo a una trampa para mostrar que tiene dueño
keeping the best hounds fed before the hunters eat || alimentando a los mejores perros antes de comer los cazadores
trading old arrowheads and tales with the shepherds || intercambiando viejas puntas de flecha e historias con los pastores
offering the lord a fine pelt when a favour is needed || ofreciendo al señor una buena piel cuando se necesita un favor
asking the oldest member to tell where the game has moved || pidiendo al miembro más anciano que diga adónde se ha movido la caza
camping out on the first night of the season as one band || acampando en grupo la primera noche de la temporada
steering the great drive toward the open ground || guiando la gran batida hacia el campo abierto
cutting a notch in the bow for every beast of note || haciendo una muesca en el arco por cada pieza notable
swearing new members to the old rules of the hunt || haciendo jurar a los nuevos socios las viejas reglas de la caza
selling feathers and bones to the apothecaries and charm-makers || vendiendo plumas y huesos a boticarios y amuleteros
keeping the skills of the old trappers alive in song || manteniendo vivas en canciones las artes de los viejos tramperos
covering tracks with ash and leaves when the hunt is secret || borrando las huellas con ceniza y hojas cuando la caza es secreta
reading the weather in the flight of the birds before every hunt || leyendo el tiempo en el vuelo de las aves antes de cada cacería
splitting the pelts of a shared kill by the length of the trail walked || repartiendo las pieles de una presa común según el trecho recorrido

[monster_hunters phrase]
a company of monster hunters || una compañía de cazadores de monstruos

[monster_hunters names]
The Bounty Men || Los Hombres de la Recompensa
The Claw and Fang Company || La Compañía de Garra y Colmillo
The Beast Takers || Los Tomadores de Bestias
The Hunters of the Long Night || Los Cazadores de la Noche Larga
The Grey Spears || Las Lanzas Grises
The Brothers of the Black Hound || Los Hermanos del Perro Negro
The Order of the Broken Tooth || La Orden del Colmillo Roto
The Trophy Takers || Los Recolectores de Trofeos
Harrow's Company || La Compañía de Harrow
The Stalkers of the Lonely Road || Los Acechadores del Camino Solitario
The Silver Nails || Los Clavos de Plata
The Hide and Horn Men || Los Hombres de Piel y Cuerno
The Howl Listeners || Los Escuchadores de Aullidos
The Company of the Red Moon || La Compañía de la Luna Roja
The Last Torch || La Última Antorcha
The Thornback Hunters || Los Cazadores del Lomo de Espinas
The Bearers of the Big Net || Los Portadores de la Red Grande
The Oath of the Snare || El Juramento del Cepo
The Sons of the Pit Trap || Los Hijos de la Trampa de Foso
The Ones Who Go Out || Los Que Salen
The Fearless Dozen || La Docena sin Miedo
The Tracks in the Mud || Las Huellas en el Barro
The Hunters of Whatever Comes || Los Cazadores de Lo Que Venga
The Dawn Patrol of the Wild || La Patrulla del Alba de lo Salvaje
The Skull Hangers || Los Colgadores de Cráneos
The Lantern and Lance Company || La Compañía de Farol y Lanza
The Grim Trackers || Los Rastreadores Sombríos
Old Marrow's Men || Los Hombres del Viejo Tuétano
The Brotherhood of the Bait || La Hermandad del Cebo
The Dread Breakers || Los Rompe Espantos
The Hounds of the Reeve || Los Sabuesos del Alguacil
The Wolfsbane Society || La Sociedad de la Matalobos
The Heavy Boots || Las Botas Pesadas
The Night Shift of the Fields || El Turno de Noche de los Campos
The Scarred Company || La Compañía de los Cicatrizados
The Gnawed Shield || El Escudo Mordido
The Ones With the Good Dogs || Los de los Buenos Perros
The Beast-Wise || Los Sabios de las Bestias
The Fang Counters || Los Contadores de Colmillos
The Hunters of Nothing in Particular || Los Cazadores de Nada en Particular

[monster_hunters]
# money
money | collect the bounty for a beast that has been taking sheep || cobrar la recompensa por una bestia que ha estado llevándose ovejas
money | raise the price of a hunt now that the beasts are bolder || subir el precio de una cacería ahora que las bestias son más atrevidas
money | win a yearly contract from the local lord to keep the land clear || ganar un contrato anual del señor local para mantener la tierra despejada
money | sell the hides and horns of every kill to the best bidder || vender las pieles y los cuernos de cada pieza al mejor postor
money | get paid in advance by frightened villagers before going out || cobrar por adelantado a los aldeanos asustados antes de salir
money | buy better nets, spears and traps with the next reward || comprar mejores redes, lanzas y trampas con la próxima recompensa
money | make a name that lets the company ask for twice the fee || forjarse un nombre que permita a la compañía pedir el doble
!money | keep a beast alive so that the bounties never run out || mantener viva a una bestia para que las recompensas no se acaben
# land
land | clear the fields beyond the last farm of whatever hunts there || despejar los campos más allá de la última granja de lo que cace allí
land | map the lairs and trails of every beast around the place || trazar un mapa de las guaridas y sendas de cada bestia de los alrededores
land | secure a safe path for herders to reach the high pastures || asegurar un paso seguro para que los pastores lleguen a los pastos altos
land | drive the wolves back from the edge of the farmland || hacer retroceder a los lobos desde el límite de las tierras de cultivo
land | win the right to hunt on land that belongs to a hard neighbour || ganar el derecho a cazar en tierras que pertenecen a un vecino duro
land | claim a stretch of wild country as the company's own hunting ground || reclamar un tramo de campo salvaje como coto propio de la compañía
land | find out why the beasts are leaving the deep wild for the farms || averiguar por qué las bestias abandonan lo más salvaje para venir a las granjas
# faith
faith | bless the spears at the shrine before every dangerous hunt || bendecir las lanzas en el santuario antes de cada cacería peligrosa
faith | find out whether the old tale of the cursed beast is true || averiguar si es cierta la vieja historia de la bestia maldita
faith | leave an offering for the fallen hunters at the roadside || dejar una ofrenda para los cazadores caídos junto al camino
faith | ask the priests to ring the bell when a beast is seen near || pedir a los sacerdotes que toquen la campana cuando se vea una bestia cerca
faith | honour the first kill of every new hunter with a small rite || honrar la primera pieza de cada cazador nuevo con un pequeño rito
faith | prove that the thing in the dark is a beast and not an omen || demostrar que lo que hay en la oscuridad es una bestia y no un presagio
!faith | let a rumour of a devil spread so that the priests need the company || dejar que se extienda el rumor de un demonio para que los sacerdotes necesiten a la compañía
# order
order | keep a watch at the edge of the settlement through the nights || mantener una vigilancia en el límite del lugar durante las noches
order | train the young to hold a spear and keep still when a beast comes || adiestrar a los jóvenes para sostener una lanza y no moverse cuando llega una bestia
order | set clear rules on who may claim the reward for a kill || fijar reglas claras sobre quién puede reclamar la recompensa por una pieza
order | stop untrained men from going out alone after a beast || impedir que hombres sin preparación salgan por su cuenta tras una bestia
order | keep a record of every beast seen, killed or lost || llevar un registro de cada bestia vista, abatida o perdida
order | agree with the watch on who handles a beast inside the settlement || acordar con la guardia quién se ocupa de una bestia dentro del lugar
order | make every hunter report a sighting before the sun goes down || obligar a cada cazador a avisar de un avistamiento antes de que se ponga el sol
!order | finish off a rival company before it takes the next contract || acabar con una compañía rival antes de que se lleve el próximo contrato
# secrets
secrets | find out what really killed the cattle last winter || averiguar qué mató de verdad al ganado el invierno pasado
secrets | learn whether the beast of the tales is only a man in a skin || saber si la bestia de los cuentos es solo un hombre con una piel
secrets | keep the real number of the beasts a secret from the villagers || mantener en secreto ante los aldeanos el número real de bestias
secrets | follow the strange tracks that no hunter can name || seguir las huellas extrañas que ningún cazador sabe nombrar
secrets | keep quiet the cost in lives of the last hunt || callar el coste en vidas de la última cacería
secrets | learn who has been feeding the beasts near the farms || saber quién ha estado dando de comer a las bestias cerca de las granjas
!secrets | blackmail a rival who has been faking kills for the reward || chantajear a un rival que ha estado fingiendo piezas para cobrar la recompensa
!secrets | hide the fact that a prized beast was spared and sold alive || ocultar que una bestia codiciada fue perdonada y vendida viva
# folk
folk | calm the villagers who have stopped going out after dark || tranquilizar a los aldeanos que han dejado de salir al caer la noche
folk | bring home the body of a hunter lost in the wild || traer a casa el cuerpo de un cazador perdido en lo salvaje
folk | tell the children the truth about which beasts to fear || contar a los niños la verdad sobre las bestias que hay que temer
folk | give the widows of fallen hunters a share of every reward || dar a las viudas de los cazadores caídos una parte de cada recompensa
folk | be the heroes of the harvest feast with a story and a trophy || ser los héroes de la fiesta de la cosecha con una historia y un trofeo
folk | teach the farmers how to set traps and mend fences || enseñar a los granjeros a poner trampas y reparar cercas
!folk | silence a farmer who keeps telling the truth about a fake kill || acallar a un granjero que no deja de contar la verdad sobre una pieza falsa

[monster_hunters methods]
tracking prints through mud and snow at first light || siguiendo huellas por el barro y la nieve a primera luz
setting snares along the trails the beasts use || colocando lazos a lo largo de las sendas que usan las bestias
baiting a pit with a freshly killed goat || cebando un foso con una cabra recién sacrificada
hanging skulls above the door to show what the company has done || colgando cráneos sobre la puerta para mostrar lo que ha hecho la compañía
questioning every shepherd who lost an animal || interrogando a cada pastor que perdió un animal
keeping hounds trained to the scent of the wild || criando perros adiestrados en el olor de lo salvaje
sleeping in shifts around a fire by the edge of the fields || durmiendo por turnos junto a un fuego en el límite de los campos
singing a loud song to keep fear and beasts away || cantando una canción a voz en cuello para ahuyentar el miedo y a las bestias
nailing silver to the points of the spears || clavando plata en las puntas de las lanzas
measuring a paw print with a stick and a knotted string || midiendo una huella con una vara y una cuerda con nudos
trading stories of old hunts in the tavern for a free drink || intercambiando historias de viejas cacerías en la taberna por una copa gratis
sending the youngest to look while the elders stay behind || enviando a los más jóvenes a mirar mientras los mayores se quedan atrás
paying the village boys a coin for every sighting || pagando una moneda a los chicos del pueblo por cada avistamiento
carrying a big net rolled up on the back of a mule || llevando una red grande enrollada a lomos de una mula
posting a notice of the bounty on every door || colocando un aviso de la recompensa en cada puerta
working in pairs so that nobody is ever alone in the wild || trabajando en parejas para que nadie esté nunca solo en lo salvaje
burning the carcass in the field so that nothing follows the scent || quemando el cadáver en el campo para que nada siga el olor
showing the head of a kill at the fair to prove the claim || mostrando la cabeza de una pieza en la feria para probar lo dicho
making noise with pots and horns to drive a beast out of cover || haciendo ruido con ollas y cuernos para sacar a una bestia de su escondite
smearing themselves with mud to hide the human smell || embadurnándose de barro para ocultar el olor humano
swearing every new member to carry out the dead and the wounded || haciendo jurar a cada miembro nuevo que sacará a los muertos y heridos
marking the trees where a beast has sharpened its claws || marcando los árboles donde una bestia ha afilado sus garras
trading beast lore with old women who remember the last one || intercambiando saberes de bestias con ancianas que recuerdan la última
sharing the loot of a hunt by an old, strict rule || repartiendo el botín de una cacería por una regla vieja y estricta
lighting a signal fire when a beast is sighted || encendiendo una hoguera de señal cuando se avista una bestia
arguing for hours over what the tracks really mean || discutiendo durante horas sobre lo que significan de verdad las huellas
hiring a boy to sit up in a tree and watch || contratando a un chico para que se suba a un árbol y vigile
digging a ditch with sharpened stakes across the beast's path || cavando una zanja con estacas afiladas en el camino de la bestia
offering the farmers a night of guard for a hot meal || ofreciendo a los granjeros una noche de guardia a cambio de una comida caliente
reading the signs of a dead animal before it is buried || leyendo las señales de un animal muerto antes de enterrarlo
keeping a bone of every great beast the company has killed || guardando un hueso de cada gran bestia que ha abatido la compañía
cutting the story of a kill a little taller each time it is told || alargando un poco la historia de una pieza cada vez que se cuenta
following the smell of blood at the edge of the farms || siguiendo el olor a sangre en el límite de las granjas
sharpening blades together by the fire after a failed hunt || afilando las hojas en grupo junto al fuego tras una cacería fallida
coaxing a witness to tell what they really saw in the dark || convenciendo a un testigo de que cuente lo que de verdad vio en la oscuridad
leaving a poisoned carcass where the trail turns || dejando una carroña envenenada donde gira el sendero
buying drinks for travellers who bring news of beasts elsewhere || invitando a beber a viajeros que traen noticias de bestias de otros sitios
wearing the teeth of old kills as a charm || llevando los dientes de viejas piezas como amuleto
teaching dogs to stay silent until the beast is near || enseñando a los perros a callar hasta que la bestia está cerca
putting a bell on the lead mule so the company can be found || poniendo una campanilla a la mula guía para que se pueda encontrar a la compañía
[wardens phrase]
a company of road wardens || una compañía de guardacaminos

[wardens names]
The Road Wardens of the Long Mile || Los Guardacaminos de la Milla Larga
The Wayfarers' Shield || El Escudo de los Caminantes
The Mile Keepers || Los Vigilantes de la Milla
The Company of the Open Road || La Compañía del Camino Abierto
The Lantern Posts || Los Faroles del Camino
The Safe Passage Men || Los Hombres del Paso Seguro
The Patrol of the Dust || La Patrulla del Polvo
The Riders of the Verge || Los Jinetes del Margen
The Brothers of the Milestone || Los Hermanos del Mojón
The Hands on the Reins || Las Manos en las Riendas
Stern's Wardens || Los Guardas de Stern
The Hooves and Horns || Cascos y Cuernos
The Order of the Wayside Shrine || La Orden del Humilde Santuario del Camino
The Keepers of the Last Stretch || Los Guardianes del Último Tramo
The Cart and Cudgel Company || La Compañía de Carreta y Garrote
The Rutted Road Company || La Compañía del Camino de Rodadas
The Trail Wardens of the Shire || Los Guardas del Sendero del Condado
The Beacon Riders || Los Jinetes de la Almenara
The Dawn Walkers || Los Caminantes del Alba
The Long Watch of the Road || La Larga Guardia del Camino
The Toll and Truncheon Men || Los Hombres del Peaje y la Porra
The Lamp and Whistle Company || La Compañía del Farol y el Silbato
The Steady Hoofbeats || Los Cascos Constantes
The Traveller's Friends || Los Amigos del Viajero
The Salt Road Guard || La Guardia del Camino de la Sal
The Sentinels of the Bend || Los Centinelas de la Curva
The Red Sash Riders || Los Jinetes de la Faja Roja
The Brotherhood of the Stirrup || La Hermandad del Estribo
The Iron Milestone || El Mojón de Hierro
The Hedgerow Patrol || La Patrulla del Seto
The Company of the Cold Ditch || La Compañía de la Zanja Fría
The Bell on the Bridle || La Campana en la Brida
The Footsore Company || La Compañía de los Pies Cansados
The Wardens of the Crossing Way || Los Guardas del Cruce de Caminos
The Wide Road Pledge || El Juramento del Camino Ancho
The Whistle and Sabre || El Silbato y el Sable
The Dust Coats || Los Capotes de Polvo
The Careful Escorts || Los Escoltas Prudentes
The Fellowship of the Open Hand || La Cofradía de la Mano Abierta
The Night Riders of the Lane || Los Jinetes Nocturnos del Camino Vecinal

[wardens]
# order
order | keep the road clear of fallen trees and loose stones || mantener el camino libre de árboles caídos y piedras sueltas
order | patrol every stretch of the road at least once a day || patrullar cada tramo del camino al menos una vez al día
order | set up a post where travellers can report a crime || montar un puesto donde los viajeros puedan denunciar un delito
order | make sure that no cart travels the road after dark without a lamp || procurar que ninguna carreta transite el camino de noche sin farol
order | agree with the watch on who handles a crime on the road || acordar con la guardia quién se ocupa de un delito en el camino
order | train new riders to arrest a robber alive || adiestrar a nuevos jinetes para detener vivo a un ladrón
order | mark the safe stops with a painted post every few miles || señalar las paradas seguras con un poste pintado cada pocas millas
order | stop the carters from racing each other along the narrow stretch || impedir que los carreteros corran unos contra otros por el tramo estrecho
!order | take down a rival company that has been selling its protection too cheap || derribar a una compañía rival que vende su protección demasiado barata
# money
money | win the contract to guard the lord's own goods on the road || ganar el contrato para escoltar los bienes del propio señor en el camino
money | collect the toll for safe passage from every merchant who uses the road || cobrar el peaje de paso seguro a cada mercader que usa el camino
money | be paid by the caravans for an escort over the dangerous stretch || cobrar de las caravanas por una escolta en el tramo peligroso
money | get the lord to pay the full wages that are overdue || lograr que el señor pague los salarios completos que se deben
money | raise a fund to mend the worst ruts and holes || reunir un fondo para arreglar los peores baches y roderas
money | offer cheaper escort to the poor traveller than to the rich one || ofrecer una escolta más barata al viajero pobre que al rico
money | charge for guarding a load that nobody else dares to carry || cobrar por custodiar una carga que nadie más se atreve a llevar
!money | quietly let a smuggler pass for a share of the cargo || dejar pasar sin ruido a un contrabandista a cambio de una parte de la carga
# land
land | hold the road open through the stretch that no one dares || mantener abierto el camino por el tramo que nadie se atreve a pisar
land | map every path that joins the main road || trazar un mapa de cada senda que se une al camino principal
land | push the bandits away from the road and into the wild || empujar a los bandidos lejos del camino y hacia lo salvaje
land | claim the right to build a hut at every day's journey || reclamar el derecho a levantar una choza a cada jornada de camino
land | win back the farmland that robbers have scared people off || recuperar las tierras de cultivo de las que los ladrones han ahuyentado a la gente
land | keep the verge free of hedges where robbers could hide || mantener la orilla libre de setos donde puedan esconderse los ladrones
land | keep the shortest way to the next settlement safe || mantener seguro el camino más corto hasta el siguiente lugar
# faith
faith | keep the wayside shrines clean and the lamps lit || mantener limpios los santuarios del camino y las lámparas encendidas
faith | see that every traveller who dies on the road is buried properly || procurar que cada viajero que muere en el camino sea enterrado como se debe
faith | escort the priests when they carry holy things along the road || escoltar a los sacerdotes cuando llevan cosas sagradas por el camino
faith | build a new shrine on the stretch where so many were lost || levantar un nuevo santuario en el tramo donde tantos se perdieron
faith | bless every new rider with a prayer for safe return || bendecir a cada nuevo jinete con una oración para volver sano y salvo
faith | find the truth of the ghost that haunts the old stretch of road || descubrir la verdad del fantasma que ronda el viejo tramo del camino
faith | honour the wardens who fell with a stone at the roadside || honrar a los guardas caídos con una piedra junto al camino
# secrets
secrets | learn who tells the robbers when a rich cart is coming || saber quién avisa a los ladrones cuando viene una carreta rica
secrets | find out who the traveller in the grey cloak really is || averiguar quién es de verdad el viajero de la capa gris
secrets | keep the schedule of the patrols hidden from every stranger || mantener oculto a todo forastero el horario de las patrullas
!secrets | learn what the carters carry under the false floors || saber qué llevan los carreteros bajo los dobles fondos
secrets | keep watch for the robbers that are friends of the wardens || vigilar a los ladrones que son amigos de los guardas
!secrets | read the letters of travellers who seem too curious || leer las cartas de los viajeros que parecen demasiado curiosos
!secrets | hide that the company is too small to guard the whole road || ocultar que la compañía es demasiado pequeña para custodiar todo el camino
!secrets | pay an informer inside the gang that preys on the road || pagar a un confidente dentro de la banda que acecha el camino
# folk
folk | bring lost travellers back to the road before the cold night || devolver al camino a los viajeros perdidos antes de la noche fría
folk | help the families whose members have not come home from the road || ayudar a las familias cuyos miembros no han vuelto del camino
folk | be known as the friends of every honest traveller || ser conocidos como los amigos de todo viajero honrado
folk | share bread and stories with the wayfarers at the day's end || compartir pan e historias con los caminantes al final de la jornada
folk | teach the children of the road how to find their way home || enseñar a los niños del camino cómo encontrar el camino a casa
folk | carry news and letters for those who live far from the town || llevar noticias y cartas a quienes viven lejos del pueblo
folk | find a way to feed the travellers stuck by the snow || encontrar la manera de dar de comer a los viajeros atrapados por la nieve

[wardens methods]
riding the length of the road at dawn and at dusk || recorriendo a caballo todo el camino al amanecer y al anochecer
setting a lamp on a post at every dangerous bend || poniendo un farol en un poste en cada curva peligrosa
blowing a horn to warn the carts of danger ahead || tocando un cuerno para avisar a las carretas del peligro que hay delante
stopping every stranger to ask where the journey leads || parando a todo forastero para preguntarle adónde lleva su viaje
keeping a tally of every cart that goes past || llevando la cuenta de cada carreta que pasa
lighting signal fires on the high ground to call for help || encendiendo hogueras de señal en lo alto para pedir ayuda
leaving food and a blanket in a hut for the lost || dejando comida y una manta en una choza para los perdidos
cutting back the brush where robbers might wait || cortando la maleza donde podrían esperar los ladrones
escorting the slow carts in a column || escoltando las carretas lentas en columna
posting a rider ahead to look for trouble || enviando por delante a un jinete a buscar problemas
sharing news with every inn along the way || compartiendo noticias con cada posada del camino
hanging a bell on the bridle of the lead horse || colgando una campana en la brida del caballo guía
filling the potholes with stone and gravel || rellenando los baches con piedra y grava
working out a code of whistles and horns || ideando un código de silbidos y cuernos
checking every wheel and axle at the start of the stretch || revisando cada rueda y cada eje al empezar el tramo
arguing with the lord over who pays for the patrol || discutiendo con el señor sobre quién paga la patrulla
asking each traveller to sign the log of the road || pidiendo a cada viajero que firme el registro del camino
keeping a list of the faces of known robbers || guardando una lista con los rostros de ladrones conocidos
passing the night in turns at a hut by the roadside || pasando la noche por turnos en una choza junto al camino
carrying water and a little wine for the weary || llevando agua y un poco de vino para los cansados
helping to mend a broken wheel for nothing || ayudando a arreglar una rueda rota sin cobrar nada
joining forces with the carters when the road is bad || uniéndose a los carreteros cuando el camino está mal
hanging a warning on a post where a robber was caught || colgando un aviso en un poste donde atraparon a un ladrón
giving every honest traveller a token to show on the road || dando a cada viajero honrado una ficha para enseñar en el camino
working out who passes and who never comes back || averiguando quién pasa y quién no vuelve nunca
planting a milestone with the distance written upon it || plantando un mojón con la distancia escrita
taking turns to sleep in the saddle on long patrols || turnándose para dormir en la silla en las patrullas largas
paying a boy to run ahead with a message || pagando a un chico para que corra por delante con un mensaje
bringing the sick to the nearest healer by cart || llevando a los enfermos al sanador más cercano en carreta
drilling the new riders on the green by the road || instruyendo a los nuevos jinetes en la pradera junto al camino
trading rumours with the pedlars who walk the whole road || intercambiando rumores con los buhoneros que recorren todo el camino
leaving a mark on a post to say that the way is safe || dejando una marca en un poste para decir que el camino es seguro
carrying a spare horse for a rider who loses one || llevando un caballo de repuesto para el jinete que pierda el suyo
raising the alarm with a long drum roll || dando la alarma con un largo redoble de tambor
holding a feast at the first frost for the whole road || celebrando un banquete con la primera helada para todo el camino
trusting the old guides who know every shortcut || confiando en los viejos guías que conocen cada atajo
keeping a ledger of who owes the company for a rescue || llevando un libro de quién debe a la compañía por un rescate
patrolling in pairs and never telling the route || patrullando en parejas y sin contar nunca la ruta
mending the signposts that the wind has turned || arreglando los postes indicadores que ha girado el viento
sending word ahead to the next inn to expect a guest || enviando aviso a la siguiente posada de que espere a un huésped
hiding a few men in a cart to look like an easy prize || escondiendo a unos hombres en una carreta para parecer una presa fácil
[carters phrase]
a fellowship of carters || una cofradía de carreteros

[carters names]
The Brothers of the Axle || Los Hermanos del Eje
The Carters of the Long Haul || Los Carreteros del Largo Acarreo
The Wheel and Yoke Fellowship || La Cofradía de la Rueda y el Yugo
The Free Drivers || Los Conductores Libres
The Ox and Cart Men || Los Hombres del Buey y la Carreta
The Fellowship of the Whip || La Cofradía del Látigo
The Lords of the Tailgate || Los Señores del Portón Trasero
The Grease and Axle Company || La Compañía de Grasa y Eje
The Load Bearers of the Old Road || Los Cargadores del Camino Viejo
The Brothers of the Heavy Wheel || Los Hermanos de la Rueda Pesada
The Linchpin Society || La Sociedad del Pasador
The Slow and Sure || Los Lentos y Seguros
The Harness Brothers || Los Hermanos del Arnés
The Mud-Splashed || Los Salpicados de Barro
The Teamsters of the Grey Mule || Los Arrieros de la Mula Gris
The Carters Beyond the Charter || Los Carreteros sin Carta
The Order of the Broken Axle || La Orden del Eje Roto
The Heavy Load Fellowship || La Cofradía de la Carga Pesada
The Cartwrights' Friends || Los Amigos de los Carreteros
The Hooves and Wheels || Cascos y Ruedas
The Brotherhood of the Straw || La Hermandad de la Paja
The Cart Horse Pride || El Orgullo del Caballo de Tiro
The Sons of the Rutted Lane || Los Hijos del Camino de Rodadas
The Wagon Masters of the East Road || Los Maestros de Carro del Camino del Este
The Toil and Tarpaulin Men || Los Hombres del Trabajo y el Toldo
The Yokemates || Los Compañeros de Yugo
The Fellowship of the Last Barrel || La Cofradía del Último Barril
The Dusty Drovers || Los Polvorientos Aguijoneros
The Carriers of Everything || Los Portadores de Todo
The Rights of Way Brotherhood || La Hermandad del Derecho de Paso
The Wain Folk || La Gente del Carretón
The Hay and Hoof Society || La Sociedad de Heno y Pezuña
The Rolling Brotherhood || La Hermandad Rodante
The Holders of the Reins || Los Sostenedores de las Riendas
The Cart Number Seven || El Carro Número Siete
The Tailboard Fellowship || La Cofradía de la Tablilla Trasera
The Barley Hauliers || Los Acarreadores de Cebada
The Strong Backs || Las Espaldas Fuertes
The Honest Weight || El Peso Honrado
The Company of the Creaking Wheel || La Compañía de la Rueda que Chirría

[carters]
# money
money | raise the rate for carrying a load in the bad season || subir la tarifa por llevar una carga en la mala estación
money | win a monopoly on the cartage of the grain harvest || ganar el monopolio del acarreo de la cosecha de grano
money | stop the caravans from undercutting the local carters' prices || impedir que las caravanas hundan los precios de los carreteros locales
money | collect a fund to pay for the repair of a broken wagon || reunir un fondo para pagar la reparación de una carreta rota
money | make the merchants pay in advance for a long haul || hacer que los mercaderes paguen por adelantado un acarreo largo
money | settle a dispute over a load that arrived short || zanjar una disputa por una carga que llegó incompleta
money | negotiate a fixed price with the lord for hauling stone and timber || negociar un precio fijo con el señor por acarrear piedra y madera
!money | overload a rival's cart by a trick and ruin the rival's name || sobrecargar el carro de un rival con una trampa y arruinar su nombre
# land
land | win the right of way through the fields of a hard farmer || ganar el derecho de paso por los campos de un granjero duro
land | widen the lane that is too narrow for two loaded carts || ensanchar el camino que es demasiado estrecho para dos carretas cargadas
land | keep the grazing near the road open for the teams at night || mantener abierto el pasto junto al camino para las yuntas por la noche
land | claim a yard by the road where the carts can be left || reclamar un patio junto al camino donde dejar las carretas
land | stop a neighbour from fencing off the old track || impedir que un vecino cierre con vallas la vieja senda
land | map the shortcuts through the farmland that only the carters know || trazar un mapa de los atajos por las tierras que solo conocen los carreteros
land | keep the muddy stretch passable with stones and branches || mantener transitable el tramo embarrado con piedras y ramas
# order
order | agree on who gives way when two carts meet on a narrow road || acordar quién cede el paso cuando dos carretas se encuentran en un camino estrecho
order | settle each dispute inside the fellowship before it reaches the watch || zanjar cada disputa dentro de la cofradía antes de que llegue a la guardia
order | set a limit on how much a cart may carry || fijar un límite de lo que puede llevar una carreta
order | make every driver keep the team rested and fed || obligar a cada conductor a mantener su yunta descansada y alimentada
order | punish a carter who leaves a load behind in the rain || castigar a un carretero que abandona una carga bajo la lluvia
order | keep a roll of every member and every cart in the fellowship || llevar un registro de cada miembro y cada carreta de la cofradía
order | agree a schedule so that no inn is crowded with carts || acordar un horario para que ninguna posada se llene de carretas
!order | break the wheels of a carter who will not join the fellowship || romper las ruedas de un carretero que no quiere unirse a la cofradía
# faith
faith | have the horses and oxen blessed at the start of each season || hacer bendecir a los caballos y bueyes al empezar cada estación
faith | give a share of every haul to the shrine of the road || dar una parte de cada acarreo al santuario del camino
faith | hold a feast for the patron of travellers once a year || celebrar una fiesta del patrón de los viajeros una vez al año
faith | pay for a funeral rite for every carter killed under the wheels of a cart || costear un rito fúnebre por cada carretero muerto bajo sus propias ruedas
faith | carry the holy goods of the temple without breaking a seal || llevar los objetos sagrados del templo sin romper un sello
faith | find out whether the cart that goes on its own is a ghost or a prank || averiguar si la carreta que va sola es un fantasma o una broma
faith | keep the old custom of tying a red thread on the first cart || mantener la vieja costumbre de atar un hilo rojo a la primera carreta
# secrets
!secrets | find out what a rich merchant hides in the crates on a cart || descubrir qué esconde un mercader rico en las cajas que transporta
secrets | keep quiet what a carter saw on the night road || callar lo que un carretero vio en el camino nocturno
secrets | learn the routes of the caravans before they leave || conocer las rutas de las caravanas antes de que salgan
secrets | keep the old fellowship rites hidden from outsiders || mantener ocultos a los forasteros los viejos ritos de la cofradía
secrets | learn who tampers with the loads on the way || saber quién manipula las cargas por el camino
!secrets | read the labels on a sealed barrel without breaking it || leer las etiquetas de un barril sellado sin romperlo
!secrets | carry something off the ledger for a customer who pays well || llevar algo fuera del libro para un cliente que paga bien
!secrets | cover up how a carter died under a load that was not the carter's || tapar cómo murió un carretero bajo una carga que no era suya
# folk
folk | feed and shelter the carters who are far from home || dar de comer y alojar a los carreteros que están lejos de casa
folk | take care of the widow and children of a carter killed on the road || cuidar de la viuda y los hijos de un carretero muerto en el camino
folk | teach the sons of the carters to drive and to read a load || enseñar a los hijos de los carreteros a conducir y a leer una carga
folk | be respected as the hands that feed the whole place || ser respetados como las manos que dan de comer a todo el lugar
folk | help a neighbour whose cart has broken for free || ayudar gratis a un vecino cuya carreta se ha roto
folk | bring the sick to the healer faster than the rest || llevar a los enfermos al sanador más rápido que nadie
folk | carry the dead home to be buried among their own || llevar a los muertos a casa para enterrarlos entre los suyos

[carters methods]
greasing every axle before a long journey || engrasando cada eje antes de un viaje largo
travelling in a column so that no cart is alone || viajando en columna para que ninguna carreta vaya aislada
meeting in the stable yard to settle the week's work || reuniéndose en el patio de la cuadra para repartir el trabajo de la semana
tying a red cloth to the first cart of the train || atando un trapo rojo a la primera carreta de la caravana
swapping a good horse for a better one at every inn || cambiando un buen caballo por otro mejor en cada posada
shouting the names of the oxen across the yard || gritando los nombres de los bueyes por el patio
carrying spare spokes and a hammer in every cart || llevando radios de repuesto y un martillo en cada carreta
voting by a show of hands on every hard matter || votando a mano alzada cada asunto difícil
holding a trial among the carters for a breach of the rule || celebrando un juicio entre carreteros por quebrantar la regla
helping a stuck cart with a rope and a team || ayudando a una carreta atascada con una soga y una yunta
writing the weight of every load in a worn book || anotando el peso de cada carga en un libro gastado
watering the horses at the same place each day || dando agua a los caballos en el mismo sitio cada día
giving each new carter an old whip as a sign || entregando a cada carretero nuevo un viejo látigo como señal
singing in unison to keep the oxen at an even pace || cantando al unísono para mantener a los bueyes a un paso constante
parking the carts in a ring when the night is cold || aparcando las carretas en círculo cuando la noche es fría
putting a fine on a carter who drives while drunk || poniendo una multa a un carretero que conduce borracho
sharing the cost of a shared stable in every town || repartiendo el coste de una cuadra común en cada pueblo
passing the word of a bad road from cart to cart || pasando de carreta en carreta el aviso de un mal camino
refusing to load a cart that is already too heavy || negándose a cargar una carreta que ya va demasiado pesada
standing together when a lord raises the road tax || plantándose en bloque cuando un señor sube el impuesto del camino
keeping the old tales of the road for the long nights || guardando los viejos cuentos del camino para las noches largas
teaching the young by letting them hold the reins || enseñando a los jóvenes dejándoles llevar las riendas
asking every inn for a fair price for the horses' straw || pidiendo a cada posada un precio justo por la paja de los caballos
tapping a barrel to bless a safe return || abriendo un barril para celebrar un regreso sano y salvo
keeping a spare wheel hung under the cart || guardando una rueda de repuesto colgada bajo la carreta
checking a bridle for wear before the first mile || revisando una brida por si está gastada antes de la primera milla
sending the loudest carter to argue with the merchants || enviando al carretero más ruidoso a discutir con los mercaderes
sharing a pot of stew on the roadside || compartiendo una olla de guiso a la vera del camino
bringing a lantern to guide the tail cart at night || llevando un farol para guiar la última carreta de noche
hiring a smith for the whole season of the great hauls || contratando a un herrero para toda la temporada de los grandes acarreos
asking the lord for a fair share of the road dues || pidiendo al señor una parte justa de los derechos de camino
passing a hat for a carter whose horse has died || pasando el sombrero por un carretero al que se le ha muerto el caballo
making a rough map of the worst holes on the road || haciendo un mapa tosco de los peores baches del camino
boasting loudly of the loads they have carried || presumiendo a voces de las cargas que han llevado
turning the wagon out of the road when a noble passes || apartando la carreta del camino cuando pasa un noble
drawing lots for the first place in the train || echando suertes por el primer puesto de la caravana
chalking the weight of the load on the tailboard || escribiendo con tiza el peso de la carga en la tablilla trasera
learning every inn and every innkeeper on the road || aprendiendo cada posada y cada posadero del camino
wearing a leather cap that marks the fellowship || llevando una gorra de cuero que distingue a la cofradía
keeping the team calm with a low hum || manteniendo tranquila a la yunta con un zumbido grave
carrying a few extra sacks in case of a spoiled load || llevando unos sacos de más por si se estropea una carga
backing a carter's claim against a cheating merchant || respaldando la queja de un carretero contra un mercader tramposo
[brewers phrase]
a fellowship of bakers and brewers || una cofradía de panaderos y cerveceros

[brewers names]
The Fellowship of Bread and Ale || La Cofradía del Pan y la Cerveza
The Brothers of the Warm Loaf || Los Hermanos de la Hogaza Caliente
The Order of the Golden Crust || La Orden de la Corteza Dorada
The Keepers of the Mash Tun || Los Guardianes de la Cuba de Mosto
The Oven and Barrel Company || La Compañía del Horno y el Barril
The Leaven Society || La Sociedad de la Levadura
The Dawn Bakers || Los Panaderos del Alba
The Foam and Flour Men || Los Hombres de la Espuma y la Harina
The Brewers of the Third Barrel || Los Cerveceros del Tercer Barril
The Rising Dough || La Masa que Sube
The Hops and Hearth Fellowship || La Cofradía del Lúpulo y el Hogar
The Honest Measure || La Medida Honrada
The Brothers of the Black Loaf || Los Hermanos del Pan Negro
The Peel and Paddle || La Pala y el Remo
The Daily Bread Company || La Compañía del Pan de Cada Día
The Froth Blowers || Los Soplaespuma
The Sons of the Malt House || Los Hijos de la Casa de Malta
The Stout Hearts || Los Corazones Robustos
The Floury Hands || Las Manos Enharinadas
The Old Yeast Brotherhood || La Hermandad de la Vieja Levadura
The Sweet Wort Society || La Sociedad del Mosto Dulce
The Crust and Tankard Men || Los Hombres de la Corteza y la Jarra
The Pot and Paddle || El Caldero y la Pala
The Brewers of the Long Table || Los Cerveceros de la Mesa Larga
The Rolling Pins of the Realm || Los Rodillos del Reino
The Barley Brothers || Los Hermanos de la Cebada
The Good Weight Fellowship || La Cofradía del Buen Peso
The Seven Sacks || Los Siete Sacos
The Breadwinners || Los Ganapanes
The Friends of the Oven || Los Amigos del Horno
The Cask and Crumb Company || La Compañía del Tonel y la Miga
The Stirrers of the Vat || Los Removedores de la Tina
The Proofing Society || La Sociedad del Reposo de la Masa
Old Barley's Company || La Compañía del Viejo Cebada
The Yeast and Honey Men || Los Hombres de Levadura y Miel
The Stale Crumb Brotherhood || La Hermandad de la Miga Seca
The Round Loaf Fellowship || La Cofradía de la Hogaza Redonda
The Wheat and Hop Pact || El Pacto del Trigo y el Lúpulo
The Brewers' Wives and Friends || Las Esposas y Amigos de los Cerveceros
The Salt of the Dough || La Sal de la Masa

[brewers]
# money
money | keep the price of bread low even in a bad year || mantener bajo el precio del pan incluso en un año malo
money | win the sole right to bake for the lord's household || ganar el derecho exclusivo de hornear para la casa del señor
money | stop outside bakers from selling cheaper loaves in the settlement || impedir que panaderos de fuera vendan hogazas más baratas en el lugar
money | raise the price of ale before the harvest feast || subir el precio de la cerveza antes de la fiesta de la cosecha
money | buy the grain together at a fair price from the farms || comprar el grano en común a un precio justo en las granjas
money | split the cost of a new oven among the whole fellowship || repartir entre toda la cofradía el coste de un horno nuevo
money | settle the debts of the members who lost a batch to spoilage || saldar las deudas de los miembros que perdieron una hornada por estropearse
!money | sink a rival's name with a story of weevils in the rival's flour || hundir el nombre de un rival con un cuento de gorgojos en la harina del rival
# land
land | secure the pick of the grain from the best fields || asegurar lo mejor del grano de los mejores campos
land | keep the right to gather wood for the ovens from the common || mantener el derecho a recoger leña para los hornos del común
land | rent a plot of barley from a landowner on fair terms || arrendar un campo de cebada a un terrateniente en condiciones justas
land | grow hops on the sunny side of the settlement || cultivar lúpulo en la parte soleada del lugar
land | win back the pasture lost to a hard landlord for the oxen that grind the grain || recuperar el pasto perdido ante un casero duro para los bueyes que muelen el grano
land | make the farmers deliver the grain to the fellowship first || lograr que los granjeros entreguen primero el grano a la cofradía
land | share a good spring of water for the brewing || compartir un buen manantial de agua para la elaboración
# faith
faith | bake the sacred loaves for the feast days of the temple || hornear las hogazas sagradas para los días de fiesta del templo
faith | brew the ale for the blessing of the fields || elaborar la cerveza para la bendición de los campos
faith | give the first loaf of each batch to the poor at the shrine || dar la primera hogaza de cada hornada a los pobres en el santuario
faith | keep the old custom of making a cross in the dough || mantener la vieja costumbre de hacer una marca en la masa
faith | honour the patron of bakers with a procession once a year || honrar al patrón de los panaderos con una procesión una vez al año
faith | prove that a miracle loaf was no trick of the baker || demostrar que una hogaza milagrosa no fue un truco del panadero
faith | pay the temple the tenth part of the best barrel || pagar al templo la décima parte del mejor barril
# order
order | stop the baking of short loaves that cheat the buyer || impedir que se hornen hogazas cortas que engañan al comprador
order | fix a clear weight and price for each kind of bread || fijar un peso y un precio claros para cada tipo de pan
order | take the right to inspect every oven in the settlement || asumir el derecho de inspeccionar cada horno del lugar
order | keep the night bakers safe from the watch's fines || proteger a los panaderos nocturnos de las multas de la guardia
order | mark each loaf with the sign of its baker || marcar cada hogaza con el signo de su panadero
order | agree on the days when no brewing is allowed during a drought || acordar los días en que no se puede elaborar cerveza durante una sequía
order | train every apprentice to the standard of the fellowship || formar a cada aprendiz según el estándar de la cofradía
!order | have a rival's oven shut for a fault it does not have || lograr que cierren el horno de un rival por una falta que no tiene
# secrets
secrets | keep the recipe for the best loaf from every outsider || guardar la receta de la mejor hogaza de todo forastero
secrets | find out who has been cutting the flour with chalk || averiguar quién ha estado mezclando la harina con tiza
secrets | learn the formula of the strong ale that only one house brews || conocer la fórmula de la cerveza fuerte que solo elabora una casa
secrets | keep a poor harvest quiet so that the price does not jump || callar una mala cosecha para que el precio no se dispare
secrets | learn what the watch writes about the bakers in its notes || saber lo que la guardia escribe sobre los panaderos en sus notas
!secrets | steal a rival's starter dough and copy the rival's loaf || robar la masa madre de un rival y copiar la hogaza del rival
!secrets | hide that a batch of ale has been spoiled and sold anyway || ocultar que una tanda de cerveza se echó a perder y se vendió igual
!money | slip a bribe to the inspector so that a short batch passes || deslizar un soborno al inspector para que pase una tanda corta
!folk | spread word that a rival baker is sick so that customers leave || correr la voz de que un panadero rival está enfermo para que los clientes se vayan
# folk
folk | feed the hungry on the day the harvest fails || dar de comer a los hambrientos el día en que la cosecha falla
folk | bake the great shared loaf for the midsummer feast || hornear la gran hogaza compartida de la fiesta de verano
folk | give the children a warm roll on the coldest morning || dar a los niños un panecillo caliente en la mañana más fría
folk | make sure the tavern ale is cheap enough for the labourers || procurar que la cerveza de la taberna sea lo bastante barata para los jornaleros
folk | offer a loaf and a pint to any traveller who is stranded || ofrecer una hogaza y una jarra a todo viajero que quede varado
folk | win the thanks of the whole settlement for a hard winter's bread || ganarse el agradecimiento de todo el lugar por el pan de un invierno duro
folk | keep the old songs of the kitchen and the vat alive || mantener vivas las viejas canciones de la cocina y la tina

[brewers methods]
waking before dawn to light the ovens || despertando antes del alba para encender los hornos
stamping each loaf with the baker's mark || estampando en cada hogaza la marca del panadero
weighing each loaf in front of the buyer || pesando cada hogaza delante del comprador
passing on a sourdough starter through the generations || transmitiendo una masa madre a través de las generaciones
tasting every barrel before it is sold || probando cada barril antes de venderlo
sharing the cost of a large grindstone among members || repartiendo el coste de una gran piedra de molino entre los miembros
giving a free loaf to a neighbour who is ill || regalando una hogaza a un vecino enfermo
holding a contest for the best crust at the feast || celebrando un concurso de la mejor corteza en la fiesta
swapping barley between farms for a better yield || intercambiando cebada entre granjas para lograr mejor cosecha
tapping the first barrel with a toast to the fellowship || abriendo el primer barril con un brindis por la cofradía
wrapping hot loaves in cloth for the road || envolviendo hogazas calientes en un paño para el camino
hiring the poor to carry sacks for a loaf a day || contratando a los pobres para cargar sacos por una hogaza al día
rubbing the paddle with flour before each bake || frotando la pala con harina antes de cada hornada
giving the old brewers a place by the fire and a free pint || dando a los viejos cerveceros un sitio junto al fuego y una jarra gratis
settling every complaint over a short loaf in the open || zanjando a la vista de todos cada queja por una hogaza corta
paying a boy to knock on doors at the first rise of the dough || pagando a un chico para que llame a las puertas cuando la masa empieza a subir
boiling the wort slowly and speaking of the weather || hirviendo el mosto despacio y hablando del tiempo
setting a fixed hour for the sale of the first bread || fijando una hora fija para vender el primer pan
asking the women of the house for their old recipes || pidiendo a las mujeres de la casa sus recetas antiguas
keeping the oldest oven in the settlement always warm || manteniendo siempre caliente el horno más viejo del lugar
carving a wheat ear on the lintel of every member || tallando una espiga de trigo en el dintel de cada miembro
lending a bag of flour to a baker who has run short || prestando un saco de harina a un panadero que se ha quedado corto
holding a meeting over a pint of the new batch || reuniéndose ante una jarra de la nueva tanda
selling day-old bread at half price to the poor || vendiendo pan del día anterior a mitad de precio a los pobres
sampling the ale of every inn once a season || probando la cerveza de cada posada una vez por estación
guarding the grain stores through the winter || vigilando las reservas de grano durante el invierno
inviting the children to knead a small loaf of their own || invitando a los niños a amasar una hogaza pequeña
weighing the flour in the presence of a witness || pesando la harina ante un testigo
trading a barrel of ale for a cart of firewood || trocando un barril de cerveza por una carreta de leña
working all night before a feast day || trabajando toda la noche antes de un día de fiesta
carrying warm bread to the night watch at midnight || llevando pan caliente a la guardia nocturna a medianoche
testing the yeast with a pinch of sugar || probando la levadura con una pizca de azúcar
pouring out a bad batch rather than selling it || vertiendo una tanda mala en lugar de venderla
keeping a ledger of who owes bread and who owes coin || llevando un libro de quién debe pan y quién debe dinero
bragging of the lightness of their crumb || presumiendo de la ligereza de su miga
refusing to sell to a miller who cheats the weight || negándose a comprar a un molinero que engaña con el peso
making the apprentice carry the first loaf to the temple || haciendo que el aprendiz lleve la primera hogaza al templo
leaving the oven door open for the neighbours on baking day || dejando la puerta del horno abierta a los vecinos el día de hornear
taking a long walk to find the sweetest water || haciendo una larga caminata para hallar el agua más dulce
sharing a stew pot from the leftovers of the week || compartiendo una olla de guiso con las sobras de la semana
whispering the old rhyme for the rising of the dough || susurrando la vieja rima para que suba la masa
sending a few loaves to the lord with a petition attached || enviando unas hogazas al señor con una petición adjunta
[troupe phrase]
a company of players || una compañía de comediantes

[troupe names]
The Players of the Painted Cart || Los Comediantes de la Carreta Pintada
The Company of the Folding Stage || La Compañía del Escenario Plegable
The Masks and Bells || Las Máscaras y los Cascabeles
The Merry Strolling Company || La Alegre Compañía Ambulante
The Lamp and Curtain Players || Los Cómicos del Farol y el Telón
The Brothers of the Borrowed Crown || Los Hermanos de la Corona Prestada
The Fools of the Long Road || Los Locos del Camino Largo
The Tumblers and Tale Tellers || Los Volatineros y Cuentistas
The Painted Faces || Las Caras Pintadas
The Company of the Crooked Smile || La Compañía de la Sonrisa Torcida
The Wandering Wits || Los Ingenios Errantes
The Players of the Open Air || Los Cómicos al Aire Libre
The Last Act Fellowship || La Cofradía del Último Acto
The Players Who Never Rehearse || Los Cómicos que Nunca Ensayan
The Motley Company || La Compañía de los Harapos de Colores
The Cue and Candle Society || La Sociedad de la Señal y la Vela
The Troupe of Three Fools and a King || La Farándula de Tres Locos y un Rey
The Dusty Wagon Players || Los Cómicos de la Carreta Polvorienta
The Kings of Straw || Los Reyes de Paja
The Whistling Harlequins || Los Arlequines Silbadores
The Players of the Midnight Farce || Los Cómicos de la Farsa de Medianoche
The Tragic Brothers || Los Hermanos Trágicos
The Trunk and Trumpet Company || La Compañía del Baúl y la Trompeta
The Beggar Princes || Los Príncipes Mendigos
The Free Speakers of the Stage || Los Libres Hablantes del Escenario
The Players of Little Fortune || Los Comediantes de Poca Fortuna
The Curtain Call Fellowship || La Cofradía de la Salida a Escena
The Painted Sun Players || Los Cómicos del Sol Pintado
The Ballad and Buffoon Company || La Compañía de la Balada y el Bufón
The Cloak and Cymbal Players || Los Cómicos de la Capa y el Címbalo
The Happy Rogues || Los Pícaros Felices
The Vagabond Muses || Las Musas Vagabundas
The Tongues of the Fool || Las Lenguas del Bufón
The Trick and Treat Company || La Compañía del Truco y el Premio
The Raised Eyebrow || La Ceja Levantada
The Two Faced Mask Society || La Sociedad de la Máscara de Dos Caras
The Rascal Players || Los Cómicos Bribones
The Barrel Stage Brotherhood || La Hermandad del Escenario de Barriles
The Brothers of the Hidden Script || Los Hermanos del Guion Oculto
The Company of the Wooden Sword || La Compañía de la Espada de Madera

[troupe]
# folk
folk | bring laughter to the place in the coldest week of winter || llevar la risa al lugar en la semana más fría del invierno
folk | play a farce in which the common folk beat the great || representar una farsa en la que el pueblo llano vence a los poderosos
folk | teach the village children the songs of the old tales || enseñar a los niños del pueblo las canciones de los viejos cuentos
folk | give the poor a seat at the front for the price of a smile || dar a los pobres un asiento delante por el precio de una sonrisa
folk | stage the great feast day play that the whole place waits for || montar la obra del gran día de fiesta que todo el lugar espera
folk | find a home for the old actors who can no longer travel || encontrar un hogar para los viejos actores que ya no pueden viajar
folk | make people forget the hunger for one evening || hacer olvidar el hambre a la gente durante una tarde
!folk | stir up the crowd against a hated tax collector with a clever song || soliviantar a la multitud contra un odiado recaudador con una canción ingeniosa
# money
money | earn the full price of a ticket from every visitor to the fair || cobrar la entrada completa de cada visitante de la feria
money | find a patron who will pay for new costumes and a better wagon || encontrar un mecenas que pague trajes nuevos y una carreta mejor
money | fill the hat after every show with more than the last time || llenar el sombrero después de cada función con más que la vez anterior
money | clear the debts that the company has carried for three winters || saldar las deudas que la compañía arrastra desde hace tres inviernos
money | win a contract to play at the wedding of a rich family || ganar un contrato para actuar en la boda de una familia rica
money | sell copies of the best play to other companies on the road || vender copias de la mejor obra a otras compañías del camino
money | share the takings fairly among every player and hand || repartir la recaudación de forma justa entre cada actor y ayudante
!money | cheat a landlord of the rent for the stage and flee in the night || estafar a un casero el alquiler del escenario y huir de noche
# secrets
secrets | keep the real name of the masked leading player hidden || mantener oculto el nombre verdadero del primer actor enmascarado
!secrets | learn the secret of the powerful from the servants who watch the show || saber el secreto de los poderosos por los criados que ven la función
secrets | hide a play that the lord has forbidden in a cart under the costumes || esconder una obra prohibida por el señor en una carreta bajo los trajes
secrets | find out who has been copying the scripts of the company || descubrir quién ha estado copiando los guiones de la compañía
secrets | keep quiet that the famous player is really a farmer's son || callar que el famoso actor es en realidad hijo de un granjero
secrets | learn why a play had to be cut at the last minute || saber por qué hubo que cortar una obra en el último momento
!secrets | put a hidden message for a rebel into the verses of a song || meter un mensaje oculto para un rebelde en los versos de una canción
!secrets | collect the gossip of a house that has paid the company to perform || reunir los chismes de una casa que ha pagado a la compañía para actuar
# order
order | win the right to play in the place without a licence fee || ganar el derecho a actuar en el lugar sin pagar licencia
order | keep the stage and the audience from turning into a brawl || evitar que el escenario y el público se conviertan en una pelea
order | agree who plays the lead and who holds the cloak this season || acordar quién hace el papel principal y quién sostiene la capa esta temporada
order | convince the watch to allow performances after sundown || convencer a la guardia de que permita funciones después del ocaso
order | rehearse until every player knows every line of the play || ensayar hasta que cada actor se sepa cada verso de la obra
order | keep the company's rules written on the lid of the trunk || mantener las reglas de la compañía escritas en la tapa del baúl
order | settle the quarrels of the leading players before the curtain rises || zanjar las disputas de los actores principales antes de que se alce el telón
!order | have a rival company run out of the place for a made up offence || hacer expulsar del lugar a una compañía rival por un delito inventado
# land
land | win the use of a barn or yard where the company can build a stage || ganar el uso de un granero o patio donde la compañía pueda montar un escenario
land | tour every settlement along the old road before the first frost || recorrer cada lugar del camino viejo antes de la primera helada
land | find a winter home on a farm that wants help for the harvest || hallar un cobijo de invierno en una granja que quiera ayuda con la cosecha
land | claim a field at the edge of the place for the summer plays || reclamar un campo en el borde del lugar para las obras de verano
land | put the place on the map of the best companies in the realm || poner el lugar en el mapa de las mejores compañías del reino
land | share the road with the other companies without feuds || compartir el camino con las otras compañías sin enemistades
land | seek out the places where nobody has ever seen a play || buscar los lugares donde nadie ha visto nunca una obra
# faith
faith | stage the holy tale on the feast day as the temple wishes || representar el relato sagrado en el día de fiesta como desea el templo
faith | play a satire on the priests without being driven out || representar una sátira sobre los sacerdotes sin que los echen
faith | honour the patron of players with a bow before every show || honrar al patrón de los cómicos con una reverencia antes de cada función
faith | earn a blessing from the temple for the sake of its audience || ganar una bendición del templo por el bien del público
faith | pay for a rite for the player who died on the road || pagar un rito por el actor que murió en el camino
faith | keep the old custom of a prayer in the dark before the show || mantener la vieja costumbre de una oración a oscuras antes de la función
faith | tell the true story behind a tale that the temple has changed || contar la historia verdadera detrás de un relato que el templo ha cambiado

[troupe methods]
rolling into the settlement on a cart painted in bright colours || entrando en el lugar en una carreta pintada de colores vivos
setting up a stage from planks and barrels in an hour || montando un escenario con tablones y barriles en una hora
calling the crowd with a drum and a loud voice || llamando a la multitud con un tambor y una voz fuerte
juggling and tumbling to draw an audience || haciendo malabares y volteretas para atraer al público
singing the news in the form of a song || cantando las noticias en forma de canción
wearing a mask to say what no bare face may say || llevando una máscara para decir lo que ningún rostro descubierto puede decir
changing the names in a play to suit the audience || cambiando los nombres de una obra para adaptarse al público
passing the hat before the last scene || pasando el sombrero antes de la última escena
making fun of the great with a funny hat and a wooden crown || burlándose de los grandes con un sombrero gracioso y una corona de madera
rehearsing in a barn at night with the doors shut || ensayando de noche en un granero con las puertas cerradas
borrowing costumes from every house in the place || tomando prestados trajes de cada casa del lugar
sleeping in the wagons and waking before dawn to move on || durmiendo en las carretas y despertando antes del alba para seguir
inviting a local to play a part for the joy of it || invitando a un vecino a hacer un papel por puro gusto
adding a verse about the lord to every song || añadiendo un verso sobre el señor a cada canción
keeping a chest of old scripts with the best lines marked || guardando un baúl de viejos guiones con las mejores frases marcadas
arguing over the order of the acts until the last minute || discutiendo el orden de los actos hasta el último minuto
selling a portrait of the leading player to admirers || vendiendo un retrato del primer actor a los admiradores
cutting the best lines when the audience grows restless || recortando las mejores frases cuando el público se inquieta
performing the same play in a dozen different ways || representando la misma obra de una docena de maneras
pinning a notice to the door of the inn before arriving || clavando un cartel en la puerta de la posada antes de llegar
bringing a dog that does tricks to win the children over || llevando un perro que hace trucos para ganarse a los niños
paying a boy to shout the first laugh in the crowd || pagando a un chico para que suelte la primera risa entre el público
bowing deep after the last line and again after the applause || haciendo una gran reverencia tras el último verso y otra tras el aplauso
trading stories with innkeepers in return for a bed || intercambiando historias con posaderos a cambio de una cama
holding an open rehearsal for the whole settlement to see || celebrando un ensayo abierto para que lo vea todo el lugar
hanging the costumes out to dry by the fire || colgando los trajes a secar junto al fuego
learning the local dialect to make the jokes land || aprendiendo el habla local para que los chistes den en el blanco
hiding a loose floorboard where the takings are kept || escondiendo un tablón suelto donde se guardan las ganancias
shouting the old lines of a play across the street for fun || gritando por la calle las viejas frases de una obra por diversión
sewing the torn costume at the side of the stage || cosiendo el traje roto al lado del escenario
telling a story of a lost king to bring a tear || contando la historia de un rey perdido para sacar una lágrima
paying the old players a share of the new plays || pagando a los viejos actores una parte de las obras nuevas
rewarding the audience with an extra tune at the end || recompensando al público con una melodía extra al final
leaving town before the creditors wake up || dejando el lugar antes de que despierten los acreedores
looking through a hole in the curtain to count the house || mirando por un agujero del telón para contar el público
trading a play for a good meal at a wealthy house || cambiando una obra por una buena comida en una casa rica
practising a fall from a chair until it looks real || practicando una caída de una silla hasta que parezca real
making the villain wear a black hat and a long moustache || haciendo que el villano lleve un sombrero negro y un bigote largo
guarding the best script with a lock and a promise || guardando el mejor guion con un candado y una promesa
telling the audience to sit down and be quiet in verse || mandando al público sentarse y callar en verso
[ratcatchers phrase]
a league of ratcatchers || una liga de cazarratas

[ratcatchers names]
The Brothers of the Gnawed Cheese || Los Hermanos del Queso Roído
The Ratcatchers of the Lower Lanes || Los Cazarratas de los Callejones Bajos
The Trap and Terrier Men || Los Hombres de la Trampa y el Perro de Presa
The Whiskered Enemies || Los Enemigos de los Bigotes
The League of the Black Sack || La Liga del Saco Negro
The Tail Counters || Los Contadores de Colas
The Society of the Clean Cellar || La Sociedad del Sótano Limpio
The Pied Fellowship || La Cofradía Moteada
The Grey Pest Hunters || Los Cazadores de la Plaga Gris
The Sons of the Poisoned Grain || Los Hijos del Grano Envenenado
The Order of the Rat King || La Orden del Rey de las Ratas
The Dirty Hands Brotherhood || La Hermandad de las Manos Sucias
The Night Hunters of the Granary || Los Cazadores Nocturnos del Granero
The Small Game Company || La Compañía de la Caza Menor
The Gnaw Stoppers || Los Detenedores del Roído
The Weasel and Ferret Society || La Sociedad de la Comadreja y el Hurón
The Sack and Snare Men || Los Hombres del Saco y el Lazo
The Lords of the Lowest Floor || Los Señores del Piso Más Bajo
The Rodent Reapers || Los Segadores de Roedores
The Brothers of the Biting Dark || Los Hermanos de la Oscuridad que Muerde
The Rat Takers' League || La Liga de los Atrapadores de Ratas
The Fellowship of Silent Steps || La Cofradía de los Pasos Silenciosos
The Cat Friends || Los Amigos de los Gatos
The Cellar and Attic Company || La Compañía del Sótano y el Desván
The Vermin Wardens || Los Guardianes contra la Alimaña
The Whisker Cutters || Los Cortabigotes
The Stinking Brothers || Los Hermanos Apestosos
The Patient Snare Society || La Sociedad del Lazo Paciente
The Poison and Pitch Fellowship || La Cofradía del Veneno y la Brea
The Little Teeth Hunters || Los Cazadores de Dientecitos
The Fine Nose Company || La Compañía del Buen Olfato
The Rat Piper's Heirs || Los Herederos del Flautista de Ratas
The Tail and Tooth Brothers || Los Hermanos de Cola y Diente
The Bait and Barrel League || La Liga del Cebo y el Barril
The Fifty Rats a Night Club || El Club de las Cincuenta Ratas por Noche
The Grain Savers || Los Salvadores del Grano
The Dark Corner Brotherhood || La Hermandad del Rincón Oscuro
The Clean Floor Order || La Orden del Suelo Limpio
The Hole Stoppers || Los Tapadores de Agujeros
The Walkers of the Rat Roads || Los Caminantes de los Caminos de Ratas

[ratcatchers]
# money
money | win the yearly contract to clear the granaries before the harvest || ganar el contrato anual para limpiar los graneros antes de la cosecha
money | charge a fair price for every house, however poor || cobrar un precio justo por cada casa, por pobre que sea
money | get a bounty from the council for every hundred tails brought in || conseguir una recompensa del consejo por cada cien colas entregadas
money | buy a good ratting dog and a ferret with the next season's pay || comprar un buen perro ratonero y un hurón con la paga de la próxima temporada
money | stop other trades from doing the work for half the price || impedir que otros oficios hagan el trabajo por la mitad del precio
money | sell the secret poison to a baker or a miller who pays well || vender el veneno secreto a un panadero o molinero que pague bien
money | save enough to buy a house with no rats in it || ahorrar lo suficiente para comprar una casa sin ratas
!money | bring in a few rats on purpose to keep the work coming || meter unas cuantas ratas a propósito para que no falte el trabajo
# folk
folk | teach the children how to keep their food safe from pests || enseñar a los niños a mantener su comida a salvo de las plagas
folk | free the poorest houses of rats without taking a coin || librar de ratas las casas más pobres sin cobrar una moneda
folk | win the respect that the dirty work should have earned || ganarse el respeto que debería haber merecido el trabajo sucio
folk | turn the scorn of the neighbours into thanks || convertir el desprecio de los vecinos en agradecimiento
folk | save the harvest feast from a plague of mice || salvar la fiesta de la cosecha de una plaga de ratones
folk | give the apprentices a clean bed and a hot meal after a hard night || dar a los aprendices una cama limpia y una comida caliente tras una noche dura
folk | find a trade for the old ratcatchers whose legs have failed || encontrar un oficio para los viejos cazarratas a los que les han fallado las piernas
!folk | frighten a landlord who refuses to mend the holes in the house || asustar a un casero que se niega a arreglar los agujeros de la casa
# order
order | agree on who hunts in which lane and which cellar || acordar quién caza en qué callejón y en qué sótano
order | keep a book of the houses that have been cleared and when || llevar un libro de las casas que se han limpiado y cuándo
order | stop untrained hunters from using poison near the wells || impedir que cazadores sin formación usen veneno cerca de los pozos
order | make the council fine the houses that leave out food and waste || lograr que el consejo multe a las casas que dejan comida y basura fuera
order | teach every new ratcatcher the old rules of the trade || enseñar a cada cazarratas nuevo las viejas reglas del oficio
order | set a standard for the traps so that no cat is hurt || fijar una norma para las trampas para que ningún gato salga herido
order | get a clean burying place for the dead pests so they do not spread illness || conseguir un lugar limpio para enterrar a las plagas muertas y que no propaguen enfermedades
# secrets
secrets | keep the secret of the poison mixture from other trades || guardar el secreto de la mezcla del veneno de otros oficios
!secrets | learn where the rats nest in every house of the place || saber dónde anidan las ratas en cada casa del lugar
secrets | find out why a plague of rats came all at once || averiguar por qué llegó de golpe una plaga de ratas
secrets | follow the old tunnels that lead under the oldest houses || seguir los viejos túneles que llevan bajo las casas más antiguas
secrets | keep quiet what the ratcatchers have seen in the cellars of the great || callar lo que los cazarratas han visto en los sótanos de los grandes
!secrets | sell what has been seen in a rich man's cellar to a rival || vender lo visto en el sótano de un hombre rico a un rival
!secrets | follow a thief into a house through the holes that only rats can pass || seguir a un ladrón a una casa por los agujeros por los que solo pasan las ratas
!order | have a rival league blamed for the plague of the lane || hacer culpar a una liga rival de la plaga del callejón
# faith
faith | prove that the rat king of the old tale was never a curse || probar que el rey de las ratas del viejo cuento nunca fue una maldición
faith | clean the temple store of the pests that gnaw the offerings || limpiar el almacén del templo de las plagas que roen las ofrendas
faith | refuse to kill the white rat that the priests call sacred || negarse a matar a la rata blanca que los sacerdotes llaman sagrada
faith | take the omen of a dead rat on a doorstep seriously || tomar en serio el presagio de una rata muerta en un umbral
faith | have the poor of the league buried with the same rite as the rich || lograr que los pobres de la liga sean enterrados con el mismo rito que los ricos
faith | burn a candle for the apprentice who died of the plague || encender una vela por el aprendiz que murió de la peste
faith | pray each night for a clean and healthy house || rezar cada noche por una casa limpia y sana
# land
land | clear the rats from the fields before the grain is cut || limpiar las ratas de los campos antes de segar el grano
land | keep the pests from spreading to the next farm along the road || evitar que las plagas pasen a la siguiente granja del camino
land | claim the rubbish ground where the pests breed as the league's own || reclamar el basurero donde crían las plagas como propio de la liga
land | map every hole, tunnel and nest along the edge of the place || trazar un mapa de cada agujero, túnel y nido en el borde del lugar
land | find a clean place to keep the dogs and ferrets of the league || hallar un lugar limpio donde guardar los perros y hurones de la liga
land | keep the larders of the great houses free from gnawing || mantener las despensas de las casas grandes libres de roeduras
land | make farmers put the grain in sealed bins || conseguir que los granjeros guarden el grano en arcones cerrados

[ratcatchers methods]
setting snares along the baseboards and under the stairs || colocando lazos a lo largo de los zócalos y bajo las escaleras
laying a trail of grain to a sack trap || tendiendo un rastro de grano hasta una trampa de saco
sending a good ratting dog into a hole after a rat || mandando a un buen perro ratonero a un agujero tras una rata
mixing the poison in secret by the light of a candle || mezclando el veneno en secreto a la luz de una vela
counting the tails at the end of the night to claim the pay || contando las colas al acabar la noche para cobrar la paga
stuffing the holes with broken glass and straw || rellenando los agujeros con cristal roto y paja
listening at the planks at dead of night for gnawing || escuchando los tablones en plena noche en busca de roeduras
keeping a ferret in a basket by the hearth || guardando un hurón en una cesta junto al hogar
wearing thick leather gloves and tall boots || llevando guantes de cuero grueso y botas altas
dropping a dead rat on the doorstep to show proof of the work || dejando una rata muerta en el umbral como prueba del trabajo
following the droppings to find the nest || siguiendo los excrementos para hallar el nido
hiring the street boys to flush out the pests || contratando a los chicos de la calle para espantar a las plagas
setting a bait of cheese and honey || poniendo un cebo de queso y miel
lighting smoke in the cellar to drive the rats upward || encendiendo humo en el sótano para empujar a las ratas hacia arriba
checking every grain sack for chewed corners || revisando cada saco de grano por si tiene esquinas roídas
trading tales of the biggest rat ever caught || intercambiando historias de la rata más grande jamás capturada
burning the dead pests in a pit outside the settlement || quemando las plagas muertas en un foso fuera del lugar
carrying a bell to warn a house that the hunt begins || llevando una campanilla para avisar a una casa de que empieza la caza
cleaning the cellar floor after the job with lye || limpiando el suelo del sótano con lejía tras el trabajo
sleeping in the day and working only at night || durmiendo de día y trabajando solo de noche
swearing never to tell what is seen in a customer's house || jurando no contar nunca lo que se ve en la casa de un cliente
making a rat pie for a dare and a laugh || haciendo un pastel de rata por un reto y una risa
teaching the cats of the street to work for the league || enseñando a los gatos de la calle a trabajar para la liga
posting a notice of the poison laid on each door || colocando un aviso del veneno puesto en cada puerta
sealing the old holes with stone and mortar || sellando los viejos agujeros con piedra y mortero
sharing the best rat dog among the whole league || compartiendo el mejor perro cazarratas entre toda la liga
paying a few coins to the miller for the right to hunt in the mill || pagando unas monedas al molinero por el derecho a cazar en el molino
leading the apprentice by the hand on the first night || llevando al aprendiz de la mano en su primera noche
draining the old cistern to hunt the rats that live in it || vaciando la vieja cisterna para cazar las ratas que viven allí
hanging a line of tails at the door of the league as a sign || colgando una hilera de colas en la puerta de la liga como señal
boasting loudly of the night's catch at the tavern || presumiendo a voces en la taberna de la captura de la noche
washing hands in lye and vinegar before every meal || lavándose las manos con lejía y vinagre antes de cada comida
spreading sand on the cellar floor to show the new tracks || esparciendo arena en el suelo del sótano para ver las huellas nuevas
filling an old barrel with water to drown the rats that fall in || llenando un barril viejo de agua para ahogar a las ratas que caen dentro
leaving a cat's hair at the mouth of a hole to scare them || dejando pelo de gato en la boca de un agujero para asustarlas
checking the old stories of a house before the hunt || comprobando las viejas historias de una casa antes de la caza
counting the rats of a house by the droppings left in a week || contando las ratas de una casa por lo que dejan en una semana
taking a rat in a sack to prove the plague was real || llevando una rata en un saco para probar que la plaga era real
showing the traps to the child who asks questions || enseñando las trampas al niño que hace preguntas
keeping the dogs from fighting each other with a firm voice || evitando que los perros se peleen con una voz firme
telling the housewives to keep the lid on the grain || diciendo a las amas de casa que mantengan tapado el grano
whistling a tune that the rats seem to hate || silbando una melodía que las ratas parecen odiar
[gravediggers phrase]
a brotherhood of gravediggers || una hermandad de sepultureros

[gravediggers names]
The Brothers of the Deep Spade || Los Hermanos de la Pala Honda
The Order of the Last Bed || La Orden del Último Lecho
The Diggers of the Quiet Ground || Los Cavadores de la Tierra Callada
The Spade and Lantern Men || Los Hombres de la Pala y el Farol
The Keepers of the Narrow House || Los Guardianes de la Casa Estrecha
The Fellowship of the Long Sleep || La Cofradía del Sueño Largo
The Hands in the Earth || Las Manos en la Tierra
The Night Shift of the Dead || El Turno de Noche de los Muertos
The Mourners' Spades || Las Palas de los Dolientes
The Company of the Six Feet || La Compañía de los Seis Pies
The Brothers of the Open Grave || Los Hermanos de la Fosa Abierta
The Earth Keepers || Los Guardianes de la Tierra
The Silent Burial Society || La Sociedad del Entierro Silencioso
The Black Shovel Fellowship || La Cofradía de la Pala Negra
The Order of the Last Rite || La Orden del Último Rito
The Pallbearers' Brotherhood || La Hermandad de los Portadores del Féretro
The Bone and Soil Company || La Compañía del Hueso y la Tierra
The Gravewardens || Los Guardatumbas
The Dusk Diggers || Los Cavadores del Crepúsculo
The Friends of the Forgotten Dead || Los Amigos de los Muertos Olvidados
The Fellowship of the Frozen Spade || La Cofradía de la Pala Helada
The Rest Givers || Los Dadores de Descanso
The Coffin and Cord Men || Los Hombres del Ataúd y la Cuerda
The Layers of the Stone || Los Colocadores de la Piedra
The Brotherhood of the Muddy Boots || La Hermandad de las Botas Embarradas
The Soil and Silence Company || La Compañía de la Tierra y el Silencio
The Hole Makers of the Quiet Hour || Los Hacedores de Hoyos de la Hora Callada
The Shovel and Shroud Society || La Sociedad de la Pala y la Mortaja
The Worm's Friends || Los Amigos del Gusano
The Last Hosts || Los Últimos Anfitriones
The Order of the Quiet Grave || La Orden de la Tumba Quieta
The Lowering Brothers || Los Hermanos del Descenso
The Burial Rope Company || La Compañía de la Cuerda del Entierro
The Keepers of the Names in Stone || Los Guardianes de los Nombres en Piedra
The Grave and Garland Society || La Sociedad de la Tumba y la Guirnalda
The Brothers of the Cold Earth || Los Hermanos de la Tierra Fría
The Tallymen of the Dead || Los Contadores de los Muertos
The Whisperers at the Grave || Los Susurradores de la Tumba
The Closing Spade || La Pala que Cierra
The Dusty Black Coats || Los Abrigos Negros Polvorientos

[gravediggers]
# faith
faith | give every body a burial with the full rite of the temple || dar a cada cuerpo un entierro con el rito completo del templo
faith | keep the graves of the poor as sacred as those of the great || mantener las tumbas de los pobres tan sagradas como las de los grandes
faith | say a quiet word over a grave that no priest will bless || decir una palabra queda sobre una tumba que ningún sacerdote quiere bendecir
faith | look after the old graves that have no family to tend them || cuidar las viejas tumbas que no tienen familia que las atienda
faith | calm the old fear that the dead walk after sundown || calmar el viejo miedo a que los muertos anden tras el ocaso
faith | honour the dead of the settlement on the day of remembrance || honrar a los muertos del lugar el día del recuerdo
faith | bury the unknown traveller with the same honour as a lord || enterrar al viajero desconocido con el mismo honor que a un señor
!faith | frighten the village with a tale of a restless dead man to raise the fees || asustar al pueblo con la historia de un muerto inquieto para subir las tarifas
# money
money | fix the fee for a burial that the poor can still pay || fijar la tarifa de un entierro que los pobres aún puedan pagar
money | keep the coffin makers from charging more at a time of plague || impedir que los ataúdes se encarezcan en tiempos de peste
money | win a fair wage from the temple for the hardest work of all || conseguir un salario justo del templo por el trabajo más duro de todos
money | take a share of what the wealthy leave for a fine grave || llevarse una parte de lo que los ricos dejan para una buena tumba
money | save a fund for the burial of those who die without coin || ahorrar un fondo para el entierro de los que mueren sin dinero
money | stop rival diggers from taking jobs for half the price || impedir que cavadores rivales se lleven trabajos por la mitad del precio
money | get a small pension for the old diggers whose backs are broken || conseguir una pequeña pensión para los viejos cavadores con la espalda rota
!money | sell the good boots and rings of the dead before the coffin is closed || vender las buenas botas y los anillos de los muertos antes de cerrar el ataúd
# order
order | keep a register of every grave and who lies in it || llevar un registro de cada tumba y de quién yace allí
order | decide who is buried first when the dead are many || decidir quién es enterrado primero cuando los muertos son muchos
order | make sure every burial is done within three days of the death || procurar que cada entierro se haga en los tres días siguientes a la muerte
order | arrange the graves in neat rows to keep the ground well used || disponer las tumbas en filas ordenadas para aprovechar bien el terreno
order | refuse to bury anyone without a witness who saw the death || negarse a enterrar a nadie sin un testigo que viera la muerte
order | work out where to bury the dead in a time of plague || decidir dónde enterrar a los muertos en tiempos de peste
order | teach the apprentices to dig a grave straight and deep || enseñar a los aprendices a cavar una tumba recta y honda
!order | have a rival digger accused of robbing a grave || hacer que acusen a un cavador rival de robar una tumba
# secrets
secrets | keep quiet what has been found in a coffin that was opened || callar lo que se ha encontrado en un ataúd que se abrió
secrets | learn who is buried in the unmarked grave beyond the hedge || saber quién yace en la tumba sin nombre más allá del seto
secrets | hide the grave of someone the great want to be forgotten || ocultar la tumba de alguien a quien los grandes quieren hacer olvidar
secrets | keep the night work of the brotherhood hidden from the living || mantener oculto a los vivos el trabajo nocturno de la hermandad
secrets | learn the cause of death that the healer will not write down || saber la causa de la muerte que el sanador no quiere anotar
!secrets | bury a body quietly for a man who pays well and asks no questions || enterrar un cuerpo en silencio para un hombre que paga bien y no hace preguntas
!secrets | dig up a grave by night to hide what was put in it || desenterrar una tumba de noche para ocultar lo que se puso dentro
!secrets | learn from the dead what the living would pay to hide || saber de los muertos lo que los vivos pagarían por ocultar
# folk
folk | stand by the grieving family through the whole burial || acompañar a la familia en duelo durante todo el entierro
folk | make sure that no child is buried without someone to weep || procurar que ningún niño sea enterrado sin alguien que lo llore
folk | win the plain thanks of the people for work that nobody wants || ganarse el sencillo agradecimiento de la gente por un trabajo que nadie quiere
folk | share a meal with the mourners after the last spadeful || compartir una comida con los dolientes tras la última palada
folk | teach the village that the dead are not to be feared || enseñar al pueblo que a los muertos no hay que temerlos
folk | keep alive the old songs and customs of a burial || mantener vivas las viejas canciones y costumbres de un entierro
folk | carry the poor to their graves with a proper procession || llevar a los pobres a sus tumbas con una procesión digna
# land
land | keep the burial ground free of weeds and wandering cattle || mantener el camposanto libre de malas hierbas y ganado errante
land | win more ground for the dead as the place grows || ganar más terreno para los muertos a medida que crece el lugar
land | stop a landlord from ploughing over the old graves || impedir que un casero arase las viejas tumbas
land | mark the boundary of the ground with stones that last || marcar el límite del terreno con piedras que duren
land | choose the best soil and the driest rise for the new graves || elegir la mejor tierra y el alto más seco para las tumbas nuevas
land | keep the paths to the graves clear in the winter snow || mantener despejados los senderos a las tumbas en la nieve del invierno
land | claim the right to dig on the land of those who died without heirs || reclamar el derecho a cavar en las tierras de los que murieron sin herederos

[gravediggers methods]
digging before dawn so that the grave is ready at the hour || cavando antes del alba para que la tumba esté lista a la hora
lowering the coffin on ropes held by six strong hands || bajando el ataúd con cuerdas sostenidas por seis manos fuertes
wearing black coats and carrying a lantern at the funeral || vistiendo abrigos negros y llevando un farol en el funeral
writing the name on a plain stone with a chisel || escribiendo el nombre en una piedra lisa con un cincel
keeping a book of the dead with date and cause || llevando un libro de los muertos con fecha y causa
tolling the bell once for every year of the dead person || tocando la campana una vez por cada año del difunto
planting a rosemary bush at the head of each grave || plantando un romero a la cabecera de cada tumba
sharing the heavy work in turns so that nobody breaks a back || compartiendo el trabajo pesado por turnos para que nadie se parta la espalda
placing a coin in the hand of the dead for the journey || poniendo una moneda en la mano del muerto para el viaje
singing the old burial song low as the earth falls || cantando bajo la vieja canción del entierro mientras cae la tierra
burying with the feet to the east and the head to the west || enterrando con los pies al este y la cabeza al oeste
smoking a pipe at the edge of the ground to pass the night shift || fumando en pipa al borde del terreno para pasar el turno de noche
washing the body and wrapping it in a plain white shroud || lavando el cuerpo y envolviéndolo en una mortaja blanca y sencilla
standing the spade upright in the earth to mark a grave in progress || clavando la pala en la tierra para señalar una tumba en curso
keeping the tools clean and oiled in a shed by the ground || manteniendo las herramientas limpias y engrasadas en un cobertizo junto al terreno
asking the priest for the right words and doing without if needed || pidiendo al sacerdote las palabras justas y arreglándose sin ellas si hace falta
taking the money for the dig before the family cries || cobrando el trabajo de cavar antes de que la familia llore
opening an old grave only in the presence of a witness || abriendo una tumba vieja solo ante un testigo
leaving a handful of earth for the family to throw || dejando un puñado de tierra para que lo arroje la familia
telling ghost stories to the new apprentice to test the nerve || contando historias de fantasmas al aprendiz nuevo para probar su temple
drinking a cup of strong spirits when the work is done || bebiendo una copa de licor fuerte cuando acaba el trabajo
digging deeper in the frost than the mourners ever see || cavando en la helada más hondo de lo que los dolientes ven jamás
keeping a list of graves that have not been visited in years || guardando una lista de tumbas que no se visitan desde hace años
laying out the dead in the order that they came || colocando a los muertos en el orden en que llegaron
smoothing the earth over a new grave with the flat of the spade || alisando la tierra sobre una tumba nueva con el plano de la pala
meeting after each burial to count the day's work || reuniéndose tras cada entierro para contar el trabajo del día
sending a boy with a lantern to light the way home || enviando a un chico con un farol para alumbrar el camino de vuelta
laying a pale flower on the grave of the stranger || dejando una flor pálida en la tumba del forastero
keeping the dead company through the last night before the burial || haciendo compañía a los muertos durante la última noche antes del entierro
speaking little and listening to the grief of others || hablando poco y escuchando el dolor ajeno
keeping the stones upright with a wedge of oak || manteniendo derechas las piedras con una cuña de roble
mixing lime into the earth in a time of fever || mezclando cal con la tierra en tiempos de fiebre
carrying a small book of prayers in the pocket || llevando en el bolsillo un pequeño libro de oraciones
paying a boy a coin to keep the crows away || pagando una moneda a un chico para mantener alejados a los cuervos
hushing the children who play too close to the ground || haciendo callar a los niños que juegan demasiado cerca del terreno
passing the old digger's spade to the next in line || pasando la pala del viejo cavador al siguiente de la fila
bowing once to the grave before turning away || inclinándose una vez ante la tumba antes de darle la espalda
marking each season with a little feast at the old graves || marcando cada estación con una pequeña fiesta junto a las tumbas viejas
sharing the news of a death from door to door at dawn || llevando la noticia de una muerte de puerta en puerta al amanecer
mending the broken stones before the first rain || arreglando las piedras rotas antes de la primera lluvia
staying silent when a question is too close to the living || guardando silencio cuando una pregunta roza demasiado a los vivos

[alchemists phrase]
a circle of alchemists || un círculo de alquimistas

[alchemists names]
The Silver Crucible || El Crisol de Plata
The Brothers of the Retort || Los Hermanos de la Retorta
The Seekers of the Stone || Los Buscadores de la Piedra
The Order of the Third Fire || La Orden del Tercer Fuego
The Quiet Alembic || El Alambique Callado
The Gilded Vial || El Frasco Dorado
The Circle of Quicksilver || El Círculo del Azogue
The Slow Furnace || El Horno Lento
The Salt and Sulphur Society || La Sociedad de la Sal y el Azufre
The Patient Flame || La Llama Paciente
The Green Lion's Table || La Mesa del León Verde
The Scholars of the Great Work || Los Sabios de la Gran Obra
The Copper Moon || La Luna de Cobre
The Ashen Hands || Las Manos Cenicientas
The Sealed Flask || El Matraz Sellado
The Weighers of Dust || Los Pesadores del Polvo
The Order of the Red Elixir || La Orden del Elixir Rojo
The Cinder Philosophers || Los Filósofos de la Ceniza
The Crooked Scales || Las Balanzas Torcidas
The Lead Dreamers || Los Soñadores del Plomo
The Fellowship of the Still || La Hermandad del Destilador
The Amber Cabinet || El Gabinete de Ámbar
The Midnight Distillers || Los Destiladores de Medianoche
Master Orrin's Pupils || Los Discípulos del Maestro Orrin
The Glass and Ash Club || El Club del Vidrio y la Ceniza
The Phoenix Powder || El Polvo del Fénix
The Keepers of the Formula || Los Guardianes de la Fórmula
The Wise Cauldron || El Caldero Sabio
The Tinkers of Gold || Los Remendones del Oro
The Violet Vapour || El Vapor Violeta
The Order of the Burning Page || La Orden de la Página Ardiente
The Measure and the Flame || La Medida y la Llama
The Last Ingredient || El Último Ingrediente
The Cracked Mortar || El Mortero Agrietado
The Society of Slow Gold || La Sociedad del Oro Lento
The Philosophers of Soot || Los Filósofos del Hollín
The Brass Alembic Club || El Club del Alambique de Latón
The Heirs of the Old Recipe || Los Herederos de la Vieja Receta
The Bubbling Order || La Orden Burbujeante
The Seventh Distillation || La Séptima Destilación
The Bitter Spirits || Los Espíritus Amargos

[alchemists]
# money
money | find a patron rich enough to pay for a full year of costly reagents || encontrar a un mecenas lo bastante rico para pagar un año entero de costosos reactivos
money | sell a trusted remedy in every house and never run short of customers || vender un remedio de confianza en cada casa y no quedarse nunca sin clientes
money | buy up the rare salts before a rival circle can raise their price || comprar las sales raras antes de que un círculo rival suba su precio
money | turn a fair profit from a tonic that cures nothing but pleases everyone || sacar un buen beneficio de un tónico que no cura nada pero a todos agrada
money | pay off the debts that the great work has piled up over many winters || saldar las deudas que la gran obra ha ido acumulando durante muchos inviernos
money | win the favour of a rich widow who dreams of a youth that never fades || ganarse el favor de una viuda rica que sueña con una juventud eterna
money | secure a steady stream of coin from the sale of dyes and fine inks || asegurar un flujo constante de monedas con la venta de tintes y tintas finas
!money | sell a false stone to a greedy buyer and be far away by the next season || vender una piedra falsa a un comprador codicioso y estar lejos la próxima estación
!money | drain the purse of an old patron by promising results that never come || vaciar la bolsa de un viejo mecenas prometiéndole resultados que nunca llegan
# land
land | secure a dry cellar of their own where the furnaces may burn day and night || asegurar un sótano seco propio donde los hornos ardan día y noche
land | rent a patch of poor ground where the strangest herbs will grow || arrendar un trozo de tierra pobre donde crezcan las hierbas más extrañas
land | buy the empty house at the edge of town to use as a proper laboratory || comprar la casa vacía a las afueras para usarla como laboratorio de verdad
land | gather clay and ore from the hills around without paying any lord for it || reunir arcilla y mineral de las colinas cercanas sin pagar a ningún señor
land | claim the old kiln on the outskirts and turn it into a great furnace || reclamar el viejo horno de las afueras y convertirlo en un gran fogón
land | win the right to grow a garden of poisonous plants behind high fences || ganar el derecho a cultivar un huerto de plantas venenosas tras altas vallas
land | move the workshop far from neighbours who complain about the smoke || trasladar el taller lejos de los vecinos que se quejan del humo
# faith
faith | prove that the work of the circle serves the faith and not its enemies || probar que la obra del círculo sirve a la fe y no a sus enemigos
faith | answer the priests who call the furnaces a mockery of the divine craft || responder a los sacerdotes que llaman a los hornos burla del oficio divino
faith | bless each new batch of draught in the quiet of the small hours || bendecir cada nueva tanda de elixir en la quietud de la madrugada
faith | gather the old texts that speak of purifying the soul alongside the metal || reunir los textos antiguos que hablan de purificar el alma junto al metal
faith | find the holy meaning hidden in the seven stages of the great work || hallar el sentido sagrado oculto en las siete etapas de la gran obra
faith | make peace with the temple by giving its healers a share of the remedies || hacer las paces con el templo dándole a sus sanadores una parte de los remedios
!faith | use the temple's own relics as an ingredient and hide every trace of it || usar las reliquias del propio templo como ingrediente y borrar todo rastro
# order
order | set clear rules for who may hold the key to the dangerous cabinet || fijar normas claras sobre quién puede guardar la llave del armario peligroso
order | keep a strict record of every formula tried, failed or only half understood || llevar un registro estricto de cada fórmula probada, fallida o apenas entendida
order | train apprentices properly so that fewer of them burn their hands or worse || formar bien a los aprendices para que menos de ellos se quemen las manos o algo peor
order | agree on one honest scale of weights so that no rival can claim a different result || acordar una escala honrada de pesos para que ningún rival alegue otro resultado
order | ban the careless use of fire during the dry months of summer || prohibir el uso descuidado del fuego durante los meses secos del verano
order | persuade the council to let the circle inspect every seller of remedies || convencer al consejo de que el círculo inspeccione a cada vendedor de remedios
order | arrange the shelves so that nothing dangerous sits beside the wrong powder || ordenar los estantes para que nada peligroso quede junto al polvo equivocado
!order | silence an apprentice who has seen too much of the real recipes || acallar a un aprendiz que ha visto demasiado de las recetas verdaderas
# secrets
secrets | steal back the notebook that vanished from the cellar last autumn || recuperar el cuaderno que desapareció del sótano el otoño pasado
secrets | decipher the cramped writing of a dead master's final pages || descifrar la letra apretada de las últimas páginas de un maestro muerto
secrets | keep the true formulas hidden from all but the three eldest brothers || mantener las fórmulas verdaderas ocultas salvo para los tres hermanos más ancianos
secrets | discover what the stranger in the grey coat really wants from the work || descubrir qué quiere en realidad de la obra el forastero del abrigo gris
secrets | find the missing step that makes every transmutation fail at the last hour || hallar el paso perdido que hace fracasar toda transmutación en la última hora
secrets | learn whether a rival circle has already cracked the great secret || saber si un círculo rival ya ha descubierto el gran secreto
!secrets | read the private letters of a rival master to learn the best methods || leer las cartas privadas de un maestro rival para conocer sus mejores métodos
!secrets | copy the formulas of another circle while its members sleep at night || copiar las fórmulas de otro círculo mientras sus miembros duermen de noche
# folk
folk | make cheap remedies that the poor can afford without a loan || preparar remedios baratos que los pobres puedan pagar sin pedir un préstamo
folk | teach the common people which herbs are safe and which are deadly || enseñar a la gente común qué hierbas son seguras y cuáles mortales
folk | clear the circle's name after the accident that frightened the street || limpiar el nombre del círculo tras el accidente que asustó a la calle
folk | show the townsfolk one true wonder to end the rumours of black magic || mostrar a los vecinos una maravilla verdadera para acabar con los rumores de magia negra
folk | cure the cough that has troubled the poorest lanes for three winters || curar la tos que lleva tres inviernos afectando a los callejones más pobres
folk | win the trust of the neighbours who fear the smell and the strange lights || ganarse la confianza de los vecinos que temen el olor y las luces extrañas

[alchemists methods]
brewing small batches and testing them on volunteers who ask for payment || elaborando pequeñas tandas y probándolas con voluntarios que piden una paga
keeping the furnace lit day and night with a rota of tired apprentices || manteniendo encendido el horno de día y de noche con un turno de aprendices cansados
sending sample vials as gifts to the households that might become patrons || enviando frascos de muestra como regalo a las casas que podrían ser mecenas
writing every formula in a private cipher that only the eldest can read || escribiendo cada fórmula en una clave privada que solo los más ancianos leen
trading rare powders with travellers passing through for the oddest things || cambiando polvos raros con viajeros de paso por las cosas más extrañas
weighing each ingredient twice and recording the result in a locked ledger || pesando cada ingrediente dos veces y anotando el resultado en un libro cerrado
hiding the dangerous experiments in a cellar with a very heavy door || escondiendo los experimentos peligrosos en un sótano con una puerta muy pesada
offering free remedies to the sick in return for a good word in the street || ofreciendo remedios gratis a los enfermos a cambio de una buena palabra en la calle
testing every new mixture on a stray cat before anyone tastes it || probando cada mezcla nueva en un gato callejero antes de que nadie la pruebe
inviting scholars from far away to argue over the meaning of old recipes || invitando a eruditos de lejos a discutir el significado de recetas antiguas
dyeing cloth in startling colours to prove that the craft is more than gold || tiñendo telas de colores asombrosos para probar que el oficio es más que oro
collecting ash, soot and slag from every smith and baker in town || recogiendo ceniza, hollín y escoria de cada herrero y panadero del lugar
lending apprentices to patrons who want a private demonstration at home || prestando aprendices a los mecenas que desean una demostración privada en casa
hanging bundles of dried herbs across every beam of the workshop || colgando manojos de hierbas secas de cada viga del taller
buying old books at fair prices from heirs who cannot read them || comprando libros viejos a buen precio a herederos que no saben leerlos
keeping a sharp eye on strangers who ask too many questions about the work || vigilando de cerca a los forasteros que hacen demasiadas preguntas sobre la obra
swearing each newcomer to a long oath before showing the inner room || haciendo jurar a cada recién llegado un largo voto antes de enseñarle la sala interior
mixing the remedy sold to the poor with a little honey to hide the taste || mezclando con un poco de miel el remedio que se vende a los pobres para ocultar el sabor
measuring the weather and the moon before starting each important brew || midiendo el tiempo y la luna antes de empezar cada preparado importante
letting rumours of a great discovery spread and then denying them politely || dejando correr rumores de un gran descubrimiento y desmintiéndolos con cortesía
paying a poor scribe to copy damaged pages before they crumble away || pagando a un escriba pobre para copiar páginas dañadas antes de que se deshagan
putting up warning signs on the door after the third small fire || poniendo carteles de aviso en la puerta tras el tercer incendio pequeño
dividing the work so that nobody knows the whole of any formula || repartiendo el trabajo para que nadie conozca entera ninguna fórmula
asking the old and the sick about the remedies their grandmothers used || preguntando a ancianos y enfermos por los remedios de sus abuelas
borrowing glassware from the potter and returning it cracked, with apologies || tomando prestado vidrio del alfarero y devolviéndolo roto, con disculpas
keeping a pet raven that tells the circle when a stranger arrives || criando un cuervo que avisa al círculo cuando llega un forastero
making friends with the apothecary and quarrelling with the physician || haciéndose amigos del boticario y enemistándose con el médico
selling bottles of coloured water during the quiet weeks of winter || vendiendo botellas de agua de colores durante las semanas tranquilas del invierno
sneaking into the library to read the pages that are chained shut || colándose en la biblioteca para leer las páginas encadenadas
leaving offerings of good wine for the old master's memory every year || dejando ofrendas de buen vino a la memoria del viejo maestro cada año
laying traps for thieves with harmless but very smelly powders || tendiendo trampas a los ladrones con polvos inofensivos pero muy apestosos
teaching the children of the street simple tricks with fire and colour || enseñando a los niños de la calle trucos sencillos con fuego y color
sealing the finished draught with wax and marking each flask with a number || sellando con cera el elixir terminado y marcando cada frasco con un número
meeting only on moonless nights when the neighbours are asleep || reuniéndose solo en noches sin luna cuando los vecinos duermen
trading the circle's best secret for a favour only when it is truly needed || cambiando el mejor secreto del círculo por un favor solo cuando es de verdad necesario
sharing the burden of the cost among the members according to their means || repartiendo la carga de los gastos entre los miembros según sus medios
arguing every night about whether lead can ever truly become gold || discutiendo cada noche si el plomo puede llegar a ser oro de verdad
washing the equipment with vinegar and boiling water after every failure || lavando el instrumental con vinagre y agua hirviendo tras cada fracaso
publishing a short pamphlet of safe recipes to calm the nervous neighbours || publicando un breve folleto de recetas seguras para calmar a los vecinos nerviosos
keeping an honest account of every coin spent on the great work || llevando una cuenta honrada de cada moneda gastada en la gran obra
[midwives phrase]
a circle of midwives and wise women || un círculo de parteras y sabias

[midwives names]
The Wise Women of the Lane || Las Sabias de la Calle
The Midwives' Table || La Mesa de las Parteras
The Sisters of the First Breath || Las Hermanas del Primer Aliento
The Hands That Catch || Las Manos que Reciben
The Circle of Warm Water || El Círculo del Agua Tibia
The Cradle Keepers || Las Guardianas de la Cuna
The Old Women of the Hearth || Las Ancianas del Hogar
The Birth Watchers || Las Vigilantes del Parto
The Herb and Linen Sisters || Las Hermanas de la Hierba y el Lino
The Lamp of the Long Night || La Lámpara de la Larga Noche
The Women Who Know || Las Mujeres que Saben
The Swaddling Society || La Sociedad de los Pañales
The First Cry Circle || El Círculo del Primer Llanto
The Knowing Hands || Las Manos Sabias
The Red Thread Sisterhood || La Hermandad del Hilo Rojo
The Bundle and Basin Club || El Círculo del Hatillo y la Palangana
The Mothers of the Lane || Las Madres de la Calle
The Eleventh Hour Sisters || Las Hermanas de la Hora Undécima
The Blessing Hands || Las Manos Bendecidas
The Cradle Song Circle || El Círculo de la Canción de Cuna
The Hushed Midwives || Las Parteras Calladas
The Women of the Silver Needle || Las Mujeres de la Aguja de Plata
The Old Remedy Women || Las Mujeres de los Remedios Antiguos
The Moon and Marigold Sisters || Las Hermanas de la Luna y la Caléndula
The Gentle Delivery || El Parto Suave
The Birthing Stool Sisters || Las Hermanas de la Silla de Parir
The Keepers of Family Secrets || Las Guardianas de los Secretos de Familia
The Sage and Fennel Circle || El Círculo de la Salvia y el Hinojo
The Women Who Come at Night || Las Mujeres que Vienen de Noche
The Honest Hands Society || La Sociedad de las Manos Honradas
The Daughters of the Old Ways || Las Hijas de las Viejas Costumbres
The Trusted Women || Las Mujeres de Confianza
The Doorstep Midwives || Las Parteras del Umbral
The Sisters of the Quiet Door || Las Hermanas de la Puerta Callada
The Women of the Warm Cloth || Las Mujeres del Paño Cálido
The Mother's Friends || Las Amigas de la Madre
The Fennel Seed Fellowship || La Hermandad de la Semilla de Hinojo
The Gentle Matrons || Las Matronas Amables
The First Light Women || Las Mujeres de la Primera Luz
The Circle of the Cradle and the Grave || El Círculo de la Cuna y la Tumba
The Wise Old Hands || Las Viejas Manos Sabias

[midwives]
# money
money | charge a fair fee for every birth and never turn away a mother who cannot pay || cobrar una tarifa justa por cada parto y no rechazar a una madre que no pueda pagar
money | keep the price of remedies low so that the poor can buy them in a bad year || mantener bajo el precio de los remedios para que los pobres puedan comprarlos en un mal año
money | win a modest pension from the council for the oldest women of the circle || conseguir del consejo una modesta pensión para las mujeres más ancianas del círculo
money | collect small gifts from the rich houses to keep the poor births free || reunir pequeños regalos de las casas ricas para que los partos de los pobres salgan gratis
money | stop the rich physicians from taking the best-paid births away from the circle || impedir que los médicos ricos quiten al círculo los partos mejor pagados
money | pay for the linen, the herbs and the warm water out of the shared purse || pagar el lino, las hierbas y el agua caliente con la bolsa común
money | refuse the coin of a family whose baby the circle could not save || rechazar el dinero de una familia cuyo bebé el círculo no pudo salvar
!money | demand a large sum from a wealthy father for keeping the secret of a birth || exigir una gran suma a un padre rico por guardar el secreto de un nacimiento
# land
land | grow a garden of herbs behind the oldest house of the circle || cultivar un huerto de hierbas tras la casa más vieja del círculo
land | find the wild plants that grow only in the damp meadows nearby || encontrar las plantas silvestres que solo crecen en los prados húmedos de la zona
land | gain the right to pick herbs on the common grazing ground || obtener el derecho a recoger hierbas en el pasto comunal
land | make sure there is a clean, warm room for births in every quarter || procurar que haya en cada barrio una sala limpia y cálida para los partos
land | walk to the farthest farms to attend births in remote houses || caminar hasta las granjas más lejanas para asistir partos en casas apartadas
land | keep a bed of mugwort and sage safe from the goats of a careless neighbour || guardar un lecho de artemisa y salvia de las cabras de un vecino descuidado
land | rent a house near the temple where mothers in need may rest for a week || alquilar una casa cerca del templo donde las madres necesitadas descansen una semana
# faith
faith | bless each newborn child with the old words before it leaves the room || bendecir a cada recién nacido con las viejas palabras antes de que salga de la habitación
faith | keep the old customs of birth that the priests would like to forget || conservar las viejas costumbres de nacimiento que los sacerdotes quisieran olvidar
faith | make peace with the temple so that its healers and the circle share their skills || hacer las paces con el templo para que sus sanadores y el círculo compartan sus saberes
faith | offer a prayer for every mother who did not survive a birth || ofrecer una oración por cada madre que no sobrevivió a un parto
faith | tie a red thread around the wrist of every child born under a lucky star || atar un hilo rojo a la muñeca de cada niño nacido bajo una estrella afortunada
faith | find the old song that is said to protect a mother in the longest night of labour || encontrar la vieja canción que dicen que protege a una madre en la noche más larga del parto
!faith | pass off a wise woman's charm as holy to hush the priests who object || hacer pasar un amuleto de una sabia por santo para callar a los sacerdotes que protestan
# order
order | train the girls who wish to learn the craft in a proper and careful way || formar a las jóvenes que quieran aprender el oficio de manera adecuada y cuidadosa
order | set rules about hot water, clean cloths and washed hands for every birth || fijar normas sobre agua caliente, paños limpios y manos lavadas en cada parto
order | settle which woman attends which house so that none is left alone || decidir qué mujer atiende cada casa para que ninguna madre quede sola
order | have the council recognise the circle as an honest and respected craft || lograr que el consejo reconozca al círculo como un oficio honrado y respetado
order | keep a record of every birth, the child and the mother, with a date || llevar un registro de cada nacimiento, del niño y de la madre, con fecha
order | resist the physicians who want every birth under their own orders || resistir a los médicos que quieren todos los partos bajo sus órdenes
order | agree on a code that says when a case is too hard and a doctor is needed || acordar un código que indique cuándo un caso es demasiado difícil y hace falta un médico
!order | expose an untrained woman who has been harming mothers and calling herself a midwife || denunciar a una mujer sin formación que ha dañado a madres y se hace llamar partera
# secrets
secrets | keep the secrets of every family whose children the circle has delivered || guardar los secretos de cada familia cuyos hijos ha asistido el círculo
secrets | learn the name of the father of a child whose mother will not speak || saber el nombre del padre de un niño cuya madre no quiere hablar
secrets | find out why the child with the strange mark was born in the old house || averiguar por qué nació en la casa vieja el niño con la extraña marca
secrets | protect the mother who gave birth in hiding from a husband who is cruel || proteger a la madre que parió a escondidas de un marido cruel
secrets | keep the recipes for soothing the pain of labour from the physicians || guardar las recetas para aliviar el dolor del parto lejos de los médicos
secrets | learn which noble family has too many children that are never seen || saber qué familia noble tiene demasiados hijos que nunca se ven
!secrets | trade what the circle knows about a rich family for a favour at the council || cambiar lo que el círculo sabe de una familia rica por un favor en el consejo
!secrets | keep a birth secret when a powerful family begs for silence || mantener en secreto un nacimiento cuando una familia poderosa suplica silencio
!folk | drive a quack out of the lane who sells false cures to frightened mothers || echar de la calle a un curandero que vende falsas curas a madres asustadas
# folk
folk | stay by the poorest mothers even when the family cannot pay a single copper || acompañar a las madres más pobres aunque la familia no pueda pagar ni un cobre
folk | teach the young mothers how to feed and warm the newborn through winter || enseñar a las madres jóvenes a alimentar y abrigar al recién nacido durante el invierno
folk | gain the trust of every mother in the settlement, rich or poor || ganarse la confianza de cada madre del lugar, rica o pobre
folk | find a home for the children whose mothers died in the birth || encontrar un hogar para los niños cuyas madres murieron en el parto
folk | reduce the number of babies lost in the first month of life || reducir el número de bebés que se pierden en el primer mes de vida
folk | keep the dignity of a mother who has no husband and no family || guardar la dignidad de una madre que no tiene marido ni familia

[midwives methods]
walking through the dark streets with a lantern when a mother calls || recorriendo las calles oscuras con una linterna cuando una madre llama
boiling cloths and knives before every birth, whatever the hour || hirviendo paños y cuchillos antes de cada parto, sea la hora que sea
humming an old lullaby softly to calm the woman in labour || tarareando una vieja nana en voz baja para calmar a la mujer de parto
carrying a satchel of herbs, thread and clean linen at all times || llevando siempre una bolsa con hierbas, hilo y lino limpio
teaching the girls of the quarter the name of every useful plant || enseñando a las chicas del barrio el nombre de cada planta útil
listening to every mother before offering a word of advice || escuchando a cada madre antes de ofrecer un consejo
warming the room with a brazier and the bed with heated stones || calentando la habitación con un brasero y la cama con piedras calientes
mixing teas of raspberry leaf and chamomile for the weeks before birth || preparando infusiones de hoja de frambuesa y manzanilla para las semanas previas al parto
watching the sky and the moon to guess when the child will come || mirando el cielo y la luna para adivinar cuándo llegará el niño
washing the hands in vinegar and lye until the skin is raw || lavándose las manos con vinagre y lejía hasta dejar la piel en carne viva
visiting each new mother for a week after the birth with a basket of food || visitando a cada madre nueva durante una semana tras el parto con una cesta de comida
whispering words of courage in the ear of a frightened girl || susurrando palabras de ánimo al oído de una joven asustada
swearing every apprentice to silence about what is seen in the houses || haciendo jurar a cada aprendiza silencio sobre lo que se ve en las casas
tying a ribbon on the door of a house where a baby has been born || atando una cinta en la puerta de la casa donde ha nacido un niño
meeting every new moon at the oldest member's kitchen table || reuniéndose cada luna nueva en la mesa de cocina de la miembro más anciana
sharing the tales of the hardest births and what was learned from them || compartiendo los relatos de los partos más difíciles y lo que se aprendió de ellos
sending a trusted girl to fetch the physician only when truly needed || enviando a una chica de confianza a buscar al médico solo cuando haga falta de verdad
treating every mother, rich or poor, with the same patient care || tratando a toda madre, rica o pobre, con el mismo cuidado paciente
bartering a remedy for a basket of eggs or a bundle of firewood || trocando un remedio por una cesta de huevos o un haz de leña
teaching mothers to recognise the signs of a fever in a newborn || enseñando a las madres a reconocer los signos de fiebre en un recién nacido
leaving a charm of dried flowers under the cradle of the newborn || dejando un amuleto de flores secas bajo la cuna del recién nacido
keeping a book of the births and the names of the children delivered || llevando un libro de los nacimientos y los nombres de los niños atendidos
asking the old for advice on the herbs that their mothers used || pidiendo consejo a las ancianas sobre las hierbas que usaron sus madres
holding the hand of a mother through the longest night of a lifetime || sosteniendo la mano de una madre durante la noche más larga de su vida
sending word through the girls of the lane when a birth is near || mandando aviso por las chicas de la calle cuando se acerca un parto
using a plain stool and a clean sheet when no better furniture exists || usando un taburete sencillo y una sábana limpia cuando no hay mejor mobiliario
planting herbs in cracked pots on every windowsill || plantando hierbas en macetas rotas en cada alféizar
answering the suspicious questions of the physicians with patience || respondiendo con paciencia a las preguntas suspicaces de los médicos
passing the craft from mother to daughter and from aunt to niece || transmitiendo el oficio de madre a hija y de tía a sobrina
trusting the voice of experience over the words of any book || confiando más en la voz de la experiencia que en las palabras de cualquier libro
bringing a spare shirt for the baby and a clean cloth for the mother || llevando una camisita de repuesto para el bebé y un paño limpio para la madre
healing small wounds and coughs on the way to a birth || curando heridas pequeñas y toses de camino a un parto
guiding frightened young women quietly to a safe room || guiando discretamente a jóvenes asustadas y sin nadie hacia una habitación segura
whispering the baby's name to the wind as an old blessing || susurrando al viento el nombre del bebé como vieja bendición
keeping the doors closed and the voices low whatever happens within || manteniendo las puertas cerradas y las voces bajas pase lo que pase dentro
checking on the poorest houses first when the cold comes || visitando primero las casas más pobres cuando llega el frío
holding a small feast for each child that survives its first year || celebrando una pequeña fiesta por cada niño que sobrevive a su primer año
raising their voices as one when the physicians insult the craft || alzando la voz a una cuando los médicos insultan el oficio
sharing the burden of the night shifts between the oldest and youngest || repartiendo la carga de los turnos de noche entre las más ancianas y las más jóvenes
gathering dew from the meadow at dawn for a certain old remedy || recogiendo rocío del prado al amanecer para un cierto remedio antiguo
[watchmen phrase]
a brotherhood of watchmen || una hermandad de vigilantes

[watchmen names]
The Night Lantern Brothers || Los Hermanos de la Linterna Nocturna
The Rank and File || La Tropa Rasa
The Brothers of the Beat || Los Hermanos de la Ronda
The Sleepless Ones || Los Insomnes
The Lamplit Round || La Ronda del Farol
The Bell and Cudgel Society || La Sociedad de la Campana y el Garrote
The Watch Beneath the Watch || La Guardia bajo la Guardia
The Sentinels of the Quiet Hours || Los Centinelas de las Horas Quietas
The Cudgel Brothers || Los Hermanos del Garrote
The Brothers of the Long Shift || Los Hermanos del Turno Largo
The Boots and Lantern Club || El Círculo de las Botas y el Farol
The Old Hands of the Watch || Los Veteranos de la Ronda
The Cold Feet Brotherhood || La Hermandad de los Pies Fríos
The Doorkeepers of the Dark || Los Porteros de la Oscuridad
The Fellowship of the Last Round || La Hermandad de la Última Ronda
The Brass Whistle Men || Los Hombres del Silbato de Latón
The Tired Sentries || Los Centinelas Cansados
The Brothers of the Midnight Shift || Los Hermanos del Turno de Medianoche
The Watchers of the Sleeping Street || Los Vigilantes de la Calle Dormida
The Honest Rounds || Las Rondas Honradas
The Fallen Comrades' Fund || El Fondo de los Camaradas Caídos
The Three Bells Company || La Compañía de las Tres Campanas
The Faithful Beat || La Ronda Fiel
The Lantern Bearers || Los Portadores del Farol
The Pavement Pounders || Los Pateadores del Empedrado
The Dawn Relief || El Relevo del Alba
The Honest Constables' League || La Liga de los Alguaciles Honrados
The Brothers of the Open Eye || Los Hermanos del Ojo Abierto
The Men of the Slow Step || Los Hombres del Paso Lento
The Pledge of the Watch || La Promesa de la Ronda
The Rain and Lantern Society || La Sociedad de la Lluvia y el Farol
The Warm Pot Brotherhood || La Hermandad de la Olla Caliente
The Stand-Fast Men || Los Hombres del Firme
The Corner Keepers || Los Guardianes de la Esquina
The Candle Stub Club || El Círculo del Cabo de Vela
The Faithful Door Knockers || Los Fieles Llamadores de Puertas
The Quiet Patrol || La Patrulla Silenciosa
The Weary Watchmen || Los Vigilantes Fatigados
The Watchers' Table || La Mesa de los Vigilantes
The Brothers of the Seventh Hour || Los Hermanos de la Séptima Hora
The Pay Day Fellowship || La Hermandad del Día de Paga

[watchmen]
# money
money | win a rise in pay that matches the dangers of the night round || conseguir una subida de paga acorde con los peligros de la ronda nocturna
money | collect a fund to support the widows of watchmen killed on duty || reunir un fondo para sostener a las viudas de vigilantes muertos en servicio
money | refuse the small bribes that tempt a tired man at the end of a long shift || rechazar los pequeños sobornos que tientan a un hombre cansado al final de un turno largo
money | secure proper boots, cloaks and lamp oil from the council's purse || asegurar botas, capas y aceite de lámpara de buena calidad con cargo a la bolsa del consejo
money | stop the captains from keeping the money meant for the men's wages || impedir que los capitanes se queden con el dinero destinado a los sueldos de los hombres
money | pay a modest pension to the old watchmen who can no longer walk the rounds || pagar una modesta pensión a los viejos vigilantes que ya no pueden hacer la ronda
money | share the reward for catching a thief fairly among the whole shift || repartir con justicia entre todo el turno la recompensa por atrapar a un ladrón
!money | take a quiet fee from the shopkeepers to guard their doors from thieves || cobrar una discreta cuota a los tenderos por guardar sus puertas de los ladrones
!land | keep a rival group of constables off the busiest streets with a few quiet threats || mantener a un grupo rival de alguaciles lejos de las calles más concurridas con unas amenazas discretas
# land
land | know every street, alley and yard of the district better than any thief || conocer cada calle, callejón y patio del distrito mejor que cualquier ladrón
land | have a warm corner at each end of the beat where a man can rest an hour || tener un rincón cálido en cada extremo de la ronda donde un hombre descanse una hora
land | extend the night rounds to the poorer lanes that nobody ever guards || extender las rondas nocturnas a los callejones más pobres que nadie vigila nunca
land | keep the outskirts safe from the dark hours of the weekly fair || mantener las afueras a salvo en las horas oscuras de la feria semanal
land | win the lease of an old house for the brotherhood to meet in || conseguir el arriendo de una casa vieja donde pueda reunirse la hermandad
land | mark the dark corners that need a lamp and ask the council to light them || señalar los rincones oscuros que necesitan un farol y pedir al consejo que los encienda
land | patrol the edge of town where the farmers' carts stop in the dark || patrullar el límite del pueblo donde se detienen en la oscuridad los carros de los campesinos
# faith
faith | pray together for the souls of the comrades who did not come home || rezar por las almas de los camaradas que no volvieron a casa
faith | keep the festival of the patron of the watch with a night of vigil || guardar la fiesta del patrón de la ronda con una noche de vigilia
faith | ring the bell at dawn so that the sleepers know the night has passed || tañer la campana al alba para que los durmientes sepan que la noche ha pasado
faith | ask the priest to bless the lanterns before the longest nights of winter || pedir al sacerdote que bendiga los faroles antes de las noches más largas del invierno
faith | hold fast to the oath sworn when the watch was first formed || mantener el juramento hecho cuando se fundó la ronda
faith | say an honest prayer for the thief who is hanged for a loaf || decir una oración sincera por el ladrón ahorcado por una hogaza de pan
# order
order | set a clear rule on where each man walks and how often to report || fijar una regla clara sobre dónde camina cada hombre y cada cuánto informa
order | put an end to the favours that the captains give to their own relatives || acabar con los favores que los capitanes hacen a sus propios parientes
order | win a say for the rank and file in how the watch is run || lograr que la tropa tenga voz en cómo se dirige la guardia
order | make sure that every arrest is written down and every prisoner seen by a clerk || asegurar que cada arresto se anote y que cada preso sea visto por un escribiente
order | train the newest recruits in the old and honest ways of the beat || formar a los nuevos reclutas en las viejas y honradas costumbres de la ronda
order | demand a reform that rids the watch of the men who take bribes || exigir una reforma que libre a la ronda de los hombres que aceptan sobornos
order | settle the quarrel between the day shift and the night shift over the best rounds || zanjar la disputa entre el turno de día y el de noche por las mejores rondas
!order | bring down a corrupt captain with proof that the watch itself has found || derribar a un capitán corrupto con pruebas que la propia ronda ha hallado
# secrets
secrets | learn who killed the watchman found in the alley without a mark || descubrir quién mató al vigilante hallado en el callejón sin una marca
secrets | find out which captain is paid to look the other way on certain nights || averiguar qué capitán cobra por mirar hacia otro lado ciertas noches
secrets | protect the one witness who saw the crime and now fears for the family || proteger al único testigo que vio el crimen y ahora teme por su familia
secrets | keep quiet about what the watch sees behind the shutters of the rich || guardar silencio sobre lo que la ronda ve tras los postigos de los ricos
secrets | collect the names of every thief who works in the district || reunir los nombres de todos los ladrones que trabajan en el distrito
secrets | trace the stranger who has been seen on three different streets at dusk || rastrear al forastero que han visto en tres calles distintas al anochecer
!secrets | burn the report that names a watchman as the one who let the thief go || quemar el informe que nombra a un vigilante como el que dejó escapar al ladrón
!secrets | copy the captain's private ledger and show it to the council || copiar el libro privado del capitán y mostrarlo al consejo
!folk | run a violent drunk out of the lane before the street takes the law into its hands || echar de la calle a un borracho violento antes de que el vecindario se tome la justicia por su mano
# folk
folk | keep the poorest streets as safe as the richest ones || mantener las calles más pobres tan seguras como las más ricas
folk | walk the old and frightened home from the tavern before the dark deepens || acompañar a casa a los ancianos asustados desde la taberna antes de que cierre la noche
folk | win the trust of the neighbours who now cross the street to avoid the watch || ganarse la confianza de los vecinos que ahora cruzan la calle para evitar a la ronda
folk | help lost children find the way back to their parents in the night || ayudar a los niños perdidos a encontrar de noche el camino de vuelta con sus padres
folk | put out small fires before they grow and wake the street in time || apagar pequeños fuegos antes de que crezcan y despertar a tiempo a la calle
folk | stop the drunk brawls with a firm word instead of a blow || detener las peleas de borrachos con una palabra firme en lugar de un golpe

[watchmen methods]
lighting a small fire in a pot on the coldest corner of the beat || encendiendo un pequeño fuego en una olla en la esquina más fría de la ronda
standing a double watch at the doors of a house where a feud is brewing || montando doble guardia en la puerta de una casa donde se cuece una enemistad
walking the same route at the same hour so that the street learns to trust it || recorriendo la misma ruta a la misma hora para que la calle aprenda a fiarse de la ronda
swinging a lantern at every corner to show that the beat is covered || agitando un farol en cada esquina para mostrar que la ronda está cubierta
calling out the hour and the weather in a low and steady voice || anunciando la hora y el tiempo con voz baja y firme
knocking at doors left open in the dark and warning the sleepers || llamando a las puertas que quedaron abiertas en la oscuridad y avisando a los durmientes
sharing a pot of hot soup between the men at the midnight halt || compartiendo una olla de sopa caliente entre los hombres en la parada de medianoche
carrying a wooden rattle to raise the alarm without shouting || llevando una carraca de madera para dar la alarma sin gritar
exchanging news at each change of shift before going home || intercambiando noticias en cada cambio de turno antes de irse a casa
walking in pairs so that no man is ever alone with a stranger || caminando en parejas para que ningún hombre se quede nunca sin compañero frente a un desconocido
marking a door with a piece of chalk to show that it has been checked || marcando una puerta con tiza para indicar que ya se ha revisado
holding a minute of silence for every comrade lost on the beat || guardando un minuto de silencio por cada camarada perdido en la ronda
keeping a book where every man writes down what was seen || llevando un libro donde cada hombre anota lo que vio
passing on the warning about a thief from man to man down the street || transmitiendo el aviso sobre un ladrón de hombre en hombre calle abajo
refusing every cup of wine offered by a shopkeeper in return for a favour || rechazando cada copa de vino que ofrece un tendero a cambio de un favor
mending each other's boots and cloaks when the pay is late || remendándose unos a otros las botas y capas cuando la paga se retrasa
asking the baker for the first warm loaf of the morning || pidiendo al panadero la primera hogaza caliente de la mañana
teaching the boys of the lane to carry word to the nearest watchman || enseñando a los chicos de la calle a llevar aviso al vigilante más cercano
standing in the rain without complaint to keep a door safe || aguantando la lluvia sin quejarse para guardar una puerta
using a particular whistle that only the watchmen know || usando un silbido particular que solo conocen los vigilantes
taking turns to rest in the cold hours before the dawn || turnándose para descansar en las horas frías antes del alba
drawing a map of the night's events on the back of an old sheet || dibujando un mapa de los sucesos de la noche en el reverso de una vieja hoja
visiting the families of those who fell with a basket and a kind word || visitando a las familias de los caídos con una cesta y una palabra amable
asking an old watchman to tell the tale of the worst night ever known || pidiendo a un viejo vigilante que cuente la peor noche que recuerde
raising a cup to the dawn at the end of every successful shift || alzando una copa al amanecer al final de cada turno bien cumplido
choosing the quietest streets for the most nervous new recruits || eligiendo las calles más tranquilas para los reclutas más nerviosos
shouting a friendly warning before opening any strange door || gritando un aviso amistoso antes de abrir cualquier puerta extraña
making friends with the lamp lighters and the street sweepers || haciéndose amigos de los faroleros y los barrenderos
following the footprints of a thief across the new snow || siguiendo las huellas de un ladrón sobre la nieve fresca
asking the cooks and servants what they have heard at night || preguntando a cocineros y criados qué han oído de noche
doubling the guard around a house that holds a sick child || reforzando la guardia alrededor de una casa donde hay un niño enfermo
reading the signs of the street, from the closed shutters to the unlit lamp || leyendo las señales de la calle, desde los postigos cerrados hasta el farol apagado
writing a petition to the council signed by every man in the shift || redactando una petición al consejo firmada por cada hombre del turno
sharing the oldest cloak among those who stand the coldest watch || compartiendo la capa más vieja entre quienes hacen la guardia más fría
meeting each week at the table of a friendly host || reuniéndose cada semana en la mesa de un anfitrión amigo
letting the old drunk sleep by the brazier rather than in the frost || dejando dormir al viejo borracho junto al brasero y no a la helada
learning the habits of the thieves as a farmer learns the weather || aprendiendo los hábitos de los ladrones como un campesino aprende el tiempo
keeping a spare lamp and a spare pair of boots for any man in need || guardando una lámpara y un par de botas de repuesto para quien las necesite
telling a captain no more than the captain needs to know || diciendo a un capitán solo lo que necesita saber
stamping the cold from their boots and counting the hours to dawn || golpeando el suelo para sacudirse el frío y contando las horas hasta el alba
[letterwriters phrase]
a fellowship of public scribes || una cofradía de escribanos públicos

[letterwriters names]
The Ink and Quill Fellowship || La Cofradía de la Tinta y la Pluma
The Scribes of the Open Stall || Los Escribanos del Puesto Abierto
The Brotherhood of the Blotted Page || La Hermandad de la Página Manchada
The Letter Bearers' Table || La Mesa de los Portadores de Cartas
The Hands That Write for Others || Las Manos que Escriben por Otros
The Public Pen || La Pluma Pública
The Order of the Sealing Wax || La Orden del Lacre
The Society of Honest Ink || La Sociedad de la Tinta Honrada
The Fellows of the Folded Sheet || Los Compañeros del Pliego Doblado
The Ledger and Letter Club || El Círculo del Libro y la Carta
The Ink-Stained Brethren || Los Hermanos de los Dedos Manchados
The Writers of the Word for Hire || Los Escritores de la Palabra Alquilada
The Penmen of the Crossroads || Los Plumillas del Cruce de Caminos
The Slow Quill Society || La Sociedad de la Pluma Lenta
The Scribes of the Seventh Seal || Los Escribas del Séptimo Sello
The Good Hand Fellowship || La Hermandad de la Buena Letra
The Stall Keepers of the Word || Los Guardianes del Puesto de la Palabra
The Copyists' Circle || El Círculo de los Copistas
The Parchment Brothers || Los Hermanos del Pergamino
The Brothers of the Borrowed Voice || Los Hermanos de la Voz Prestada
The Secret Keepers of the Letter || Los Guardianes del Secreto de la Carta
The Sander and Seal Society || La Sociedad de la Arenilla y el Sello
The Speakers for the Silent || Los Voceros de los Callados
The Thin Quill Company || La Compañía de la Pluma Fina
The Writers of Wills and Pleas || Los Redactores de Testamentos y Súplicas
The Corner Desk Brotherhood || La Hermandad del Pupitre de la Esquina
The Scriveners' Pact || El Pacto de los Amanuenses
The Letter Mill || El Taller de las Cartas
The Round Hand Society || La Sociedad de la Letra Redonda
The Faithful Copyists || Los Copistas Fieles
The Night Lamp Scribes || Los Escribas de la Lámpara Nocturna
The Notaries of the Lane || Los Notarios de la Calle
The Inkwell Fellowship || La Hermandad del Tintero
The Binders of the Word || Los Atadores de la Palabra
The Open Letter Fellowship of the Poor || La Carta Abierta de los Pobres
The Fair Copy Society || La Sociedad de la Copia en Limpio
The Fine Hand Brotherhood || La Hermandad de la Mano Fina
The Letter Wrights || Los Artesanos de la Carta
The Black Ink Order || La Orden de la Tinta Negra
The Many Pens || Las Muchas Plumas
The Sealers of Secrets || Los Lacradores de Secretos

[letterwriters]
# money
money | set a fair price for a letter that a poor family can afford || fijar un precio justo para una carta que una familia pobre pueda pagar
money | stop the rival writers from undercutting the price of honest work || impedir que los escribanos rivales rebajen el precio del trabajo honrado
money | find a rich patron who will pay a steady wage for legal writing || encontrar a un mecenas rico que pague un sueldo regular por la escritura legal
money | buy ink, paper and wax in bulk to lower the price for every member || comprar tinta, papel y lacre al por mayor para abaratarlo a cada miembro
money | win the contract to write the letters of the town's biggest trading house || ganar el contrato para escribir las cartas de la mayor casa comercial del lugar
money | share the earnings of a busy season with those who had a slow one || compartir las ganancias de una temporada ocupada con quienes tuvieron una lenta
money | pay the fine that the temple scribes demand for writing without a licence || pagar la multa que exigen los escribas del templo por escribir sin licencia
!money | charge a stranger double for a letter whose contents the scribe has already read || cobrar el doble a un forastero por una carta cuyo contenido el escribano ya ha leído
!money | forge a bill of sale that makes a poor man's field belong to a client || falsificar un contrato de venta que haga que el campo de un pobre pase a un cliente
# land
land | write the deeds that settle the borders of fields that quarrelling farmers dispute || redactar las escrituras que fijan los lindes de campos que disputan los labradores
land | keep a copy of every land record in a dry place away from the damp || guardar copia de cada registro de tierras en un lugar seco, lejos de la humedad
land | prove with old papers who truly owns the meadow by the road || probar con papeles viejos quién es en verdad el dueño del prado junto al camino
land | write the petitions of the small farmers who seek a fair rent || escribir las peticiones de los pequeños agricultores que buscan un alquiler justo
land | gain a permanent place in the square for their desks || ganar un sitio fijo en la plaza para sus pupitres
land | record the sales and boundaries of every plot in the district || registrar las ventas y los límites de cada parcela del distrito
land | find the lost deed that would end a quarrel between two old families || hallar la escritura perdida que acabaría con una riña entre dos viejas familias
# faith
faith | copy the holy texts in a clear hand for those who cannot read them || copiar los textos sagrados con letra clara para quienes no saben leerlos
faith | write prayers and blessings for those who ask them on the feast days || escribir oraciones y bendiciones para quienes las piden en las fiestas
faith | work in peace beside the temple's own scribes with no jealousy || trabajar en paz junto a los escribas del propio templo sin celos
faith | write a letter to the dead that is read aloud at the graveside || escribir una carta a los difuntos que se lea en voz alta junto a la tumba
faith | prove that honest writing is a service as holy as any prayer || probar que escribir con honradez es un servicio tan sagrado como cualquier oración
faith | swear an oath never to write a letter that hurts the innocent || jurar no escribir nunca una carta que dañe a un inocente
# order
order | demand that every scribe be tested before writing a legal paper || exigir que todo escribano sea examinado antes de redactar un documento legal
order | fight a law that would force all scribes to buy a costly licence || combatir una ley que obligaría a todos los escribanos a comprar una costosa licencia
order | agree on a standard form for each kind of common letter or contract || acordar un modelo único para cada tipo de carta o contrato común
order | root out the forger who sells false seals to anyone who pays || extirpar al falsificador que vende sellos falsos a cualquiera que pague
order | teach apprentices to read and write a clean and honest hand || enseñar a los aprendices a leer y escribir con letra limpia y honrada
order | set the order of who sits in the best spot of the square each day || fijar el orden de quién ocupa cada día el mejor sitio de la plaza
order | draw up a code that forbids copying a letter without the sender's leave || redactar un código que prohíba copiar una carta sin permiso de quien la envía
!order | have the council ban a rival scribe by spreading a rumour of forged papers || lograr que el consejo vete a un escribano rival difundiendo el rumor de papeles falsos
# secrets
secrets | keep the contents of every letter secret, even from the town's lord || guardar el contenido de cada carta en secreto, incluso del señor del lugar
secrets | learn what the scandalous letter that everyone whispers about really says || saber qué dice en realidad la carta escandalosa de la que todos murmuran
secrets | find the scribe who has been selling the secrets of the clients || descubrir al escribano que vende los secretos de los clientes
secrets | decipher a coded letter that was left on a desk and never claimed || descifrar una carta cifrada que quedó en un pupitre sin que nadie la reclamara
secrets | protect the one scribe who knows who wrote the poison pen letters || proteger al único escribano que sabe quién escribió las cartas anónimas
secrets | keep a hidden record of every strange request made to the fellowship || guardar un registro oculto de cada petición extraña hecha a la cofradía
!secrets | read a client's sealed letter and copy it before delivering it || leer la carta sellada de un cliente y copiarla antes de entregarla
!secrets | sell what a letter says to the person it was written against || vender lo que dice una carta a la persona contra quien fue escrita
!folk | warn a widow in secret that the letter from the creditor is a trap || avisar en secreto a una viuda de que la carta enviada por su acreedor es una trampa
# folk
folk | write letters free of charge for the sick, the old and the lonely || escribir cartas gratis para los enfermos, los ancianos y los solitarios
folk | read aloud the letters of the unlettered who cannot read their own mail || leer en voz alta las cartas de quienes no saben leer su propio correo
folk | help the poor write a plea to the lord or the council in a respectful tone || ayudar a los pobres a escribir una súplica al señor o al consejo en tono respetuoso
folk | carry news between families who were parted by the long road || llevar noticias entre familias separadas por el largo camino
folk | teach the children of the lane to read the signs of the street || enseñar a los niños de la calle a leer los letreros del lugar
folk | write a gentle letter to a mother whose son never came back || escribir una carta amable a una madre cuyo hijo nunca regresó

[letterwriters methods]
sitting at the same corner desk every morning with ink and paper ready || sentándose cada mañana al mismo pupitre de la esquina con tinta y papel preparados
reading each letter aloud to the client to be sure it says the right thing || leyendo cada carta en voz alta al cliente para asegurarse de que dice lo correcto
sealing a letter with the client's own ring and the scribe's small mark || sellando una carta con el anillo del cliente y la pequeña marca del escribano
asking each stranger to wait outside while the first draft dries || pidiendo a cada forastero que espere fuera mientras se seca el primer borrador
copying every letter twice and keeping the copy in a locked box || copiando cada carta dos veces y guardando la copia en una caja cerrada
using a soft hand and a polite tone in every letter to a great lord || usando una letra suave y un tono cortés en cada carta a un gran señor
charging by the line and counting every word with care || cobrando por línea y contando cada palabra con cuidado
teaching a client to sign a name of their own for the first time || enseñando a un cliente a firmar con un nombre propio por primera vez
mixing the ink fresh each morning from oak galls and iron || mezclando la tinta fresca cada mañana con agallas de roble y hierro
warning every newcomer never to write anything they cannot undo || advirtiendo a cada recién llegado que nunca escriba nada que no pueda deshacerse
trading old parchment for fresh at a fair price with the tanner || cambiando pergamino viejo por nuevo a buen precio con el curtidor
taking dictation from the sick in their own beds || tomando dictado a los enfermos en sus propias camas
reading the old texts to learn how an ancient scribe would phrase it || leyendo textos antiguos para saber cómo lo diría un escriba de antaño
learning to spot a forged seal and a forged hand from the first line || aprendiendo a descubrir de un vistazo un sello falso y una letra falsa desde la primera línea
tying a thread of the client's colour around each letter delivered || atando un hilo del color del cliente a cada carta entregada
writing in a hand so clear that even a child could read it || escribiendo con una letra tan clara que hasta un niño podría leerla
collecting stories from every client to write better letters next time || recogiendo historias de cada cliente para escribir mejores cartas la próxima vez
sending a trusted boy to deliver urgent letters across the town || enviando a un chico de confianza a entregar cartas urgentes por todo el pueblo
meeting every week to compare handwriting and share new phrases || reuniéndose cada semana para comparar la letra y compartir frases nuevas
rubbing out an error with pumice rather than scratching the page || borrando un error con piedra pómez en vez de rascar la página
swearing every apprentice to silence over a cup of cheap wine || haciendo jurar a cada aprendiz silencio ante una copa de vino barato
lending a pen and a sheet to a person who wishes to write in private || prestando una pluma y una hoja a quien desee escribir en privado
sanding the ink and folding the letter with a careful crease || secando la tinta con arena y plegando la carta con un pliegue cuidadoso
gossiping with the carriers about who sends the most letters and why || cotilleando con los mensajeros sobre quién envía más cartas y por qué
holding a great gathering on the feast of the patron of writers || celebrando una gran reunión en la fiesta del patrón de los escritores
shaping every request into a short and respectful petition || dando forma a cada solicitud en una petición breve y respetuosa
swapping the best phrases and verses for a good meal || cambiando las mejores frases y versos por una buena comida
placing a tiny private mark in each letter to prove it is genuine || poniendo una diminuta marca privada en cada carta para probar que es auténtica
setting up a modest school of writing for the poor children of the lane || montando una modesta escuela de escritura para los niños pobres de la calle
bringing a stool, a desk and a spare quill to the great fair || llevando un taburete, un pupitre y una pluma de repuesto a la gran feria
turning away a client who asks for a letter that would do harm || rechazando al cliente que pide una carta que haría daño
dipping the quill in ink only when the thought is fully formed || mojando la pluma en tinta solo cuando el pensamiento está bien formado
reading the old laws to know what a paper may and may not say || leyendo las viejas leyes para saber lo que un papel puede decir y no puede decir
exchanging the news of every town with travelling carriers and clerks || intercambiando las noticias de cada ciudad con mensajeros y escribientes viajeros
hiding a copy of a dangerous letter in the hollow of an old book || ocultando una copia de una carta peligrosa en el hueco de un libro viejo
forming a queue of waiting clients at the desk by the hour || formando una fila de clientes que esperan junto al pupitre cada hora
wearing a small ink-stained apron as the sign of the trade || vistiendo un pequeño delantal manchado de tinta como señal del oficio
delivering a message to a sleeping household before dawn || entregando un mensaje a una casa dormida antes del alba
checking each letter for the mistakes that cost a client dearly || revisando cada carta en busca de los errores que cuestan caro a un cliente
helping a nervous client to find the first line of a hard letter || ayudando a un cliente nervioso a encontrar la primera línea de una carta difícil
"""
