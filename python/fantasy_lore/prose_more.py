"""More phrases for the labels of the tables of the generators (content version 11).

Every label of a table of ``prose_en`` / ``prose_es`` has its old phrase and, from content
version 11, two more that say the same thing in other words (the same dice result, the same slot
of the sentence, the same grammar). Which of the three a settlement uses is a stable hash of the
settlement and of the name of the table, so it is the same for every label of a table in one
settlement (the Spanish fortification texts rely on it to name a shop that is also a service
once) and no random stream is used. Before version 11 only the old phrase is used.

One block a table: ``[NAME]`` (the name of the table without ``_EN``/``_ES``), then one line a
phrase, ``Label | English || Español``; a table that exists in one language only (the Spanish
``FORTIFICATION_FEATURES`` and ``FORTIFICATION_PROVISIONS``) has an empty English part.
"""

from __future__ import annotations

from collections.abc import Mapping

from . import prose_en, prose_es
from .content import PROSE_FROM, current, settlement_key, stable_pick

_BLOCKS = """
[TRADING_POST_VISITORS]
Desert | visitors are very rare || los visitantes son rarísimos
Desert | almost nobody stops here || casi nadie se detiene aquí
Groups | a few small parties pass through now and then || de tarde en tarde pasan pequeños grupos
Groups | only the odd small group stops by || solo se deja ver algún grupo pequeño de vez en cuando
Clusters | strangers arrive nearly every day || casi cada día se ven forasteros
Clusters | there are fresh arrivals almost daily || casi a diario aparecen viajeros nuevos
Crowds | plenty of people pass through all the time || a todas horas pasa mucha gente por allí
Crowds | a great many people come through constantly || recibe un gran número de personas con frecuencia
Masses | it is forever crowded with people coming and going || está siempre abarrotado de gente que entra y sale
Masses | there is a constant bustle of people || hay un trasiego constante de gente

[TRADING_POST_CONDITION]
Ramshackle | is rickety and nearly falling apart || está en ruinas y casi se cae a pedazos
Ramshackle | is a rundown wreck, close to collapse || está maltrecho y a punto de derrumbarse
Poor | is grimy and in bad repair || está mugriento y descuidado
Poor | is filthy and neglected || está sucio y deteriorado
Decent | is tidy and plainly decorated || está aseado y sencillamente decorado
Decent | is clean and simply adorned || está limpio y con una decoración austera
Good | is in good order || se mantiene en buen estado
Good | is looked after with care || está bien conservado
Immaculate | is spotless || está reluciente
Immaculate | looks flawless || se muestra impoluto

[TRADING_POST_ATTITUDE]
Hostile | its people treat visitors with hostility || sus habitantes tratan con hostilidad a los visitantes
Hostile | its people are openly hostile toward strangers || sus habitantes reciben con hostilidad a los forasteros
Unfriendly | its people are cold, wary and fearful || sus habitantes son fríos, recelosos y miedosos
Unfriendly | its people are surly, distrustful and afraid || sus habitantes son huraños, desconfiados y asustadizos
Neutral | its people are aloof, though they can be agreeable || sus habitantes son reservados, aunque pueden ser amables
Neutral | its people keep their distance, though they can be kind || sus habitantes guardan las distancias, aunque saben ser agradables
Friendly | its people are warm and hospitable || sus habitantes son cordiales y hospitalarios
Friendly | its people are kind and make visitors welcome || sus habitantes son afables y acogedores
Open | its people are frank and rejoice when visitors arrive || sus habitantes son francos y se alegran con la llegada de visitantes
Open | its people are outgoing and cheer the arrival of visitors || sus habitantes son abiertos y festejan la llegada de forasteros

[VILLAGE_PRODUCTION]
Agriculture | makes its living mainly from farming, grain and crops || se sostiene sobre todo con la agricultura y sus cosechas
Agriculture | depends chiefly on tilling the land and its harvests || vive principalmente del cultivo de la tierra y del grano
Livestock | makes its living mainly from herds and the keeping of animals || se gana la vida sobre todo con los rebaños y la cría de animales
Livestock | depends chiefly on pastoralism and livestock || depende sobre todo del pastoreo y del ganado
Mining | makes its living mainly from mines and the digging of ore || se gana la vida sobre todo con las minas y la extracción de mineral
Mining | depends chiefly on mining and the working of its ore || depende sobre todo de la explotación minera y del mineral
Forestry | makes its living mainly from the woods, timber and firewood || se gana la vida sobre todo con el bosque, la madera y la leña
Forestry | depends chiefly on logging and the wood it cuts || depende sobre todo de la tala y de la madera
Fishing | makes its living mainly from fishing and the bounty of the water || se gana la vida sobre todo con la pesca y los recursos del agua
Fishing | depends chiefly on the catch from its waters || depende sobre todo de lo que dan las aguas y de la pesca
Crafting | makes its living mainly from craftsmanship and turns out handmade goods || se gana la vida sobre todo con el oficio artesano y fabrica productos hechos a mano
Crafting | depends chiefly on its workshops and artisan wares || depende sobre todo de sus talleres y de las mercancías artesanales

[VILLAGE_DEMOGRAPHICS]
Homogeneous | The community is uniform, sharing one prevailing culture. || La comunidad es uniforme y comparte una sola cultura predominante.
Homogeneous | Everyone in the community shares the same dominant culture. || Toda la comunidad comparte la misma cultura dominante.
Mostly Homogeneous | The community is largely uniform, with a split of about 80/20. || La comunidad es en su mayor parte homogénea, repartida en torno al 80/20.
Mostly Homogeneous | The community is mostly of one kind, divided around 80/20. || La comunidad es casi homogénea, con una proporción aproximada de 80/20.
Mixed | Several cultures share the community. || En la comunidad coexisten varias culturas.
Mixed | Different cultures live together in the community. || Varias culturas comparten la vida de la comunidad.
Diverse | The community is varied and draws together many different origins. || La comunidad es variada y agrupa procedencias muy distintas.
Diverse | The community is diverse, with people of many different backgrounds. || La comunidad es diversa, con gentes de orígenes muy distintos.
Highly Diverse | The community is extremely diverse and multicultural. || La comunidad es extremadamente diversa y multicultural.
Highly Diverse | The community is a great mix of peoples and cultures. || La comunidad es un gran crisol de pueblos y culturas.

[VILLAGE_DENSITY]
Very Sparse | The houses lie far apart. || Las casas se hallan muy distantes entre sí.
Very Sparse | Homes are scattered far from one another. || Las viviendas están muy dispersas.
Sparse | Houses are spaced fairly wide. || Las casas están bastante espaciadas.
Sparse | Homes are a little scattered. || Las viviendas están algo dispersas.
Moderate | The population is of average density. || La densidad de población es media.
Moderate | The settlement has a middling population density. || La población se reparte con una densidad intermedia.
Dense | Houses sit close to one another. || Las casas están muy próximas entre sí.
Dense | Homes are built close together. || Las viviendas se levantan muy pegadas.
Very Dense | Houses are crammed together. || Las casas están apretujadas.
Very Dense | Homes are squeezed in against one another. || Las viviendas se amontonan unas junto a otras.

[VILLAGE_WEALTH]
Impoverished | Most people live in dire want. || La mayoría vive en la indigencia.
Impoverished | Most people are destitute. || La mayoría pasa verdaderas penurias.
Poor | Most people are poor. || La mayoría es pobre.
Poor | Most people make do with very little. || La mayoría subsiste con muy poco.
Average | Most people have just enough to live on. || La mayoría cuenta con lo justo para vivir.
Average | Most people manage well enough. || La mayoría vive sin grandes apuros.
Prosperous | Most people live well. || La mayoría vive bien.
Prosperous | Most people enjoy a comfortable life. || La mayoría disfruta de una vida cómoda.
Wealthy | Most people enjoy plenty and even luxury. || La mayoría vive con abundancia e incluso con lujo.
Wealthy | Most people lack nothing, and some live in luxury. || A la mayoría no le falta nada, y hasta hay lujos.

[VILLAGE_ATTITUDE]
Hostile | The villagers are openly hostile and distrust outsiders. || Sus gentes son abiertamente hostiles y recelan de los forasteros.
Hostile | The villagers are hostile and mistrust strangers. || Sus gentes se muestran hostiles y desconfían de los extraños.
Unfriendly | The villagers are cold and guarded. || Sus gentes son frías y reservadas.
Unfriendly | The villagers are standoffish and wary. || Sus gentes son esquivas y cautelosas.
Neutral | The villagers are indifferent and put up with outsiders. || Sus gentes son indiferentes y soportan a los forasteros.
Neutral | The villagers are impartial and accept outsiders. || Sus gentes no toman partido y admiten a los forasteros.
Friendly | The villagers are kind and hospitable. || Sus gentes son cordiales y hospitalarias.
Friendly | The villagers are cheerful and glad to receive guests. || Sus gentes son alegres y reciben bien a los huéspedes.
Very Friendly | The villagers are very warm and rejoice when visitors arrive. || Sus gentes son muy cordiales y se alegran de la llegada de visitantes.
Very Friendly | The villagers are extremely friendly and cheer the arrival of visitors. || Sus gentes son extremadamente amistosas y festejan la llegada de visitantes.

[VILLAGE_ADVERSITY_KINDS]
Conflict | a {severity} conflict arising from internal quarrels || un conflicto surgido de querellas internas
Conflict | a {severity} conflict sparked by disputes among its own people || un conflicto nacido de disputas entre sus propios vecinos
Famine | a {severity} famine brought on by a lack of food || una hambruna por falta de comida
Famine | a {severity} famine after food ran short || una hambruna debida a la escasez de víveres
Incursion | a {severity} incursion, an attack from outside || una incursión, una agresión exterior,
Incursion | a {severity} incursion, a raid by outsiders || una incursión, un ataque venido de fuera,
Plague | a {severity} plague following an outbreak of sickness || una peste tras un brote de enfermedad
Plague | a {severity} plague once disease broke out || una peste originada por una epidemia
Natural Disaster | a {severity} natural disaster, like a flood or a storm || un desastre natural, como una riada o un temporal,
Natural Disaster | a {severity} natural disaster, for example a flood or a tempest || un desastre natural, por ejemplo una inundación o una tormenta,
Betrayal | a {severity} betrayal by way of disloyalty or robbery || una traición mediante perfidia o robo
Betrayal | a {severity} betrayal, whether by treachery or theft || una traición por infidelidad o hurto
Loss of Resources | a {severity} loss of resources as stocks ran out || una pérdida de recursos al agotarse las reservas
Loss of Resources | a {severity} loss of resources when supplies dwindled || una pérdida de recursos porque se acabaron las existencias

[VILLAGE_ADVERSITY_SEVERITY]
Minor | slight || ligera
Minor | small || menor
Moderate | middling || media
Moderate | sizeable || mediana
Severe | serious || considerable
Severe | grave || elevada
Catastrophic | devastating || devastadora
Catastrophic | disastrous || desastrosa

[FORTIFICATION_SIZE]
Small | humble stronghold || humilde puesto defensivo
Small | small fortified post || pequeño fuerte
Medium | solid, settled fortification || fortificación bien asentada
Medium | firmly established stronghold || sólida plaza fuerte
Large | formidable military fortress || formidable fortaleza militar
Large | grand fortress of arms || poderosa fortaleza de guerra
Massive | colossal bastion of might || colosal bastión de poder
Massive | towering citadel of war || imponente ciudadela de guerra

[FORTIFICATION_AGE]
Recent | newly built || de factura reciente
Recent | freshly raised || de reciente creación
Established | well-founded || de larga existencia
Established | enduring || de larga data
Historic | age-worn || con muchos años a cuestas
Historic | storied || con el sello de los años
Ancient | age-old || de tiempos remotos
Ancient | venerable || de orígenes remotos

[FORTIFICATION_PURPOSE]
Border Defense | watches over the border against outside threats || protege la frontera de las amenazas exteriores
Border Defense | shields the frontier from foreign dangers || custodia la frontera ante peligros venidos de fuera
Trade Control | keeps a firm hold on trade in the region || ejerce un férreo control sobre el comercio regional
Trade Control | oversees and tightly regulates regional commerce || supervisa y regula con rigor el comercio de la zona
Prisoner Holding | serves as a secure place of confinement || hace las veces de centro de reclusión seguro
Prisoner Holding | works as a safe prison for captives || funciona como una prisión segura
Strategic Position | holds a strategic site of vital importance || controla un enclave estratégico de vital importancia
Strategic Position | controls a key strategic position || ocupa una posición estratégica clave
Resource Protection | safeguards valuable resources of the region || resguarda valiosos recursos de la región
Resource Protection | protects the region's precious resources || protege los preciados recursos de la comarca
Outpost | works as a distant outpost || actúa como un puesto avanzado apartado
Outpost | stands as a remote forward post || se alza como un puesto de avanzada distante

[FORTIFICATION_GARRISON]
Small | modest || escasa
Small | thin || menguada
Medium | average-sized || de dimensiones medias
Medium | mid-sized || de tamaño moderado
Large | sizable || considerable
Large | big || nutrida
Huge | vast || inmensa
Huge | immense || descomunal

[FORTIFICATION_COMMAND]
Military Commander | led by a military commander || a las órdenes de un comandante militar
Military Commander | with a military commander in charge || con un comandante militar al frente
Local Noble | led by a local noble || a las órdenes de un noble local
Local Noble | with a local noble in charge || con un noble local al frente
Mercenary Captain | led by a mercenary captain || a las órdenes de un capitán mercenario
Mercenary Captain | with a captain of mercenaries in charge || con un capitán de mercenarios al frente
Royal Officer | led by an officer of the crown || a las órdenes de un oficial de la corona
Royal Officer | with a royal officer in charge || con un oficial real al frente
Elder/Leader | led by an elder or leader || a las órdenes de un anciano o líder
Elder/Leader | with an elder or leader in charge || con un anciano o líder al frente
Council | led by a council || a las órdenes de un consejo
Council | with a council in charge || con un consejo al frente
Autonomous | on its own authority || bajo su propia autoridad
Autonomous | under self-rule || con mando independiente

[FORTIFICATION_DENSITY]
Military | Daily life within follows the order of a disciplined military community. || La vida de puertas adentro es la de una comunidad militar bien disciplinada.
Military | Inside, life runs like that of a well-drilled military community. || Por dentro se vive como en una comunidad militar de férrea disciplina.

[FORTIFICATION_SPECIALTY]
Military stronghold | It is chiefly a military stronghold. || Es principalmente un baluarte militar.
Military stronghold | Before anything else, it is a military stronghold. || Por encima de todo, es una plaza fuerte militar.
Prison fortress | It is best known as a prison fortress. || Es célebre principalmente como fortaleza prisión.
Prison fortress | Its reputation is that of a fortress that serves as a prison. || Su fama es la de una fortaleza que sirve de cárcel.
Trade checkpoint | Its daily business is that of a trade checkpoint. || Su trabajo de cada día es el de un control de comercio.
Trade checkpoint | Day to day, it works as a checkpoint for trade. || En el día a día funciona como puesto de control comercial.
Resource defense | Its daily business is guarding resources. || Su trabajo de cada día es guardar los recursos.
Resource defense | Day to day, it protects resources. || En el día a día se dedica a proteger los recursos.
Border patrol | Its daily business is patrolling the frontier. || Su quehacer cotidiano es patrullar la frontera.
Border patrol | Day to day, it patrols the border. || En el día a día se dedica a patrullar la frontera.
Strategic garrison | At heart, it is a strategic garrison. || En el fondo, es una guarnición estratégica.
Strategic garrison | In short, it is a garrison of strategic value. || Básicamente es una guarnición de valor estratégico.

[FORTIFICATION_CONDITION]
Poor | in bad shape, with plain damage || se halla deteriorada, con daños a la vista
Poor | badly worn, its damage easy to see || está en mal estado y muestra daños visibles
Fair | kept in passable condition || se conserva en un estado razonable
Fair | in reasonable repair || está en condiciones aceptables
Good | in sound repair and able to be defended || se conserva bien y puede defenderse
Good | kept in good order and easy to defend || está en buen estado y se puede defender
Excellent | in superb condition, with fresh repairs || luce en perfectas condiciones, con arreglos recientes
Excellent | in outstanding shape, recently repaired || se encuentra en un estado magnífico, con reparaciones recientes

[FORTIFICATION_MORALE]
Low | morale is troubling || inquietante
Low | spirits are low || baja
Fair | morale is adequate || correcta
Fair | spirits are middling || suficiente
Good | morale is high || firme
Good | spirits are firm || alta
Excellent | morale is outstanding || extraordinaria
Excellent | spirits are remarkably high || sobresaliente

[FORTIFICATION_RELATIONS]
Hostile | It is openly at odds with its neighbors. || Mantiene una abierta hostilidad con sus vecinos.
Hostile | Its neighbors and it are on openly hostile terms. || La relación con los vecinos es de franca hostilidad.
Tense | Dealings with its neighbors are tense and awkward. || El trato con los vecinos es tenso y complicado.
Tense | It is on uneasy terms with its neighbors. || Su relación con los vecinos es incómoda y tirante.
Neutral | It keeps an even footing with the nearby settlements. || Se mantiene neutral frente a los asentamientos de alrededor.
Neutral | It stays neutral toward the surrounding settlements. || Guarda relaciones de neutralidad con los asentamientos vecinos.
Friendly | It has built friendly ties with its neighbors. || Ha entablado buenas relaciones con sus vecinos.
Friendly | It enjoys cordial relations with its neighbors. || Goza de una relación cordial con los vecinos.

[FORTIFICATION_VISITORS]
Very Low | Entry is tightly restricted: almost no one is admitted. || El acceso está muy limitado: casi nadie logra entrar.
Very Low | Access is closed off, and scarcely anyone gets in. || El paso está vedado y apenas entra alguien.
Low | Few visitors come, and they are strictly controlled. || Llegan pocos visitantes y se los controla con rigor.
Low | Visitors are rare and tightly restricted. || Las visitas son escasas y muy restringidas.
Moderate | Visitor numbers are kept in check. || El número de visitantes se mantiene bajo control.
Moderate | Visits are allowed under regulation. || Las visitas se permiten de forma regulada.
High | Merchants and officials are welcome, so traffic is constant. || Acoge a mercaderes y funcionarios, así que el tránsito es continuo.
High | It admits merchants and officials, so people come and go steadily. || Admite a comerciantes y funcionarios, de modo que el trasiego es constante.

[FORTIFICATION_CRIME]
Very Low | Discipline is rigidly kept and crime is extremely rare. || La disciplina se impone con firmeza y el delito es rarísimo.
Very Low | Strict discipline keeps crime almost unknown. || Una disciplina estricta mantiene el crimen casi inexistente.
Low | Crime is scarce and well kept in check. || Hay poca delincuencia y está bien controlada.
Low | There is little crime, and it is well controlled. || El crimen es escaso y se mantiene a raya.
Moderate | A little petty crime occurs among the troops. || Entre la tropa hay algunos delitos menores.
Moderate | Minor offenses happen within the ranks. || Dentro de las filas ocurren pequeñas faltas.
High | Corruption in the ranks is a grave problem. || La corrupción entre la tropa es un problema serio.
High | The ranks are plagued by serious corruption. || Las filas sufren una corrupción grave.

[FORTIFICATION_WEALTH]
Poor | Provisions are basic and there is little left over. || Las provisiones son básicas y queda poco de sobra.
Poor | Stores are meager, with little to spare. || Los pertrechos son escasos y casi no sobra nada.
Fair | Its means are sufficient. || Sus medios son suficientes.
Fair | It has adequate resources. || Dispone de lo necesario.
Good | It is well supplied with funds. || Dispone de buenos fondos.
Good | It has good funding. || Está bien financiada.
Excellent | Its means are plentiful. || Sus medios son abundantes.
Excellent | It has resources in plenty. || Dispone de recursos en abundancia.

[FORTIFICATION_WORSHIP]
Chapel | a place of prayer || un lugar de oración
Chapel | an oratory || un oratorio
Shrine | a holy shrine || un lugar sagrado
Shrine | a sanctuary || un altar sagrado

[FORTIFICATION_FEATURES]
Barracks | || los dormitorios de la tropa
Barracks | || las barracas
Armory | || el arsenal
Armory | || la sala de armas
Training Grounds | || los patios de instrucción
Training Grounds | || el terreno de adiestramiento
Watchtowers | || las torres de vigilancia
Watchtowers | || las torres de guardia
Walls | || los muros
Walls | || los muros defensivos
Gates | || los portones
Gates | || las entradas
Stables | || las caballerizas
Stables | || las cuadras
Infirmary | || la sala de curas
Infirmary | || el hospital de la guarnición
Supply Store | || el depósito de suministros
Supply Store | || los almacenes de provisiones
Kitchen | || las cocinas
Kitchen | || la cocina de la tropa
Chapel | || el oratorio
Chapel | || la sala de oración
Command Center | || el puesto de mando
Command Center | || la sala de mando

[FORTIFICATION_PROVISIONS]
Blacksmith | || el maestro herrero
Blacksmith | || el forjador de hierro
Armorer | || el fabricante de armaduras
Armorer | || el maestro armero
Healer | || el sanador
Healer | || el curandero de la tropa
Quartermaster | || el encargado de suministros
Quartermaster | || el despensero
Tavern | || la posada
Tavern | || el mesón
Leatherworker | || el talabartero
Leatherworker | || el trabajador del cuero
Weaponsmith | || el fabricante de armas
Weaponsmith | || el espadero
Herbalist | || el recolector de hierbas
Herbalist | || el conocedor de hierbas
"""

Table = dict[str, dict[str, tuple[str, ...]]]


def _parse(block: str) -> tuple[Table, Table]:
    en: dict[str, dict[str, list[str]]] = {}
    es: dict[str, dict[str, list[str]]] = {}
    name = ""
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        if line.startswith("["):
            name = line.strip("[]")
            en[name], es[name] = {}, {}
            continue
        label, _, rest = line.partition(" | ")
        english, sep, spanish = rest.partition("||")
        if not sep or not spanish.strip():
            raise ValueError(f"line {number} is not 'Label | English || Español': {line!r}")
        if english.strip():
            en[name].setdefault(label, []).append(english.strip())
        es[name].setdefault(label, []).append(spanish.strip())
    return (
        {n: {k: tuple(v) for k, v in t.items()} for n, t in en.items()},
        {n: {k: tuple(v) for k, v in t.items()} for n, t in es.items()},
    )


MORE_EN, MORE_ES = _parse(_BLOCKS)


def _registry() -> dict[int, tuple[str, bool]]:
    found: dict[int, tuple[str, bool]] = {}
    for module, suffix, spanish in ((prose_en, "_EN", False), (prose_es, "_ES", True)):
        for attr, value in vars(module).items():
            if attr.endswith(suffix) and isinstance(value, dict):
                found[id(value)] = (attr[: -len(suffix)], spanish)
    return found


_TABLES = _registry()


def phrase(
    table: Mapping[str, str], label: str, settlement: object | None, *, key: str | None = None
) -> str:
    """The phrase of ``label`` in ``table``, one of the tables of ``prose_en`` or ``prose_es``.

    Before content version 11 it is ``table[label]``. From then on it is the old phrase or one of
    the two more, by a stable hash of the settlement (or an explicit ``key``) and of the name of
    the table: every label of a table uses the same position, whatever the list it is in.
    """
    old = table[label]
    if current() < PROSE_FROM:
        return old
    name, spanish = _TABLES[id(table)]
    more = (MORE_ES if spanish else MORE_EN).get(name, {}).get(label, ())
    if not more:
        return old
    where = key if key is not None else settlement_key(settlement)
    return stable_pick([old, *more], f"{where}/prose.{name}")
