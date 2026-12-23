"""More sentences for the districts, content version 12.

Every pair of a flavour and a wealth that the text names (rich and poor) and every pool of the
districts of moderate wealth of version 10 gets new sentences, in the same forms as
``district_lore.BODIES`` (``{name}``, ``{app}``, ``{tail}`` and the ``[is|are]`` marks) and with
the English and the Spanish on one line, ``English || Español``. A sentence of a moderate district
never names its means; a rich or poor one says it in other words. They are appended to the pools
of ``district_lore`` as options of version 12, so versions 1 to 11 draw exactly what they drew.

One block a pool: ``[flavour Rich]``, ``[flavour Poor]`` or ``[flavour moderate10]``.
"""

from .content import added_pairs

TEXT = """
[noble Rich]
{name}{app} keeps liveried servants and polished knockers on every door. || {name}{app} tiene criados de librea y aldabas bruñidas en cada puerta.
{name} sets the fashion for everyone else{tail}. || {name} marca la moda para todos los demás{tail}.
{name}{app} wears its wealth in silk, gilt and good horses. || {name}{app} luce su riqueza en sedas, dorados y buenos caballos.
{name} gives balls that everybody talks about for weeks{tail}. || {name} da bailes de los que todos hablan durante semanas{tail}.
{name}{app} has old families whose purses are as deep as their pedigrees. || {name}{app} tiene familias antiguas con bolsas tan hondas como sus linajes.
{name} lacks for nothing, and its families make sure everyone knows it{tail}. || {name} no echa nada en falta, y sus familias se aseguran de que todos lo sepan{tail}.
{name}{app} is all clipped hedges, gilded railings and unhurried leisure. || {name}{app} es un lugar de setos podados, verjas doradas y ocio sin prisa.
{name} lives on old fortune, carefully kept and freely spent{tail}. || {name} vive de una vieja fortuna, bien guardada y gastada sin reparo{tail}.
{name}{app} dines late, dresses well and never counts the cost. || {name}{app} cena tarde, viste bien y nunca cuenta lo que cuesta.

[noble Poor]
{name}{app} patches its finery and hopes nobody looks too closely. || {name}{app} remienda sus galas y espera que nadie se fije demasiado.
{name} keeps up appearances with an empty purse{tail}. || {name} mantiene las apariencias con la bolsa vacía{tail}.
{name}{app} sells off the family silver one spoon at a time. || {name}{app} vende la plata de la familia cuchara a cuchara.
{name} wears its coats of arms over faded paint and bare cupboards{tail}. || {name} luce sus escudos sobre pintura desvaída y alacenas vacías{tail}.
{name}{app} has proud names, draughty rooms and unpaid bills. || {name}{app} tiene apellidos orgullosos, salas con corrientes de aire y deudas sin pagar.
{name} has more ancestors than servants{tail}. || {name} tiene más antepasados que criados{tail}.
{name}{app} dresses for feast days and goes hungry on the others. || {name}{app} se viste de gala en las fiestas y pasa hambre el resto del año.
{name} lets the roofs sag rather than admit that the money is gone{tail}. || {name} deja que se hundan los tejados antes que admitir que el dinero se acabó{tail}.
{name}{app} lives on the memory of better days. || {name}{app} vive del recuerdo de tiempos mejores.

[merchant Rich]
{name}{app} has full counting-houses and fuller strongboxes. || {name}{app} tiene las casas de cuentas llenas y los arcones más llenos aún.
{name} sees silver change hands before breakfast{tail}. || {name} ve cambiar de manos la plata antes del desayuno{tail}.
{name}{app} deals in fine cloth, spice and good coin. || {name}{app} trata en paños finos, especias y buena moneda.
{name} has merchants who build their houses taller every year{tail}. || {name} tiene mercaderes que levantan sus casas más altas cada año{tail}.
{name}{app} counts its profits in heavy purses. || {name}{app} cuenta sus ganancias en bolsas pesadas.
{name} turns a good profit on every cart that arrives{tail}. || {name} saca buen beneficio de cada carro que llega{tail}.
{name}{app} overflows with well-dressed brokers and well-fed clerks. || {name}{app} rebosa de corredores bien vestidos y escribientes bien alimentados.
{name} lends to half the region and borrows from nobody{tail}. || {name} presta a media comarca y no pide a nadie{tail}.
{name}{app} pays its debts early and collects other people's with interest. || {name}{app} paga sus deudas por adelantado y cobra las ajenas con intereses.

[merchant Poor]
{name}{app} sells a great deal and keeps very little. || {name}{app} vende mucho y se queda con muy poco.
{name} has stalls full of goods and purses full of nothing{tail}. || {name} tiene puestos llenos de género y bolsas llenas de nada{tail}.
{name}{app} haggles over every copper. || {name}{app} regatea cada cobre.
{name} sells on credit and waits a long time to be paid{tail}. || {name} vende a crédito y espera mucho tiempo a que le paguen{tail}.
{name}{app} has more peddlers than customers. || {name}{app} tiene más buhoneros que clientes.
{name} lives from one small sale to the next{tail}. || {name} vive de una pequeña venta a la siguiente{tail}.
{name}{app} marks its prices low and its debts high. || {name}{app} pone los precios bajos y las deudas altas.
{name} lays out its wares at dawn and packs most of them away again at dusk{tail}. || {name} saca su género al alba y casi todo vuelve a guardarse al anochecer{tail}.
{name}{app} counts coppers where others count silver. || {name}{app} cuenta cobres donde otros cuentan plata.

[craftsman Rich]
{name}{app} has masters whose work is ordered years ahead. || {name}{app} tiene maestros cuyo trabajo se encarga con años de antelación.
{name} puts gold leaf and fine carving on everything it makes{tail}. || {name} pone pan de oro y fina talla en todo lo que hace{tail}.
{name}{app} holds workshops with polished tools and scrubbed floors. || {name}{app} alberga talleres de herramientas pulidas y suelos fregados.
{name} sells its work to people who never ask the price{tail}. || {name} vende su obra a gente que nunca pregunta el precio{tail}.
{name}{app} has more apprentices waiting than its masters can take. || {name}{app} tiene más aprendices esperando de los que sus maestros pueden admitir.
{name} makes pieces that people travel far to own{tail}. || {name} hace piezas que la gente viene de lejos a poseer{tail}.
{name}{app} lets nothing leave its benches unless it is fine. || {name}{app} no deja salir de sus bancos nada que no sea excelente.
{name} lives well on the finest work of the finest hands{tail}. || {name} vive bien del mejor trabajo de las mejores manos{tail}.
{name}{app} has masters who dine well and sleep soundly. || {name}{app} tiene maestros que cenan bien y duermen tranquilos.

[craftsman Poor]
{name}{app} works from dawn to dusk and still goes short. || {name}{app} trabaja del alba al anochecer y aun así pasa estrecheces.
{name} has skilled hands and empty shelves{tail}. || {name} tiene manos hábiles y estantes vacíos{tail}.
{name}{app} mends old tools because new ones cost too much. || {name}{app} arregla herramientas viejas porque las nuevas cuestan demasiado.
{name} turns out fine pieces that barely pay for the next load of wood{tail}. || {name} saca piezas excelentes que apenas dan para la próxima carga de leña{tail}.
{name}{app} has masters who work late by a single candle. || {name}{app} tiene maestros que trabajan hasta tarde con una sola vela.
{name} sells its best work for the price of its worst{tail}. || {name} vende su mejor obra al precio de la peor{tail}.
{name}{app} cannot afford the apprentices it would like to train. || {name}{app} no puede permitirse los aprendices que querría formar.
{name} has plenty of skill and nothing else to speak of{tail}. || {name} tiene destreza de sobra y nada más digno de mención{tail}.
{name}{app} makes beautiful things and cannot afford to keep any. || {name}{app} hace cosas hermosas y no puede permitirse conservar ninguna.

[residential Rich]
{name}{app} [has|have] broad gardens behind trimmed hedges. || {name}{app} [tiene|tienen] amplios jardines tras setos recortados.
{name} [is|are] a place of large houses and few neighbours{tail}. || {name} [es|son] un lugar de casas grandes y pocos vecinos{tail}.
{name}{app} [keeps|keep] a servant in nearly every house. || {name}{app} [mantiene|mantienen] un criado en casi cada casa.
{name} [keeps|keep] [its|their] quiet behind well-swept steps{tail}. || {name} [guarda|guardan] la calma tras escalones bien barridos{tail}.
{name}{app} [is|are] all glazed windows and painted shutters. || {name}{app} [es|son] todo ventanas con cristales y postigos pintados.
{name} [lives|live] in comfort, and [its|their] people never hurry{tail}. || {name} [vive|viven] con holgura, y su gente nunca tiene prisa{tail}.
{name}{app} [has|have] chimneys that smoke all winter and larders that never empty. || {name}{app} [tiene|tienen] chimeneas que humean todo el invierno y despensas que nunca se vacían.
{name} [is|are] where those who have done well go home at night{tail}. || {name} [es|son] el hogar de quienes han prosperado{tail}.
{name}{app} [is|are] home to carved lintels and well-fed cats. || {name}{app} [es|son] hogar de dinteles tallados y gatos bien alimentados.

[residential Poor]
{name}{app} [crowds|crowd] whole families into single rooms. || {name}{app} [amontona|amontonan] a familias enteras en una sola habitación.
{name} [is|are] a place of leaking roofs and patched doors{tail}. || {name} [es|son] un lugar de tejados con goteras y puertas remendadas{tail}.
{name}{app} [shares|share] a crust among many mouths. || {name}{app} [reparte|reparten] una hogaza entre muchas bocas.
{name} [feels|feel] the winter cold through every crack{tail}. || {name} [siente|sienten] el frío del invierno por cada rendija{tail}.
{name}{app} [hangs|hang] washing from every window and [owns|own] little else. || {name}{app} [cuelga|cuelgan] la colada de cada ventana y [tiene|tienen] poco más.
{name} [lives|live] on thin soup and long hours{tail}. || {name} [vive|viven] de sopa aguada y jornadas largas{tail}.
{name}{app} [has|have] doors that do not lock and nothing worth taking behind them. || {name}{app} [tiene|tienen] puertas que no cierran y nada que valga la pena llevarse tras ellas.
{name} [is|are] where the lamp oil runs out before the night does{tail}. || {name} [ve|ven] acabarse el aceite de las lámparas antes que la noche{tail}.
{name}{app} [counts|count] [its|their] blessings on one hand. || {name}{app} [cuenta|cuentan] sus alegrías con los dedos de una mano.

[mixed Rich]
{name}{app} has fine houses beside busy shops. || {name}{app} tiene casas elegantes junto a tiendas concurridas.
{name} sells, makes and lives well, all on the same street{tail}. || {name} vende, fabrica y vive bien, todo en la misma calle{tail}.
{name}{app} has something for every taste and the coin to buy it. || {name}{app} tiene algo para cada gusto y moneda para comprarlo.
{name} mixes workshops and large houses, and every door is freshly painted{tail}. || {name} mezcla talleres y casas grandes, y todas las puertas están recién pintadas{tail}.
{name}{app} thrives on a little of everything. || {name}{app} prospera con un poco de todo.
{name} has never needed to choose one trade, for all of them pay{tail}. || {name} nunca ha tenido que elegir un oficio, porque todos rinden{tail}.
{name}{app} buzzes with every sort of work, and everyone lives well. || {name}{app} bulle de todo tipo de trabajo, y todos viven bien.
{name} offers a bit of everything, and plenty of coin passes through its streets{tail}. || {name} ofrece de todo un poco, y por sus calles pasa mucha moneda{tail}.
{name}{app} puts shopfronts, workshops and fine parlours side by side. || {name}{app} pone fachadas de tienda, talleres y salones elegantes codo con codo.

[mixed Poor]
{name}{app} makes do with a bit of everything and enough of nothing. || {name}{app} se las arregla con un poco de todo y suficiente de nada.
{name} has a trade on every corner and a coin in no pocket{tail}. || {name} tiene un oficio en cada esquina y una moneda en ningún bolsillo{tail}.
{name}{app} takes any work going, and every kind pays badly. || {name}{app} acepta cualquier trabajo, y todos se pagan mal.
{name} crams shops, sheds and homes together, with few pennies among them{tail}. || {name} junta tiendas, cobertizos y viviendas, con pocas monedas entre todos{tail}.
{name}{app} is a hard place to earn a living at any one thing. || {name}{app} es un lugar duro para ganarse la vida con una sola cosa.
{name} patches its income together from small jobs{tail}. || {name} remienda sus ingresos con trabajitos{tail}.
{name}{app} has shacks beside shops and nothing to spare in either. || {name}{app} tiene chamizos junto a tiendas, y en ninguno sobra nada.
{name} lives hand to mouth, from whichever trade is busiest that week{tail}. || {name} vive al día, del oficio que tenga más trabajo esa semana{tail}.
{name}{app} swaps goods and favours because coin is scarce. || {name}{app} intercambia géneros y favores porque la moneda escasea.

[industrial Rich]
{name}{app} has furnaces that never cool and owners who never worry. || {name}{app} tiene hornos que nunca se enfrían y dueños que nunca se preocupan.
{name} turns out more goods than any place nearby{tail}. || {name} produce más género que cualquier otro lugar de los alrededores{tail}.
{name}{app} has foremen in good boots and owners in fine coats. || {name}{app} tiene capataces con buenas botas y dueños con abrigos finos.
{name} fills its sheds faster than it can empty them{tail}. || {name} llena sus naves más deprisa de lo que puede vaciarlas{tail}.
{name}{app} pays its workers on time, and its owners do better still. || {name}{app} paga a sus obreros a tiempo, y a sus dueños les va aún mejor.
{name} works day and night, and the profit shows in every yard{tail}. || {name} trabaja de día y de noche, y el beneficio se ve en cada patio{tail}.
{name}{app} gains with every load that leaves its yards. || {name}{app} gana con cada carga que sale de sus patios.
{name} has big yards, big kilns and big ledgers{tail}. || {name} tiene patios grandes, hornos grandes y libros de cuentas grandes{tail}.
{name}{app} makes a good deal of money out of a good deal of smoke. || {name}{app} saca mucho dinero de mucho humo.

[industrial Poor]
{name}{app} burns a great deal of fuel for very little pay. || {name}{app} quema mucho combustible por muy poca paga.
{name} has tired workers, worn tools and thin wages{tail}. || {name} tiene obreros cansados, herramientas gastadas y jornales flacos{tail}.
{name}{app} works long shifts for short coin. || {name}{app} hace turnos largos por moneda corta.
{name} coughs in its own smoke and has little to show for all the labour{tail}. || {name} tose en su propio humo y tiene poco que enseñar por tanto trabajo{tail}.
{name}{app} has owners who profit and workers who do not. || {name}{app} tiene dueños que se lucran y obreros que no.
{name} lives from one shift to the next{tail}. || {name} vive de un turno al siguiente{tail}.
{name}{app} uses its tools until they break and mends them with string. || {name}{app} usa sus herramientas hasta que se rompen y las arregla con cuerda.
{name} offers grime, noise and bad wages{tail}. || {name} ofrece mugre, ruido y malos jornales{tail}.
{name}{app} sends out good goods and takes home bad wages. || {name}{app} despacha buen género y se lleva a casa malos jornales.

[temple Rich]
{name}{app} has gilded icons and well-fed priests. || {name}{app} tiene imágenes doradas y sacerdotes bien alimentados.
{name} receives rich gifts and puts them to fine use{tail}. || {name} recibe ricas ofrendas y les da buen uso{tail}.
{name}{app} burns costly incense and never runs out of candles. || {name}{app} quema incienso caro y nunca se queda sin velas.
{name} holds festivals that pilgrims remember for years{tail}. || {name} celebra fiestas que los peregrinos recuerdan durante años{tail}.
{name}{app} shines with polished brass and fresh paint. || {name}{app} reluce con latón pulido y pintura fresca.
{name} gives generously to the poor and still has plenty left{tail}. || {name} da con generosidad a los pobres y aún le sobra mucho{tail}.
{name}{app} finds a donor for every repair and a patron for every feast. || {name}{app} encuentra un donante para cada arreglo y un mecenas para cada fiesta.
{name} keeps its robes fine and its chests full{tail}. || {name} mantiene finas sus túnicas y llenos sus cofres{tail}.
{name}{app} serves its god in comfort, and the offerings keep coming. || {name}{app} sirve a su dios con holgura, y las ofrendas no dejan de llegar.

[temple Poor]
{name}{app} prays hard and eats little. || {name}{app} reza mucho y come poco.
{name} lights one candle where it would like to light ten{tail}. || {name} enciende una vela donde querría encender diez{tail}.
{name}{app} has robes worn thin and offerings thinner still. || {name}{app} tiene túnicas desgastadas y ofrendas aún más escasas.
{name} shares its last loaf with the pilgrims who pass{tail}. || {name} reparte su última hogaza con los peregrinos que pasan{tail}.
{name}{app} mends its holy things with glue and patience. || {name}{app} repara sus cosas sagradas con cola y paciencia.
{name} keeps the feast days with bread and water{tail}. || {name} celebra las fiestas con pan y agua{tail}.
{name}{app} has more faith than coin. || {name}{app} tiene más fe que moneda.
{name} prays in bare rooms by borrowed candles{tail}. || {name} reza en salas desnudas con velas prestadas{tail}.
{name}{app} relies on alms to keep its lamps burning. || {name}{app} depende de las limosnas para mantener encendidas sus lámparas.

[administrative Rich]
{name}{app} pays its officials well and expects them to be prompt. || {name}{app} paga bien a sus funcionarios y espera de ellos puntualidad.
{name} has handsome offices and clerks in good coats{tail}. || {name} tiene oficinas vistosas y escribientes con buenas casacas{tail}.
{name}{app} signs, seals and stamps in comfort. || {name}{app} firma, sella y registra con comodidad.
{name} keeps its records in polished cabinets{tail}. || {name} guarda sus registros en armarios pulidos{tail}.
{name}{app} never runs short of ink, paper or wax. || {name}{app} nunca carece de tinta, papel ni lacre.
{name} has the best-paid scribes in the land{tail}. || {name} tiene a los escribas mejor pagados de la comarca{tail}.
{name}{app} rules from deep chairs and warm rooms. || {name}{app} gobierna desde sillones hondos y salas caldeadas.
{name} funds its offices from a full treasury{tail}. || {name} financia sus oficinas con una tesorería bien repleta{tail}.
{name}{app} gives its officials fine houses and fine salaries. || {name}{app} da a sus funcionarios buenas casas y buenos sueldos.

[administrative Poor]
{name}{app} has offices with cracked windows and clerks with worn shoes. || {name}{app} tiene oficinas con ventanas agrietadas y escribientes con zapatos gastados.
{name} rations its paper and its patience{tail}. || {name} raciona su papel y su paciencia{tail}.
{name}{app} pays its officials late, and sometimes in thanks. || {name}{app} paga tarde a sus funcionarios, y a veces con agradecimientos.
{name} writes on both sides of every sheet{tail}. || {name} escribe por las dos caras de cada hoja{tail}.
{name}{app} has the stamps and seals, but not the funds to put them to work. || {name}{app} tiene los sellos, pero no los fondos para ponerlos a trabajar.
{name} receives petitioners in a damp room with a cold stove{tail}. || {name} recibe a los peticionarios en una sala húmeda con la estufa apagada{tail}.
{name}{app} makes its clerks bring their own ink. || {name}{app} hace que sus escribientes traigan su propia tinta.
{name} puts off every ruling for lack of funds{tail}. || {name} aplaza cada dictamen por falta de fondos{tail}.
{name}{app} runs official business on a beggar's budget. || {name}{app} lleva los asuntos oficiales con un presupuesto de mendigo.

[harbor Rich]
{name}{app} sees full holds come in and full purses go home. || {name}{app} ve entrar bodegas llenas y volver a casa bolsas llenas.
{name} counts its cargo by the shipload and its coin by the chest{tail}. || {name} cuenta su carga por barcos y su moneda por cofres{tail}.
{name}{app} has shipowners with fine houses facing the water. || {name}{app} tiene armadores con casas elegantes frente al agua.
{name} is where the best ships dock and the best prices are paid{tail}. || {name} es donde atracan los mejores barcos y se pagan los mejores precios{tail}.
{name}{app} unloads silks, spices and wine, and grows fat on the dues. || {name}{app} descarga sedas, especias y vino, y engorda con los derechos.
{name} has captains who spend ashore what the voyage earned{tail}. || {name} tiene capitanes que gastan en tierra lo que ganó el viaje{tail}.
{name}{app} keeps its quays freshly tarred and its warehouses full. || {name}{app} mantiene sus muelles recién embreados y sus almacenes llenos.
{name} grows richer on every tide{tail}. || {name} se enriquece con cada marea{tail}.
{name}{app} keeps chandlers, shipwrights and brokers busy and well paid. || {name}{app} mantiene ocupados y bien pagados a proveedores, carpinteros de ribera y corredores.

[harbor Poor]
{name}{app} has leaky boats and threadbare nets. || {name}{app} tiene barcas con filtraciones y redes raídas.
{name} waits on ships that bring little{tail}. || {name} espera barcos que traen poco{tail}.
{name}{app} sews sails from scraps and caulks hulls with hope. || {name}{app} cose velas con retales y calafatea cascos con esperanza.
{name} lives on small catches and smaller wages{tail}. || {name} vive de capturas pequeñas y jornales menores{tail}.
{name}{app} has dockhands hired by the day and paid when the captain remembers. || {name}{app} tiene estibadores contratados por días y pagados cuando el capitán se acuerda.
{name} hauls cargo for others and keeps only the scraps{tail}. || {name} acarrea carga ajena y se queda solo con las migajas{tail}.
{name}{app} ties up old boats with older rope. || {name}{app} amarra barcas viejas con cuerdas más viejas.
{name} sells fish cheap and buys rope dear{tail}. || {name} vende el pescado barato y compra la cuerda cara{tail}.
{name}{app} watches richer ports take the good cargoes. || {name}{app} ve cómo otros puertos más ricos se llevan las buenas cargas.

[military Rich]
{name}{app} has polished armour and full barracks. || {name}{app} tiene armaduras bruñidas y cuarteles llenos.
{name} arms its soldiers with the best steel{tail}. || {name} arma a sus soldados con el mejor acero{tail}.
{name}{app} drills in new boots and under fresh banners. || {name}{app} se ejercita con botas nuevas y bajo estandartes recién bordados.
{name} pays its soldiers promptly, and they repay it in loyalty{tail}. || {name} paga puntualmente a sus soldados, y ellos se lo devuelven en lealtad{tail}.
{name}{app} feeds its garrison on meat and white bread. || {name}{app} alimenta a su guarnición con carne y pan blanco.
{name} keeps stables full of good horses and stores full of good grain{tail}. || {name} mantiene cuadras llenas de buenos caballos y despensas llenas de buen grano{tail}.
{name}{app} has officers in fine cloaks and sergeants in good leather. || {name}{app} tiene oficiales con capas finas y sargentos con buen cuero.
{name} never runs short of spears, saddles or drums{tail}. || {name} nunca se queda sin lanzas, sillas ni tambores{tail}.
{name}{app} keeps order with a well-fed, well-armed watch. || {name}{app} mantiene el orden con una guardia bien alimentada y bien armada.

[military Poor]
{name}{app} has soldiers in patched coats and rusted mail. || {name}{app} tiene soldados con casacas remendadas y cotas oxidadas.
{name} drills with borrowed spears{tail}. || {name} se ejercita con lanzas prestadas{tail}.
{name}{app} feeds its watch on thin soup and hard bread. || {name}{app} alimenta a su guardia con sopa aguada y pan duro.
{name} has barracks that need mending and pay that comes late{tail}. || {name} tiene cuarteles que necesitan arreglo y una paga que llega tarde{tail}.
{name}{app} stands its watch in worn boots. || {name}{app} hace guardia con botas gastadas.
{name} keeps one good sword among a dozen soldiers{tail}. || {name} guarda una espada buena entre una docena de soldados{tail}.
{name}{app} holds to its orders though the quartermaster has little to give. || {name}{app} cumple sus órdenes aunque el intendente tenga poco que dar.
{name} sells its old gear to buy new bread{tail}. || {name} vende su equipo viejo para comprar pan nuevo{tail}.
{name}{app} marches on empty stomachs and unbroken discipline. || {name}{app} marcha con el estómago vacío y la disciplina intacta.

[noble moderate10]
{name}{app} still bows to precedence at every doorway. || {name}{app} aún respeta la precedencia en cada umbral.
{name} hangs portraits of its ancestors in every hall{tail}. || {name} cuelga retratos de sus antepasados en todas las salas{tail}.
{name}{app} speaks softly, and everyone knows who is related to whom. || {name}{app} habla en voz baja, y todos saben quién es pariente de quién.
{name} keeps a strict order of who sits where{tail}. || {name} guarda un orden estricto de quién se sienta dónde{tail}.
{name}{app} is proud of its crests, its pedigrees and its dogs. || {name}{app} se enorgullece de sus blasones, sus linajes y sus perros.
{name} settles its quarrels with letters and long silences{tail}. || {name} resuelve sus disputas con cartas y largos silencios{tail}.

[merchant moderate10]
{name}{app} bustles with porters, scales and weights. || {name}{app} bulle de mozos de carga, balanzas y pesas.
{name} measures everything twice, once for the buyer and once for the seller{tail}. || {name} lo mide todo dos veces, una para el comprador y otra para el vendedor{tail}.
{name}{app} weighs and wraps goods at every counter. || {name}{app} pesa y envuelve género en cada mostrador.
{name} puts signs, scales and samples out on every doorstep{tail}. || {name} saca letreros, balanzas y muestras a cada puerta{tail}.
{name}{app} argues over weights and measures from dawn till dusk. || {name}{app} discute pesos y medidas del alba al anochecer.
{name} sends its carts out full and takes them back loaded again{tail}. || {name} despacha sus carros cargados y los recibe cargados de nuevo{tail}.

[craftsman moderate10]
{name}{app} rings with hammers and the rasp of saws. || {name}{app} resuena con martillos y el rechinar de las sierras.
{name} lines its streets with half-finished chairs, barrels and cartwheels{tail}. || {name} llena sus calles de sillas, barriles y ruedas de carro a medio hacer{tail}.
{name}{app} trains its apprentices from the age of ten. || {name}{app} forma a sus aprendices desde los diez años.
{name} judges a master by the fit of a joint{tail}. || {name} juzga a un maestro por el ajuste de una junta{tail}.
{name}{app} stamps its guild marks on every handle and hinge. || {name}{app} estampa su marca de gremio en cada mango y cada bisagra.
{name} swaps tools and tricks of the trade over fences{tail}. || {name} intercambia herramientas y trucos del oficio por encima de las vallas{tail}.

[residential moderate10]
{name}{app} [keeps|keep] a lamp lit in every window at dusk. || {name}{app} [mantiene|mantienen] una luz encendida en cada ventana al anochecer.
{name} [is|are] a place of cats on rooftops and bread left to cool on sills{tail}. || {name} [es|son] un lugar de gatos en los tejados y pan enfriándose en los alféizares{tail}.
{name}{app} [knows|know] every neighbour by the sound of a step. || {name}{app} [conoce|conocen] a cada vecino por el sonido de sus pasos.
{name} [fills|fill] with talk across the fences on summer evenings{tail}. || {name} [se llena|se llenan] de charlas por encima de las vallas en las tardes de verano{tail}.

[industrial moderate10]
{name}{app} coughs smoke from a dozen chimneys. || {name}{app} tose humo por una docena de chimeneas.
{name} sends its carts out at dawn, heavy with finished goods{tail}. || {name} manda sus carros al alba, pesados de género acabado{tail}.
{name}{app} keeps its fires fed and its tools sharp. || {name}{app} mantiene alimentados los fuegos y afilada la herramienta.
{name} wakes to the clang of the first shift{tail}. || {name} despierta con el estruendo del primer turno{tail}.
{name}{app} stacks timber, ore and sacks in every yard. || {name}{app} apila madera, mineral y sacos en cada patio.
{name} blackens every house front within a hundred paces{tail}. || {name} ennegrece cada fachada en cien pasos a la redonda{tail}.

[temple moderate10]
{name}{app} walks softly and speaks in whispers. || {name}{app} camina con paso suave y habla en susurros.
{name} keeps a hundred small shrines at its corners{tail}. || {name} guarda un centenar de pequeños altares en sus esquinas{tail}.
{name}{app} smells of wax, oil and old stone. || {name}{app} huele a cera, aceite y piedra vieja.
{name} halts its work for every call to prayer{tail}. || {name} detiene su trabajo a cada llamada a la oración{tail}.
{name}{app} marks the seasons with processions and vigils. || {name}{app} marca las estaciones con procesiones y vigilias.
{name} teaches its children the hymns before the letters{tail}. || {name} enseña a sus niños los himnos antes que las letras{tail}.

[administrative moderate10]
{name}{app} files, copies and countersigns from morning till dusk. || {name}{app} archiva, copia y refrenda de la mañana al anochecer.
{name} sends runners between offices with sealed bundles{tail}. || {name} manda mensajeros entre oficinas con fardos sellados{tail}.
{name}{app} has a form for every request and a clerk for every form. || {name}{app} tiene un impreso para cada petición y un escribiente para cada impreso.
{name} keeps its ledgers of births, deeds and wills in neat rows{tail}. || {name} guarda sus registros de nacimientos, escrituras y testamentos en filas ordenadas{tail}.
{name}{app} hushes its voices in the corridors. || {name}{app} baja la voz en los pasillos.
{name} answers every question with another document{tail}. || {name} responde a cada pregunta con otro documento{tail}.

[harbor moderate10]
{name}{app} listens for the bell of every arriving ship. || {name}{app} atiende a la campana de cada barco que llega.
{name} hauls nets, barrels and sailcloth along its quays{tail}. || {name} arrastra redes, barriles y lona por sus muelles{tail}.
{name}{app} speaks in sailors' words and sailors' oaths. || {name}{app} habla con palabras y juramentos de marineros.
{name} mends nets on every doorstep{tail}. || {name} repara redes en cada umbral{tail}.
{name}{app} reads the weather in the sky before it reads anything else. || {name}{app} lee el tiempo en el cielo antes que cualquier otra cosa.
{name} fills with strangers whenever a ship comes in{tail}. || {name} se llena de forasteros cada vez que atraca un barco{tail}.

[military moderate10]
{name}{app} turns out for roll call at first light. || {name}{app} pasa lista a primera hora.
{name} keeps its spears racked and its boots lined up{tail}. || {name} tiene las lanzas en su soporte y las botas alineadas{tail}.
{name}{app} is run by whistles, watchwords and the sergeant's voice. || {name}{app} se gobierna a golpe de silbatos, contraseñas y la voz del sargento.
{name} marches its recruits up and down until they step as one{tail}. || {name} hace marchar a sus reclutas de un lado a otro hasta que pisan a una{tail}.
{name}{app} salutes its officers, polishes its buckles and sharpens its blades. || {name}{app} saluda a sus oficiales, abrillanta sus hebillas y afila sus hojas.
{name} changes the sentries on the hour, every hour{tail}. || {name} releva a los centinelas a cada hora en punto{tail}.
"""


def _blocks() -> dict[tuple[str, str], list[tuple[str, str]]]:
    """The new sentences of each ``(flavour, wealth)`` pool of ``district_lore.BODIES``."""
    found: dict[tuple[str, str], list[tuple[str, str]]] = {}
    for chunk in TEXT.split("\n["):
        chunk = chunk.strip().removeprefix("[")
        if not chunk:
            continue
        head, _, body = chunk.partition("]")
        flavour, _, wealth = head.partition(" ")
        key = (flavour, "Moderate" if wealth == "moderate10" else wealth)
        found[key] = added_pairs(12, body)
    return found


MORE_12 = _blocks()
