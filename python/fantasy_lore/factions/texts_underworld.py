"""Phrase, names, goals and methods of the kinds of faction of the underworld, the secret and the indebted.

Read by ``new_kinds``, which tells the format.
"""

TEXT_UNDERWORLD = """\
[smugglers phrase]
a ring of smugglers || una red de contrabandistas

[smugglers names]
The Salt Lantern || La Linterna de Sal
The Quiet Cartwheel || La Rueda Callada
The False Bottom || El Doble Fondo
The Night Carters || Los Carreteros de la Noche
The Muffled Hooves || Los Cascos Amortiguados
The Brothers of the Back Door || Los Hermanos de la Puerta Trasera
The Lamp Without Oil || La Lámpara sin Aceite
The Grey Toll || El Peaje Gris
The Open Palm || La Palma Abierta
The Third Barrel || El Tercer Barril
The Moonless Road || El Camino sin Luna
The Sealed Crates || Las Cajas Selladas
The Hollow Keg || El Cuñete Hueco
The Cellar Folk || La Gente del Sótano
The Whispering Axle || El Eje Susurrante
The Tithe Dodgers || Los Esquivadores del Diezmo
The Straw Bundle || El Haz de Paja
The Fog Carriers || Los Porteadores de la Niebla
The Cheap Tobacco Circle || El Corro del Tabaco Barato
The Hidden Ledger || El Libro Escondido
The Lame Dog's Men || Los Hombres del Perro Cojo
The Muleteers of the Dark || Los Arrieros de la Oscuridad
The Dry Footprints || Las Huellas Secas
The Unmarked Wagon || El Carro sin Marca
The Brown Lantern || La Linterna Parda
The Crooked Milestone || El Hito Torcido
The Patient Wick || La Mecha Paciente
The Little Cargo || La Carguita
The Lost Sack || El Saco Perdido
The Friends of the Short Measure || Los Amigos de la Medida Corta
The Lamplighters of the Lane || Los Faroleros del Callejón
The Wet Sacking || La Arpillera Mojada
The Black Cask || La Pipa Negra
The Loose Plank || La Tabla Suelta
The Tallow Road || El Camino del Sebo
The Slow Barge Fellows || Los Compadres de la Barcaza Lenta
The Penny Under the Stone || La Moneda bajo la Piedra
The Spare Key || La Llave de Repuesto
The Dusk Haulers || Los Acarreadores del Anochecer
The Courteous Thieves of Duty || Los Ladrones Corteses del Arancel
The Seventh Crate || La Séptima Caja

[smugglers]
# money
money | bring in a cart of untaxed wine before the next festival || meter un carro de vino sin gravar antes de la próxima fiesta
money | pay off the debt that a failed shipment left behind || saldar la deuda que dejó un cargamento fracasado
money | find a buyer for goods that nobody may ask about || encontrar un comprador para mercancías sobre las que nadie debe preguntar
money | undercut the licensed traders on salt and spice || vender más barato que los comerciantes con licencia la sal y las especias
money | raise enough coin to buy a trusted carter a second wagon || reunir las monedas para comprarle una segunda carreta a un carretero de confianza
money | split the profit of the winter run fairly among the carriers || repartir con justicia entre los porteadores el beneficio del viaje de invierno
money | open a second route when the first one grows too watched || abrir una segunda ruta cuando la primera esté demasiado vigilada
money | sell hidden stocks of tea and tobacco at twice their price || vender a doble precio las reservas ocultas de té y tabaco
# land
land | keep a cellar, a barn and a lane that nobody else may use || conservar un sótano, un granero y un callejón que nadie más pueda usar
land | buy a quiet farmstead beside the main road || comprar una granja tranquila junto al camino principal
land | make sure the owner of an old warehouse never sells it || lograr que el dueño de un viejo almacén no lo venda nunca
land | map every path that the toll collectors have not learned yet || trazar cada sendero que los recaudadores aún no conocen
land | rent a field where the wagons can change their loads by night || alquilar un campo donde los carros cambien su carga de noche
land | lease the empty stable at the edge of the road || arrendar la cuadra vacía al borde del camino
# faith
faith | pay for a candle at the shrine to bring luck to every run || pagar una vela en el santuario para dar suerte a cada viaje
faith | hide a barrel under the altar of a priest who asks no questions || esconder un barril bajo el altar de un sacerdote que no hace preguntas
faith | keep the feast of the carriers' patron in secret each year || celebrar en secreto cada año la fiesta del patrón de los porteadores
faith | give alms in the open so that the ring seems pious || dar limosna a la vista de todos para que la red parezca piadosa
faith | win the blessing of a wandering friar for the next long haul || ganar la bendición de un fraile errante para el próximo gran viaje
faith | bury a smuggler's dead with the honour that the ring owes them || enterrar a un contrabandista muerto con el honor que la red le debe
# order
order | decide who leads a run when two captains both claim it || decidir quién dirige un viaje cuando dos capitanes lo reclaman
order | teach the young carriers the code of silence || enseñar a los jóvenes porteadores el código del silencio
order | settle a quarrel over a lost shipment before it turns to blows || zanjar una disputa por un cargamento perdido antes de que acabe a golpes
order | keep every member from selling to a stranger || impedir que algún miembro venda a un forastero
order | fix the share that each hand takes from a good night || fijar la parte que se lleva cada mano de una buena noche
order | have a newcomer prove worth on a small, safe run || hacer que el recién llegado demuestre su valía en un viaje corto y seguro
# secrets
secrets | learn the hours when the toll watchers change their shifts || saber a qué hora cambian de turno los vigilantes del peaje
secrets | find a safe place to hide a stock of forbidden goods || encontrar un lugar seguro donde esconder una remesa de bienes prohibidos
secrets | keep the true size of the ring from its own newest members || ocultar el verdadero tamaño de la red a sus propios miembros más nuevos
secrets | learn which of the carriers talks too much over a drink || descubrir cuál de los porteadores habla demasiado cuando bebe
secrets | copy the book of marks that the customs officials keep || copiar el libro de marcas que guardan los funcionarios de aduanas
secrets | carry a message in a hollow loaf from one village to another || llevar un mensaje en una hogaza hueca de una aldea a otra
# folk
folk | keep the village fed with cheap goods in a hard winter || mantener alimentado al pueblo con géneros baratos en un invierno duro
folk | win the goodwill of the families that live beside the route || ganarse el favor de las familias que viven junto a la ruta
folk | hire the unemployed young men of the district for easy errands || contratar para recados fáciles a los jóvenes sin trabajo del barrio
folk | pass out free salt to the poorest houses at the new year || repartir sal gratis entre las casas más pobres al empezar el año
folk | make the tavern keepers friends of the ring || hacer amigos de la red a los taberneros
folk | protect a widow whose husband died on a run || proteger a una viuda cuyo marido murió en un viaje
# private
!secrets | bribe a customs officer who has begun to count too carefully || sobornar a un funcionario de aduanas que ha empezado a contar con demasiado cuidado
!money | sink the wagon of a rival ring before it reaches the town || hundir la carreta de una red rival antes de que llegue al pueblo
!order | make an informer disappear before reaching the guard || hacer desaparecer a un chivato antes de que llegue a la guardia
!secrets | plant a false trail that leads the watch to an innocent carter || sembrar una pista falsa que lleve a la ronda hasta un carretero inocente
!secrets | blackmail the clerk who has seen a forged paper || chantajear al escribiente que ha visto un papel falsificado
!money | cheat the licensed traders with goods of the wrong weight || engañar a los comerciantes con licencia con géneros de peso falso
!order | scare the owner of an inn into giving up the cellar || asustar al dueño de una posada para que ceda su bodega
!money | steal a rival's secret route and sell it to the guards || robar la ruta secreta de un rival y vendérsela a los guardias
!secrets | burn the one record that lists the ring's members || quemar el único registro que enumera a los miembros de la red
!land | take over a rival's hiding place while the rival is away || adueñarse del escondite de un rival mientras está fuera
!money | strip a captured wagon before the officials can list its cargo || desvalijar un carro capturado antes de que los funcionarios anoten su carga
!order | silence a carter who wants to give up the trade and tell all || callar a un carretero que quiere dejar el oficio y contarlo todo
!secrets | slip a spy into the customs house as a servant || colar a un espía en la aduana como criado
!order | warn off the guard captain with a gift that cannot be refused || avisar al capitán de la guardia con un regalo que no pueda rechazar

[smugglers methods]
moving goods by night on roads that have no name || moviendo mercancías de noche por caminos que no tienen nombre
hiding casks beneath loads of straw and turnips || escondiendo toneles bajo cargas de paja y nabos
paying the guards with a coin for every blind eye || pagando a los guardias una moneda por cada ojo cerrado
using false bottoms in carts, chests and coffins || usando dobles fondos en carros, arcones y ataúdes
passing messages by the way a lantern is lit in a window || pasando mensajes por la forma de encender un farol en la ventana
changing the route of every run at the last moment || cambiando la ruta de cada viaje en el último momento
keeping a different story ready for every inspector || teniendo preparada una historia distinta para cada inspector
storing crates in the cellars of friendly innkeepers || guardando cajas en las bodegas de posaderos amigos
splitting a large cargo among many small carts || repartiendo un cargamento grande entre muchas carretas pequeñas
dressing carriers as pilgrims, peddlers or mourners || vistiendo a los porteadores de peregrinos, buhoneros o plañideras
wrapping hooves in rags so that the road stays silent || envolviendo los cascos en trapos para que el camino calle
trading favours with the clerks who stamp the papers || cambiando favores con los escribientes que sellan los papeles
leaving a chalk mark where the next drop will be || dejando una marca de tiza donde estará el próximo alijo
letting honest traders take the blame for small mistakes || dejando que los comerciantes honrados carguen con la culpa de pequeños errores
learning the tolls and the moods of every officer on the road || aprendiéndose los peajes y el humor de cada oficial del camino
keeping only ledgers that a stranger cannot read || llevando solo libros que un extraño no pueda leer
meeting only in a barn that is lent for the night || reuniéndose solo en un establo que se presta por una noche
sharing the profits in sacks left at a door before dawn || repartiendo los beneficios en sacos que se dejan en una puerta antes del alba
sending the youngest members to scout the road ahead || enviando a los miembros más jóvenes a explorar el camino
sinking a barrel in a pond until the search is over || hundiendo un barril en un estanque hasta que pase el registro
choosing carriers who owe the ring a favour || eligiendo porteadores que le deben un favor a la red
buying the silence of every witness with small gifts || comprando el silencio de cada testigo con pequeños regalos
using a funeral procession to move a heavy load || aprovechando un cortejo fúnebre para mover una carga pesada
whistling a tune to tell the carriers the way is clear || silbando una melodía para avisar a los porteadores de que el paso está libre
stamping its goods with the mark of a respectable house || marcando sus géneros con el sello de una casa respetable
spreading rumours that send the guards the wrong way || difundiendo rumores que mandan a los guardias en la dirección equivocada
lending a mule to anyone who keeps quiet || prestando una mula a quien guarde silencio
keeping a list of the officers who can be bought || llevando la cuenta de los oficiales que se pueden comprar
paying a small fee to the old women who watch the lanes || pagando una pequeña cuota a las ancianas que vigilan los callejones
hauling goods on fair days among a crowd of honest sellers || acarreando bienes los días de feria entre una multitud de vendedores honrados
trusting only kin and neighbours with the heaviest cargo || confiando la carga más pesada solo a parientes y vecinos
arranging a staged theft to explain a missing shipment || escenificando un robo para explicar un cargamento perdido
sewing small goods into the hems of coats || cosiendo pequeños géneros en los dobladillos de los abrigos
moving everything at once on the night of a great feast || moviéndolo todo a la vez en la noche de una gran fiesta
splitting the ring into cells that do not know each other || dividiendo la red en grupos que no se conocen entre sí
renting a respectable shop as a front for the real trade || alquilando una tienda respetable como pantalla del verdadero negocio
repainting the carts so that no guard recognises them || repintando los carros para que ningún guardia los reconozca
letting rumour make the ring seem larger than it is || dejando que el rumor haga la red mayor de lo que es
carrying out a small honest trade to explain its coin || llevando un pequeño negocio honrado para explicar sus monedas
leaving the toll collector a gift of wine at every turn of the year || dejando al recaudador un regalo de vino cada cambio de año
teaching its children to carry parcels without a question || enseñando a sus hijos a llevar paquetes sin preguntar

[mercenaries phrase]
a mercenary company || una compañía de mercenarios

[mercenaries names]
The Iron Pennant || El Banderín de Hierro
The Free Lances || Las Lanzas Libres
The Company of the Broken Spear || La Compañía de la Lanza Rota
The Hired Sword || La Espada Alquilada
The Grey Cloaks || Las Capas Grises
The Crimson Ledger || El Libro Carmesí
The Sellswords of the Dry Season || Los Mercenarios de la Estación Seca
The Bold Wolves || Los Lobos Audaces
The Coin and Steel || La Moneda y el Acero
The Long Marchers || Los Marchadores Largos
The Black Pennant Company || La Compañía del Pendón Negro
The Brothers of the Open Contract || Los Hermanos del Contrato Abierto
The Rust-Red Company || La Compañía Rojo Óxido
The Steady Pay || La Soldada Firme
The Last Muster || La Última Leva
The Company of Thorns || La Compañía de las Espinas
The Seven Bronze Helms || Los Siete Yelmos de Bronce
The Wayside Blades || Las Hojas del Camino
The Bright Buckle || La Hebilla Brillante
The Tattered Standard || El Estandarte Raído
The Third Rank || La Tercera Fila
The Fortune Spears || Las Lanzas de la Fortuna
The Red Quartermasters || Los Intendentes Rojos
The Company of the Hawk || La Compañía del Halcón
The Hard Bargain || El Trato Duro
The Frost-March Company || La Compañía de la Marcha Helada
The Sergeants of the Square || Los Sargentos de la Plaza
The Sunburnt Company || La Compañía Quemada por el Sol
The Dented Shields || Los Escudos Abollados
The Honest Blades || Las Espadas Honradas
The Company of the Cold Fire || La Compañía del Fuego Frío
The Drummers for Hire || Los Tamborileros a Sueldo
The Coin-Counted Oath || El Juramento Contado en Monedas
The Steel Ravens || Los Cuervos de Acero
The Muddy Boots || Las Botas Embarradas
The Spearmen of the Season || Los Lanceros de la Temporada
The Company of the Long Road || La Compañía del Camino Largo
The Quarrelsome Captains || Los Capitanes Pendencieros
The Bronze Fellowship || La Hermandad de Bronce
The Wandering Banner || El Pendón Errante
The Veteran Hirelings || Los Contratados Veteranos

[mercenaries]
# money
money | win a long contract with a patron who pays on time || ganar un contrato largo con un patrón que pague a tiempo
money | collect the wages that a bankrupt lord still owes the company || cobrar la soldada que un señor arruinado aún debe a la compañía
money | raise the price of a sword for hire before the spring campaigns || subir el precio de una espada de alquiler antes de las campañas de primavera
money | share out the spoils of the last campaign in a way that all accept || repartir el botín de la última campaña de un modo que todos acepten
money | put aside a fund for the widows of the fallen || reservar un fondo para las viudas de los caídos
money | outbid a rival company for the guarding of a rich caravan || ofrecer más que una compañía rival por la escolta de una caravana rica
money | pay for new armour before the next hard winter || pagar armaduras nuevas antes del próximo invierno duro
money | refuse any contract that leaves the company out of pocket || rechazar todo contrato que deje a la compañía con pérdidas
# land
land | win a plot of land where the old soldiers can settle and farm || conseguir una parcela donde los soldados viejos puedan asentarse y labrar
land | secure a winter camp where the company is welcome || asegurar un campamento de invierno donde la compañía sea bien recibida
land | have the company paid in a village and a field instead of coin || lograr que la compañía cobre en una aldea y un campo en lugar de moneda
land | rent a practice yard at the edge of the settlement || alquilar un patio de instrucción en las afueras del lugar
land | hold a stretch of road for a patron and keep it safe || mantener un tramo de camino para un patrón y conservarlo seguro
land | keep a rival company away from the best camping ground || mantener a una compañía rival lejos del mejor terreno de acampada
# faith
faith | pay for a blessing on the banners before the next march || pagar una bendición para los estandartes antes de la próxima marcha
faith | find a priest willing to bury the dead of the company properly || encontrar a un sacerdote dispuesto a enterrar como es debido a los muertos de la compañía
faith | keep the feast of the company's patron even on campaign || mantener la fiesta del patrón de la compañía incluso en campaña
faith | carry the sacred lamp of the company safely through the winter || llevar sin daño la lámpara sagrada de la compañía durante el invierno
faith | repay a temple that once gave the company shelter || devolver el favor a un templo que dio refugio a la compañía
faith | have the oath of every new hire sworn on the old banner || lograr que cada recluta jure sobre el viejo estandarte
# order
order | enforce the rules of the camp so that no hand strikes another || hacer cumplir las reglas del campamento para que nadie golpee a un compañero
order | settle who will command the company when its captain retires || decidir quién mandará la compañía cuando su capitán se retire
order | keep the company from fighting for both sides of a feud || evitar que la compañía luche por los dos bandos de una disputa
order | drill the new hires until they march as one || adiestrar a los reclutas hasta que marchen como uno solo
order | put a stop to dicing and drunken brawls in the camp || acabar con los dados y las peleas de borrachos en el campamento
order | have the contract written plainly so that no patron can twist it || hacer que el contrato se escriba con claridad para que ningún patrón lo retuerza
# secrets
secrets | learn what the patron is really asking the company to do || averiguar qué pide de verdad el patrón a la compañía
secrets | find out which rival company has offered a better price || saber qué compañía rival ha ofrecido un precio mejor
secrets | keep the true strength of the company from its enemies || ocultar a los enemigos la verdadera fuerza de la compañía
secrets | discover who sold the company's marching plans || descubrir quién vendió los planes de marcha de la compañía
secrets | learn the weak points of a place that may soon hire them || conocer los puntos débiles de un lugar que pronto podría contratarlos
secrets | read the letters carried by the patron's messengers || leer las cartas que llevan los mensajeros del patrón
# folk
folk | earn the trust of the townsfolk who fear armed strangers || ganarse la confianza de los vecinos que temen a los forasteros armados
folk | train the village youth to defend their own homes || instruir a los jóvenes del pueblo para que defiendan sus propios hogares
folk | take in orphans of the war as drummers and messengers || acoger como tamborileros y mensajeros a los huérfanos de la guerra
folk | behave so well in the settlement that nobody wants the company gone || comportarse tan bien en el lugar que nadie quiera que la compañía se vaya
folk | find work for the soldiers who came home without a trade || buscar oficio a los soldados que volvieron sin ninguno
folk | win a place for the company at the harvest feast || ganar un lugar para la compañía en la fiesta de la cosecha
# private
!money | sell the company to the highest bidder in the middle of a campaign || vender la compañía al mejor postor en plena campaña
!secrets | take payment from both sides of a quarrel and betray one of them || cobrar de los dos bandos de una disputa y traicionar a uno
!order | remove a captain who has grown too careful to win || apartar a un capitán que se ha vuelto demasiado cauto para vencer
!money | strip a captured camp of everything that can be sold || despojar un campamento capturado de todo lo que pueda venderse
!secrets | hide the true number of dead from the patron to keep the pay || ocultar al patrón el verdadero número de muertos para conservar la paga
!order | make a rival captain look like a coward before the ranks || hacer que un capitán rival parezca un cobarde ante sus propias filas
!land | seize the land of a patron who failed to pay || apoderarse de las tierras de un patrón que no pagó
!secrets | pass the patron's secrets to an enemy for a fat purse || pasar los secretos del patrón a un enemigo por una bolsa abultada
!money | desert at night with the strongbox of a ruined lord || desertar de noche con la caja fuerte de un señor arruinado

[mercenaries methods]
signing contracts only after the pay has been shown on the table || firmando contratos solo cuando se ha puesto la paga sobre la mesa
marching at dawn with drums and a full show of strength || marchando al alba con tambores y una gran muestra de fuerza
keeping a list of every patron who ever paid late || llevando la lista de todos los patrones que alguna vez pagaron tarde
choosing captains by the vote of the old soldiers || eligiendo a los capitanes por voto de los soldados veteranos
sending the best talker to bargain before every campaign || enviando al mejor conversador a negociar antes de cada campaña
guarding rich caravans along the roads for a fixed fee || escoltando caravanas ricas por los caminos a cambio de una tarifa fija
washing its blood-stained banner only after a victory || lavando su estandarte manchado de sangre solo tras una victoria
punishing any thief in the ranks with a public flogging || castigando con azotes públicos a todo ladrón de las filas
offering its blades to the lord who offers the most || ofreciendo sus espadas al señor que más ofrezca
sharing the plunder in equal parts, with a double share for the wounded || repartiendo el botín a partes iguales, con doble parte para los heridos
camping at the edge of a town and trading with its people || acampando a las afueras de un pueblo y comerciando con su gente
swearing the oath of the company on a bent coin || jurando el voto de la compañía sobre una moneda doblada
hiring out a small band for work that a lord does not want to be seen || alquilando un grupo pequeño para tareas que un señor no quiere que se vean
leaving every rule written on a long scroll carried by the sergeant || dejando cada regla escrita en un largo rollo que lleva el sargento
holding drills in the open so that every rival can watch || haciendo instrucción al aire libre para que todo rival pueda mirar
buying the loyalty of the best archers with higher pay || comprando la lealtad de los mejores arqueros con más paga
keeping its sick and wounded fed from the common pot || manteniendo a sus enfermos y heridos con la olla común
taking no work against a former patron || rechazando todo trabajo contra un antiguo patrón
sending veterans to teach the sons of the local landowners || enviando veteranos a instruir a los hijos de los terratenientes locales
telling stories of past victories at every inn || contando historias de victorias pasadas en cada posada
drawing lots for the most dangerous posts || echando a suertes los puestos más peligrosos
collecting a small fee from every traveller on the road it guards || cobrando una tasa pequeña a cada viajero del camino que custodia
trading its experience of war for a seat at a lord's table || cambiando su experiencia de guerra por un asiento en la mesa de un señor
taking the oath of every recruit before a witness || tomando el juramento de cada recluta ante un testigo
writing the names of the fallen on the banner || escribiendo los nombres de los caídos en el estandarte
burying its dead with full honours wherever the march ends || enterrando a sus muertos con todos los honores allí donde acabe la marcha
selling spare weapons and armour to the militia || vendiendo armas y armaduras de sobra a la milicia
keeping its captains at the same table as the common soldiers || sentando a sus capitanes a la misma mesa que los soldados rasos
leasing a few spearmen to guard a wedding or a festival || cediendo unos lanceros para custodiar una boda o una fiesta
passing on every bit of news from the road to its patrons || transmitiendo a sus patrones cada noticia del camino
pooling the wages of the company in a single locked chest || juntando las soldadas de la compañía en un solo cofre cerrado
singing the company's marching song loud and often || cantando muy alto y a menudo la canción de marcha de la compañía
treating every contract as a matter of honour once signed || tratando cada contrato como cuestión de honor una vez firmado
bringing the cooks and the smiths along on every march || llevando consigo a cocineros y herreros en cada marcha
feeding the poor from its camp kitchen after a victory || dando de comer a los pobres desde su cocina de campaña tras una victoria
rewarding the first to fight with a share of the pay || premiando al primero en combatir con una parte de la paga
renewing its contracts every year on the same day || renovando sus contratos cada año el mismo día
rolling dice to settle an argument before it grows || echando los dados para zanjar una discusión antes de que crezca
polishing its helmets for the visit of a patron || puliendo sus yelmos para la visita de un patrón
keeping watch over the camp in turns that never change || vigilando el campamento en turnos que nunca cambian

[cult phrase]
a secret cult || un culto secreto

[cult names]
The Sleepers Below || Los Durmientes de Abajo
The Pale Hours || Las Horas Pálidas
The Chorus of the Unlit Room || El Coro de la Sala sin Luz
The Seekers of the Silent Star || Los Buscadores de la Estrella Muda
The Hooded Vigil || La Vigilia Encapuchada
The Children of the Long Night || Los Hijos de la Larga Noche
The Order of the Thirteenth Candle || La Orden de la Decimotercera Vela
The Whispering Circle || El Círculo Susurrante
The Waiting Hands || Las Manos que Esperan
The Hollow Crown || La Corona Hueca
The Keepers of the Cold Flame || Los Guardianes de la Llama Fría
The Faithful of the Deep Well || Los Fieles del Pozo Hondo
The Mask and the Mirror || La Máscara y el Espejo
The Lamp That Never Burns || La Lámpara que Nunca Arde
The Brothers of the Black Dawn || Los Hermanos del Alba Negra
The Dreamers of the Low Hill || Los Soñadores de la Loma Baja
The Eyes Beneath the Floor || Los Ojos bajo el Suelo
The Fellowship of the Veil || La Hermandad del Velo
The Thin Choir || El Coro Delgado
The Twice-Born || Los Nacidos Dos Veces
The Bone Psalm || El Salmo de Hueso
The Last Page of the Book || La Última Página del Libro
The Salt and Ash Society || La Sociedad de la Sal y la Ceniza
The Moon-Eaters || Los Devoradores de la Luna
The Seekers of the Open Door || Los Buscadores de la Puerta Abierta
The Silent Procession || La Procesión Silenciosa
The Wound in the Sky || La Herida del Cielo
The Reborn Under Glass || Los Renacidos bajo el Cristal
The Night Gardeners || Los Jardineros de la Noche
The Lantern of the Drowned || La Linterna de los Ahogados
The Voice in the Wall || La Voz en la Pared
The Sisters of the Late Hour || Las Hermanas de la Hora Tardía
The Dark Moon Society || La Sociedad de la Luna Negra
The Slow Awakening || El Lento Despertar
The Circle of the Third Eye || El Círculo del Tercer Ojo
The Tide Within || La Marea Interior
The Brotherhood of the Empty Chair || La Hermandad de la Silla Vacía
The Cinder Congregation || La Congregación de la Ceniza
The Watchers of the Seventh Door || Los Vigilantes de la Séptima Puerta
The Dusk Initiates || Los Iniciados del Crepúsculo
The Quiet Penance || La Penitencia Callada

[cult]
# money
money | gather enough silver to buy the old house where the rites are held || reunir plata suficiente para comprar la vieja casa donde se celebran los ritos
money | pay for the rare herbs and the black wax used in the rites || pagar las hierbas raras y la cera negra que se usan en los ritos
money | take in the savings of the lonely and the grieving as offerings || recibir como ofrendas los ahorros de los solitarios y los afligidos
money | free a loyal member from a debt that could expose the cult || librar de una deuda a un miembro leal antes de que pueda delatar al culto
money | keep a hidden treasury safe from the greedy hands of newcomers || mantener un tesoro oculto a salvo de las manos codiciosas de los recién llegados
money | commission a carved idol from a craftsman who asks no questions || encargar un ídolo tallado a un artesano que no haga preguntas
# land
land | claim the hollow behind the hill where the first rite was held || reclamar la hondonada tras la colina donde se celebró el primer rito
land | buy a patch of barren ground that the cult believes is holy || comprar un pedazo de tierra yerma que el culto cree sagrado
land | keep the farmers away from the field where the stones lean together || mantener a los labradores lejos del campo donde las piedras se inclinan unas hacia otras
land | rent a cellar deep enough to hide the sound of singing || alquilar un sótano lo bastante hondo para que no se oiga el canto
land | find a ruin far from the road for the next great gathering || encontrar una ruina lejos del camino para la próxima gran reunión
land | map the old paths that lead to the place of the first vision || trazar los senderos antiguos que llevan al lugar de la primera visión
# faith
faith | wake the Sleeper whose dream is said to hold the town || despertar al Durmiente cuyo sueño, según dicen, sostiene el pueblo
faith | complete the thirteen rites that nobody has finished before || completar los trece ritos que nadie ha acabado antes
faith | keep the hidden name of the power from every outsider || guardar el nombre oculto del poder lejos de todo forastero
faith | find the relic that proves the old teaching true || hallar la reliquia que demuestra que la vieja enseñanza es cierta
faith | read the omens of the night sky before the turn of the season || leer los presagios del cielo nocturno antes del cambio de estación
faith | raise a silent shrine in a place where nobody goes || levantar un santuario silencioso en un lugar al que no va nadie
faith | prepare a new initiate for the night of the long vigil || preparar a un nuevo iniciado para la noche de la larga vigilia
# order
order | choose a new voice for the cult after the old one fell ill || elegir una nueva voz para el culto cuando la antigua enfermó
order | forbid members to speak of the rites even in their sleep || prohibir a los miembros hablar de los ritos hasta en sueños
order | teach the rank of the robes so that nobody mistakes another's place || enseñar el rango de las túnicas para que nadie confunda su sitio
order | expel a member who has questioned the old teaching || expulsar a un miembro que ha puesto en duda la vieja enseñanza
order | keep the three circles of the cult apart from each other || mantener separados entre sí los tres círculos del culto
order | settle which house hosts the next gathering without a quarrel || decidir qué casa acoge la próxima reunión sin disputas
# secrets
secrets | keep the existence of the cult from the priests and the watch || ocultar la existencia del culto a los sacerdotes y a la ronda
secrets | decode the signs that appear on the doors of the old house || descifrar los signos que aparecen en las puertas de la vieja casa
secrets | learn the true name of the voice that speaks in dreams || conocer el verdadero nombre de la voz que habla en los sueños
secrets | find the book that the first teacher hid before dying || encontrar el libro que el primer maestro escondió antes de morir
secrets | watch over the dreams of every new recruit || velar por los sueños de cada nuevo recluta
secrets | pass a sign of recognition from hand to hand through the town || hacer circular por el pueblo, de mano en mano, una señal de reconocimiento
# folk
folk | offer comfort and company to the lonely and the sleepless || ofrecer consuelo y compañía a los solitarios y a los insomnes
folk | bring the poor into the cult with food and kind words || llevar a los pobres al culto con comida y buenas palabras
folk | find the sick a cure that the temple refused to give || dar a los enfermos una cura que el templo se negó a dar
folk | recruit the young who feel that nobody listens to them || reclutar a los jóvenes que sienten que nadie los escucha
folk | take care of the families of the members who vanish || cuidar de las familias de los miembros que desaparecen
folk | give the outcasts of the town a place where they belong || dar a los marginados del pueblo un lugar al que pertenecer
# private
!secrets | make a doubting member swear a new oath that cannot be broken || obligar a un miembro vacilante a jurar un nuevo voto que no se pueda romper
!order | frighten a priest who has begun to ask about the night rites || asustar a un sacerdote que ha empezado a preguntar por los ritos nocturnos
!secrets | burn the diary of a former member who left and means to speak || quemar el diario de un antiguo miembro que se marchó y piensa hablar
!faith | offer the Sleeper a gift that the town would never forgive || ofrecer al Durmiente un regalo que el pueblo nunca perdonaría
!order | make a rival preacher vanish before the next full moon || hacer desaparecer a un predicador rival antes de la próxima luna llena
!secrets | slip a follower into the household of the lord to listen || colar a un seguidor en la casa del señor para escuchar
!folk | drive a hopeful young soul to give up family and friends || empujar a un joven esperanzado a abandonar a su familia y a sus amigos
!money | take the whole inheritance of a dying member || quedarse con la herencia entera de un miembro moribundo
!secrets | frame a harmless hermit for the signs painted on the doors || culpar a un ermitaño inofensivo de los signos pintados en las puertas
!order | stop a rescuer from reaching a member who wants to leave || impedir que un rescatador llegue hasta un miembro que quiere irse
!land | empty a farmstead by night to make room for the rite || vaciar una granja de noche para dejar sitio al rito
!secrets | poison the well of trust between two honest neighbours || envenenar la confianza entre dos vecinos honrados
!faith | steal the relic of a saint to serve in a secret rite || robar la reliquia de un santo para usarla en un rito secreto
!order | blackmail a clerk into hiding the cult's burial records || chantajear a un escribiente para que oculte los registros de entierros del culto

[cult methods]
meeting at midnight in a cellar lit by a single candle || reuniéndose a medianoche en un sótano alumbrado por una sola vela
wearing hoods that hide every face || llevando capuchas que ocultan todos los rostros
chanting in a tongue that nobody outside the circle knows || cantando en una lengua que nadie fuera del círculo conoce
marking doors with a small sign that only members read || marcando las puertas con una pequeña señal que solo leen los miembros
fasting for three days before every rite || ayunando tres días antes de cada rito
leaving a single black feather as a sign of favour || dejando una sola pluma negra como señal de favor
whispering the teaching to one person at a time || susurrando la enseñanza a una sola persona cada vez
burning herbs that make the senses dull and the dreams strong || quemando hierbas que embotan los sentidos y avivan los sueños
giving every member a new name that no outsider may use || dando a cada miembro un nuevo nombre que ningún extraño puede usar
walking the old paths in the dark with covered lanterns || recorriendo de noche los viejos senderos con faroles tapados
tracing circles of salt around the place of the rite || trazando círculos de sal alrededor del lugar del rito
sharing a silent meal after every gathering || compartiendo una comida silenciosa tras cada reunión
inviting only the lonely to a first visit || invitando a una primera visita solo a los solitarios
asking each new member to confess a secret as a pledge || pidiendo a cada nuevo miembro que confiese un secreto como prenda
writing the teaching on strips of cloth hidden in hems || escribiendo la enseñanza en tiras de tela escondidas en los dobladillos
tending a garden of pale flowers that bloom at night || cuidando un jardín de flores pálidas que florecen de noche
reading the entrails of a sacrificed hen to find the right day || leyendo las entrañas de una gallina sacrificada para hallar el día propicio
using the first light of a new moon to seal an oath || usando la primera luz de una luna nueva para sellar un juramento
keeping a vigil beside every member who dies || velando a cada miembro que muere
sending dreams of calm to the troubled with gifts of tea || enviando sueños de calma a los atribulados con regalos de té
trading in rumours of strange lights on the hill || traficando con rumores de luces extrañas en la colina
using the funeral of a member to hide a rite || aprovechando el funeral de un miembro para ocultar un rito
ringing a small bell three times to call the members || tañendo tres veces una campanilla para llamar a los miembros
keeping the inner circle unknown to the outer ones || manteniendo el círculo interior desconocido para los exteriores
carving its sign into the undersides of benches and tables || tallando su signo en la parte inferior de bancos y mesas
testing the faith of new members with small, odd tasks || probando la fe de los nuevos con tareas pequeñas y extrañas
walking barefoot to the meeting place on cold nights || yendo descalzos al lugar de reunión las noches frías
painting an eye on the inside of a closed door || pintando un ojo en el interior de una puerta cerrada
asking for no coin from the poor but a promise || pidiendo a los pobres no monedas sino una promesa
keeping a book of dreams in which every vision is written || llevando un libro de sueños donde se anota cada visión
passing messages in the folds of a prayer cloth || pasando mensajes en los pliegues de un paño de oración
taking an oath on the ashes of a burned name || jurando sobre las cenizas de un nombre quemado
making a circle around a sleeper and waiting for a dream || haciendo un corro alrededor de un durmiente y esperando un sueño
paying a rumour-monger to hide the truth behind a tale || pagando a un chismoso para que esconda la verdad tras un cuento
using a harmless guild feast to cover the rite || usando una inocente fiesta de gremio para cubrir el rito
holding the rites at the turn of every season || celebrando los ritos en cada cambio de estación
hiding the sacred objects inside ordinary household things || escondiendo los objetos sagrados dentro de cosas comunes del hogar
leading the lost to the circle by gentle, patient talk || llevando a los perdidos al círculo con una charla suave y paciente
thanking the patient with a quiet gift on the night after a rite || agradeciendo a los pacientes con un regalo discreto la noche después de un rito
keeping a list of the dates when the stars were right || llevando una lista de las fechas en que las estrellas fueron propicias

[beggars phrase]
a brotherhood of beggars || una hermandad de mendigos

[beggars names]
The Open Bowls || Los Cuencos Abiertos
The Brothers of the Empty Hand || Los Hermanos de la Mano Vacía
The Patched Cloaks || Las Capas Remendadas
The Crutch and Cup || La Muleta y la Copa
The Sitters at the Steps || Los Sentados de la Escalinata
The Penny Chorus || El Coro del Céntimo
The Hollow Pockets || Los Bolsillos Huecos
The Brotherhood of the Cold Stone || La Hermandad de la Piedra Fría
The Crumb Gatherers || Los Recogedores de Migas
The Watchful Rags || Los Harapos Vigilantes
The Fellowship of the Bare Foot || La Hermandad del Pie Desnudo
The Wayside Choir || El Coro del Camino
The Hunger Bell || La Campana del Hambre
The Ragged Court || La Corte Andrajosa
The Second Helping || La Segunda Ración
The Kings of the Gutter || Los Reyes del Arroyo
The Whisper of the Doorway || El Susurro del Portal
The Humble Ledger || El Libro Humilde
The Lame and Loyal || Los Cojos y Leales
The Barefoot Watch || La Ronda Descalza
The Bowl-Keepers || Los Guardacuencos
The Street Corner Lords || Los Señores de la Esquina
The Patient Palms || Las Palmas Pacientes
The Tattered Crown || La Corona Raída
The Fellowship of the Sleepless || La Hermandad de los Desvelados
The Beggar-Saint's Heirs || Los Herederos del Santo Mendigo
The Last Crust || La Última Corteza
The Thin Soup Brothers || Los Hermanos de la Sopa Aguada
The Cobbled Eyes || Los Ojos del Empedrado
The Brotherhood of the Cracked Bowl || La Cofradía del Cuenco Rajado
The Broken Staff || El Báculo Roto
The Cold Hearth Society || La Sociedad del Hogar Frío
The Lanterns of the Lost || Los Faroles de los Perdidos
The Keepers of the Shabby Door || Los Guardianes de la Puerta Pobre
The Alley Sparrows || Los Gorriones del Callejón
The Hands Held Out || Las Manos Tendidas
The Poor Parish of the Pavement || La Pobre Parroquia del Pavimento
The Wooden Spoon Company || La Compañía de la Cuchara de Palo
The Weary Pilgrims of the Road || Los Peregrinos Cansados del Camino
The Brothers of the Last Coin || Los Hermanos de la Última Moneda

[beggars]
# money
money | gather enough coins to buy a winter blanket for every member || reunir monedas bastantes para comprar una manta de invierno a cada miembro
money | win the best pitch before the great feast, where alms come thickest || conseguir el mejor puesto antes de la gran fiesta, donde las limosnas abundan
money | pool the day's alms in one pot so that none go hungry || juntar las limosnas del día en un solo bote para que nadie pase hambre
money | collect enough for the funeral of a brother who died alone || reunir lo bastante para el funeral de un hermano que murió solo
money | keep the better-dressed rogues from begging in their place || impedir que los pillos mejor vestidos pidan en su lugar
money | open a small stall where the lame can sell cheap trinkets || abrir un pequeño puesto donde los cojos vendan bagatelas
money | persuade the rich to pay a monthly sum for the poor || convencer a los ricos de que paguen una suma mensual para los pobres
money | buy a cart so that members who cannot walk may ride || comprar un carro para que los miembros que no pueden andar vayan montados
# land
land | win the right to sleep under the arches of the old hall || ganar el derecho a dormir bajo los arcos del viejo salón
land | find a hut where the sick can lie in the cold months || encontrar una choza donde los enfermos puedan yacer en los meses fríos
land | keep the doorways of the best streets for the brotherhood || reservar para la hermandad los portales de las mejores calles
land | secure a patch of ground on which to grow beans and cabbages || asegurar un trozo de tierra donde cultivar habas y coles
land | stop the landlords from clearing the lanes where members sleep || impedir que los dueños despejen los callejones donde duermen los miembros
land | claim a corner of the square that nobody will dispute || reclamar un rincón de la plaza que nadie discuta
# faith
faith | win the temple's promise to feed the poor every holy day || obtener del templo la promesa de dar de comer a los pobres cada día santo
faith | persuade the priests to give a share of the offerings || persuadir a los sacerdotes de que cedan una parte de las ofrendas
faith | pray at every grave so that the dead will plead for the living || rezar en cada tumba para que los muertos intercedan por los vivos
faith | carry the lamp of the poor in the procession of the saint || llevar la lámpara de los pobres en la procesión del santo
faith | find a holy man who will bless the brotherhood's bowls || encontrar a un hombre santo que bendiga los cuencos de la hermandad
faith | keep a night vigil for every brother who dies on the street || velar de noche a cada hermano que muera en la calle
# order
order | settle who has the right to each corner of the street || decidir quién tiene derecho a cada esquina de la calle
order | stop the quarrels between old beggars and newcomers || acabar con las riñas entre los viejos mendigos y los recién llegados
order | enforce the rule that no one may beg with a false wound || hacer cumplir la norma de que nadie pida con una herida falsa
order | keep the brotherhood together when two leaders clash || mantener unida a la hermandad cuando dos jefes chocan
order | teach the new arrivals the unwritten laws of the pitch || enseñar a los recién llegados las leyes no escritas del puesto
order | keep the watch from driving the poor out of the main street || impedir que la ronda expulse a los pobres de la calle mayor
# secrets
secrets | learn what the rich say about the poor when they think nobody listens || saber qué dicen los ricos de los pobres cuando creen que nadie escucha
secrets | keep watch on the comings and goings of every street || vigilar las idas y venidas de cada calle
secrets | find out which beggars are informers for the watch || descubrir qué mendigos son confidentes de la ronda
secrets | trade what the brotherhood sees for a loaf and a blanket || cambiar lo que ve la hermandad por una hogaza y una manta
secrets | learn the habits of the richest households on the route || conocer las costumbres de las casas más ricas de la ruta
secrets | keep the hiding place of the common pot unknown to outsiders || ocultar a los extraños el escondite de la olla común
# folk
folk | feed the hungry children of the street every evening || dar de comer cada tarde a los niños hambrientos de la calle
folk | find a bed for every beggar that falls ill || encontrar una cama para cada mendigo que enferme
folk | teach the orphans a trade so they need not beg || enseñar un oficio a los huérfanos para que no tengan que mendigar
folk | shame the rich into giving more at the festivals of the poor || avergonzar a los ricos para que den más en las fiestas de los pobres
folk | win the sympathy of the townsfolk after a harsh edict || ganarse la simpatía del pueblo tras un duro edicto
folk | gather the old and the lame for a hot meal each week || reunir a los viejos y a los cojos para una comida caliente cada semana
# private
!money | rob the rich who treat the brotherhood with contempt || robar a los ricos que tratan con desprecio a la hermandad
!secrets | sell what the brotherhood has learned to the highest bidder || vender lo que la hermandad ha aprendido al mejor postor
!order | punish a member who stole from the common pot || castigar a un miembro que robó del bote común
!money | drive a rival gang of beggars out of the best street || echar de la mejor calle a una banda rival de mendigos
!secrets | follow a wealthy merchant in order to learn the merchant's secrets || seguir a un rico mercader para conocer los secretos del mercader
!order | frighten a watchman who beat a brother || asustar a un guardia que golpeó a un hermano
!order | take revenge on the carter who ran over a blind member || vengarse del carretero que atropelló a un miembro ciego
!secrets | pass false news to the watch to protect a hidden friend || dar noticias falsas a la ronda para proteger a un amigo escondido

[beggars methods]
sitting on the temple steps and at the temple door with bowls held out || sentándose en las gradas y en la puerta del templo con los cuencos tendidos
sharing every coin received in the evening at a common table || repartiendo en la mesa común cada moneda recibida por la tarde
passing news along the street from one doorway to the next || pasando las noticias por la calle de portal en portal
choosing the best pitches by drawing lots at the new moon || sorteando los mejores puestos cada luna nueva
keeping a watch on every street corner throughout the day || vigilando todas las esquinas durante el día
using a silent code of gestures to warn of the watch || usando un código mudo de gestos para avisar de la ronda
singing sad songs at the doors of the rich || cantando canciones tristes a las puertas de los ricos
carrying the sick to the temple steps on feast days || llevando a los enfermos a las gradas del templo en días de fiesta
sharing out a stew made from leftovers begged at kitchens || repartiendo un guiso hecho con las sobras pedidas en las cocinas
sending the youngest to run errands for the shopkeepers || enviando a los más jóvenes a hacer recados a los tenderos
tying coloured rags to mark the pitch of every member || atando trapos de colores para marcar el puesto de cada miembro
refusing to beg on the day of a member's funeral || negándose a pedir el día del funeral de un miembro
raising a loud cry whenever an official insults a brother || alzando un gran clamor cuando un funcionario insulta a un hermano
collecting old clothes from every charitable house || recogiendo ropa vieja de cada casa caritativa
fostering a rumour that a hard-hearted lord will be cursed || fomentando el rumor de que un señor duro será maldecido
keeping a book of the debts of mercy that the rich owe || llevando un libro de las deudas de misericordia que tienen los ricos
sleeping in turns so that one always watches the others || durmiendo por turnos para que siempre uno vele a los otros
trading small favours with the cooks of the great houses || cambiando pequeños favores con los cocineros de las casas grandes
laying a wreath on the grave of a brother each year || poniendo una corona sobre la tumba de un hermano cada año
swearing every new member to share the last crust || haciendo jurar a cada nuevo miembro que compartirá su última corteza
leaving a bowl of soup at the door of the very old || dejando un cuenco de sopa en la puerta de los muy ancianos
telling the tale of the founding beggar at every gathering || contando la historia del mendigo fundador en cada reunión
marking the houses where a kind word may be had || marcando las casas donde se puede obtener una palabra amable
knowing every dog and doorkeeper along the route || conociendo a cada perro y portero del recorrido
walking in a long line behind the blind and the lame || caminando en larga fila tras los ciegos y los cojos
patching the same cloak with a stitch from every member || remendando la misma capa con una puntada de cada miembro
meeting under a stone arch on the coldest nights || reuniéndose bajo un arco en las noches más frías
sending a delegate to speak for the poor before the council || enviando a un delegado a hablar por los pobres ante el consejo
leaving gifts of herbs at the doors of friendly healers || dejando regalos de hierbas en las puertas de los sanadores amigos
seeing that nobody dies of cold in the doorway of the rich || cuidando de que nadie muera de frío en el portal de los ricos
using a tame crow to carry small messages || usando un cuervo amaestrado para llevar pequeños mensajes
dividing the town into districts for every squad of the brotherhood || dividiendo el pueblo en distritos para cada grupo de la hermandad
singing for a bit of bread at the tavern door || cantando por un trozo de pan a la puerta de la taberna
standing in the way of any cart that threatens a child || plantándose ante todo carro que amenaza a un niño
teaching every newcomer the best phrases for a plea || enseñando a cada recién llegado las mejores frases para una súplica
mending the shoes of the poor for the price of a smile || remendando los zapatos de los pobres por el precio de una sonrisa
keeping watch over the weak at night || velando por los débiles durante la noche
trading stories of better days around a shared fire || intercambiando historias de días mejores alrededor de un fuego compartido
paying a debt of thanks to those who gave in hard times || pagando una deuda de gratitud a quienes dieron en tiempos duros
putting a stone on a doorstep to mark a kind house || poniendo una piedra en un umbral para marcar una casa amable

[heretics phrase]
a band of heretics || un grupo de herejes

[heretics names]
The Other Reading || La Otra Lectura
The Brothers of the Plain Word || Los Hermanos de la Palabra Llana
The Followers of the Older Teaching || Los Seguidores de la Enseñanza Antigua
The Unbound Book || El Libro Desatado
The Fellowship of the Open Hand || La Hermandad de la Mano Franca
The Doubters of the Second Verse || Los Dudosos del Segundo Verso
The Humble Dissent || La Humilde Disidencia
The Cellar Pulpit || El Púlpito del Sótano
The Whisper Against the Bell || El Susurro contra la Campana
The True Copyists || Los Copistas Verdaderos
The Candle Without a Priest || La Vela sin Sacerdote
The Gleaners of the Lost Page || Los Espigadores de la Página Perdida
The Pilgrims of the Inner Road || Los Peregrinos del Camino Interior
The Secret Sermon || El Sermón Secreto
The Brothers of the Burned Chapter || Los Hermanos del Capítulo Quemado
The Plain Cloth Congregation || La Congregación de la Tela Sencilla
The Unanswered Prayer || La Plegaria sin Respuesta
The Readers by Night || Los Lectores de Noche
The Reformed Remnant || El Resto Reformado
The Little Flock Apart || El Pequeño Rebaño Aparte
The Nameless Teachers || Los Maestros sin Nombre
The Cross-Reading Society || La Sociedad de la Lectura Cruzada
The Truthful Margin || El Margen Veraz
The Quiet Break || La Ruptura Callada
The Seekers of the Pure Rule || Los Buscadores de la Regla Pura
The Faith Without Doors || La Fe sin Puertas
The Bearers of the Old Word || Los Portadores de la Vieja Palabra
The Penitent Scribes || Los Escribas Penitentes
The Disowned || Los Desheredados de la Fe
The Backroom Choir || El Coro de la Rebotica
The Unsealed Page || La Página Sin Sellar
The Brothers of the Narrow Door || Los Hermanos de la Puerta Estrecha
The Unshaven Reformers || Los Reformadores Sin Afeitar
The Friends of the Lost Verse || Los Amigos del Verso Perdido
The Children of the Bare Altar || Los Hijos del Altar Desnudo
The Rewritten Creed || El Credo Reescrito
The Humble Gathering || La Humilde Asamblea
The Dissenters of the Hearth || Los Disidentes del Hogar
The Lamp of the Other Way || La Lámpara del Otro Camino
The Hidden Teaching of the Poor || La Enseñanza Oculta de los Pobres
The Witnesses of the Silent Page || Los Testigos de la Página Muda

[heretics]
# money
money | stop the priests from selling pardons that the old teaching forbids || impedir que los sacerdotes vendan perdones que la vieja enseñanza prohíbe
money | pay a copyist to make fresh copies of the forbidden book || pagar a un copista para que haga copias nuevas del libro prohibido
money | raise the fine that a convicted member owes the temple || reunir la multa que debe al templo un miembro condenado
money | get a rich convert to fund a hidden school || conseguir que un converso rico financie una escuela oculta
money | hide the offerings from the temple's tax collector || ocultar las ofrendas al recaudador del templo
money | feed the families of members who lost their work for their faith || alimentar a las familias de los miembros que perdieron su trabajo por su fe
# land
land | find a secret meeting place beyond the reach of the temple || hallar un lugar de reunión secreto fuera del alcance del templo
land | buy a patch of ground where members may be buried in peace || comprar un terreno donde los miembros puedan ser enterrados en paz
land | shelter a preacher in a barn on a distant farm || dar cobijo a un predicador en un granero de una granja lejana
land | keep an old chapel from being torn down by the priests || evitar que los sacerdotes derriben una vieja capilla
land | build a safe road for those who flee persecution || abrir un camino seguro para quienes huyen de la persecución
land | claim the quiet glen where the first teacher once spoke || reclamar el valle callado donde habló una vez el primer maestro
# faith
faith | restore the old teaching to its first plain form || devolver la vieja enseñanza a su primera forma sencilla
faith | prove that the priests have changed the meaning of the old words || demostrar que los sacerdotes han cambiado el sentido de las viejas palabras
faith | have a plain feast kept without incense, gold or robes || lograr que se celebre una fiesta sencilla sin incienso, oro ni vestiduras
faith | persuade a respected priest to read from the true text || persuadir a un sacerdote respetado de que lea el texto verdadero
faith | spread the other reading of the sacred verses through the district || difundir por el distrito la otra lectura de los versos sagrados
faith | win the right to pray in the open without a priest || ganar el derecho a rezar al aire libre sin sacerdote
faith | recite the lost verses at every wedding in secret || recitar en secreto los versos perdidos en cada boda
# order
order | agree who may teach and who may only listen || acordar quién puede enseñar y quién solo escuchar
order | settle a bitter argument over the meaning of a single verse || zanjar una agria discusión sobre el sentido de un solo verso
order | keep the band from splitting into two quarrelling sects || evitar que el grupo se parta en dos sectas enfrentadas
order | write a rule of conduct that every member can follow || escribir una regla de conducta que todo miembro pueda seguir
order | have the members swear never to betray each other || hacer que los miembros juren no traicionarse nunca
order | decide whom to trust with the one complete copy of the book || decidir a quién confiar la única copia completa del libro
# secrets
secrets | hide the forbidden books in a place the inquirers cannot find || esconder los libros prohibidos donde los inquisidores no puedan hallarlos
secrets | learn which priest has begun to ask questions about the band || saber qué sacerdote ha empezado a hacer preguntas sobre el grupo
secrets | keep the names of the members from every written list || mantener los nombres de los miembros fuera de toda lista escrita
secrets | find the lost commentary that supports the other reading || encontrar el comentario perdido que respalda la otra lectura
secrets | pass the next meeting place by a sign on a doorstep || indicar el próximo lugar de reunión con una señal en un umbral
secrets | test newcomers before they are told about the book || poner a prueba a los recién llegados antes de hablarles del libro
# folk
folk | comfort the poor who feel that the priests have forgotten them || consolar a los pobres que sienten que los sacerdotes los han olvidado
folk | teach the common folk to read the sacred text for themselves || enseñar a la gente común a leer por sí misma el texto sagrado
folk | give a plain burial to a poor neighbour who was refused one || dar un entierro sencillo a un vecino pobre al que se lo negaron
folk | shelter the families of members who have been driven out || acoger a las familias de los miembros que han sido expulsados
folk | bring a quiet comfort to those who have lost their faith || llevar un consuelo discreto a quienes han perdido la fe
folk | offer plain bread to every hungry visitor || ofrecer pan sencillo a cada visitante hambriento
# private
!order | hide a fugitive preacher from the temple's officers || ocultar a un predicador fugitivo de los agentes del templo
!secrets | smuggle a forbidden book into the temple's own library || introducir de contrabando un libro prohibido en la biblioteca del propio templo
!order | stop an informer who has begun to sell the band's names || detener a un delator que ha empezado a vender los nombres del grupo
!secrets | forge a letter that makes the priests doubt one another || falsificar una carta que haga dudar a los sacerdotes unos de otros
!order | make an inquirer look foolish before the whole congregation || dejar en ridículo a un inquisidor ante toda la congregación
!secrets | carry a hidden copy of the book out of the district || sacar del distrito una copia oculta del libro
!money | pay the guard to look away from a night meeting || pagar a la guardia para que mire hacia otro lado en una reunión nocturna
!secrets | spread a story that a persecutor has begun to doubt the persecution || difundir la historia de que un perseguidor ha empezado a dudar de la persecución
!order | convert a priest's servant into a friend and a spy || convertir al criado de un sacerdote en amigo y espía
!money | steal the temple's own offerings to fund the band || robar las propias ofrendas del templo para financiar al grupo
!secrets | destroy the record of a trial that named a member || destruir el acta de un juicio en el que se nombró a un miembro
!order | silence a former member who threatens to confess everything || callar a un antiguo miembro que amenaza con confesarlo todo
!land | hide a family in a cellar until the search has passed || esconder a una familia en un sótano hasta que pase el registro
!order | force a vote of the council to delay a sentence || forzar una votación del concejo para retrasar una condena

[heretics methods]
reading the text in a whisper at the back of the room || leyendo el texto en un susurro al fondo de la sala
copying the forbidden book by hand a page at a time || copiando a mano el libro prohibido, una página cada vez
meeting in a barn on the night of a fair || reuniéndose en un granero la noche de una feria
using a plain word where the priests use a grand one || usando una palabra sencilla donde los sacerdotes usan una solemne
asking questions that the priests cannot answer || haciendo preguntas que los sacerdotes no saben responder
passing pages from hand to hand in a basket of bread || pasando páginas de mano en mano en una cesta de pan
refusing to bow to the images in the temple || negándose a inclinarse ante las imágenes del templo
holding a simple meal in place of a grand rite || celebrando una comida sencilla en lugar de un gran rito
writing the teaching in the margins of common books || escribiendo la enseñanza en los márgenes de libros comunes
recruiting only after a year of careful friendship || reclutando solo tras un año de amistad cuidadosa
speaking in the code of everyday trades || hablando con el código de los oficios de cada día
posting a child to watch the road during a reading || apostando a un niño para vigilar el camino durante una lectura
preaching in the guise of telling an old fable || predicando bajo la apariencia de contar una vieja fábula
leaving a verse on a scrap of paper under a stone || dejando un verso en un trozo de papel bajo una piedra
refusing to pay for blessings that the old teaching gives freely || negándose a pagar bendiciones que la vieja enseñanza da gratis
singing the old hymns with new and plainer words || cantando los viejos himnos con letras nuevas y más llanas
using each other's houses in turn to avoid notice || usando por turnos las casas de los demás para pasar inadvertidos
sending friends to listen to the temple's sermons and report || enviando a amigos a escuchar los sermones del templo y a informar
sewing pages into the lining of a cloak || cosiendo páginas en el forro de una capa
keeping the teaching in memory, never on paper || guardando la enseñanza en la memoria y nunca en el papel
winning over the poor with soup and plain talk || ganándose a los pobres con sopa y charla sencilla
teaching the children a rhyme that carries the hidden message || enseñando a los niños una rima que lleva el mensaje oculto
giving a stranger bread and asking nothing in return || dando pan a un forastero sin pedir nada a cambio
making a promise of silence at every gathering || haciendo una promesa de silencio en cada reunión
using the nights of festival, when no one counts heads || aprovechando las noches de fiesta, cuando nadie cuenta cabezas
arguing the old points over cups of ale || discutiendo los viejos puntos con jarras de cerveza
honouring the dead in a plain ritual of its own || honrando a los muertos con un sencillo ritual propio
reading aloud to the blind and the old || leyendo en voz alta a los ciegos y a los ancianos
leaving every image standing and only ignoring it || dejando en pie todas las imágenes y limitándose a ignorarlas
trusting a handful of elders with the whole book || confiando todo el libro a un puñado de ancianos
gathering at dawn before the temple bell rings || reuniéndose al alba, antes de que suene la campana del templo
using a harmless harvest song as a call to meet || usando una inocente canción de cosecha como llamada a reunirse
standing by any member who is called before the priests || apoyando a cualquier miembro llamado ante los sacerdotes
keeping a list of the questions the priests dread || llevando una lista de las preguntas que temen los sacerdotes
sending a trusted voice to the next settlement along the road || enviando una voz de confianza al siguiente pueblo del camino
making converts through kindness and not argument || haciendo conversos con amabilidad y no con argumentos
adding a verse to the old teaching only when all agree || añadiendo un verso a la vieja enseñanza solo cuando todos están de acuerdo
laughing gently at the pomp of the great feasts || riéndose con suavidad de la pompa de las grandes fiestas
leaving every sermon unfinished so that listeners must come back || dejando inacabado cada sermón para que los oyentes vuelvan
teaching a trade to the sons of members who were turned away || enseñando un oficio a los hijos de los miembros a quienes se cerraron las puertas

[gamblers phrase]
a gambling ring || un círculo de apostadores

[gamblers names]
The Loaded Dice || Los Dados Cargados
The Last Throw || La Última Tirada
The Crooked Deck || La Baraja Torcida
The Table of the Third Candle || La Mesa de la Tercera Vela
The Lucky Penny Circle || El Círculo de la Moneda Afortunada
Snake Eyes || Los Ojos de Serpiente
The Whispering Table || La Mesa Susurrante
The Night Bettors || Los Apostadores de la Noche
Double or Nothing || Doble o Nada
The Ace in the Sleeve || El Naipe en la Manga
The Back Table Players || Los Jugadores de la Mesa del Fondo
The Pot Keepers || Los Guardianes del Bote
The Brothers of the Wager || Los Hermanos de la Apuesta
Fortune's Fools || Los Necios de la Fortuna
The Lady's Gamble || La Apuesta de la Dama
The Rolling Bones || Los Huesos Rodantes
The Gilded Dice Cup || El Cubilete Dorado
The Marked Cards || Las Cartas Marcadas
The Black Chip || La Ficha Negra
The Odds Setters || Los Fijadores de Cuotas
The Long Shots || Las Apuestas Arriesgadas
Fool's Luck || La Suerte del Necio
The Fifth Ace || El Quinto Naipe
The Hidden Hand || La Mano Oculta
The Midnight Pot || El Bote de Medianoche
The Tipsy Wheel || La Rueda Ebria
The Dice Shakers || Los Sacudidores de Dados
The Coin Flippers || Los Lanzadores de Moneda
The Raised Stakes || Las Apuestas Subidas
The House Always Wins || La Casa Siempre Gana
The Court of Lady Fortune || La Corte de la Dama Fortuna
The Silent Ante || La Puesta Callada
The Last Hand || La Última Mano
The Folded Hand || La Mano Retirada
The Bluffers || Los Faroleros
The Sharp Fingers || Los Dedos Ágiles
The Card Sharps' Table || La Mesa de los Tahúres
The Penny Pot || El Bote de Monedas
The Wandering Wager || La Apuesta Errante
The Seventh Draw || La Séptima Baza

[gamblers]
# money
money | clear the debts of the players who still pay the house a share || saldar las deudas de los jugadores que aún pagan una parte a la casa
money | grow the pot of the weekly game until it draws players from afar || engordar el bote de la partida semanal hasta que atraiga a jugadores de lejos
money | take a fair cut of every bet placed on the great horse race || quedarse con una parte justa de cada apuesta hecha en la gran carrera de caballos
money | win back what a careless noble lost at the table last winter || recuperar lo que un noble descuidado perdió en la mesa el invierno pasado
money | find a backer rich enough to cover the biggest wager of the year || encontrar a un mecenas lo bastante rico para cubrir la mayor apuesta del año
money | keep the coin of the table out of the hands of the tax collectors || mantener el dinero de la mesa lejos de las manos de los recaudadores
money | lend small stakes to the poor and never ask for them back too soon || prestar pequeñas apuestas a los pobres y no reclamarlas demasiado pronto
!money | milk a rich newcomer until the purse is empty and the debts are signed || ordeñar a un rico recién llegado hasta vaciarle la bolsa y firmar las deudas
!money | rig the next contest of wrestlers so that the odds pay out to the ring || amañar el próximo combate de luchadores para que las cuotas paguen al círculo
!money | squeeze a debtor who has gambled away the goods of an employer || estrujar a un deudor que ha jugado a los dados la mercancía de un patrón
# land
land | rent a quiet room above a stable where games can run all night || alquilar un cuarto tranquilo sobre una cuadra donde se juegue toda la noche
land | buy a plot beside the road where travellers stop to try their luck || comprar un solar junto al camino donde los viajeros paran a probar suerte
land | take a lease on the fairground for the days of the great festival || conseguir el arrendamiento del recinto de la feria en los días de la gran fiesta
land | hold on to the field where the cockfights and races are run || conservar el campo donde se celebran las peleas de gallos y las carreras
land | win the deed of a house that a ruined player staked and lost || ganar la escritura de una casa que un jugador arruinado apostó y perdió
# order
order | draw up the rules of the table so that every dispute has an answer || redactar las reglas de la mesa para que cada disputa tenga respuesta
order | put out any player caught with loaded dice or marked cards || expulsar a cualquier jugador que sea sorprendido con dados cargados o cartas marcadas
order | agree with the watch on which nights the games will be left alone || acordar con la guardia qué noches se dejará en paz a las partidas
order | name a trusted keeper who holds the stakes until the winner is clear || nombrar a un depositario de confianza que guarde las apuestas hasta que el ganador esté claro
order | set a limit on the stakes so that no family is ruined in a single night || fijar un límite a las apuestas para que ninguna familia se arruine en una noche
order | settle by lot the quarrel of two players who both claim the pot || zanjar por sorteo la riña de dos jugadores que reclaman el mismo bote
!order | break the nerve of a rival ring that set up a table too close || quebrar el ánimo de un círculo rival que puso una mesa demasiado cerca
# secrets
secrets | learn the tricks of the best cheat in the district before the others do || aprender los trucos del mejor tramposo de la comarca antes que los demás
secrets | keep the place of the next game from anyone but the trusted || mantener el lugar de la próxima partida lejos de todos salvo de los de confianza
!secrets | find out which player is selling the secrets of the table to the watch || averiguar qué jugador vende a la guardia los secretos de la mesa
!secrets | hide the losses of a respected official who has gambled away public coin || ocultar las pérdidas de un funcionario respetado que ha perdido a las cartas dinero público
!secrets | keep a ledger of the debts of the powerful, to be used when needed || llevar un libro con las deudas de los poderosos, para usarlo llegado el momento
secrets | uncover who has been spreading word of the ring to the preachers || descubrir quién ha ido hablando del círculo a los predicadores
# faith
faith | have a priest bless the dice before the greatest game of the year || conseguir que un sacerdote bendiga los dados antes de la mayor partida del año
faith | keep a small shrine of luck with a candle that never goes out || mantener un pequeño altar de la suerte con una vela que no se apague nunca
faith | give a tenth of every great win to the temple that keeps silent || dar la décima parte de cada gran premio al templo que guarda silencio
faith | answer a preacher who calls every wager a sin against the faith || responder a un predicador que llama pecado contra la fe a toda apuesta
faith | hold the old festival of luck, when all debts are forgiven for one day || celebrar la vieja fiesta de la suerte, en que por un día se perdonan todas las deudas
!faith | pay a priest to look away from the tables on the nights of the feast || pagar a un sacerdote para que no mire hacia las mesas en las noches de fiesta
# folk
folk | win the goodwill of the town by paying for a feast out of a great win || ganarse la simpatía del lugar pagando un banquete con un gran premio
folk | teach the young how to play fair and how to see a cheat coming || enseñar a los jóvenes a jugar limpio y a ver venir al tramposo
folk | keep a table where the old and the poor can play for pennies || mantener una mesa donde ancianos y pobres puedan jugar por unos centavos
folk | stage a contest of cards that brings travellers to the inn || organizar un torneo de cartas que traiga viajeros a la posada
folk | help the families of players who gambled away their rent || ayudar a las familias de los jugadores que perdieron al juego el alquiler
folk | find work for those who were left with nothing by the dice || dar trabajo a quienes los dados dejaron sin nada

[gamblers methods]
fixing the odds quietly before the crowd arrives || fijando las cuotas con discreción antes de que llegue la gente
seating a trusted watcher behind every rich player || sentando a un vigilante de confianza detrás de cada jugador rico
changing the place of the game every other night || cambiando de sitio la partida cada dos noches
paying a boy to whistle when the watch comes down the street || pagando a un chico para que silbe cuando la guardia baje por la calle
lending coin at the table and writing the debt on the wall || prestando dinero en la mesa y apuntando la deuda en la pared
cutting the deck twice whenever a stranger sits down || cortando la baraja dos veces cuando se sienta un forastero
playing the first hand free to draw in the curious || regalando la primera mano para atraer a los curiosos
passing a signal with a cough to the player who is winning || avisando con una tos al jugador que va ganando
keeping the stakes in a locked box under the keeper's chair || guardando las apuestas en un cofre cerrado bajo la silla del depositario
sending the losers home with a drink and a kind word || mandando a los perdedores a casa con un trago y una palabra amable
asking every newcomer to be sponsored by a regular || pidiendo a cada recién llegado que lo avale uno de los habituales
spreading the tale of a miraculous win to bring in the hopeful || difundiendo la historia de una victoria milagrosa para atraer a los esperanzados
hiding the tables behind a card game that looks innocent || escondiendo las mesas tras una partida de cartas de aspecto inocente
settling every quarrel by a roll of the dice || resolviendo cada pelea con una tirada de dados
buying drinks for the guards who might look in || invitando a copas a los guardias que podrían asomarse
whispering the secret word at the door || susurrando la contraseña en la puerta
trading debts among the members so that none is ever forgotten || intercambiando deudas entre los socios para que ninguna se olvide
marking the rich players' favourite cards with a thumbnail || marcando con la uña las cartas favoritas de los jugadores ricos
holding a game on every feast day when the town is merry || montando una partida cada día de fiesta, cuando el pueblo está alegre
throwing out any player who bets more than the purse can bear || echando a quien apueste más de lo que soporta la bolsa
keeping two sets of dice, one honest and one not || guardando dos juegos de dados, uno honrado y otro no
sharing out the pot at dawn in front of every witness || repartiendo el bote al amanecer ante todos los testigos
offering credit to the desperate on the worst terms || ofreciendo crédito a los desesperados en las peores condiciones
sending a rich player home with a little less each night || mandando a casa a un jugador rico con un poco menos cada noche
borrowing a respected name to give the games a good face || tomando prestado un nombre respetado para dar buena cara a las partidas
betting on anything that moves: horses, birds, even the weather || apostando por todo lo que se mueve: caballos, aves, incluso el tiempo
rewarding the member who brings in the richest new player || premiando al socio que trae al jugador nuevo más rico
refusing to play with anyone who has been caught cheating twice || negándose a jugar con quien ha sido sorprendido haciendo trampa dos veces
swapping the deck when the stakes get high || cambiando la baraja cuando suben las apuestas
using the festival crowds as cover for the biggest games || aprovechando las multitudes de la fiesta como tapadera de las mayores partidas
making every loser promise silence over a cup of wine || haciendo prometer silencio a cada perdedor ante una copa de vino
counting the pot aloud so that nobody can accuse the keeper || contando el bote en voz alta para que nadie acuse al depositario
teaching a clever child to read the faces of the players || enseñando a un niño listo a leer las caras de los jugadores
carrying the dice sewn into a sleeve || llevando los dados cosidos en una manga
taking bets on the quarrels of the neighbours || tomando apuestas sobre las peleas de los vecinos
dropping a hint about a loser's debt in the right ear || soltando una indirecta sobre la deuda de un perdedor en el oído oportuno
moving the pot to a new hiding place after every game || llevando el bote a un escondite nuevo después de cada partida
keeping count of every coin lost to the table in a coded book || anotando cada moneda perdida en la mesa en un libro cifrado
calling off the game the moment a stranger asks too many questions || suspendiendo la partida en cuanto un forastero hace demasiadas preguntas
inviting the bored sons of rich families to try their luck || invitando a los hijos aburridos de familias ricas a probar suerte

[moneylenders phrase]
a house of moneylenders || una casa de prestamistas

[moneylenders names]
The House of the Open Purse || La Casa de la Bolsa Abierta
The Counting Table || La Mesa de Cuentas
The Brass Scales || Las Balanzas de Latón
The Pledge Keepers || Los Guardianes de la Prenda
The Heavy Purse || La Bolsa Pesada
The Sealed Ledger || El Libro Sellado
The Interest Brothers || Los Hermanos del Interés
The Lenders of the Long Table || Los Prestamistas de la Mesa Larga
The Coin and Candle || La Moneda y la Vela
The Open Account || La Cuenta Abierta
The Iron Strongbox || El Arca de Hierro
The Due Day || El Día del Vencimiento
The Silver Thread || El Hilo de Plata
The Bond and Seal || El Pagaré y el Sello
The Weighers of Silver || Los Pesadores de Plata
The Careful Hand || La Mano Cuidadosa
The Patient Creditors || Los Acreedores Pacientes
The Kind Terms || Las Buenas Condiciones
The House of Many Keys || La Casa de las Muchas Llaves
The Small Print || La Letra Pequeña
The Third Pledge || La Tercera Prenda
The Debt Book || El Libro de Deudas
The Brothers of the Coin || Los Hermanos de la Moneda
The Fair Rate || La Tasa Justa
The Counting House || La Casa de Cuentas
The Weight of Gold || El Peso del Oro
The Locked Drawer || El Cajón Cerrado
The Tallymen || Los Contadores de Tablillas
The Quiet Banker || El Banquero Callado
The Lenders' Round || La Ronda de los Prestamistas
The Ink-Stained Fingers || Los Dedos Manchados de Tinta
The Pawn and Pledge || La Prenda y el Empeño
The Open Door at Dusk || La Puerta Abierta al Anochecer
The House of Second Chances || La Casa de las Segundas Oportunidades
The Cautious Purse || La Bolsa Prudente
The Coin Changers || Los Cambistas
The Surety || La Fianza
The Long Memory || La Larga Memoria
The Compound Brothers || Los Hermanos del Interés Compuesto
The Gilt Ledger || El Libro Dorado
The Seal of the House || El Sello de la Casa
The Lenders of Last Resort || Los Prestamistas del Último Recurso

[moneylenders]
# money
money | recover a long debt from a merchant who keeps promising next season || cobrar una vieja deuda a un mercader que siempre promete pagar la próxima temporada
money | raise the rate on loans to the farmers after a poor harvest || subir el interés de los préstamos a los campesinos tras una mala cosecha
money | lend to a great house in return for a slice of its rents || prestar a una casa grande a cambio de una parte de sus rentas
money | buy up the small debts of a district and collect them as one || comprar las pequeñas deudas de un barrio y cobrarlas en bloque
money | keep a store of coin large enough to lend whenever a fair ends || mantener una reserva de monedas suficiente para prestar al acabar cada feria
money | win the trust of the merchants who must borrow before every voyage || ganarse la confianza de los mercaderes que deben pedir prestado antes de cada viaje
money | outlast a rival lender by offering loans at a loss for one season || aguantar más que un prestamista rival ofreciendo préstamos con pérdida una temporada
money | turn the pledges of the poor into a profitable sale at the fair || convertir las prendas de los pobres en una venta rentable en la feria
!money | squeeze a failing workshop until it must sell its tools || estrangular a un taller en apuros hasta que tenga que vender sus herramientas
!money | lend to both sides of a dispute and profit whoever wins || prestar a los dos bandos de una disputa y sacar provecho gane quien gane
# land
land | take the lands of a debtor who can no longer pay || quedarse con las tierras de un deudor que ya no puede pagar
land | hold the mortgage of a large farm until its owner comes to terms || retener la hipoteca de una finca grande hasta que su dueño ceda
land | buy the empty plots of a family that has lost its fortune || comprar los solares vacíos de una familia que ha perdido su fortuna
land | gain the lease of a workshop by lending the price of its repair || lograr el arriendo de un taller prestando el coste de su arreglo
land | own the street where its debtors live, one house at a time || ser dueña de la calle donde viven sus deudores, casa por casa
land | exchange a forgiven debt for a strip of good land by the road || cambiar una deuda perdonada por una franja de buena tierra junto al camino
# order
order | write a code of lending that every honest house will follow || escribir un código de préstamos que cumplan todas las casas honradas
order | persuade the council to enforce contracts and punish defaulters || convencer al consejo de que haga cumplir los contratos y castigue a los morosos
order | name a neutral judge to settle disputes between lender and borrower || nombrar a un juez neutral que resuelva las disputas entre prestamista y deudor
order | stop outsiders from lending at a rate that undercuts the old houses || impedir que los de fuera presten a un interés que arruine a las casas antiguas
order | have every loan witnessed, written and sealed before the coin moves || lograr que cada préstamo se firme, se selle y tenga testigos antes de entregar el dinero
order | set an honest limit on interest that all members swear to keep || fijar un límite honrado al interés que todos los socios juren respetar
!order | have a troublesome debtor locked up until the debt is paid || hacer que encierren a un moroso incómodo hasta que pague la deuda
# secrets
secrets | find out how deep the debts of the lord really run || averiguar cuán hondas son realmente las deudas del señor
secrets | learn which merchant is near ruin before the news reaches the fair || saber qué mercader está al borde de la ruina antes de que la noticia llegue a la feria
secrets | keep the true size of the house's fortune hidden from its neighbours || ocultar a los vecinos el verdadero tamaño de la fortuna de la casa
!secrets | read the private letters of a debtor who has been avoiding payment || leer las cartas privadas de un deudor que evita pagar
!secrets | buy a clerk who can copy the ledgers of a rival house || sobornar a un escribiente que pueda copiar los libros de una casa rival
!secrets | forge a note of debt that turns a rival's friend into a debtor || falsificar un pagaré que convierta al amigo de un rival en deudor
secrets | hide the names of the great who borrow in a book no one may see || esconder los nombres de los grandes que piden prestado en un libro que nadie vea
# faith
faith | win the favour of the temple by lending to it at no interest || ganarse el favor del templo prestándole sin interés
faith | answer the preachers who call lending a sin against the faith || contestar a los predicadores que llaman pecado contra la fe al préstamo
faith | pay for a new altar and have the temple bless the ledgers || pagar un altar nuevo y conseguir que el templo bendiga los libros
faith | forgive all debts of the poor on the greatest feast of the year || perdonar todas las deudas de los pobres en la mayor fiesta del año
faith | persuade a dying member to leave a gift to the temple, and a share to the house || persuadir a un socio moribundo de que deje un legado al templo, y una parte a la casa
faith | swear every new member on a holy book to deal honestly || hacer jurar a cada nuevo socio sobre un libro sagrado que tratará con honradez
# folk
folk | offer small loans to the poor so that they need not turn to worse lenders || ofrecer pequeños préstamos a los pobres para que no acudan a prestamistas peores
folk | win the town's liking with a loan at the harvest feast || ganarse el cariño del pueblo con un préstamo en la fiesta de la cosecha
folk | take apprentices from families that owe the house a favour || tomar aprendices de familias que deben un favor a la casa
folk | settle a family's debts quietly so that its good name stays whole || saldar en silencio las deudas de una familia para que conserve su buen nombre
folk | help young couples to buy a house with a loan on gentle terms || ayudar a las parejas jóvenes a comprar una casa con un préstamo en condiciones suaves
folk | teach the townsfolk to keep accounts so they are not cheated by others || enseñar a la gente a llevar cuentas para que otros no la engañen

[moneylenders methods]
weighing every coin twice before counting it || pesando cada moneda dos veces antes de contarla
keeping a ledger in a hand that only the clerks can read || llevando un libro con una letra que solo los escribientes saben leer
lending in the morning and calling in the loan by the evening of the year || prestando por la mañana y reclamando el préstamo al caer la tarde del año
taking a pledge that is worth more than the loan || aceptando una prenda que vale más que el préstamo
visiting a debtor politely on the day a payment is due || visitando con cortesía a un deudor el día que vence un pago
offering a friendly first loan and a harder second one || ofreciendo un primer préstamo amable y un segundo más duro
keeping the pledges of the poor in a locked room || guardando las prendas de los pobres en una habitación cerrada
lending only to those who have a guarantor || prestando solo a quienes tienen un avalista
sending a clerk to count a debtor's stock before every loan || enviando a un escribiente a contar las existencias de un deudor antes de cada préstamo
sharing the risk of a large loan between several houses || repartiendo el riesgo de un gran préstamo entre varias casas
lending to the lord when the taxes are late || prestando al señor cuando se retrasan los impuestos
writing loans in two copies, one of which is hidden || redactando los préstamos por duplicado y escondiendo una copia
reminding a debtor of the house's long memory || recordando a un deudor la larga memoria de la casa
accepting goods in place of coin, at a price of its own choosing || aceptando mercancías en lugar de monedas, a un precio fijado por la casa
forgiving a small debt to bind a large one more tightly || perdonando una deuda pequeña para atar mejor una grande
sitting at a long table in the open so that all may see it deal fairly || sentándose a una mesa larga a la vista de todos para mostrar su trato justo
bringing a witness to every signing of a debt || llevando un testigo a cada firma de una deuda
lending money for harvest seed and taking part of the crop || prestando dinero para la semilla y quedándose con parte de la cosecha
spreading word of a rival's unpaid loans || difundiendo la noticia de los préstamos impagados de un rival
trading debts with other houses to gather them under one hand || intercambiando deudas con otras casas para reunirlas bajo una sola mano
auctioning the goods of a defaulter on the busiest feast day || subastando los bienes de un moroso el día de fiesta con más gente
sending a polite letter that is harder to refuse than a threat || enviando una carta cortés más difícil de rechazar que una amenaza
using the temple as a safe place for its savings || usando el templo como lugar seguro para sus ahorros
hiring a former soldier as a quiet reminder of the due date || contratando a un antiguo soldado como recordatorio discreto del vencimiento
changing coin from far lands at a profit || cambiando moneda de tierras lejanas con beneficio
telling the great that their debts are a private matter || diciendo a los grandes que sus deudas son un asunto privado
keeping a list of who pays late and who pays early || llevando una lista de quién paga tarde y quién paga pronto
giving a small gift on the day a loan is signed || haciendo un pequeño regalo el día en que se firma un préstamo
refusing to lend to anyone who has cheated a member of the house || negándose a prestar a quien haya engañado a algún miembro de la casa
paying the town crier to announce honest dealings || pagando al pregonero para que anuncie sus tratos honrados
sending an agent to every fair with a purse and a list || mandando a un agente a cada feria con una bolsa y una lista
telling stories of the ruin of those who borrowed elsewhere || contando historias de la ruina de quienes pidieron prestado en otra parte
turning down a loan so politely that the borrower thanks it || rechazando un préstamo con tanta cortesía que el solicitante da las gracias
holding the notes of a debtor's debtors as well || reteniendo también los pagarés de los deudores de su deudor
sharing a meal with the family of a debtor before the visit to collect || compartiendo una comida con la familia de un deudor antes de ir a cobrar
keeping the loan rates written on a slate that changes weekly || escribiendo los tipos de interés en una pizarra que cambia cada semana
lending on the word of a respected neighbour || prestando con la palabra de un vecino respetado
asking an old debtor to vouch for a new one || pidiendo a un viejo deudor que responda por uno nuevo
sending a gift basket to a debtor in hard times || enviando una cesta de regalo a un deudor en tiempos difíciles
counting the coin of a loan aloud in front of the borrower || contando en voz alta, ante el deudor, las monedas del préstamo
writing off a hopeless debt in return for lasting loyalty || dando por perdida una deuda sin remedio a cambio de lealtad duradera

[spies phrase]
a ring of foreign spies || una red de espías extranjeros

[spies names]
The Distant Ear || El Oído Lejano
The Listening Wall of Another Court || La Pared que Escucha de Otra Corte
The Letter Carriers || Los Portadores de Cartas
The Quiet Correspondents || Los Corresponsales Callados
The Far Court's Eyes || Los Ojos de la Corte Lejana
The Neighbour's Hand || La Mano del Vecino
The Plain Travellers || Los Viajeros Corrientes
The Dust on the Road || El Polvo del Camino
The Second Ledger || El Segundo Libro
The Nameless Clerks || Los Escribientes sin Nombre
The Faithful Visitors || Los Visitantes Fieles
The Careful Guests || Los Huéspedes Cuidadosos
The Reporters of the Border || Los Informantes de la Frontera
The Ink and the Seal || La Tinta y el Sello
The Friends Abroad || Los Amigos del Exterior
The Pigeon Post || El Correo de las Palomas
The Humble Merchants || Los Humildes Mercaderes
The Weight of a Whisper || El Peso de un Susurro
The Hidden Quill || La Pluma Escondida
The Patient Watchers || Los Vigilantes Pacientes
The Open Ears || Los Oídos Abiertos
The Third Candle in the Window || La Tercera Vela de la Ventana
The Cousins from Afar || Los Primos de Lejos
The Quiet Pilgrims || Los Peregrinos Silenciosos
The Servants of the Distant Crown || Los Siervos de la Corona Lejana
The Message in the Bread || El Mensaje en el Pan
The Honest Peddlers || Los Buhoneros Honrados
The Seal of Another Land || El Sello de Otra Tierra
The Dead Drop Society || La Sociedad del Buzón Muerto
The Far Whisperers || Los Susurradores Lejanos
The Borrowed Tongue || La Lengua Prestada
The Shadow Correspondents || Los Corresponsales de la Sombra
The Wayside Informants || Los Informantes del Camino
The Chalk Mark || La Marca de Tiza
The Watchful Neighbours || Los Vecinos Atentos
The Night Scribes || Los Escribas de la Noche
The Silent Subjects of Elsewhere || Los Súbditos Silenciosos de Otra Parte
The Paper Trail || El Rastro de Papel
The Eyes at the Table || Los Ojos en la Mesa
The Border Friends || Los Amigos de la Frontera
The Counters of Soldiers || Los Contadores de Soldados

[spies]
# secrets
secrets | learn how many soldiers the lord can really muster || saber cuántos soldados puede reunir de verdad el señor
secrets | count the stores of grain before the winter siege season || contar las reservas de grano antes de la temporada de asedio del invierno
secrets | send the true size of the settlement's wealth to the distant court || enviar a la corte lejana el verdadero tamaño de la riqueza del lugar
secrets | keep the identity of every member hidden even from the others || mantener oculta la identidad de cada miembro incluso a los demás
secrets | copy the lord's letters to the other courts before they leave || copiar las cartas del señor a otras cortes antes de que salgan
secrets | learn what the temple thinks of the distant court || saber qué opina el templo de la corte lejana
secrets | find the weak points of the settlement and note them down || hallar los puntos débiles del lugar y anotarlos
!secrets | bribe a clerk of the council to bring the minutes of every secret session || sobornar a un escribiente del consejo para que traiga las actas de cada sesión secreta
!secrets | find out who among the leading citizens could be turned into an informer || descubrir cuál de los vecinos principales podría convertirse en confidente
!secrets | trap a courier and read the letters before they are delivered || interceptar a un correo y leer las cartas antes de entregarlas
!secrets | find a defector and get the person safely over the border || encontrar a un tránsfuga y llevarlo sano y salvo al otro lado de la frontera
# order
order | keep the roads open for the messengers of the distant court || mantener abiertos los caminos para los mensajeros de la corte lejana
order | set up a safe house where agents can rest between journeys || montar una casa segura donde los agentes descansen entre viajes
order | train new agents to keep a plain face and a good memory || adiestrar a nuevos agentes para mantener un gesto neutro y una buena memoria
order | agree on signals to warn of a search by the watch || acordar señales para avisar de un registro de la guardia
order | change the code every season so that no old letter can be read || cambiar el código cada temporada para que no pueda leerse ninguna carta vieja
order | keep each cell of the ring apart so one capture cannot ruin all || mantener cada célula de la red separada para que una captura no lo arruine todo
!order | silence a member who has been talking too much in the taverns || acallar a un miembro que habla demasiado en las tabernas
!order | unmask a double agent before the next meeting of the ring || desenmascarar a un agente doble antes de la próxima reunión de la red
# money
money | pay for the information of clerks and servants with small coin || pagar con moneda menuda la información de escribientes y criados
money | disguise the wages of the ring as the profits of an honest trade || disfrazar la paga de la red como las ganancias de un comercio honrado
money | keep a merchant house as a cover that pays for itself || mantener una casa mercantil como tapadera que se pague a sí misma
money | learn the price of grain and salt in every town on the road || conocer el precio del grano y la sal en cada pueblo del camino
money | buy a share in a business that sends goods to the border || comprar una parte de un negocio que envíe mercancías a la frontera
!money | smuggle gold to a local supporter without any record || hacer llegar oro a un simpatizante local sin dejar rastro
!money | ruin a local trader who refuses to sell information || arruinar a un comerciante local que se niega a vender información
# folk
folk | make friends among the servants of every great house || hacer amistades entre los criados de cada casa grande
folk | listen at the festival where tongues loosen with wine || escuchar en la fiesta donde el vino suelta las lenguas
folk | win the trust of the townsfolk by being kind and unremarkable || ganarse la confianza del pueblo siendo amable y corriente
folk | hear what the common people say about the lord || oír lo que dice la gente común sobre el señor
folk | learn which families have kin on the other side of the border || averiguar qué familias tienen parientes al otro lado de la frontera
folk | pass for a friendly pedlar who knows everyone's business || hacerse pasar por un amable buhonero que conoce los asuntos de todos
!folk | stir a local grievance until it troubles the lord's rule || avivar un agravio local hasta que moleste al gobierno del señor
!folk | spread a doubt about the lord's honour in every tavern || difundir una duda sobre el honor del señor en cada taberna
# land
land | map the roads, fords and passes that an army would use || trazar los caminos, vados y pasos que usaría un ejército
land | learn which fields could feed a force that marched through || averiguar qué campos podrían alimentar a una fuerza que pasara
land | note the places where a small band could cross the border unseen || anotar los lugares por donde una partida pequeña podría cruzar la frontera sin ser vista
land | rent a farmhouse on the road for the use of the ring || alquilar una granja junto al camino para uso de la red
land | learn the state of the lord's fortifications and their repair || conocer el estado de las fortificaciones del señor y su reparación
# faith
faith | use the pilgrims' roads to move letters without suspicion || usar los caminos de los peregrinos para mover cartas sin sospecha
faith | learn which priests quarrel with the lord and why || saber qué sacerdotes riñen con el señor y por qué
faith | hide a message in the offerings of a temple that asks no questions || esconder un mensaje en las ofrendas de un templo que no hace preguntas
faith | keep the feast days of the homeland in secret || guardar en secreto las fiestas de la patria
!faith | turn a discontented priest into a source of information || convertir a un sacerdote descontento en una fuente de información

[spies methods]
writing letters in a hand that looks like a shopping list || escribiendo cartas con una letra que parece una lista de la compra
hiding a message in the hollow of a walking stick || ocultando un mensaje en el hueco de un bastón
carrying news in the lining of a pedlar's coat || llevando noticias en el forro del abrigo de un buhonero
leaving a chalk mark on a wall to say that a message waits || dejando una marca de tiza en una pared para indicar que hay un mensaje esperando
meeting in a different inn each time || reuniéndose cada vez en una posada distinta
using a children's rhyme as a password || usando una canción infantil como contraseña
passing letters through a cousin who owns a cart || pasando las cartas a través de un primo que tiene una carreta
reading the faces of the great at every public feast || leyendo los rostros de los grandes en cada fiesta pública
keeping ink made from berries that fades in a week || preparando una tinta de bayas que se borra en una semana
turning a servant's grudge into a source of news || convirtiendo el rencor de un criado en una fuente de noticias
counting the wagons that pass the road each day || contando los carros que pasan por el camino cada día
letting a rumour travel and seeing who repeats it || soltando un rumor y viendo quién lo repite
sewing coded notes into the hems of cloaks || cosiendo notas cifradas en los dobladillos de las capas
giving each agent only the part of the plan they need || dando a cada agente solo la parte del plan que necesita
hiring a scribe who cannot read the language of the letters || contratando a un escriba que no sabe leer el idioma de las cartas
learning the habits of the watch to pass between its rounds || aprendiendo las costumbres de la guardia para pasar entre sus rondas
wearing a plain ribbon in a pattern that only friends know || llevando una cinta sencilla con un dibujo que solo conocen los amigos
paying a guard to forget a face || pagando a un guardia para que olvide una cara
reporting only what has been seen twice || informando solo de lo que se ha visto dos veces
placing a cheerful widow at the heart of the gossip of the town || poniendo a una viuda alegre en el centro de los chismes del pueblo
relaying news by lamp from one house to the next at night || transmitiendo noticias con lámparas de una casa a otra por la noche
posing as an honest buyer of grain and wool || haciéndose pasar por un comprador honrado de grano y lana
making a careful friend of the lord's steward || trabando una amistad cuidadosa con el mayordomo del señor
keeping a false trade ledger to show any inquisitive visitor || llevando un libro de comercio falso para enseñarlo a cualquier visitante curioso
sending false news to the neighbour to mislead its own agents || enviando noticias falsas al vecino para engañar a sus propios agentes
dressing as pilgrims to cross the border unquestioned || vistiéndose de peregrinos para cruzar la frontera sin preguntas
asking only small questions that nobody remembers || haciendo solo preguntas pequeñas que nadie recuerda
retiring from the ring any agent who is noticed twice || retirando de la red a cualquier agente al que noten dos veces
memorising the letters and burning the pages || memorizando las cartas y quemando las páginas
leaving a coin in a certain hollow tree as a signal || dejando una moneda en un tronco hueco como señal
using a bird as a carrier of short notes || usando un ave para llevar notas cortas
flattering a gossiping official until the tongue loosens || halagando a un funcionario chismoso hasta que suelta la lengua
changing lodgings every two months and never leaving a trace || cambiando de alojamiento cada dos meses sin dejar rastro
sharing a meal with the soldiers and counting the helmets || comiendo con los soldados y contando los yelmos
teaching an apprentice to tell the truth in a way that deceives || enseñando a un aprendiz a decir la verdad de una forma que engaña
keeping a second set of keys to the offices of clerks || guardando un segundo juego de llaves de las oficinas de los escribientes
passing messages in the offerings of a temple || pasando mensajes en las ofrendas de un templo
telling the distant court what it wishes to hear, and the truth only when asked || diciendo a la corte lejana lo que quiere oír y la verdad solo si pregunta
using a quarrel in public to cover a private meeting || usando una pelea pública para tapar una reunión privada
staying plain, polite and well forgotten || manteniéndose sencillo, cortés y bien olvidado

[forbidden phrase]
a circle of forbidden lore || un círculo de saber prohibido

[forbidden names]
The Sealed Shelf || El Estante Sellado
The Candle Under the Cloth || La Vela bajo el Paño
The Ninth Page || La Novena Página
The Unread Volumes || Los Volúmenes sin Leer
The Whispered Index || El Índice Susurrado
The Keepers of the Locked Chest || Los Guardianes del Cofre Cerrado
The Circle of the Closed Book || El Círculo del Libro Cerrado
The Margin Notes || Las Notas del Margen
The Black Ribbon || El Lazo Negro
The Last Chapter || El Último Capítulo
The Burned Preface || El Prólogo Quemado
The Cellar Readers || Los Lectores de Sótano
The Scribes of the Sealed Room || Los Escribas de la Sala Sellada
The Unspoken Tongue || La Lengua No Dicha
The Third Reading || La Tercera Lectura
The Forgotten Alphabet || El Alfabeto Olvidado
The Cold Lamp || La Lámpara Fría
The Wax and the Warning || La Cera y el Aviso
The Heirs of the Lost Library || Los Herederos de la Biblioteca Perdida
The Pale Ink || La Tinta Pálida
The Door With No Handle || La Puerta sin Picaporte
The Fellowship of the Torn Leaf || La Hermandad de la Hoja Rota
The Secret Annotators || Los Anotadores Secretos
The Hush of Pages || El Silencio de las Páginas
The Dust-Covered Few || Los Pocos Cubiertos de Polvo
The Hidden Reading Room || La Sala de Lectura Escondida
The Uneasy Scholars || Los Estudiosos Inquietos
The Careful Curious || Los Curiosos Cuidadosos
The Ash and the Archive || La Ceniza y el Archivo
The Margin and the Flame || El Margen y la Llama
The Watchers of the Unlit Shelf || Los Vigilantes del Estante a Oscuras
The Silent Copyists || Los Copistas Silenciosos
The Hollow Binding || La Encuadernación Hueca
The Quiet Curators || Los Conservadores Callados
The Whispering Leaf || La Hoja que Susurra
The Table Beneath the Stairs || La Mesa bajo la Escalera
The Last Key || La Última Llave
The Seekers of the Broken Seal || Los Buscadores del Sello Roto
The Star-Gazing Few || Los Pocos que Miran las Estrellas
The Brothers of the Strange Sum || Los Hermanos de la Suma Extraña
The Low Candle Society || La Sociedad de la Vela Baja

[forbidden]
# secrets
secrets | keep a forbidden book out of the hands of those who would burn it || mantener un libro prohibido lejos de quienes lo quemarían
secrets | copy a banned text in secret before it is lost for good || copiar en secreto un texto prohibido antes de que se pierda para siempre
secrets | learn what the sealed archive truly contains || saber qué contiene realmente el archivo sellado
secrets | work out a code that hides the titles of the books from visitors || idear un código que oculte los títulos de los libros a los visitantes
secrets | find the missing pages of an old and dangerous volume || hallar las páginas que faltan de un viejo y peligroso volumen
secrets | decide which members may read the most dangerous works || decidir qué socios pueden leer las obras más peligrosas
!secrets | hide a death that came of an experiment gone wrong || ocultar una muerte causada por un experimento que salió mal
!secrets | steal a book from the temple's locked room before it is destroyed || robar un libro de la sala cerrada del templo antes de que lo destruyan
!secrets | silence a scribe who has seen the sealed archive and means to talk || acallar a un escriba que ha visto el archivo sellado y piensa hablar
!secrets | burn a rival's copy of a rare book so that the circle holds the only one || quemar la copia de un rival de un libro raro para que el círculo tenga la única
!order | blackmail a book warden with proof that the temple's own shelves hold banned works || chantajear a un vigilante de libros con la prueba de que los estantes del propio templo guardan obras prohibidas
# faith
faith | learn what the old teaching meant before it was rewritten || averiguar qué decía la antigua enseñanza antes de ser reescrita
faith | understand a ritual that nobody now knows how to finish || comprender un ritual que ya nadie sabe cómo terminar
faith | protect the temple from a truth that might shake the faithful || proteger al templo de una verdad que podría sacudir a los fieles
faith | study the forbidden prayers without being drawn into them || estudiar las plegarias prohibidas sin dejarse arrastrar por ellas
faith | win a priest to the cause so that the circle has a protector || ganar a un sacerdote para la causa y que el círculo tenga protector
faith | stop the circle's work from becoming a cult || evitar que la obra del círculo se convierta en un culto
# order
order | keep the circle's membership small, old and careful || mantener el círculo pequeño, antiguo y prudente
order | set rules so that no dangerous experiment is made without a witness || fijar normas para que nadie haga un experimento peligroso sin un testigo
order | draw up an oath of silence that every new member signs || redactar un juramento de silencio que firme cada nuevo miembro
order | settle the quarrel between those who would publish and those who would hide || zanjar la disputa entre quienes querrían publicar y quienes prefieren ocultar
order | name a keeper who will hold the key to the sealed room || nombrar a un guardián que custodie la llave de la sala sellada
order | write a list of works that must never leave the shelf || escribir una lista de obras que nunca deben salir del estante
!order | frighten a rival circle away from a book that the first circle found || ahuyentar a un círculo rival de un libro que halló el primero
# money
money | pay for rare books from a travelling dealer who asks no questions || pagar libros raros a un librero ambulante que no hace preguntas
money | find a patron who will fund the study and keep the name out of it || encontrar a un mecenas que financie el estudio y deje fuera su nombre
money | sell a harmless copy of a banned book to cover the costs || vender una copia inofensiva de un libro prohibido para cubrir los gastos
money | pay a binder to repair a crumbling and dangerous volume || pagar a un encuadernador para reparar un volumen frágil y peligroso
money | buy at auction the library of a dead scholar before the heirs sell it || comprar en subasta la biblioteca de un sabio difunto antes de que los herederos la vendan
money | save enough to keep the circle alive through a lean winter || ahorrar lo suficiente para mantener vivo el círculo en un invierno flaco
# land
land | rent a quiet house with a deep cellar for the experiments || alquilar una casa tranquila con un sótano profundo para los experimentos
land | find a hidden place outside the settlement where the books can be stored || encontrar un lugar oculto a las afueras donde guardar los libros
land | dig for the ruin where an old text says something was left || excavar en busca de la ruina donde un viejo texto dice que se dejó algo
land | map the odd places where the old writings say the air is strange || cartografiar los lugares extraños donde los viejos escritos dicen que el aire es raro
land | win the use of an abandoned chapel for the circle's meetings || conseguir el uso de una capilla abandonada para las reuniones del círculo
folk | answer the questions of a young reader before someone else does || responder a las preguntas de un joven lector antes de que lo haga otro
# folk
folk | teach a few gifted young people the old language with care || enseñar con cuidado la lengua antigua a unos pocos jóvenes dotados
folk | calm the neighbours who fear that the circle brings bad luck || calmar a los vecinos que temen que el círculo traiga mala suerte
folk | cure the sick of the town with a remedy found in a forbidden text || curar a los enfermos del pueblo con un remedio hallado en un texto prohibido
folk | explain an odd event to the townsfolk without naming the true cause || explicar a la gente un suceso raro sin nombrar la verdadera causa
folk | find the child who dreams of the things in the old books || encontrar al niño que sueña con lo que dicen los libros antiguos
folk | protect those who have already read too much from the fear of others || proteger a quienes ya han leído demasiado del miedo de los demás

[forbidden methods]
reading by the light of a single low candle || leyendo a la luz de una sola vela baja
keeping the forbidden books in the bindings of harmless ones || guardando los libros prohibidos en las encuadernaciones de otros inofensivos
copying one page a night so that no one sees the whole || copiando una página cada noche para que nadie vea el conjunto
meeting after the last bell in a room without windows || reuniéndose tras la última campana en una habitación sin ventanas
whispering the title of a book rather than writing it down || susurrando el título de un libro en lugar de escribirlo
passing a coded note through a scholar's bookshelf || pasando una nota cifrada por la estantería de un estudioso
sealing the room with wax every time it is left || sellando la sala con cera cada vez que se abandona
hiding a key in the bindings of an ordinary prayer book || escondiendo una llave en la encuadernación de un devocionario corriente
reading aloud only the passages that seem safe || leyendo en voz alta solo los pasajes que parecen seguros
refusing to study the most dangerous text without a companion || negándose a estudiar el texto más peligroso sin compañía
testing each strange claim twice before believing it || comprobando dos veces cada afirmación extraña antes de creerla
turning down a gift from a stranger who asks about the circle || rechazando un regalo de un forastero que pregunta por el círculo
trading a copied page for a rare tale from a traveller || cambiando una página copiada por un relato raro de un viajero
inking the margins with notes only members can follow || llenando los márgenes de notas que solo los miembros pueden seguir
sending a young member to listen at the sermons of the priests || mandando a un joven miembro a escuchar los sermones de los sacerdotes
learning dead languages one word at a time || aprendiendo lenguas muertas palabra a palabra
burning the notes of any experiment that goes wrong || quemando los apuntes de cualquier experimento que sale mal
sharing a meal of bread and wine before reading something grave || compartiendo una comida de pan y vino antes de leer algo grave
speaking of the work as a hobby of astronomy and old tales || hablando de la labor como una afición a las estrellas y los cuentos antiguos
keeping a lamp at the window as a sign that the meeting is on || manteniendo una lámpara en la ventana como señal de que hay reunión
trading in old paper and parchment as a respectable cover || comerciando con papel y pergamino viejos como tapadera respetable
checking each newcomer for a steady mind before the first reading || examinando a cada novato para ver si tiene la mente firme antes de la primera lectura
swearing never to carry a book out of the sealed room || jurando no sacar nunca un libro de la sala sellada
pressing a dried flower in every volume that has been read || prensando una flor seca en cada volumen leído
learning the habits of the temple's book warden and avoiding them || aprendiendo las costumbres del vigilante de libros del templo y evitándolas
giving false names for the books in every inventory || dando nombres falsos a los libros en cada inventario
asking the oldest member to speak first at each meeting || pidiendo al miembro más anciano que hable primero en cada reunión
keeping a record of those who stopped coming and why || llevando un registro de quienes dejaron de acudir y de por qué
searching the old chests of dead scholars for loose leaves || rebuscando en los viejos arcones de sabios difuntos hojas sueltas
smoothing over the doubts of anxious neighbours with small favours || calmando las dudas de los vecinos inquietos con pequeños favores
walking home by a different road after every gathering || volviendo a casa por un camino distinto después de cada reunión
noting down only what can be burned in an instant || anotando solo lo que pueda quemarse en un instante
reading the stars in the hour before dawn for an omen || leyendo las estrellas en la hora previa al alba en busca de un presagio
drawing diagrams in ash that vanish with the morning || dibujando esquemas en ceniza que se borran con la mañana
cataloguing the books by their smell and weight, not their titles || catalogando los libros por su olor y peso, no por sus títulos
giving a book a new cover after every reading || poniendo una cubierta nueva a un libro tras cada lectura
sharing with outsiders only what the temple already knows || compartiendo con extraños solo lo que el templo ya sabe
meeting at the hour when the town is busiest with its own affairs || reuniéndose a la hora en que el pueblo está más ocupado en sus asuntos
keeping a bucket of water by every reading table || manteniendo un cubo de agua junto a cada mesa de lectura
marking the safe books with a pale thread in the spine || marcando los libros seguros con un hilo pálido en el lomo

[youth_gang phrase]
a gang of street youths || una pandilla de jóvenes de la calle

[youth_gang names]
The Alley Cats || Los Gatos del Callejón
The Dirty Hands || Las Manos Sucias
The Gutter Sparrows || Los Gorriones de la Cuneta
The Cobble Runners || Los Corredores del Empedrado
The Lost Boys of the Lane || Los Chicos Perdidos del Callejón
The Rooftop Rats || Las Ratas del Tejado
The Penny Wolves || Los Lobos de Penique
The Tattered Crowns || Las Coronas Hechas Jirones
The Back Street Kings || Los Reyes de la Calle Trasera
The Bare Feet Brotherhood || La Hermandad de los Pies Descalzos
The Little Foxes || Los Zorrillos
The Stray Dogs of the Yard || Los Perros Callejeros del Patio
Red Nell's Crew || La Banda de Nell la Roja
The Midnight Urchins || Los Pilluelos de Medianoche
The Scabbed Knees || Las Rodillas Raspadas
The Grease and Soot Gang || La Banda del Hollín y la Grasa
The Barefoot Barons || Los Barones Descalzos
The Crumb Thieves || Los Ladrones de Migas
The Sharp Elbows || Los Codos Afilados
The Window Climbers || Los Trepadores de Ventanas
The Whistling Boys || Los Chicos Silbadores
The Ragged Dozen || La Docena Andrajosa
The Cutpurse Cubs || Las Crías de Cortabolsas
The Bold Brats of the Row || Los Chiquillos Atrevidos de la Hilera
The Chalk Mark Gang || La Banda de la Marca de Tiza
The Thorn Kids || Los Chicos de la Espina
The Mud Larks || Las Alondras del Barro
The Swift Fingers Club || El Club de los Dedos Ligeros
The Short Cut Crew || La Banda del Atajo
The Hungry Hounds || Los Sabuesos Hambrientos
Tam and His Lot || Tam y los Suyos
The Skinned Knuckles || Los Nudillos Pelados
The Wild Ones of the Lane || Los Salvajes de la Calle
The Cracked Slate Boys || Los Chicos de la Pizarra Rota
The Pocket Pirates || Los Piratas de Bolsillo
The Loud Lads || Los Muchachos Ruidosos
The Smoke and Mirrors Crew || La Banda del Humo y los Espejos
The Dusk Prowlers || Los Merodeadores del Crepúsculo
The Patchwork Pack || La Manada Remendada
The Trouble Sprouts || Los Brotes de Problemas
The Cinder Kids || Los Chicos de la Ceniza

[youth_gang]
# money
money | pool every stolen copper into a hidden jar for the winter || juntar cada cobre robado en un tarro escondido para el invierno
money | find honest odd jobs that pay better than a day of picking pockets || encontrar trabajillos honrados que paguen mejor que un día de bolsillos ajenos
money | collect a small toll from the younger children who play on their street || cobrar un pequeño peaje a los niños menores que juegan en su calle
money | buy a proper meal for every member at least once a week || comprar una comida decente para cada miembro al menos una vez por semana
money | save enough to pay a tailor to turn rags into matching jackets || ahorrar lo bastante para que un sastre convierta harapos en chaquetas iguales
money | win a bet on the fastest runner and keep every winning coin || ganar una apuesta sobre el corredor más rápido y quedarse con cada moneda
money | sell the odd bits and pieces they find to anyone who does not ask questions || vender las cosas sueltas que encuentran a quien no hace preguntas
!money | empty the purse of a drunken merchant on the way home || vaciar la bolsa de un mercader borracho de camino a casa
!money | rob the shop of a baker who has been cruel to hungry children || robar la tienda de un panadero que ha sido cruel con niños hambrientos
# land
land | claim the cellar under the old bakery as a hideout of their own || reclamar el sótano bajo la vieja panadería como escondite propio
land | defend the corner by the fountain from the rival gang next street over || defender la esquina de la fuente de la pandilla rival de la calle de al lado
land | win the empty yard where all the best games of the quarter are played || ganar el patio vacío donde se juegan los mejores juegos del barrio
land | keep a lookout post on the highest roof from which the whole lane can be seen || mantener un puesto de vigía en el tejado más alto desde donde se ve toda la calle
land | map every shortcut, hole in a fence and loose board in the neighbourhood || trazar cada atajo, agujero de valla y tabla suelta del vecindario
land | turn an abandoned shed into a clubhouse with a lock only they can open || convertir un cobertizo abandonado en un club con una cerradura que solo ellos abren
land | stop the older boys from taking over the lane at night || impedir que los chicos mayores se adueñen de la calle por la noche
# faith
faith | light a candle every week for the friend who never came back || encender cada semana una vela por el amigo que nunca volvió
faith | swear a solemn oath on a bent coin that no member will ever betray another || jurar sobre una moneda doblada que ningún miembro traicionará jamás a otro
faith | make the priests stop calling every child of the street a sinner || lograr que los sacerdotes dejen de llamar pecador a cada niño de la calle
faith | beg a blessing from the old woman at the temple before the biggest dare || pedir la bendición de la anciana del templo antes del mayor reto
faith | keep the feast days with a stolen cake and a great deal of singing || guardar las fiestas con un pastel robado y mucho canto
faith | find out whether luck truly follows those who carry the lucky charm || averiguar si la suerte sigue de verdad a quien lleva el amuleto
# order
!order | scare a rival gang out of the lane with a night of broken windows || echar a una pandilla rival de la calle con una noche de ventanas rotas
order | settle who leads the gang once the oldest member grows too old || decidir quién manda en la pandilla cuando el miembro mayor se haga demasiado viejo
order | write down a code that every new recruit must learn by heart || escribir un código que cada nuevo recluta deba aprender de memoria
order | keep the peace between the two halves who quarrel over the loot || mantener la paz entre las dos mitades que riñen por el botín
order | teach the youngest members to run, hide and keep quiet when told || enseñar a los más pequeños a correr, esconderse y callar cuando se les ordena
order | set up a fair rota for who keeps watch and who sleeps in the hideout || montar un turno justo de quién vigila y quién duerme en el escondite
order | stay out of the sight of the watch for a whole month without a single arrest || mantenerse fuera de la vista de la guardia un mes entero sin una sola detención
order | decide once and for all what happens to a member who steals from the gang || decidir de una vez qué ocurre con un miembro que roba a la pandilla
!order | frighten a witness who might name the gang before the magistrate || asustar a un testigo que podría nombrar a la pandilla ante el magistrado
# secrets
secrets | learn what the older patron really wants in return for the gifts || averiguar qué quiere de verdad a cambio de sus regalos el patrón mayor
secrets | find out who told the watch about the hideout under the old stairs || descubrir quién avisó a la guardia del escondite bajo la vieja escalera
secrets | keep the real names of the leaders from every outsider in town || guardar los nombres reales de los jefes lejos de todo forastero del lugar
secrets | overhear the quarrel of the grown folk who plan something in the dark || escuchar a escondidas la riña de los mayores que traman algo en la oscuridad
secrets | uncover who is paying a rival gang to cause trouble in the lane || descubrir quién paga a una pandilla rival para causar problemas en la calle
secrets | hide a stash of treasure so well that even its owners cannot find it || esconder un tesoro tan bien que ni sus dueños pueden encontrarlo
!secrets | pass a few small secrets to a rich man's steward in exchange for coin || pasar unos pequeños secretos al mayordomo de un rico a cambio de monedas
!secrets | follow a magistrate home and learn the habits of the household || seguir a un magistrado hasta su casa y conocer las costumbres de su hogar
# folk
folk | protect the little ones of the street from the cruel grown folk || proteger a los pequeños de la calle de los mayores crueles
folk | find a safe place to sleep for every orphan who wanders into the lane || encontrar un lugar seguro donde dormir para cada huérfano que llegue al callejón
folk | earn the respect of the neighbours who always shout at them || ganarse el respeto de los vecinos que siempre les gritan
folk | grow up and become something more than the street ever expected of them || crecer y llegar a ser algo más de lo que la calle esperaba de ellos
folk | share the feast of the first snow with every child in the quarter || compartir la fiesta de la primera nevada con cada niño del barrio
folk | give the old beggar by the corner a warm coat before winter comes || dar al viejo mendigo de la esquina un abrigo caliente antes de que llegue el invierno

[youth_gang methods]
running ahead of every rumour to sweeten the neighbours with small gifts || adelantándose a cada rumor para ablandar a los vecinos con pequeños regalos
running messages across town for anyone who pays a copper || llevando recados por el lugar a quien pague un cobre
leaving chalk marks on the doors that only the gang can read || dejando marcas de tiza en las puertas que solo la pandilla sabe leer
whistling a different signal for every kind of danger || silbando una señal distinta para cada clase de peligro
splitting up in the crowd and meeting again at the usual stoop || separándose entre la multitud y volviendo a juntarse en el portal de siempre
sending the smallest child to distract the shopkeeper while the others work || mandando al niño más pequeño a distraer al tendero mientras los demás trabajan
climbing the roofs at dusk to see what the grown folk are up to || trepando a los tejados al anochecer para ver qué hacen los mayores
trading stolen apples for secrets with the cook's boy || cambiando manzanas robadas por secretos con el mozo de la cocina
singing rude songs outside the house of anyone who crosses them || cantando canciones groseras ante la casa de quien los ofenda
hiding in barrels and carts whenever the watch comes near || escondiéndose en barriles y carros cuando la guardia se acerca
wearing a scrap of red cloth tied to the wrist as a sign || llevando atado a la muñeca un trozo de tela roja como señal
passing a coin from hand to hand so the right one is never found || pasándose una moneda de mano en mano para que nunca se encuentre al culpable
asking a stranger the time and leaving without the purse || preguntando la hora a un forastero y marchándose sin su bolsa
begging with a very sad face outside the finest houses || mendigando con cara muy triste a la puerta de las mejores casas
setting a fierce dog on anyone who follows them into the lane || soltando un perro bravo contra quien los siga por el callejón
making friends with a sleepy night guard who looks the other way || haciéndose amigos de un guardia nocturno adormilado que mira hacia otro lado
spreading false alarms so that the watch runs the wrong way || esparciendo falsas alarmas para que la guardia corra en dirección contraria
sharing every meal equally down to the last crust || repartiendo cada comida a partes iguales hasta la última corteza
keeping a map of the streets drawn in charcoal on a cellar wall || guardando un plano de las calles dibujado con carbón en la pared de un sótano
testing each newcomer with a dare that is harder than it looks || poniendo a prueba a cada recién llegado con un reto más difícil de lo que parece
trading favours with the carters, the porters and the lamp lighters || intercambiando favores con carreteros, mozos de carga y faroleros
spreading a rumour that the old house is haunted to keep people away || difundiendo el rumor de que la casa vieja está encantada para ahuyentar a la gente
sleeping in a pile for warmth and trading stories until dawn || durmiendo amontonados para darse calor y contándose historias hasta el alba
taking turns to guard the hideout and the last of the bread || turnándose para guardar el escondite y el último pan
sending a spokesman with clean hands and a good manner to speak for them || enviando a un portavoz de manos limpias y buenos modales a hablar por ellos
learning a trade on the quiet from a kind craftsman who asks nothing || aprendiendo un oficio a escondidas de un artesano amable que no pide nada
daring each other across the highest beams in the quarter || retándose unos a otros por las vigas más altas del barrio
stealing small things only from those who can easily afford them || robando cosas pequeñas solo a quienes pueden permitírselo con facilidad
building a secret door into the back of an empty shed || abriendo una puerta secreta en el fondo de un cobertizo vacío
playing endless games of knucklebones for the right to choose the next target || jugando partidas interminables de tabas por el derecho a elegir el próximo objetivo
carrying a stolen lantern that is shuttered whenever it is needed || llevando una linterna robada que se tapa cuando hace falta
scaring off rival boys with a loud cry and a fast pair of heels || espantando a los chicos rivales con un grito fuerte y unos talones rápidos
watching the bakers at dawn and begging for the burnt loaves || vigilando a los panaderos al amanecer y pidiendo las hogazas quemadas
telling every newcomer the legend of the gang's first brave leader || contando a cada recién llegado la leyenda del primer jefe valiente de la pandilla
tying a rope across the lane to trip the rival gang at night || tendiendo una cuerda a través de la calle para que la pandilla rival tropiece de noche
mending shoes and coats for each other with scraps from the rubbish heap || remendando zapatos y abrigos unos a otros con retales del montón de basura
borrowing a cart in the night and returning it before the owner wakes || tomando prestado un carro por la noche y devolviéndolo antes de que su dueño despierte
playing dumb whenever a grown man asks who their leader is || haciéndose los tontos cuando un adulto pregunta quién es su jefe
sending a clever girl to charm the guards at the first sign of trouble || enviando a una chica lista a encandilar a los guardias al primer signo de problemas
making a great noise at one end of the street while the rest work at the other || armando un gran ruido en un extremo de la calle mientras el resto trabaja en el otro
[debtors phrase]
a league of debtors || una liga de deudores

[debtors names]
The Empty Purse League || La Liga de la Bolsa Vacía
The Brothers of the Unpaid Bill || Los Hermanos de la Cuenta Sin Pagar
The Burdened Ones || Los Agobiados
The Open Ledger || El Libro Abierto
The Ones Who Owe || Los que Deben
The Fellowship of the Pawned Coat || La Hermandad del Abrigo Empeñado
The Chain and Slate Society || La Sociedad de la Cadena y la Pizarra
The Weary Borrowers || Los Prestatarios Cansados
The Penniless Council || El Consejo de los Sin Un Cuarto
The Compact of the Broken Tally || El Pacto de la Cuenta Rota
The Free Debtors of the Lane || Los Deudores Libres de la Calle
The Heavy Pockets || Los Bolsillos Pesados
The Seals Unbroken || Los Sellos Intactos
The Honest Insolvents || Los Insolventes Honrados
The Brotherhood of the Last Coin || La Hermandad de la Última Moneda
The Great Forgiveness || El Gran Perdón
The Thin Wallets || Las Carteras Flacas
The Owing Many || Los Muchos que Deben
The Shackled Purses || Las Bolsas Encadenadas
The Walkers of the Debt Road || Los Caminantes del Camino de la Deuda
The Ragged Creditors' Foes || Los Enemigos de los Acreedores Harapientos
The Debt Breakers || Los Rompedeudas
The Lean Table Club || El Club de la Mesa Escasa
The Bare Cupboard Order || La Orden de la Alacena Vacía
The Common Ruin || La Ruina Común
The Sworn Together || Los Jurados al Unísono
The Many Mouths || Las Muchas Bocas
The Unlocked Cell || La Celda Sin Cerrar
The Pledge of the Poor || La Promesa de los Pobres
The Counting House Rebels || Los Rebeldes de la Casa de Cuentas
The Faithful Debtors || Los Deudores Fieles
The Writ Burners || Los Quemadores de Pagarés
The Slim Savings Circle || El Círculo de los Ahorros Escasos
The Settling Day || El Día del Ajuste
The Stooped Shoulders || Los Hombros Encorvados
The Mortgaged Hearth || El Hogar Hipotecado
The Interest Resisters || Los Resistentes al Interés
The Dusty Ledgers || Los Libros Polvorientos
The Pennywise Fellows || Los Compañeros Ahorradores
The Seven Pennies || Los Siete Peniques
The Unpaid Wages Club || El Club de los Jornales Impagados

[debtors]
# money
money | cancel every debt that has already been paid twice over in interest || cancelar toda deuda que ya se ha pagado dos veces en intereses
money | agree on a fair rate that no lender may raise without the consent of all || acordar un interés justo que ningún prestamista pueda subir sin el acuerdo de todos
money | pay off the smallest debts first so that fewer families lose their homes || saldar primero las deudas más pequeñas para que menos familias pierdan su hogar
money | set up a shared fund that lends coin to members in the worst winters || crear un fondo común que preste monedas a los miembros en los peores inviernos
money | refuse to pay a single copper until the lenders accept a reasonable deal || negarse a pagar un solo cobre hasta que los prestamistas acepten un trato razonable
money | win back the tools and goods that the lenders have seized from the poor || recuperar las herramientas y bienes que los prestamistas han embargado a los pobres
money | spread the burden of the biggest debts across every member so none is ruined || repartir la carga de las mayores deudas entre todos para que ninguno se arruine
!money | forge a receipt that proves a debt was paid long ago and never recorded || falsificar un recibo que pruebe que una deuda se pagó hace tiempo y nunca se anotó
!money | burn the ledger of a lender who hides how much is lent at ruinous rates || quemar el libro de un prestamista que oculta cuánto presta a intereses ruinosos
!land | hide the cattle of a member in a neighbour's barn before the bailiff comes || esconder el ganado de un miembro en el establo de un vecino antes de que llegue el alguacil
# land
land | stop the seizure of the small houses and plots of those who cannot pay || detener el embargo de las casitas y parcelas de quienes no pueden pagar
land | keep the family fields from falling into the lender's hands one acre at a time || evitar que los campos familiares caigan en manos del prestamista palmo a palmo
land | defend the cottage of a widow whom the lender wants out before the new year || defender la casa de una viuda a quien el prestamista quiere echar antes del año nuevo
land | find new land to let at a low rent for those thrown out of their holdings || encontrar tierra nueva en alquiler barato para quienes han perdido sus tierras
land | block the sale of the common pasture to settle one rich man's debt || impedir la venta del pasto comunal para saldar la deuda de un hombre rico
land | return the shops of ruined craftsmen to their rightful owners || devolver los talleres de artesanos arruinados a sus legítimos dueños
land | share the harvest so that no member is forced to sell the field || compartir la cosecha para que ningún miembro se vea obligado a vender el campo
# faith
faith | ask the temple to forbid every loan whose interest is a cruel burden || pedir al templo que prohíba todo préstamo cuyo interés sea una carga cruel
faith | remind the faithful that the old teaching condemns those who crush the poor || recordar a los fieles que la vieja enseñanza condena a quienes aplastan a los pobres
faith | hold a day of forgiveness every year when all small debts are wiped clean || celebrar cada año un día de perdón en que se borren todas las deudas pequeñas
faith | win the priests over to the cause of the poor and the heavily indebted || ganar a los sacerdotes para la causa de los pobres y los muy endeudados
faith | swear a holy oath that no member will ever abandon another to the jail || jurar un voto sagrado de que ningún miembro abandonará a otro en la cárcel
faith | find a prayer to be said every time a family loses its last possession || hallar una oración para decir cada vez que una familia pierde su último bien
# order
order | have the debt jail closed or at least made to feed its prisoners properly || lograr que se cierre la cárcel por deudas o al menos que alimente bien a sus presos
order | petition the council for a law that limits how much a lender may seize || pedir al consejo una ley que limite lo que un prestamista puede embargar
order | replace the unfair judge who always rules in favour of the rich lender || reemplazar al juez injusto que siempre falla a favor del rico prestamista
order | force every lender to write down the real terms of every loan in plain words || obligar a cada prestamista a escribir en lenguaje claro las condiciones reales de cada préstamo
order | organise a strike on payment that is orderly, peaceful and impossible to ignore || organizar una huelga de pagos ordenada, pacífica e imposible de ignorar
order | keep a clear list of who owes how much and to whom || llevar una lista clara de quién debe cuánto y a quién
order | hire a good advocate to speak for the poorest debtors before the court || contratar a un buen abogado que hable por los deudores más pobres ante el tribunal
!order | scare off a bailiff who keeps coming to seize the goods of members || ahuyentar a un alguacil que insiste en embargar los bienes de los miembros
# secrets
secrets | expose the lender whose private books hide twice as much as they show || sacar a la luz al prestamista cuyos libros privados esconden el doble de lo que muestran
secrets | find out which judge was paid to rule against the debtors last spring || averiguar qué juez cobró para fallar contra los deudores la primavera pasada
secrets | keep the names of the members hidden from the bailiffs and the lenders || mantener los nombres de los miembros ocultos a los alguaciles y a los prestamistas
secrets | learn which great family is deeply in debt and ashamed to say so || saber qué gran familia está muy endeudada y avergonzada de decirlo
secrets | trace the real owner of the house that buys up every seized property || rastrear al verdadero dueño de la casa que compra cada propiedad embargada
secrets | uncover the clerk who changes the figures in the lender's account books || descubrir al escribiente que cambia las cifras en los libros de cuentas del prestamista
!secrets | copy the keys to the lender's strongroom and read every private contract || copiar las llaves del cuarto fuerte del prestamista y leer cada contrato privado
!secrets | blackmail a corrupt judge with a letter about private debts of the bench || chantajear a un juez corrupto con una carta sobre sus propias deudas privadas
# folk
folk | bring every ruined family a warm meal and a bed when the bailiff has been || llevar a cada familia arruinada una comida caliente y una cama tras la visita del alguacil
folk | gather at every door where a seizure is about to take place || acudir en grupo a cada puerta donde se vaya a ejecutar un embargo
folk | teach the common people to read a contract before they put a mark on it || enseñar a la gente común a leer un contrato antes de ponerle su marca
folk | free the debtor who has languished in jail for a loan of three silver coins || liberar al deudor que lleva tiempo en la cárcel por un préstamo de tres monedas de plata
folk | give the children of the indebted a chance to learn a good trade || dar a los hijos de los endeudados la oportunidad de aprender un buen oficio
folk | end the shame that follows a family for generations after a failed loan || acabar con la vergüenza que persigue a una familia durante generaciones tras un préstamo fallido

[debtors methods]
smuggling a message to a prisoner inside a loaf of bread || haciendo llegar un mensaje a un preso dentro de una hogaza de pan
gathering every month at the same table to compare debts and share advice || reuniéndose cada mes en la misma mesa para comparar deudas y compartir consejos
sending a delegation to the council with a petition signed by hundreds || enviando una delegación al consejo con una petición firmada por cientos
paying each lender a little at a time so that none can complain of silence || pagando a cada prestamista un poco cada vez para que ninguno pueda quejarse del silencio
standing in a silent circle around any house under seizure || formando un corro silencioso alrededor de toda casa embargada
sharing a lawyer among members and splitting the cost into small parts || compartiendo un abogado entre los miembros y dividiendo el coste en partes pequeñas
copying every contract by hand and keeping it with the league's papers || copiando a mano cada contrato y guardándolo con los papeles de la liga
lending a coin from the fund to a member on the edge of ruin || prestando una moneda del fondo a un miembro al borde de la ruina
visiting the debt jail every week with bread and a kind word || visitando la cárcel por deudas cada semana con pan y una palabra amable
shaming the harshest lender in songs sung outside the door || avergonzando al prestamista más duro con canciones cantadas ante su puerta
hanging a black cloth on the door of every house a lender has ruined || colgando un paño negro en la puerta de cada casa que un prestamista ha arruinado
refusing to buy from any shop that is owned by a ruthless lender || negándose a comprar en toda tienda que pertenezca a un prestamista despiadado
raising the matter at the temple on every feast day || planteando el asunto en el templo cada día de fiesta
offering a lender a clean and reasonable deal in front of many witnesses || ofreciendo a un prestamista un trato limpio y razonable ante muchos testigos
keeping a tally of broken promises kept in a place where all can see it || llevando una cuenta de promesas rotas en un lugar donde todos la vean
meeting in the cellar of a friendly baker who asks nothing in return || reuniéndose en el sótano de un panadero amigo que no pide nada a cambio
swearing newcomers to silence and to the common cause || haciendo jurar a los recién llegados silencio y lealtad a la causa común
making a list of fair lenders and a list of the cruel ones || haciendo una lista de prestamistas justos y otra de los crueles
visiting the clerk of the court with a modest gift and a polite question || visitando al escribano del tribunal con un modesto regalo y una pregunta cortés
walking in a slow line through the main street on the day of payment || caminando en fila lenta por la calle principal el día de pago
teaching members to answer a lender's questions with questions of their own || enseñando a los miembros a responder a las preguntas del prestamista con otras preguntas
passing hats for every member who has lost a cow or a tool || pasando el sombrero por cada miembro que ha perdido una vaca o una herramienta
printing a short sheet that lists the real interest on each loan || imprimiendo una hoja breve que enumera el interés real de cada préstamo
sending the children with notes to every door in the street || enviando a los niños con notas a todas las puertas de la calle
bargaining as a body and not one by one, which scares the lenders || negociando en bloque y no uno a uno, lo que asusta a los prestamistas
keeping a list of friendly advocates who take small cases || manteniendo una lista de abogados amigos que aceptan casos pequeños
reading aloud the worst contracts at the weekly gathering || leyendo en voz alta los peores contratos en la reunión semanal
calling on a rich friend for an honest loan with no interest || acudiendo a un amigo rico para un préstamo honrado y sin interés
standing guard at night over the goods of a family about to be seized || montando guardia por la noche sobre los bienes de una familia a punto de ser embargada
getting an honest priest to bless each new agreement between debtor and lender || logrando que un sacerdote honrado bendiga cada nuevo acuerdo entre deudor y prestamista
writing letters to distant relatives and begging a small contribution || escribiendo cartas a parientes lejanos y pidiéndoles una pequeña contribución
trading skills among members so that fewer coins need to be spent || intercambiando habilidades entre los miembros para gastar menos monedas
interrupting the auction of seized goods with a loud and orderly protest || interrumpiendo la subasta de bienes embargados con una protesta fuerte y ordenada
waiting outside the court every morning to remind the judge who is watching || esperando cada mañana a la puerta del tribunal para recordar al juez quién observa
collecting small sums from every member each week without fail || recogiendo pequeñas sumas de cada miembro cada semana sin falta
stitching a banner of old purses to carry at every meeting || cosiendo una bandera de viejas bolsas para llevarla a cada reunión
learning the law of loans from an old clerk who has seen too much || aprendiendo la ley de los préstamos de un viejo escribiente que ha visto demasiado
sending a polite warning to anyone who dares to buy a seized house || enviando un aviso educado a quien se atreva a comprar una casa embargada
drawing up a long list of the lender's own unpaid favours || redactando una larga lista de los favores sin pagar del propio prestamista
arriving in black to the funeral of every member ruined by debt || acudiendo de negro al funeral de cada miembro arruinado por las deudas
[relic_dealers phrase]
a ring of relic dealers || una red de traficantes de reliquias

[relic_dealers names]
The Bone Brothers || Los Hermanos del Hueso
The Saints' Auction || La Subasta de los Santos
The Reliquary Ring || El Anillo del Relicario
The Quiet Appraisers || Los Tasadores Silenciosos
The House of Whispered Relics || La Casa de las Reliquias Susurradas
The Gilded Finger Bone || El Hueso del Dedo Dorado
The Hands of Many Saints || Las Manos de Muchos Santos
The Veil and Vault Society || La Sociedad del Velo y la Cripta
The Grave Pennies || Los Peniques de la Tumba
The Holy Trade || El Santo Comercio
The Dust of Saints Company || La Compañía del Polvo de Santos
The Brothers of the Open Casket || Los Hermanos del Féretro Abierto
The Midnight Reliquarists || Los Relicarios de Medianoche
The Bright Skull Merchants || Los Mercaderes del Cráneo Brillante
The Lost Saint's Agents || Los Agentes del Santo Perdido
The Silver Casket Club || El Círculo del Cofre de Plata
The Faithless Brokers || Los Corredores Sin Fe
The Dealers in Sacred Things || Los Traficantes de Cosas Sagradas
The Nail and Thread Company || La Compañía del Clavo y el Hilo
The Sealed Box Fellowship || La Hermandad de la Caja Sellada
The Collectors of Holy Dust || Los Coleccionistas del Polvo Santo
The Third Rib Ring || La Red de la Tercera Costilla
The Bartered Blessing || La Bendición Trocada
The Purchase of the Pious || La Compra de los Piadosos
The Veiled Buyers || Los Compradores Velados
The Shrouded Ledger || El Libro Amortajado
The Pilgrim's Toll || El Peaje del Peregrino
The Silent Sextons || Los Sacristanes Silenciosos
The Wax Seal Brokers || Los Corredores del Sello de Cera
The Twice Blessed || Los Dos Veces Benditos
The Authentic Few || Los Pocos Auténticos
The Golden Tooth Society || La Sociedad del Diente de Oro
The Fingers of the Faithful || Los Dedos de los Fieles
The Costly Prayer || La Oración Costosa
The Holy Smugglers || Los Contrabandistas Santos
The Black Reliquary || El Relicario Negro
The Brothers of the Ninth Vault || Los Hermanos de la Novena Cripta
The Crooked Pilgrimage || La Peregrinación Torcida
The Traders of the Dead || Los Tratantes de los Muertos
The Appraisal || La Tasación
The Cloth and Bone Dealers || Los Tratantes de Tela y Hueso

[relic_dealers]
# money
money | sell a single finger bone to three different buyers without any of them knowing || vender un mismo hueso de dedo a tres compradores distintos sin que ninguno lo sepa
money | find a rich collector abroad who pays well for anything that looks holy and old || encontrar a un coleccionista rico en el extranjero que pague bien por todo lo que parezca santo y viejo
money | raise the price of a relic by letting the rumours of its miracles spread || subir el precio de una reliquia dejando que se extiendan los rumores de sus milagros
money | buy relics from desperate families and sell them far away for ten times as much || comprar reliquias a familias desesperadas y venderlas lejos por diez veces más
money | run a trade of small holy tokens for the pilgrims who pass through town || llevar un comercio de pequeños amuletos sagrados para los peregrinos que pasan por el lugar
money | pay the debts of the ring with the profits of one great sale || pagar las deudas de la red con las ganancias de una gran venta
money | agree on a fair share of every sale among all members of the ring || acordar un reparto justo de cada venta entre todos los miembros de la red
!money | sell forged bones as true saints to a buyer who cannot tell the difference || vender huesos falsos como santos verdaderos a un comprador que no sabe distinguirlos
!money | dig up a forgotten grave for the bones and sell them as a saint's || desenterrar una tumba olvidada para sacar los huesos y venderlos como de un santo
!money | cheat a priest into buying the temple's own stolen relic back at a high price || engañar a un sacerdote para que recompre a alto precio la reliquia robada a su propio templo
# land
land | secure a quiet warehouse far from the road to keep the stock safe || asegurar un almacén tranquilo lejos del camino para guardar el género a salvo
land | map the old burial grounds of the region to find undisturbed graves || cartografiar los viejos cementerios de la comarca para encontrar tumbas intactas
land | buy a patch of old ground where a forgotten saint is said to lie || comprar un pedazo de terreno antiguo donde se dice que yace un santo olvidado
land | learn which old holy places stand empty and unguarded in the region || saber qué viejos lugares sagrados de la comarca están vacíos y sin vigilancia
land | find roads that avoid the tolls and the watchful eyes of the temple || hallar caminos que eviten los peajes y los ojos vigilantes del templo
land | take over a ruined chapel that nobody has visited in many years || adueñarse de una capilla en ruinas que nadie visita desde hace muchos años
land | own the field where the pilgrims always rest so the ring can watch them || poseer el campo donde siempre descansan los peregrinos para que la red los observe
# faith
faith | keep the true relics of the faith from falling into unworthy hands || evitar que las verdaderas reliquias de la fe caigan en manos indignas
faith | find the lost relic that the temple has searched for over a hundred years || encontrar la reliquia perdida que el templo busca desde hace cien años
faith | earn the blessing of a priest who understands what the ring really does || ganarse la bendición de un sacerdote que entiende lo que hace la red en realidad
faith | restore a stolen relic to the faithful in return for a quiet reward || devolver una reliquia robada a los fieles a cambio de una discreta recompensa
faith | persuade the pious that a bought relic has the power to heal || convencer a los piadosos de que una reliquia comprada tiene poder de sanar
faith | save the relics of a dying order before its last members pass away || salvar las reliquias de una orden moribunda antes de que mueran sus últimos miembros
faith | sort the true relics from the forged so that none are wrongly honoured || separar las reliquias verdaderas de las falsas para que ninguna reciba honra indebida
!faith | bribe a priest to vouch for a forged bone before the whole congregation || sobornar a un sacerdote para que dé por auténtico un hueso falso ante toda la congregación
!faith | steal the relic from a temple during the night of the great feast || robar la reliquia de un templo durante la noche de la gran fiesta
# order
order | make sure that every sale is done in the right order and the right place || asegurar que cada venta se haga en el orden y el lugar debidos
order | appoint one trusted member who judges whether a relic is true or false || nombrar a un miembro de confianza que juzgue si una reliquia es verdadera o falsa
order | keep a careful record of every relic and where it has been sent || llevar un registro cuidadoso de cada reliquia y adónde ha sido enviada
order | settle the quarrels among the dealers who each claim the same relic || zanjar las riñas entre los traficantes que reclaman la misma reliquia
order | set a rule that no member may sell to the temple's enemies || fijar una regla por la que ningún miembro venda a los enemigos del templo
order | train a few quiet apprentices who can carry the goods without being seen || formar a unos aprendices discretos que lleven el género sin ser vistos
!order | silence a priest who has noticed the missing relics in the vault || acallar a un sacerdote que ha notado las reliquias que faltan en la cripta
!order | dispose of a buyer who now knows too much about the ring || deshacerse de un comprador que ya sabe demasiado de la red
# secrets
secrets | hide the true source of every relic from the buyers and the temple || ocultar el verdadero origen de cada reliquia a los compradores y al templo
secrets | discover which relics in the temple's vault are copies and which are real || descubrir qué reliquias de la cripta del templo son copias y cuáles verdaderas
secrets | learn which priests in the region look away for a small gift || saber qué sacerdotes de la comarca hacen la vista gorda a cambio de un pequeño regalo
secrets | find the sealed box that holds the one relic whose power is real || hallar la caja sellada que guarda la única reliquia cuyo poder es verdadero
secrets | protect the names of the members from a prying temple inquirer || proteger los nombres de los miembros de un indagador entrometido del templo
secrets | find out who is buying relics at high prices on behalf of a distant lord || averiguar quién compra reliquias a altos precios por encargo de un señor lejano
!secrets | blackmail a priest with proof of a bribe taken for a false blessing || chantajear a un sacerdote con pruebas de un soborno aceptado por una falsa bendición
!secrets | follow the buyer who suspects the ring to see who is told || seguir al comprador que sospecha de la red para ver a quién se lo cuenta
# folk
folk | let the poor pray before a relic for a small coin or a kind word || dejar que los pobres recen ante una reliquia por una moneda pequeña o una palabra amable
folk | quiet the rumours among the pilgrims about holy things that have vanished || acallar los rumores entre los peregrinos sobre cosas sagradas que han desaparecido
folk | protect the local people from false healers who sell worthless bones || proteger a la gente del lugar de falsos curanderos que venden huesos sin valor
folk | persuade the grieving to sell the keepsakes of their dead for a fair price || convencer a los afligidos de vender los recuerdos de sus difuntos a un precio justo
folk | give a share of every profit to the families of the unlucky gravediggers || dar una parte de cada ganancia a las familias de los sepultureros desafortunados
!folk | frame a local gravedigger for a theft that the ring itself committed || incriminar a un sepulturero local por un robo cometido por la propia red

[relic_dealers methods]
lending a real relic for a week so a buyer can show it off to friends || prestando una reliquia verdadera una semana para que el comprador la enseñe a sus amigos
wrapping each bone in plain linen and a false label || envolviendo cada hueso en lino sencillo y una etiqueta falsa
hiding small relics inside the hollow heels of travelling boots || escondiendo reliquias pequeñas en los tacones huecos de las botas de viaje
paying a corrupt sexton to leave a door unlocked on the right night || pagando a un sacristán corrupto para que deje una puerta sin cerrar la noche indicada
using a trusted pilgrim to carry the goods from town to town || usando a un peregrino de confianza para llevar el género de pueblo en pueblo
writing a long and convincing history to go with each relic || escribiendo una historia larga y convincente para acompañar cada reliquia
speaking in a low voice only in the back rooms of friendly inns || hablando en voz baja solo en las trastiendas de posadas amigas
testing buyers with a cheap fake before showing the true goods || poniendo a prueba a los compradores con una falsificación barata antes de mostrar el género verdadero
ageing new bones with smoke, tea and a little dust of old graves || envejeciendo huesos nuevos con humo, té y un poco de polvo de tumbas viejas
signing each deal with a sealed letter that carries no name || cerrando cada trato con una carta sellada que no lleva ningún nombre
sending the same relic along three different roads to hide where it goes || enviando la misma reliquia por tres caminos distintos para ocultar su destino
meeting buyers in places where the temple bell can be heard || citando a los compradores en lugares donde se oye la campana del templo
bribing gravediggers to report any old grave that has been opened || sobornando a sepultureros para que informen de cualquier tumba antigua que se haya abierto
selling tickets to a private viewing of a famous relic for the rich || vendiendo entradas para una exhibición privada de una reliquia famosa a los ricos
borrowing a priest's robe for the most delicate of the sales || tomando prestada la túnica de un sacerdote para las ventas más delicadas
keeping the real stock in a place that no member has ever seen || guardando el género real en un lugar que ningún miembro ha visto jamás
using a dead language on the labels so only the dealers understand them || usando una lengua muerta en las etiquetas para que solo los traficantes las entiendan
changing the name of a saint on the paper when the buyer is not pleased || cambiando el nombre de un santo en el papel cuando el comprador no queda satisfecho
splitting each relic into small parts to be sold to different buyers || dividiendo cada reliquia en partes pequeñas para vendérselas a distintos compradores
hiring a respectable scholar to vouch for the great pieces || contratando a un erudito respetable para que dé fe de las grandes piezas
passing a coded word of greeting to recognise one another on the road || diciendo una palabra de saludo cifrada para reconocerse en el camino
weighing each bone and measuring it against the old drawings || pesando cada hueso y comparándolo con los dibujos antiguos
staging a small miracle so that a relic seems more valuable || montando un pequeño milagro para que una reliquia parezca más valiosa
buying drinks for the temple's lay brothers on feast nights || invitando a beber a los hermanos legos del templo en las noches de fiesta
keeping three versions of the ledger, each for a different audience || llevando tres versiones del libro de cuentas, cada una para un público distinto
travelling in the company of pilgrims to avoid suspicion || viajando en compañía de peregrinos para evitar sospechas
hiding behind a modest shop that sells candles and holy images || escondiéndose tras una modesta tienda que vende velas e imágenes sagradas
cutting out the middleman whenever the buyer is rich enough || eliminando al intermediario cuando el comprador es lo bastante rico
leaving the goods under a loose stone and sending the buyer a riddle || dejando el género bajo una piedra suelta y enviando al comprador un acertijo
swearing every new member on the bone of a forgotten saint || haciendo jurar a cada nuevo miembro sobre el hueso de un santo olvidado
whispering in the ears of priests who like gold more than prayer || susurrando al oído de los sacerdotes que aman más el oro que la oración
asking the old to recall where the long forgotten burial places lie || preguntando a los ancianos dónde están los lugares de entierro hace tiempo olvidados
carrying the relic through town in a basket of bread and fish || cruzando el pueblo con la reliquia dentro de una cesta de pan y pescado
refusing to sell to anyone who asks too many questions || negándose a vender a quien haga demasiadas preguntas
placing a false trail in front of the temple's inquirers || dejando una pista falsa ante los indagadores del templo
buying a cheap copy of a holy image to use as the case for a real relic || comprando una copia barata de una imagen sagrada para usarla como estuche de una reliquia real
leaving a small candle burning on the grave they have just emptied || dejando una vela encendida en la tumba que acaban de vaciar
keeping one honest piece in every shipment to prove the rest || guardando una pieza honrada en cada envío para dar fe del resto
sending a letter to the buyer only after the goods are far away || enviando una carta al comprador solo cuando el género está lejos
borrowing the title of an old order that has no members left || tomando prestado el título de una orden antigua que ya no tiene miembros
"""
