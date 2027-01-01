"""The kinds of notice of a board: original pieces in English and Spanish.

A kind starts with ``= key category voices pay conditions``: the category is ``job``, ``bounty``,
``request`` or ``odd``; the voices (comma separated) are who may post it; the pay is ``errand``,
``small``, ``job``, ``danger``, ``great``, ``fine`` (a bounty that follows the fines), ``kind`` (paid
in kind) or ``none``; the conditions are those of ``notices.tags_of`` (``a|b``, ``!a``, ``-``).
Under it, ``S`` is what it is about (no article, for the titles), ``T`` a text as it is posted and
``X`` a truth that only this kind has. Each line has ``English || Spanish``.

The marks are those of ``notices._Writer``: ``<m|f>`` agrees with the person looked for. The
texts name no one as "I" with a gender, so any voice and any poster can say them.
"""

from __future__ import annotations

JOBS = """
= escort_road job merchant,neighbour,faction job near_land
S escort to {dest} || escolta hasta {dest}
T Two steady people wanted to walk beside a loaded cart to {dest}, {way}. || Se necesitan dos personas de fiar que acompañen un carro cargado hasta {dest}, {way}.
T A traveller with more baggage than courage must reach {dest} {way}. Company sought, the armed kind preferred. || Alguien con más equipaje que valor tiene que llegar a {dest} {way}. Se busca compañía, a ser posible armada.
X The cart carries no trade goods: it carries a person who must not be seen leaving {town}. || En el carro no va mercancía: va alguien a quien no deben ver salir {de_town}.

= escort_sea job merchant,faction job near_sea
S passage guard to {dest} || guardia de travesía hasta {dest}
T A boat sails for {dest} and needs hands who can hold a blade and keep their supper down. || Sale una barca hacia {dest} y hacen falta manos que sepan sostener un arma sin echar la cena por la borda.
T Cargo for {dest} goes by sea. Guards wanted for the crossing, there and back. || Sale carga para {dest} por mar. Se necesita guardia para la travesía, ida y vuelta.
X The last two crossings were attacked by people who knew the hour of sailing, and the pilot sells it. || Las dos últimas travesías las atacó gente que sabía la hora de salida, y quien la vende es el piloto.

= escort_pilgrim job temple,neighbour,plea small worship
S company for a vow || compañía para cumplir un voto
T A vow must be paid at a far shrine before the season turns. Companions wanted who walk slowly and do not mock. || Hay que cumplir un voto en un santuario lejano antes de que cambie la estación. Se buscan acompañantes de paso tranquilo y sin ganas de burla.
T An old pilgrim asks for two sound backs to carry offerings and water on the holy walk. || Un viejo peregrino pide dos buenas espaldas que carguen ofrendas y agua en la caminata santa.

= delivery_parcel job merchant,neighbour,scholar small -
S parcel to be carried || paquete que hay que llevar
T A sealed parcel, not heavy, must reach {someone} beyond {spot}. No questions, no opening. || Un paquete lacrado, poco pesado, debe llegar a manos de {someone}, más allá de {spot}. Sin preguntas y sin abrirlo.
T Someone quick on foot is wanted to take {item} to {someone} and bring back a signed line. || Se busca a alguien de pie ligero que lleve {item} a {someone} y vuelva con dos líneas firmadas.
X The parcel holds a letter of credit, and two parties already know who will carry it. || El paquete guarda una carta de pago, y ya hay dos bandos que saben quién la llevará.

= delivery_news job neighbour,plea,merchant small near
S word to be taken to {dest} || recado para {dest}
T Family in {dest} must hear news before others bring it. A runner with a good memory is sought. || En {dest} hay familia que debe saber una noticia antes de que se la cuenten otros. Se busca quien la lleve y tenga buena memoria.
T A spoken message for {dest}, to be said to one person only and never written down. || Recado de palabra para {dest}, que se dice a una sola persona y no se escribe jamás.

= delivery_beasts job merchant,neighbour job herd|farm|grass|village
S beasts to be driven || ganado que hay que conducir
T Twelve head of stock have to be moved past {spot} to new grazing. Dogs welcome, idlers not. || Hay que llevar doce cabezas de ganado a pastos nuevos pasando por {spot}. Los perros, bienvenidos; los holgazanes, no.
T A drover short of help wants someone who can tell a lame animal from a lazy one. || Un ganadero corto de manos quiere a alguien que distinga una res coja de una perezosa.

= guard_store job merchant,faction,tavern job urban|trade|post
S night guard for a store || guardia de noche para un almacén
T A store full of {good} needs somebody awake from dusk to first light. || Un almacén lleno de {good} necesita a alguien despierto desde el anochecer hasta el alba.
T Locks have failed twice. A watchman is wanted who sleeps only by day. || Las cerraduras han fallado dos veces. Se necesita quien vele de noche y duerma solo de día.
X The thief has a key: it is the owner's own relative, and the guard is meant to be the witness that clears the family. || Quien roba tiene llave: es de la propia familia, y el guardia está ahí para ser el testigo que la deje limpia.

= guard_feast job faction,neighbour,tavern small feast
S order at {feast} || orden en «{feast}»
T Cool heads wanted to stand about during {feast} and stop quarrels before the benches fly. || Se necesitan cabezas frías que estén por allí durante «{feast}» y corten las riñas antes de que vuelen los bancos.
T Last year {feast} ended with broken teeth. This year there will be paid stewards. || El año pasado «{feast}» acabó con dientes rotos. Este año habrá vigilantes pagados.

= feast_hands job neighbour,faction,temple small feast
S hands before {feast} || manos antes de «{feast}»
T Ropes, tables, lamps and benches must be ready before {feast}. Strong arms and patient ones both welcome. || Cuerdas, mesas, faroles y bancos tienen que estar listos antes de «{feast}». Valen brazos fuertes y también pacientes.
T The preparations for {feast} are behind. Anyone who can sew, carry or carve may apply. || Los preparativos de «{feast}» van con retraso. Puede presentarse quien sepa coser, cargar o tallar.
X Part of the money for the feast is gone, and whoever keeps the accounts hopes the helpers will not count. || Falta parte del dinero de la fiesta, y quien lleva las cuentas confía en que la ayuda no sepa contar.

= labour_wall job decree,watch,faction small walls
S labour on the walls || jornaleros para la muralla
T Stones have loosened along the wall. Masons and carriers taken on by the day. || Se han soltado piedras de la muralla. Se toman canteros y porteadores a jornal.
T The wall ditch is choked with rubbish. Diggers wanted, shovels lent. || El foso está cegado de basura. Se buscan cavadores; las palas se prestan.

= labour_harvest job neighbour,merchant small farm|plains|village
S harvest hands || jornaleros para la cosecha
T The fields will not wait. Cutters and binders taken on, dinner in the field. || El campo no espera. Se admiten segadores y atadores, con la comida en el tajo.
T One family cannot bring in its crop alone this year. Honest labour sought. || Una familia no puede recoger sola la cosecha este año. Se busca gente trabajadora y honrada.

= labour_mine job merchant,faction,decree job mine
S work below ground || trabajo bajo tierra
T A gallery must be shored before anyone digs again. Those who fear the dark need not ask. || Hay que apuntalar una galería antes de que nadie vuelva a picar. Quien tema a la oscuridad que no pregunte.
T Pickmen wanted for a new face. Lamps provided, boots not. || Se necesitan picadores para un frente nuevo. Lámparas incluidas; botas, no.
X The gallery broke into old workings, and the owner wants them explored before anyone official hears. || La galería ha dado con labores antiguas, y el dueño quiere explorarlas antes de que se entere la autoridad.

= labour_docks job merchant,faction small port|harbour
S porters on the quay || mozos de carga en el muelle
T A ship must be emptied between two tides. Every back counts. || Hay que vaciar un barco entre dos mareas. Toda espalda cuenta.
T Barrels, bales and one very heavy crate to unload. Fair pay for care. || Toneles, fardos y una caja pesadísima que descargar. Se paga bien el cuidado.

= labour_timber job merchant,neighbour small forest|wood
S woodcutters || leñadores
T Firewood is short. Cutters wanted for the marked trees only. || Falta leña. Se buscan leñadores, solo para los árboles marcados.
T A fallen giant lies across the track and someone must saw it up. || Un árbol enorme ha caído sobre la senda y alguien tiene que serrarlo.

= labour_well job neighbour,decree,temple small -
S cleaning a well || limpieza de un pozo
T Something has fouled the water of a well. A thin and fearless person wanted on the end of a rope. || Algo ha estropeado el agua de un pozo. Se busca persona menuda y valiente para colgar de una cuerda.
T A cellar floods every night for no reason anyone can find. Labour and wits wanted. || Un sótano se inunda cada noche sin que nadie sepa por qué. Se piden brazos e ingenio.

= guide job merchant,scholar,neighbour job forest|mountain|swamp|desert|tundra|underground
S guide into the wild || guía para salir al monte
T A guide is wanted who knows the paths past {spot} and will admit it when lost. || Se busca guía que conozca los senderos de más allá de {spot} y reconozca cuándo se ha perdido.
T Three days out and back, with a stranger who carries too many instruments. || Tres días de ida y vuelta con un forastero que carga demasiados instrumentos.

= teach_letters job merchant,neighbour,plea small urban|faith|learning
S a patient teacher || maestro con paciencia
T A child of the house must learn letters before spring. The last two teachers gave up. || Una criatura de la casa tiene que aprender las letras antes de la primavera. Los dos últimos maestros se rindieron.
T Somebody who writes a clear hand is needed to copy accounts for a few weeks. || Se necesita quien tenga buena letra para copiar cuentas durante unas semanas.

= nurse job plea,temple,neighbour small -
S someone to sit with the sick || alguien que vele a un enfermo
T A sickbed needs watching at night. No physician's skill asked, only that you stay awake. || Hay que velar de noche a un enfermo. No se pide ciencia de médico, solo no dormirse.
T An old man wants someone to read to him and to notice if he stops breathing. || Un anciano quiere que alguien le lea y avise si deja de respirar.

= recruit_watch job watch,decree job urban|fort|walls !noenf
S recruits for the watch || reclutas para la guardia
T The watch is short of boots to fill. Sober applicants of either sex may present themselves. || La guardia tiene botas sin dueño. Pueden presentarse hombres y mujeres que lleguen sobrios.
T Night rounds need a third pair of eyes. A short trial before any oath. || Las rondas de noche necesitan otro par de ojos. Hay un periodo de prueba antes del juramento.

= caravan_hands job merchant,faction job trade|post|crossroads
S hands for the next caravan || gente para la próxima caravana
T The caravan leaves when it is full. Loaders, cooks and one good liar for the tolls. || La caravana sale cuando esté completa. Hacen falta cargadores, cocineros y alguien que mienta bien en los peajes.
T A wagon master wants drivers who can mend a wheel by moonlight. || Un jefe de caravana quiere carreteros que sepan arreglar una rueda a la luz de la luna.

= pest job neighbour,tavern,merchant small -
S vermin to be cleared || plaga que limpiar
T Something with teeth lives under the floor and it has company. Bring your own courage. || Bajo el suelo vive algo con dientes, y no está solo. El arrojo lo trae cada cual.
T {animal} in the loft, and the family will not go up. A firm hand wanted. || Hay {animal} en el desván y la familia no se atreve a subir. Se busca mano firme.

= dive job merchant,neighbour job water|coast|river
S a strong swimmer || alguien que nade bien
T {item} went into the water near {spot}. A diver is wanted before the mud takes it. || {item} cayó al agua cerca de {spot}. Se busca quien bucee antes de que se lo trague el fango.
T A net, an anchor and a secret lie at the bottom. Good lungs paid by the dive. || En el fondo hay una red, un ancla y algo más. Se pagan buenos pulmones por cada zambullida.

= demolish job decree,merchant,neighbour job urban|old
S pulling down an old house || derribo de una casa vieja
T A house leans over the lane and must come down before it chooses its own day. || Una casa se inclina sobre la calle y hay que tirarla antes de que elija ella el día.
T Walls to knock through and a sealed room nobody remembers. Labourers wanted. || Hay tabiques que derribar y un cuarto tapiado que nadie recuerda. Se buscan peones.
X Inside there is a room walled up on purpose, and two families would pay to keep it so. || Dentro hay un cuarto tapiado a propósito, y dos familias pagarían por que siguiera así.
"""

BOUNTIES = """
= wanted_thief bounty watch,decree fine crime
S {target} || {target}
T Wanted: {target}, called "{alias}", to answer before the law for this offence: {lcrime}. Last seen near {spot}. || Se busca a {target}, alias «{alias}», para que responda ante la ley por este delito: {lcrime}. Última vez que se <le|la> vio: cerca de {spot}.
T {target} has not appeared to answer a charge ({lcrime}). Whoever brings <him|her> in unharmed will be paid. || {target} no ha comparecido por una acusación ({lcrime}). Se pagará a quien <lo|la> entregue sin daño.

= wanted_fled bounty watch,decree fine crime
S runaway from justice || <fugado|fugada> de la justicia
T {target} slipped the lock before sentence. The charge was this: {lcrime}. Look for {mark}. || {target} burló el cerrojo antes de la sentencia. Se <le|la> acusaba de esto: {lcrime}. Señas: {mark}.
T Reward for news or person of {target}, fled after being accused. Offence: {lcrime}. Known by {mark}. || Recompensa por noticias o por la persona de {target}, <huido|huida> tras la acusación. Delito: {lcrime}. Se <le|la> reconoce por {mark}.

= wanted_victim bounty plea,merchant,neighbour fine crime
S the one who wronged this house || quien agravió a esta casa
T This house has suffered and the law is slow. Find {target} and bring <him|her> before the judge. Offence: {lcrime}. || Esta casa ha sufrido y la justicia va despacio. Que alguien encuentre a {target} y <lo|la> lleve ante el juez. Delito: {lcrime}.
T Private reward for {target}, to be handed to the law and to no one else. What was done: {lcrime}. || Recompensa particular por {target}, para entregar a la justicia y a nadie más. Lo que hizo: {lcrime}.
X The poster does not mean to hand anyone to the law: a cart and a quiet road are already arranged. || Quien ofrece el dinero no piensa entregar a nadie a la justicia: ya tiene preparado un carro y un camino discreto.

= wanted_unknown bounty watch,merchant,neighbour fine crime
S the unknown offender || quien lo hizo
T Nobody knows the name. The deed is known: {lcrime}, near {spot}. Pay for a name with proof. || Nadie sabe el nombre. El hecho sí se sabe: {lcrime}, cerca de {spot}. Se paga por un nombre con pruebas.
T Somebody saw what happened by {spot} on the night of the offence ({lcrime}) and has kept quiet. There is money for speaking. || Alguien vio lo que pasó junto a {spot} la noche del delito ({lcrime}) y se ha callado. Hay dinero por hablar.

= beast_wolf bounty neighbour,decree,merchant danger wild forest|mountain|cold|plains|grass
S the beast of {spot} || la bestia de {spot}
T {beast} has taken stock near {spot}. Paid on sight of the hide. || {beast} se está llevando ganado cerca de {spot}. Se paga contra entrega de la piel.
T Keep the children in. {beast} prowls by {spot} and has grown bold. || Que no salgan los niños. {beast} ronda {spot} y ha perdido el miedo.
X It is not hunting for pleasure: its own ground past the hill has been cleared by someone who wants that land. || No caza por gusto: alguien que codicia esas tierras ha arrasado su guarida al otro lado del cerro.

= beast_raid bounty neighbour,merchant,plea job wild
S a raider of yards || un saqueador de corrales
T {raider} comes by night and leaves feathers and tears. Whoever ends it eats at our table besides. || {raider} viene de noche y deja plumas y llantos. Quien acabe con esto, además, come en nuestra mesa.
T Traps have failed against {raider}. Someone cleverer than a trap is sought. || Las trampas no han podido con {raider}. Se busca a alguien más listo que una trampa.
X There is no animal at the yard at night: a hungry neighbour makes the tracks with a carved foot. || Al corral no entra ningún animal: las huellas las hace con una pata tallada alguien del vecindario que pasa hambre.

= beast_water bounty merchant,neighbour,decree danger wild coast|river|water|swamp
S what lurks in the water || lo que acecha en el agua
T Nets torn, a dog gone, and {wbeast} seen near {water}. Boat provided. || Redes rotas, un perro desaparecido y {wbeast} a la vista cerca de {water}. Se presta la barca.
T Nobody will go near {water} since {wbeast} was seen there. Clear the water and be paid. || Nadie se acerca a {water} desde que se vio allí {wbeast}. Se paga a quien limpie el agua.

= beast_den bounty decree,watch,faction great wild forest|mountain|desert|tundra|underground|swamp
S a den to be cleared || una guarida que limpiar
T {beast} has its den beyond {spot} and two travellers have not come home. Only serious hunters. || {beast} tiene su guarida más allá de {spot} y dos caminantes no han vuelto. Solo cazadores de verdad.
T A great reward for the end of {beast}. Those who went before are not to be asked about. || Gran recompensa por acabar con {beast}. Más vale no preguntar por los que lo intentaron antes.
X The travellers were not killed by any animal: they were robbed, and the story of the den keeps people off that path. || A los caminantes no los mató ningún animal: los asaltaron, y el cuento de la guarida aleja a la gente de ese sendero.

= deserters bounty watch,decree fine war_now|fort
S deserters || desertores
T Soldiers who left their post are hiding near {spot}. A sum for each one delivered alive. || Hay soldados que abandonaron su puesto escondidos cerca de {spot}. Se paga por cada uno entregado vivo.
T {target} walked away from the colours with a comrade's pay. Look for {mark}. || {target} abandonó la bandera con la paga de un compañero. Señas: {mark}.
X They ran after being ordered to burn a village, and they still carry the written order. || Huyeron tras recibir la orden de quemar una aldea, y aún guardan la orden escrita.

= spy bounty decree,watch great war_now
S a spy of {foe} || un espía {de_foe}
T Someone counts our stores and our guards for {foe}. Pay for the name, more for the letters. || Alguien cuenta nuestras reservas y nuestros guardias para {foe}. Se paga por el nombre y más por las cartas.
T Loose talk helps {foe}. Report the stranger who asks how deep the wells are. || Las lenguas sueltas sirven a {foe}. Avisen de todo forastero que pregunte lo hondos que son los pozos.
X The spy is somebody born here, well liked, whose family is held on the other side. || Quien espía nació aquí, cae bien a todos y tiene a su familia retenida al otro lado.

= outlaws bounty merchant,faction,decree great road|crossroads|post|trade|near
S robbers on the road || salteadores del camino
T Armed people wait by {spot} and take what passes. A purse for each one stopped. || Hay gente armada junto a {spot} que se queda con todo lo que pasa. Una bolsa por cada uno que caiga.
T Three carts stripped in a month. The traders have pooled their coin. || Tres carros desvalijados en un mes. Los mercaderes han juntado el dinero.
"""

REQUESTS = """
= find_item request neighbour,plea,merchant,scholar small -
S {item} gone missing || el paradero de {item}
T {item} has been missing since the last market. Returned whole, no questions asked. || Falta {item} desde el último mercado. A quien lo devuelva entero no se le preguntará nada.
T Lost between home and {spot}: {item}. It matters more than it looks. || Se ha perdido entre la casa y {spot} {item}. Importa más de lo que parece.
X It was not lost: it was pawned by someone of the same house who cannot redeem it. || No se ha perdido: lo empeñó alguien de la misma casa que no puede recuperarlo.

= find_person request plea,widow,neighbour job -
S {kin} who did not come home || {kin} que no ha vuelto
T {kin} went out past {spot} and has not come back. Any news, good or bad. || {kin} salió más allá de {spot} y no ha regresado. Cualquier noticia, buena o mala.
T Has anyone seen {kin} of this house? Gone nine nights, known by {mark}. || ¿Alguien ha visto a {kin} de esta casa? Falta hace nueve noches y se reconoce por {mark}.
X The one who is missing left on purpose and is alive, and would pay more to stay lost. || Quien falta se fue porque quiso, está con vida y pagaría más por que no lo encuentren.

= legend_relic request scholar,temple,neighbour great legend
S what the old tale of {place} left behind || lo que dejó la vieja historia {de_place}
T Those who know the old tale of {place} know something was left there. Whoever brings it will be paid without haggling. || Quien conozca la vieja historia {de_place} sabe que algo quedó allí. A quien lo traiga se le paga sin regatear.
T Wanted: proof of the story told about {place}, an object if there is one, a witness if not. || Se busca prueba de lo que se cuenta {de_place}: un objeto, si lo hay, y si no, un testigo.
X The poster already has half of it and needs a stranger to take the other half from its present keeper. || Quien paga ya tiene la mitad y necesita que un extraño le arrebate la otra a quien la guarda.

= legend_truth request scholar,neighbour small legend
S the truth about {place} || la verdad sobre {place}
T A writer of records will pay for any old account of {place} that has not been told a hundred times. || Quien escribe la crónica paga por cualquier relato antiguo sobre {place} que no se haya repetido cien veces.
T Grandparents' versions of what happened at {place} wanted. Bring them before they are forgotten. || Se buscan las versiones de los abuelos sobre lo que pasó en {place}. Tráiganlas antes de que se olviden.

= ingredient request tavern job tavern
S {dish} for the kitchen || {dish} para la cocina
T The kitchen of {tavern} wants {dish}, fresh and in quantity. No substitutes. || En la cocina {de_tavern} quieren {dish}, sin escatimar. No valen sustitutos.
T {tavern} will pay well for {dish} before the next great supper. || {tavern} paga bien por {dish} antes de la próxima gran cena.
X A guest of rank asked for the dish, and the last cook who failed to serve it lost more than the job. || El plato lo pide un comensal poderoso, y quien cocinaba antes perdió algo más que el puesto por no servirlo.

= lost_caravan request merchant,faction great buys
S the overdue caravan of {good} || la caravana de {good} que no llega
T A caravan bringing {good} is nine days late. Find the carts, the drivers or what remains. || Una caravana que traía {good} lleva nueve días de retraso. Que se encuentren los carros, los carreteros o lo que quede.
T No {good} has arrived and the last word came from near {spot}. Paid for the load recovered. || No llega el cargamento de {good}, y las últimas noticias venían de cerca de {spot}. Se paga por la carga recuperada.
X The wagon master sold the load on the way and is drinking it two valleys over. || Quien mandaba la caravana vendió la carga por el camino y se la está bebiendo dos valles más allá.

= deliver_message request neighbour,plea,scholar small -
S a letter that must not be seen || una carta que nadie debe ver
T A letter for {someone}, to be put in the hand and nowhere else. || Una carta para {someone}, que se entrega en mano y no se deja en ningún otro sitio.
T Words must reach {someone} without the household knowing. A discreet person is asked for. || Unas palabras deben llegar a {someone} sin que la casa se entere. Se pide discreción.

= investigate_noise request neighbour,temple,tavern small -
S noises by night || ruidos de noche
T Knocking from {spot} every night after the second watch. Someone to sit up and find out. || Cada noche, pasada la medianoche, hay golpes en {spot}. Se busca quien trasnoche y averigüe qué es.
T Lights move where nobody lives. Paid for an explanation that can be believed. || Hay luces donde no vive nadie. Se paga por una explicación creíble.
X Someone is tunnelling by night towards a cellar full of another's goods. || Alguien cava de noche un túnel hacia un sótano lleno de género ajeno.

= investigate_theft request merchant,temple,faction job urban|trade|worship
S things that vanish || cosas que desaparecen
T Small sums and one heirloom have gone from a locked chest. A clear head wanted, not a loud one. || De un arcón cerrado han volado monedas sueltas y una joya de familia. Se busca cabeza fría, no voces.
T Stock goes missing though every door is barred. Find how, then who. || Falta género aunque todas las puertas estén atrancadas. Primero cómo, luego quién.
X The poster takes it and needs an outsider to accuse the apprentice. || Se lo lleva quien pone el anuncio, que necesita a alguien de fuera que acuse al aprendiz.

= investigate_death request plea,widow,faction great urban|village|post|fort
S a death that was called an accident || una muerte que llaman accidente
T A fall, they said. This house does not believe it. Paid for the truth, whatever it is. || Dijeron que fue una caída. En esta casa no lo creemos. Se paga por la verdad, sea cual sea.
T Questions asked about a drowning are not welcome, so ask them well. || Preguntar por cierto ahogado no está bien visto: pregunten con tino.

= recover_debt request merchant,faction job urban|trade|craft
S a debt to be collected || una deuda por cobrar
T A sum long overdue from {someone}. Persuasion only: broken bones cannot pay. || Hay un dinero que {someone} debe desde hace tiempo. Solo persuasión: con los huesos rotos no se paga.
T Paper in order, debtor slippery. A share of what is recovered. || El pagaré está en regla y quien debe es escurridizo. Se da parte de lo cobrado.
X The paper is forged, and the debtor's only fault is owning a house the poster wants. || El pagaré es falso, y la única falta del deudor es tener una casa que el acreedor codicia.

= recover_heirloom request plea,neighbour,merchant job -
S {item} sold by mistake || {item} que se vendió por error
T {item} left this house in a sale that should never have been. It will be bought back fairly. || De esta casa salió {item} en una venta que no debió hacerse. Se recompra a precio justo.
T A dead mother's wish: that {item} come home. Ask among pedlars. || Última voluntad de una madre: que {item} vuelva a casa. Pregunten a los buhoneros.

= herbs request temple,neighbour,plea small forest|mountain|swamp|plains|valley|grass
S healing plants || plantas que curan
T Fever in two houses and the shelf is bare. Roots and bark needed from beyond {spot}. || Hay fiebre en dos casas y el estante está vacío. Se necesitan raíces y cortezas de más allá de {spot}.
T Gatherers wanted who know the good leaf from the one that only looks like it. || Se buscan recolectores que distingan la hoja buena de la que solo lo parece.

= scholar_copy request scholar,temple small learning|faith|urban
S an inscription to be copied || una inscripción que copiar
T Carved words near {spot} are wearing away. A careful copy is worth coin. || Las letras talladas cerca de {spot} se están borrando. Una buena copia se paga.
T Wanted: rubbings, sketches or memory of the marks on the old stone. || Se buscan calcos, dibujos o recuerdos de las marcas de la piedra vieja.
X The marks give the bounds of an old grant, and the reading would move who owns a third of the fields. || Las marcas fijan los lindes de una concesión antigua, y leerlas cambiaría de dueño un tercio de los campos.

= witness request watch,neighbour,merchant small crime
S a witness || un testigo
T Who passed {spot} on the night of the trouble? Honest memory is paid and protected. || ¿Quién pasó por {spot} la noche del alboroto? La memoria honrada se paga y se protege.
T A neighbour stands accused. Anyone who can say where <he|she> was that evening, come forward. || Hay una persona del vecindario acusada. Quien sepa dónde estaba esa noche, que dé un paso al frente.

= heir request decree,scholar job urban|old
S an heir || quien herede
T A house stands empty and its heir is unheard of. Bring {someone}, or proof that no one of that name lives. || Una casa está vacía y de quien la hereda no se sabe nada. Traigan a {someone} o la prueba de que ya no vive.
T Seeking kin of the late owner, last heard of far off. Papers will be asked for. || Se busca pariente del difunto dueño, del que no hay noticias desde hace años. Se pedirán papeles.

= envoy request decree,faction job near court|city|capital|villa|council|monarchy|republic
S a go-between || un intermediario
T A talk with people from {dest} has stalled. Someone neither side knows is wanted to carry offers. || Las conversaciones con gente de {dest} se han atascado. Se busca a alguien que ningún bando conozca para llevar propuestas.
T Tactful person sought to deliver a gift to {dest} and report how it is received. || Se busca persona con tacto que entregue un regalo en {dest} y cuente cómo lo reciben.
X The gift is meant to be refused: the insult is the excuse somebody needs. || El regalo está pensado para que lo rechacen: el desaire es la excusa que alguien necesita.

= levy request decree,watch kind war_now
S names for the levy || nombres para la leva
T By order, every third house gives one able body to march against {foe}. Volunteers are fed first. || Por orden superior, una de cada tres casas aporta una persona útil para marchar contra {foe}. A quien se apunte se le da de comer antes.
T The muster against {foe} lacks cooks, smiths and carters as much as spears. || A la leva contra {foe} le faltan cocineros, herreros y carreteros tanto como lanzas.

= war_supplies request decree,watch job war_now
S supplies for the war || pertrechos para la guerra
T Blankets, salt and horseshoes bought for the campaign against {foe}. Fair weight or none. || Se compran mantas, sal y herraduras para la campaña contra {foe}. Peso justo o nada.
T Carters wanted to reach the lines. The road is not safe and the pay says so. || Se buscan carreteros que lleguen hasta las líneas. El camino no es seguro y la paga lo reconoce.
"""

ODDITIES = """
= lost_cat odd neighbour,child small -
S a lost cat || un gato perdido
T Our cat is grey, fat and rude. Answers to nothing. Last seen going towards {spot}. || Nuestro gato es gris, gordo y maleducado. No responde a ningún nombre. Iba camino de {spot}.
T Lost: a ginger cat with half an ear. He owes nobody anything and we want him back. || Se ha perdido un gato rojizo con media oreja. No debe nada a nadie y queremos que vuelva.
X The cat wears a collar with something sewn into it that two people are searching for. || El gato lleva un collar con algo cosido que ya buscan dos personas.

= lost_dog odd child,neighbour kind -
S a lost dog || un perro perdido
T If you see a brown dog who is afraid of hats, please bring him. He is all we have to play with. || Si ven un perro canelo que tiene miedo a los sombreros, tráiganlo, por favor. No tenemos con quién más jugar.
T A dog with one white paw did not come to supper. He likes cheese. || Un perro con una pata blanca no ha venido a cenar. Le gusta el queso.

= lonely_heart odd anon,neighbour none -
S a companion for the winter || compañía para el invierno
T Person of sound teeth and modest roof seeks another to share both fire and silence. || Persona con buenos dientes y techo modesto busca otra con quien compartir lumbre y silencios.
T To whoever smiled by {spot} on market day: the smile was noticed. Come back. || Para quien sonrió junto a {spot} el día de mercado: la sonrisa no pasó inadvertida. Vuelve.
X The note is a signal between two people of feuding houses, and one of the families has begun to read it. || El anuncio es una señal entre dos personas de casas enemistadas, y una de las familias ya ha empezado a leerlo.

= poem odd anon none -
S some verses || unos versos
T "The kettle sings, the roof lets rain, / I owe the baker once again." || «Canta la olla, gotea el tejado, / y al panadero le debo lo pasado».
T "Go lightly, you who read this board: / the moon is free, the bread is not." || «Pisa despacio, lector del tablón: / la luna es gratis, el pan no».
T "I planted beans where love had been. / The beans, at least, came up." || «Planté habas donde hubo amor. / Las habas, al menos, salieron».
X The first letters of the verses hung this month spell a meeting place and a night. || Las primeras letras de los versos colgados este mes forman un lugar de reunión y una noche.

= for_sale odd merchant,neighbour none -
S {item} for sale || venta de {item}
T To be sold: {item}. Little used, reason for selling not to be discussed. || Se vende {item}. Poco uso; el motivo de la venta no se discute.
T Offered to the first fair bidder: {item}, and a chair that only rocks on one side. || Se ofrece al primer precio justo {item}, con una silla que solo se mece de un lado.

= found_item odd neighbour,tavern,temple none -
S something found || un hallazgo
T Found by {spot}: {item}. Describe it well and it is yours. || Se ha encontrado junto a {spot} {item}. Quien lo describa bien se lo lleva.
T Somebody left {item} behind and has not asked. It will be kept one month. || Alguien olvidó {item} y no ha preguntado. Se guarda un mes.
X The thing was taken from a dead man, and whoever claims it will have to say how they know it. || El objeto se le quitó a un muerto, y quien lo reclame tendrá que explicar de qué lo conoce.

= apology odd anon,neighbour none -
S a public apology || disculpas en público
T What was said about the neighbour's bread was untrue and said in drink. This is written sober. || Lo que se dijo del pan de la casa vecina era falso y fruto del vino. Esto se escribe en ayunas.
T To the owner of the hen: regrets, sincerely. The hen was delicious. || A quien tenía una gallina: lo sentimos de corazón. Estaba muy rica.

= challenge odd neighbour,anon none -
S a challenge || un reto
T Whoever claims to throw stones farther than this hand, meet by {spot} and bring a wager. || Quien presuma de tirar piedras más lejos que esta mano, que acuda junto a {spot} con su apuesta.
T A contest of riddles is open to all. The loser buys for the whole table. || Queda abierto a todos un duelo de acertijos. Quien pierda invita a la mesa entera.

= complaint odd neighbour none -
S a complaint || una queja
T Whoever keeps the rooster that sings at midnight is asked to have a word with it. || Se ruega a quien tenga el gallo que canta a medianoche que hable seriamente con él.
T The smell from a certain cellar has been noticed by all. This is the last polite notice. || El olor de cierto sótano ya lo ha notado todo el mundo. Este es el último aviso amable.
X The complaint hides something far worse next door, which the writer knows and dares not name. || La queja esconde algo mucho peor en la casa de al lado, que quien escribe conoce y no se atreve a nombrar.

= child_wanted odd child kind -
S a player for a game || alguien para jugar
T We are one short for the game. Grown people may come if they accept the rules. || Nos falta uno para el juego. Las personas mayores pueden venir si aceptan las reglas.
T Wanted: someone tall to get our ball off a roof. || Se busca alguien alto que baje nuestra pelota de un tejado.

= blessing odd temple none worship
S a day of prayer || un día de rogativas
T All are asked to come and pray for good weather. Those who prayed for rain last time are asked to agree first. || Se pide a todos que acudan a rogar por buen tiempo. A quienes pidieron lluvia la otra vez se les ruega que antes se pongan de acuerdo.
T A candle will be lit for every absent name left at the door. || Se encenderá una vela por cada nombre de ausente que se deje en la puerta.

= tonic odd merchant,anon none -
S a wondrous tonic || un tónico prodigioso
T Restores hair, courage and lost appetite. One flask per household, no refunds. || Devuelve el pelo, el valor y el apetito. Un frasco por casa y sin devoluciones.
T Learn to sleep soundly in three lessons. The first is free and very dull. || Aprenda a dormir de un tirón en tres lecciones. La primera es gratis y aburridísima.
X The seller left two customers very ill in another town and has changed names since. || Quien lo ofrece dejó muy enfermos a dos clientes en otro pueblo y desde entonces usa otro nombre.
"""

KIND_BLOCKS = (JOBS, BOUNTIES, REQUESTS, ODDITIES)
