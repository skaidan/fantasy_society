"""The pieces of the looks, voices and habits of the named people (see ``glance``).

One piece a line, ``conditions ## English || Spanish``. The conditions are a comma-separated
list that must all hold (``a|b``: either; ``!a``: not ``a``; ``-``: none) out of: ``m f`` (gender),
``baby child youth adult old mid`` (age; ``mid`` is 40 or more), ``rich poor``, ``cold hot``,
``naval nomadic highland river hunting lake`` (the culture's way of life, ``naval`` also by the
sea), a role (``role_law``...) or a trade (``smith``...). Pieces for ``baby`` or ``child`` are only
drawn for those; every other piece is only for people of 12 or more. ``{masculine|feminine}``
marks agree with the person. A piece of a look also says, with ``@``, what it occupies (``@head``,
``@torso``...): no two pieces of one look occupy the same. Worn or poor things are ``!rich`` and
fine ones ``rich``.
"""

# ruff: noqa: E501

BUILD = """
@stature ## wiry and quick || complexión enjuta y nervuda
@stature ## tall and a little stooped || estatura alta y espalda algo encorvada
@stature ## short and square-shouldered || estatura baja y hombros cuadrados
@arms,@legs,@stature ## long in the arms and legs || brazos y piernas largos
@stature ## upright as a post || porte tieso como una estaca
@stature ## narrow-shouldered and light on the feet || hombros estrechos y paso ligero
@hands ## broad hands and a steady stance || manos anchas y pies bien plantados
grown,@stature ## the slow, sure walk of someone on their feet all day || andares lentos y seguros de quien pasa el día en pie
old,@stature ## small and bent, but spry || cuerpo menudo y encorvado, aunque ágil
old,@stature ## a careful walk that favours one hip || un caminar cuidadoso que carga sobre una cadera
youth,@arms,@legs,@stature ## all elbows and knees, still growing || puro codo y rodilla, todavía creciendo
smith|miner,@arms ## a smith's heavy forearms || antebrazos de herrería
smith,@stature ## shoulders built at the anvil || hombros forjados en el yunque
miner,@stature ## a back bent from low tunnels || espalda doblada por las galerías bajas
sailor|naval,@stature ## a rolling, wide-legged walk || andares de piernas abiertas y balanceo
farmer,@neck,@stature ## a sunburnt neck and a ploughing stride || nuca quemada y zancada de arado
guard,@stature ## a soldier's squared stance || postura cuadrada de soldado
performer,@stature ## a dancer's easy balance || el equilibrio suelto de quien baila
scholar,@stature ## shoulders rounded over many pages || hombros vencidos sobre muchas páginas
highland,@legs,@stature ## sturdy calves from steep paths || pantorrillas recias de subir cuestas
nomadic,@legs,@stature ## bowed legs from long days in the saddle || piernas arqueadas de tantos días de silla
"""

FACE = """
@cheeks ## a long, thoughtful face || un rostro alargado y pensativo
@eyes ## bright, restless eyes || ojos vivos e inquietos
@brow ## heavy brows that almost meet || cejas espesas que casi se juntan
@mouth ## a crooked, ready smile || una sonrisa torcida y fácil
@chin,@nose ## a sharp nose and a pointed chin || nariz afilada y barbilla en punta
@cheeks,@chin ## freckles from brow to jaw || pecas de la frente a la mandíbula
@eyes ## pale grey eyes that rarely blink || ojos gris pálido que apenas parpadean
@cheeks,@mouth ## round cheeks and a solemn mouth || mejillas redondas y boca solemne
@cheeks ## high cheekbones and a level gaze || pómulos altos y mirada firme
@eyes ## dark, deep-set eyes || ojos oscuros y hundidos
@mouth ## a gap between the front teeth || un hueco entre los dientes delanteros
@ears ## ears that stick out a little || orejas algo salidas
@brow ## one eyebrow forever raised || una ceja siempre levantada
@mouth ## lips pressed thin with concentration || labios apretados de concentración
old,@cheeks ## a web of deep wrinkles || una red de arrugas hondas
old,@eyes ## watery, kindly eyes || ojos acuosos y bondadosos
youth,@cheeks ## a face still spotted and smooth || cara lampiña y con granos
m,grown,@chin ## a thick beard cut square || una barba espesa cortada en recto
m,grown,@chin ## a long moustache waxed at the tips || un bigote largo encerado en las puntas
m,old,@chin ## a white beard down to the chest || una barba blanca hasta el pecho
m,grown,@chin ## two days of stubble || barba de dos días
m,grown,rich,@chin ## a neatly trimmed, scented beard || una barba recortada y perfumada
cold,@cheeks ## cheeks reddened by the wind || mejillas enrojecidas por el viento
hot,@eyes ## eyes narrowed against the sun || ojos entornados contra el sol
sailor,@eyes ## crow's feet from squinting at the water || patas de gallo de mirar el agua
"""

HAIR = """
@hair ## a thick braid over one shoulder || una trenza gruesa sobre un hombro
@hair ## hair cropped close to the skull || el pelo rapado casi al cero
@hair ## unruly curls that escape every tie || rizos rebeldes que escapan a cualquier atadura
@hair ## straight hair tied back with a cord || pelo lacio atado atrás con un cordel
@hair ## coppery hair that catches the light || pelo cobrizo que atrapa la luz
@hair ## jet-black hair parted in the middle || pelo negro azabache partido por la mitad
@eyes,@hair ## sandy hair that falls over the eyes || pelo pajizo que cae sobre los ojos
@hair ## hair wound up and pinned with a wooden stick || un moño sujeto con un palillo de madera
@hair ## many small braids ending in beads || muchas trencitas rematadas con cuentas
!rich,@hair ## chestnut hair badly cut by their own hand || pelo castaño mal cortado por mano propia
@hair ## a single white lock in dark hair || un mechón blanco en el pelo oscuro
mid,@hair ## hair going to iron at the temples || sienes color hierro
old,@hair ## thin white hair like thistledown || pelo blanco y fino como vilano
old,@hair ## a silver plait coiled round the head || una trenza de plata enroscada en la cabeza
m,mid,@hair,@head ## a bald crown shining like a kettle || una calva reluciente como un cazo
m,grown,@hair ## a high, retreating hairline || entradas muy marcadas
f,@hair ## loose hair held by two combs || melena suelta sujeta con dos peinetas
rich,@hair ## hair oiled and dressed in the latest fashion || pelo untado en aceite y peinado a la moda
poor,!rich,@hair,@head ## hair tied up in a faded rag || pelo recogido en un trapo desteñido
smith|baker,@hair ## hair singed short over the brow || el flequillo chamuscado
hot,@head ## a headcloth wound against the sun || un paño enrollado contra el sol
cold,@hair,@head ## hair tucked under a knitted cap || el pelo metido bajo un gorro de punto
"""

CLOTHES = """
@torso ## a shirt the colour of old cream || una camisa color de nata vieja
!rich,@torso ## a long vest with wooden toggles || un chaleco largo con botones de madera
!rich,@waist ## a rope belt knotted three times || un cinturón de cuerda con tres nudos
@torso ## a short cape fastened with a bone pin || una capita prendida con un alfiler de hueso
!rich,@arms,@torso ## elbow patches in a different colour || coderas de otro color
@neck ## a striped neckcloth || un corbatín a rayas
@torso ## a russet tunic with a neat hem || un sayo rojizo de bajo bien rematado
!rich,@feet ## clogs that announce every step || unos zuecos que anuncian cada paso
!rich,@head,@torso ## a felt cap twisted out of shape || un gorro de fieltro deformado
!rich,@torso ## a coat that was clearly someone else's || un gabán que a las claras fue de otra persona
f,@torso ## a tightly laced bodice over plain linen || un corpiño muy ceñido sobre lino sencillo
@waist ## trousers tied below the knee with cord || calzas atadas bajo la rodilla con cordel
@torso ## a fresh flower in the buttonhole || una flor fresca en el ojal
@wrist ## a dark cloth bound round one wrist || un paño oscuro atado a una muñeca
!rich,@torso ## a patched brown cloak || una capa parda remendada
!rich,@arms,@torso ## sleeves rolled to the elbow || las mangas remangadas hasta el codo
@waist ## a belt hung with small pouches || un cinto del que cuelgan bolsitas
@neck,@torso ## a shirt buttoned to the chin || una camisa abrochada hasta la barbilla
@neck ## a green scarf worn in all weathers || un pañuelo verde que no se quita con ningún tiempo
!rich,@feet ## sturdy boots caked with mud || botas recias con costras de barro
!rich,@torso ## a waistcoat with one button missing || un chaleco al que le falta un botón
@torso ## a tunic dyed a stubborn blue || una túnica de un azul tozudo
@waist ## a woven sash in family colours || una faja tejida con los colores de la familia
@head ## a broad-brimmed hat pushed back || un sombrero de ala ancha echado hacia atrás
!rich,@torso ## a grey smock with deep pockets || un blusón gris de bolsillos hondos
!rich,@torso ## a leather jerkin polished by wear || un jubón de cuero bruñido por el uso
!rich,@torso ## clothes that are clean and very carefully mended || ropa limpia y zurcida con mucho cuidado
rich,@hands ## rings on most fingers || anillos en casi todos los dedos
rich,@torso ## a velvet coat with silver clasps || una casaca de terciopelo con broches de plata
rich,@neck ## a fine embroidered collar || un cuello bordado muy fino
rich,@feet ## soft shoes that have never seen mud || calzado blando que nunca ha pisado barro
noble|role_ruler,@torso ## a heavy chain of office || una pesada cadena de cargo
poor,!rich,@torso ## a coat two sizes too big || un abrigo dos tallas más grande
poor,!rich,@feet ## bare or rag-wrapped feet || pies descalzos o envueltos en trapos
poor,!rich,@torso ## a sack sewn into an apron || un delantal hecho de un saco
priest,!rich,@torso ## a plain vestment frayed at the hem || una vestidura sencilla deshilachada en el bajo
priest,@torso ## a stole stitched with holy signs || una estola bordada con signos sagrados
priest|mage,@head,@skin,@torso ## a hooded robe smelling of incense || un hábito con capucha que huele a incienso
smith,@torso ## a scorched leather apron || un mandil de cuero chamuscado
baker,@torso ## an apron white with flour || un delantal blanco de harina
healer,!rich,@torso ## a linen apron with old brown stains || un delantal de lino con viejas manchas pardas
guard,@torso ## a dented breastplate, carefully oiled || un peto abollado y bien engrasado
guard,@torso ## a tabard with the arms half faded || una sobreveste con el blasón medio borrado
guard,role_law,@torso ## a badge pinned where everyone can see it || una placa prendida bien a la vista
scholar,@torso ## black oversleeves to spare the cuffs || manguitos negros para proteger los puños
sailor|naval,@torso ## a salt-stiffened oilskin || un capote encerado tieso de sal
farmer,!rich,@head ## a straw hat frayed at the edge || un sombrero de paja deshilachado
trader,@torso ## a travelling coat full of inner pockets || un gabán de viaje lleno de bolsillos interiores
innkeep,!rich,@torso ## a damp cloth thrown over one shoulder || un paño húmedo al hombro
craft,@torso ## an apron with tools in a row || un delantal con las herramientas en fila
miner,@legs ## knee pads of thick hide || rodilleras de piel gruesa
hunter|hunting,@torso ## a deerskin vest laced at the sides || un chaleco de gamuza atado a los lados
performer,@torso ## a motley cape sewn from festival scraps || una capa de retales de fiestas
nomadic,@torso ## layers of striped felt || capas de fieltro a rayas
highland,@neck,@torso ## a thick plaid thrown over one shoulder || una manta de lana gruesa cruzada al hombro
river|lake,@feet ## tall wading boots || botas altas de vadear
cold,@ears,@neck ## a fur collar turned up to the ears || un cuello de piel subido hasta las orejas
cold,@torso ## a sheepskin coat || una zamarra de borrego
cold,rich,@torso ## a cloak lined with marten fur || una capa forrada de piel de marta
cold,!rich,@hands ## fingerless wool mittens || mitones de lana
f,cold,!rich,@torso ## two shawls, one over the other || dos toquillas, una sobre otra
hot,@torso ## a loose robe of pale linen || una túnica holgada de lino claro
hot,@feet,@head ## open sandals and a sun veil || sandalias abiertas y un velo contra el sol
f,old,@torso ## a knitted shawl even at midday || un mantón de punto aun a mediodía
m,old,@neck ## a muffler even at midday || una bufanda aun a mediodía
"""

MARK = """
@brow ## a small scar through one eyebrow || una pequeña cicatriz que parte una ceja
@mouth ## a chipped front tooth || un diente delantero mellado
@nose ## a mole beside the nose || un lunar junto a la nariz
@hands,@skin ## a burn shiny on the back of one hand || una quemadura brillante en el dorso de una mano
@hands ## a missing fingertip || la yema de un dedo que falta
@nose ## a nose that was broken once || una nariz partida tiempo atrás
@neck,@skin ## a wine-coloured birthmark on the neck || un antojo de color vino en el cuello
!rich,@hands ## bitten nails || las uñas mordidas
@chin ## a thin white line across the chin || una fina línea blanca en la barbilla
@eyes ## one eye greener than the other || un ojo más verde que el otro
@skin ## a faint smell of woodsmoke || un leve olor a leña
grown,@mouth ## a missing back tooth that shows when laughing || una muela que falta y se nota al reír
grown,@skin,@wrist ## an old, faded tattoo on the wrist || un tatuaje viejo y desvaído en la muñeca
old,@hands ## knuckles swollen with age || nudillos hinchados por los años
scholar,@hands ## ink stains up to the second knuckle || manchas de tinta hasta el segundo nudillo
smith,@arms,@skin ## spark burns scattered up both arms || quemaduras de chispas por los brazos
baker,@hands ## dough under the fingernails || masa bajo las uñas
guard,@arms ## an old blade scar along the forearm || un viejo tajo cicatrizado en el antebrazo
guard,grown,@ears ## a notch missing from one ear || una muesca en una oreja
farmer,!rich,@hands ## cracked, earth-lined hands || manos agrietadas con tierra en las grietas
sailor,@hands,@skin ## rope burns across both palms || quemaduras de soga en las palmas
healer,@hands ## fingers stained yellow by herbs || dedos teñidos de amarillo por las hierbas
craft,!rich,@hands ## dye or glue that never quite washes off || restos de tinte o cola que no salen nunca
mage,@skin ## a silvery burn shaped like a leaf || una quemadura plateada con forma de hoja
hunter|hunting,@skin ## claw scratches on one shoulder || arañazos de garra en un hombro
poor,!rich,@hands ## chapped, reddened knuckles || nudillos agrietados y rojos
rich,@hands ## perfectly clean, trimmed nails || uñas limpísimas y bien cortadas
cold,@nose ## a nose nipped by old frostbite || la nariz marcada por una antigua congelación
"""

CARRIED = """
!rich,@carried ## a heel of bread wrapped in a cloth || un mendrugo envuelto en un paño
@carried ## a ring of old keys || un aro de llaves viejas
@carried ## a small knife for whittling || una navajita de tallar
@carried ## a clay pipe, rarely lit || una pipa de barro que casi nunca enciende
@carried ## a bulging canvas satchel || un morral de lona a reventar
@carried ## a lucky stone on a string || una piedra de la suerte en un cordel
@carried ## a walking stick with a carved knob || un bastón de puño tallado
@carried ## a water skin on a strap || un odre en bandolera
@carried ## a folded letter gone soft with handling || una carta doblada y gastada de tanto manoseo
@carried,@ears ## a sprig of something green behind one ear || una ramita verde tras la oreja
rich,@carried ## a silver snuffbox || una tabaquera de plata
rich,@carried ## a fan of painted silk || un abanico de seda pintada
rich,old,@carried ## a cane with an ivory head || un bastón con puño de marfil
poor,!rich,@carried ## a bundle of kindling picked up on the way || un hatillo de leña recogida por el camino
priest,@carried ## a string of prayer beads || un rosario de cuentas
priest,@carried ## a dog-eared book of rites || un libro de ritos con las esquinas dobladas
smith,@carried ## a small hammer thrust through the belt || un martillo pequeño metido en el cinto
baker,@carried ## a wooden peel || una pala de horno
healer,@carried ## a pouch of dried roots || una bolsa de raíces secas
guard,@carried ## a whistle on a leather cord || un silbato en un cordón de cuero
guard,@carried ## a cudgel worn smooth || una porra pulida por el uso
scholar,@carried ## a bundle of papers tied with tape || un legajo atado con cinta
scholar,@carried,@ears ## two quills behind the ear || dos plumas tras la oreja
trader,@carried ## a folding balance for coins || una balanza plegable para monedas
trader|role_ruler,@carried ## a seal on a short chain || un sello colgado de una cadenilla
farmer,@carried ## a pruning hook || una podadera
sailor,@carried ## a net needle and a hank of twine || una aguja de red y un ovillo de bramante
innkeep,@carried ## a chalk stub for tallying debts || un cabo de tiza para apuntar deudas
mage,@carried ## a crystal lens on a ribbon || una lente de cristal en una cinta
craft,@carried ## a knotted measuring cord || un cordel de medir con nudos
miner,@carried ## a candle stub in a tin holder || un cabo de vela en una palmatoria de hojalata
hunter|hunting,@carried ## a coil of snare wire || un rollo de alambre para lazos
performer,@carried ## a tin flute || una flauta de hojalata
nomadic,@carried ## a saddle blanket rolled on the back || una manta de montura enrollada a la espalda
cold,@carried ## a flask of something warming || una petaca de algo que calienta
hot,@carried ## a woven palm fan || un soplillo de palma
"""

CHILD_BODY = """
child,@stature ## small for their age and very fast || poca talla para su edad y mucha velocidad
child,@legs,@stature ## long coltish legs || piernas largas de potrillo
child,@mouth ## a gap where a milk tooth was || un hueco donde hubo un diente de leche
child,@ears ## ears like two jug handles || orejas como asas de jarra
child,@hair ## a mop of hair nobody can comb || una mata de pelo que no hay quien peine
child,@hair ## two tight little braids || dos trencitas muy apretadas
child,@cheeks,@nose ## a snub nose full of freckles || una nariz chata llena de pecas
child,@eyes ## enormous, curious eyes || ojos enormes y curiosos
child,@legs ## scabbed knees || las rodillas con postillas
child,@cheeks ## a solemn little face || una carita muy seria
"""

CHILD_CLOTHES = """
child,!rich,@legs,@torso ## a hand-me-down shirt to the knees || una camisa heredada que llega a las rodillas
child,!rich,@torso ## a smock with a torn pocket || un babi con un bolsillo roto
child,!rich,@feet ## shoes stuffed with rag to fit || zapatos rellenos de trapo para que ajusten
child,@torso ## a bright knitted waistcoat || un chaleco de punto de colores
child,!rich,@waist ## a belt cut down from a grown-up's || un cinturón recortado de uno de mayor
child,@hands,@torso ## sleeves that swallow both hands || mangas que le tapan las manos
child,!rich,@legs ## mud up to the shins || barro hasta las espinillas
child,cold,@head ## a hood with a fur trim || una capucha ribeteada de piel
child,cold,@hands ## mittens on a string || manoplas colgadas de un cordón
child,hot,@head ## a little straw hat || un sombrerito de paja
child,rich,@neck ## a collar that itches, plainly || un cuello de vestir que a las claras le pica
"""

CHILD_CARRIED = """
child,@carried ## a stick that is certainly a sword || un palo que sin duda es una espada
child,@carried ## a pocket full of pebbles || un bolsillo lleno de chinas
child,@carried ## a rag doll missing an arm || un muñeco de trapo manco
child,@carried ## a wooden whistle || un pito de madera
child,@carried ## a jar with something alive in it || un tarro con algo vivo dentro
child,@carried ## a half-eaten apple || una manzana a medio comer
child,@carried ## a ball of string and feathers || una pelota de cuerda y plumas
child,@carried,@nose ## a sooty smudge on the nose || un tiznón en la nariz
child,@carried ## a plaster of leaves on one elbow || un emplasto de hojas en un codo
child,@carried ## a spinning top || una peonza
"""

BABY_BODY = """
baby,@hair ## a tuft of fine hair || una pelusilla en la coronilla
baby,@cheeks ## round, very red cheeks || mofletes redondos y muy rojos
baby,@hair,@head ## a bald, shining head || una cabecita calva y brillante
baby,@eyes ## wide dark eyes || ojos oscuros muy abiertos
baby,@hands ## tiny fists, always clenched || puños diminutos siempre cerrados
baby,@chin ## a dimpled chin || un hoyuelo en la barbilla
baby,@eyes ## long lashes || pestañas larguísimas
baby,@legs,@stature ## plump little legs that never stop || piernecitas rollizas que no paran
"""

BABY_CLOTHES = """
baby,!rich,@torso ## wrapped in a patched blanket || una manta remendada que todo lo envuelve
baby,@head ## a knitted bonnet || un capillo de punto
baby,!rich,@torso ## swaddling bands of old linen || fajas de lino viejo
baby,@torso ## a shawl tied across a relative's chest || un mantón atado al pecho de un pariente
baby,!rich,@torso ## a gown handed down three times || un faldón heredado tres veces
baby,@torso ## a bib sewn with a lucky sign || un babero con un signo de la suerte cosido
baby,cold,@torso ## a lambskin lining the basket || una piel de cordero en el cesto
baby,hot,@torso ## a gauze against the flies || una gasa contra las moscas
"""

BABY_CARRIED = """
baby,@wrist ## a red thread round one wrist || un hilo rojo en una muñeca
baby,@carried,@mouth ## a wooden teething ring || un mordedor de madera
baby,@carried ## a little charm pinned to the clothes || un amuleto prendido en la ropa
baby,@feet,@skin ## a strawberry mark on one heel || una mancha de fresa en un talón
baby,@skin ## a smell of warm milk || olor a leche tibia
baby,@carried ## a rattle made from a dried gourd || un sonajero de calabaza seca
baby,@carried,@mouth ## a crust to gum || un currusco para las encías
"""

VOICE = """
- ## speaks slowly, weighing each word || habla despacio, sopesando cada palabra
- ## talks in short, clipped bursts || habla a golpes, con frases cortadas
- ## barely raises the voice above a whisper || apenas levanta la voz por encima de un susurro
- ## booms as if across a field || retumba como si llamara desde la otra punta de un campo
- ## has a soft lisp || cecea suavemente
- ## rolls every r like a cart wheel || arrastra cada erre como una rueda de carro
- ## ends half their questions with a laugh || remata con una risa la mitad de sus preguntas
- ## never calls anyone by name || nunca llama a nadie por su nombre
- ## quotes proverbs at every turn || suelta un refrán a cada paso
- ## talks as much with the hands as the mouth || habla tanto con las manos como con la boca
- ## has a dry, papery voice || tiene una voz seca, como de papel
- ## speaks in a warm, unhurried murmur || murmura con calidez y sin prisa
- ## rushes and runs out of breath || se embala y se queda sin aliento
- ## pauses long before answering || calla un buen rato antes de contestar
- ## answers a question with a question || contesta a una pregunta con otra
- ## has a nasal, carrying tone || tiene un tono gangoso que llega lejos
- ## sounds hoarse, as after a long night || suena ronc{o|a}, como tras una noche larga
- ## sings the ends of sentences || canta el final de las frases
- ## clears the throat before anything important || carraspea antes de decir algo importante
- ## speaks in a flat, even tone || habla en un tono llano, sin subir ni bajar
- ## repeats the last words of whoever is talking || repite las últimas palabras de quien habla
- ## swallows the ends of words || se come el final de las palabras
- ## pronounces every syllable with care || pronuncia cada sílaba con esmero
- ## talks out of one side of the mouth || habla por un lado de la boca
- ## has a deep voice that surprises people || tiene una voz grave que sorprende
- ## has a high, bright voice || tiene una voz aguda y clara
- ## stammers a little when pressed || tartamudea un poco cuando le aprietan
- ## interrupts, then apologises for it || interrumpe y luego pide perdón
- ## calls everyone friend || llama amigo a todo el mundo
- ## speaks as if giving orders || habla como quien da órdenes
- ## tells everything as a long story || lo cuenta todo como un largo cuento
- ## drops the voice to share the smallest thing || baja la voz para contar cualquier nimiedad
- ## speaks through a smile || habla sin dejar de sonreír
- ## sighs before every answer || suspira antes de cada respuesta
- ## counts off points one by one || enumera sus razones una por una
- ## swears by small, harmless things || jura por cosas pequeñas e inofensivas
- ## asks twice to be sure of the answer || pregunta dos veces para asegurarse de la respuesta
- ## talks to the floor rather than the listener || habla al suelo más que a quien escucha
- ## holds your eye and does not let go || habla clavando la mirada sin soltarla
- ## mutters asides to nobody || masculla apartes para nadie
- ## chooses old-fashioned words || escoge palabras anticuadas
- ## talks fast and cheerful like a market seller || parlotea alegre y deprisa como en un puesto de mercado
- ## speaks only when the others have finished || solo habla cuando los demás han terminado
- ## laughs through the nose || se ríe por la nariz
- ## says “well, now” before every thought || antepone un «bueno, a ver» a cada idea
- ## clicks the tongue when disagreeing || chasquea la lengua cuando no está de acuerdo
- ## has a gravelly, patient voice || tiene una voz rasposa y paciente
- ## speaks in a rhythm, like a work song || habla con compás, como en una canción de faena
- ## trails off and starts again || deja la frase a medias y vuelve a empezar
- ## overstates everything || lo exagera todo
- ## understates everything || le quita importancia a todo
- ## whistles faintly on every s || silba un poco en cada ese
grown ## speaks to adults as if to children || habla a los mayores como a niños
old ## begins with “in my day” || empieza con un «en mis tiempos»
old ## has a thin, quavering voice || tiene un hilo de voz tembloroso
old ## speaks loudly, being hard of hearing || habla a gritos, por lo mal que oye
youth ## has a voice that still cracks || tiene una voz que aún se le quiebra
youth ## mumbles and shrugs || farfulla y se encoge de hombros
rich ## drawls, certain of being heard out || arrastra las palabras, con la certeza de que le escucharán
rich ## has a polished, schooled accent || tiene un acento pulido, de estudios
poor ## talks in the thick slang of the back lanes || habla la jerga cerrada de las callejas
priest ## speaks in the cadence of prayer || habla con cadencia de rezo
priest ## blesses people halfway through a sentence || bendice a la gente a media frase
guard ## barks first and softens after || primero ladra y luego se ablanda
guard,role_law ## asks names before anything else || pide el nombre antes que nada
scholar ## corrects themselves to be exact || se corrige para no errar ni en un detalle
trader ## talks in prices and bargains || todo lo dice en precios y tratos
innkeep ## can be heard over a full room || se hace oír sobre una sala llena
farmer ## talks of everything by the season || todo lo fecha por las cosechas
sailor|naval ## shouts as if into a gale || grita como contra el vendaval
healer ## speaks low and soothing || habla bajo y con calma, como a un enfermo
smith ## speaks between breaths, loud and brief || habla fuerte y breve, entre resoplidos
mage ## drops in words nobody else knows || intercala palabras que nadie más conoce
craft ## explains things as a lesson in the craft || lo explica todo como una lección del oficio
role_ruler|role_councillor ## says “we” when meaning “I” || dice «nosotros» cuando quiere decir «yo»
noble ## never finishes a sentence for an inferior || deja las frases sin terminar ante quien tiene por menos
highland ## has a broad hill burr || tiene un acento cerrado de la sierra
river|lake ## has the soft drawl of the water folk || tiene el deje suave de la gente del agua
nomadic ## greets at length before getting to the point || saluda largamente antes de ir al grano
hunting ## speaks softly, as if not to startle game || habla quedo, como para no espantar la caza
cold ## speaks through barely parted lips || habla casi sin separar los labios
hot ## speaks lazily in the heat of the day || habla con la pereza de la hora de la siesta
"""

CHILD_VOICE = """
child ## asks why after everything || pregunta por qué a todo
child ## pipes up louder than needed || chilla más de lo necesario
child ## whispers behind a hand || cuchichea tapándose la boca
child ## tells long, tangled stories || cuenta historias largas y enredadas
child ## answers in one word || contesta con una sola palabra
child ## copies grown-up phrases, slightly wrong || copia frases de mayores, un poco mal
child ## giggles in the middle of words || se le escapa la risa a media palabra
child ## speaks very seriously about small things || habla muy en serio de cosas pequeñas
child ## mixes up long words || se lía con las palabras largas
child ## hides and talks from behind a leg || habla escondid{o|a} tras las piernas de alguien
child ## sing-songs a counting rhyme || canturrea una retahíla
child ## says it is not fair || dice que no es justo
child ## talks without drawing breath || habla sin respirar
child ## only nods until trust is won || solo asiente hasta que coge confianza
"""

BABY_VOICE = """
baby ## babbles at anyone who looks || balbucea a quien le mire
baby ## crows with delight || suelta grititos de alegría
baby ## grizzles quietly || lloriquea bajito
baby ## hiccups and looks surprised || hipa y se sorprende
baby ## gurgles like a brook || gorjea como un arroyo
baby ## bellows when put down || berrea en cuanto le sueltan
baby ## stares in silence || mira en silencio
baby ## coos at lamps and faces || arrulla a las lámparas y a las caras
baby ## squeals at dogs || chilla al ver perros
baby ## sighs like a tired elder || suspira como un viejo cansado
"""

# Added when the plain voices run out (a village census)
VOICE_TAILS = """
- ## and nods along to every word || y asiente a cada palabra
- ## and ends with a little cough || y remata con una tosecilla
- ## and laughs before the joke is out || y se ríe antes de acabar el chiste
- ## and keeps glancing over one shoulder || y mira de reojo por encima del hombro
- ## and says “mind you” far too often || y repite «ojo» demasiadas veces
- ## and gets louder towards the end || y va subiendo el tono hasta el final
- ## and goes quiet at loud noises || y enmudece ante cualquier ruido
- ## and hums between sentences || y tararea entre frase y frase
- ## and names the day of everything || y pone fecha a todo
- ## and agrees before disagreeing || y da la razón antes de llevar la contraria
- ## and sucks the teeth when thinking || y sorbe entre los dientes al pensar
- ## and blames the weather for everything || y le echa la culpa de todo al tiempo
- ## and mentions a relative in every story || y mete a algún pariente en cada historia
- ## and finishes other people's sentences || y termina las frases ajenas
- ## and apologises for no reason || y pide perdón sin motivo
- ## and asks what was just said || y pregunta qué acaban de decir
"""

# Sample lines, said by one key character in three
SAYINGS = """
- ## Sit, sit. It can wait. || Siéntate, siéntate, que no corre prisa.
- ## I only say what I saw. || Yo solo digo lo que vi.
- ## Not today, friend. Ask me after the rain. || Hoy no. Pregúntame cuando escampe.
- ## Who sent you? || ¿Quién te manda?
- ## Mind the step. Everyone trips on it. || Ojo con el escalón, que ahí tropieza todo el mundo.
- ## You look like you could use a meal. || Tienes cara de no haber comido caliente en días.
- ## That will cost you. || Eso no te va a salir gratis.
- ## My mother would have known. || Eso lo habría sabido mi madre.
- ## Say that again, slower. || A ver, repítelo más despacio.
- ## Nothing happens here, you know. || Aquí nunca pasa nada, ya ves.
- ## Keep your voice down. || Baja la voz.
- ## I had a feeling about you. || Ya me daba a mí en la nariz que traías algo.
- ## Come back tomorrow. || Vuelve mañana.
- ## Well, that depends. || Según y cómo.
- ## I never forget a face. || A mí no se me olvida una cara.
- ## Wipe your feet, please. || Límpiate las botas antes de entrar.
- ## Is that so? || ¡No me digas!
- ## Don't quote me on it. || Que no salga de aquí.
- ## We have our own ways here. || Aquí hacemos las cosas a nuestra manera.
- ## Strangers always ask that. || Los forasteros siempre preguntan lo mismo.
- ## One thing at a time. || Cada cosa a su tiempo.
- ## I was just about to close. || Estaba a punto de cerrar.
- ## You did not hear it from me. || De mi boca no ha salido.
- ## Fair is fair. || Las cosas, como son.
- ## Are you hungry? || ¿Traes hambre?
- ## Three coppers says you're wrong. || Me juego tres cobres a que te equivocas.
- ## Mind your purse around here. || Aquí, la bolsa bien atada.
- ## It was not like this before. || Esto antes no era así.
- ## Come on, out with it. || Venga, suéltalo ya.
- ## We'll see about that. || Eso ya se verá.
rich ## I am sure we can come to an arrangement. || Seguro que nos entendemos.
poor ## Spare a coin and I'll spare the story. || Suelta una moneda y te ahorro el cuento.
old ## When you're my age, you'll see. || Cuando tengas mis años, ya verás.
youth ## Nobody tells me anything. || A mí nadie me cuenta nada.
priest ## Peace on your road. || Ve en paz.
guard ## Move along, nothing to see. || Circulando, que aquí no hay nada que ver.
innkeep ## The first cup is on the house. || A la primera invita la casa.
trader ## For you, a special price. || A ti te hago precio.
smith ## Hold that, and don't drop it. || Aguanta esto y que no se te caiga.
healer ## Show me where it hurts. || A ver, ¿dónde te duele?
scholar ## Strictly speaking, no. || En rigor, no.
farmer ## Rain by nightfall, mark me. || Antes de la noche llueve, ya lo verás.
sailor|naval ## The tide waits for nobody. || La marea no espera a nadie.
craft ## Done properly or not done at all. || O se hace bien o no se hace.
cold ## Shut the door, the heat's getting out. || Cierra, que se escapa el calor.
hot ## Too hot to argue. || Con este calor no se puede ni discutir.
"""

HABIT = """
- ## turns a cup a quarter turn at a time || va girando el vaso un cuarto de vuelta cada vez
- ## buttons and unbuttons a cuff || se abrocha y desabrocha un puño
- ## picks a splinter out of the table || arranca una astilla de la mesa
- ## stirs a pot that does not need it || remueve un guiso que no lo necesita
- ## smooths a creased cloth flat || alisa un paño arrugado
- ## counts coins while talking || cuenta monedas mientras habla
- ## polishes a ring on one sleeve || saca brillo a un anillo con la manga
- ## cracks each knuckle in turn || se cruje los nudillos uno a uno
- ## hums the same three notes || tararea siempre las mismas tres notas
- ## chews on a twig || mordisquea un palito
- ## corrects other people's grammar || corrige la gramática ajena
- ## writes everything down || lo apunta todo
- ## feeds crumbs to whatever cat is near || da migas al primer gato que pasa
- ## straightens whatever is crooked nearby || endereza todo lo que esté torcido
- ## peels an apple in one long strip || pela una manzana en una sola tira
- ## ties and unties a bit of string || hace y deshace nudos en un cordel
- ## drums fingers on any surface || tamborilea con los dedos donde sea
- ## brushes off invisible crumbs || se sacude migas que no existen
- ## tugs one earlobe while thinking || se tira del lóbulo al pensar
- ## rubs the back of the neck || se frota la nuca
- ## offers food before answering || ofrece algo de comer antes de contestar
- ## folds a scrap of paper into ever smaller squares || dobla un papelito en cuadros cada vez más pequeños
- ## scratches a dog that may not be theirs || rasca a un perro que quizá no sea suyo
- ## squints at the sky to judge the weather || escruta el cielo para adivinar el tiempo
- ## bites the lower lip before disagreeing || se muerde el labio antes de disentir
- ## rolls a pebble between finger and thumb || hace rodar una china entre los dedos
- ## taps a foot without noticing || zapatea sin darse cuenta
- ## sweeps the same patch of floor again || vuelve a barrer el mismo trozo de suelo
- ## sniffs every drink before tasting it || olfatea cada bebida antes de probarla
- ## leans on whatever will hold || se apoya en lo primero que aguante
- ## cleans under the nails with a splinter || se limpia las uñas con una astilla
- ## twists a strand of hair || enrosca un mechón de pelo
- ## tosses a key and catches it || lanza una llave al aire y la recoge
- ## pats every pocket, looking for something || se palpa todos los bolsillos buscando algo
- ## arranges small objects in a row || alinea objetos pequeños
- ## blows on their hands || se sopla las manos
- ## never sits, even when asked || no se sienta ni aunque se lo pidan
- ## pulls up a stool for every visitor || acerca un taburete a cada visita
- ## yawns at the worst moment || bosteza en el peor momento
- ## shells beans while listening || desgrana judías mientras escucha
- ## cracks nuts in one fist || casca nueces con el puño
- ## scrapes mud off a boot with a stick || se quita el barro de la bota con un palo
- ## winks to close a point || guiña un ojo para rematar
- ## rearranges their collar || se recoloca el cuello de la ropa
- ## draws little maps in spilled drink || dibuja mapas en las gotas derramadas
- ## sucks on a dried fruit stone || chupa un hueso de fruta seca
- ## knocks on wood at any bad word || toca madera a la primera mala palabra
- ## smells of mint from chewing it all day || mastica menta todo el día
- ## picks lint from the listener's clothes || quita pelusas de la ropa ajena
- ## points with the chin, never a finger || señala con la barbilla, nunca con el dedo
- ## shades their eyes even indoors || se hace visera con la mano hasta bajo techo
- ## rocks from heel to toe || se balancea de talón a punta
- ## wrings a cap between both hands || estruja una gorra entre las manos
- ## spits tidily to one side before a promise || escupe con pulcritud a un lado antes de prometer
- ## asks the time and ignores the answer || pregunta la hora y no escucha la respuesta
- ## mends something small while chatting || remienda alguna cosilla mientras charla
- ## sorts seeds by colour || separa semillas por colores
- ## braids grass or straw || trenza briznas de paja
- ## sharpens a knife that is already sharp || afila un cuchillo que ya corta
- ## cups an ear toward the speaker || arrima la mano a la oreja
- ## hooks both thumbs in the belt || mete los pulgares en el cinto
- ## touches a doorframe in passing || toca el marco de cada puerta al pasar
- ## keeps a kettle on and keeps refilling cups || tiene siempre el cazo al fuego y rellena las tazas
- ## scribbles sums on the nearest wall || garabatea cuentas en la pared más cercana
- ## remembers birthdays aloud || recuerda cumpleaños en voz alta
- ## lines up the salt, the knife and the cup || coloca en fila la sal, el cuchillo y el vaso
priest ## traces a holy sign over the cup || traza un signo sagrado sobre el vaso
priest ## tells beads with closed eyes || pasa las cuentas con los ojos cerrados
priest ## trims candle wicks between sentences || despabila velas entre frase y frase
smith ## turns a nail over and over to check it || da vueltas a un clavo para revisarlo
smith ## tests the edge of anything on a thumbnail || prueba cualquier filo en la uña
baker ## kneads an imaginary loaf || amasa un pan imaginario
healer ## takes people's wrists to feel the pulse || toma la muñeca de la gente para mirarle el pulso
healer ## asks to see your tongue || pide ver la lengua
guard ## keeps the back to a wall || se queda siempre de espaldas a la pared
guard ## looks at hands before faces || mira las manos antes que la cara
scholar ## blots and reblots the same line || seca y vuelve a secar la misma línea
scholar ## marks their place with a finger and looks up unwillingly || marca la página con el dedo y alza la vista de mala gana
trader ## bites a coin out of habit || muerde las monedas por costumbre
trader ## weighs things in one hand and names a price || sopesa las cosas en la mano y les pone precio
innkeep ## wipes one cup far longer than it needs || seca la misma jarra mucho más de lo necesario
farmer ## rubs a pinch of soil between the fingers || desmenuza una pizca de tierra entre los dedos
sailor|naval ## splices rope ends without looking || empalma cabos sin mirar
craft ## sights along every straight edge || guiña un ojo para ver si las cosas están rectas
mage ## rubs chalk dust from fingertips || se quita polvo de tiza de las yemas
miner ## taps the walls and listens || golpea las paredes y escucha
hunter|hunting ## licks a finger to find the wind || se chupa un dedo para buscar el viento
performer ## walks a coin across the knuckles || pasea una moneda por los nudillos
servant ## tidies cups before they are empty || recoge las tazas antes de que se vacíen
thief ## knows where every door is without looking || sabe dónde están las puertas sin mirarlas
role_ruler|role_councillor ## signs papers while pretending to listen || firma papeles fingiendo escuchar
role_law ## repeats the last answer back, slowly || repite despacio la última respuesta
rich ## sends for wine before any business || manda traer vino antes de tratar nada
rich ## checks their reflection in any polished thing || se mira en cualquier cosa que brille
poor ## saves string ends and bent nails || guarda cabos de cuerda y clavos torcidos
old ## dozes off and wakes mid-argument || da una cabezada y despierta discutiendo
old ## massages a stiff knee || se soba una rodilla tiesa
youth ## kicks a stone while talking || da patadas a una piedra mientras habla
youth ## picks at a spot || se rasca un grano
cold ## stamps and rubs both arms || patea el suelo y se frota los brazos
hot ## fans themselves with anything flat || se abanica con cualquier cosa plana
nomadic ## keeps glancing at where the animals are || vigila de reojo dónde andan las bestias
highland ## whistles to a dog that is far away || silba a un perro que está lejos
river|lake ## reads the water level on any post || mira en cualquier poste hasta dónde llegó el agua
"""

CHILD_HABIT = """
child ## hops on one foot || salta a la pata coja
child ## chews the end of a sleeve || chupa el puño de la manga
child ## tugs at grown-ups' clothes || tira de la ropa a los mayores
child ## collects things off the ground || recoge cosas del suelo
child ## sticks out their tongue while concentrating || saca la lengua al concentrarse
child ## hides behind furniture and peeks || se esconde tras los muebles y asoma
child ## swings on doors || se columpia en las puertas
child ## counts steps aloud || cuenta los pasos en voz alta
child ## draws on any dusty surface || dibuja en cualquier superficie con polvo
child ## chases hens || persigue gallinas
child ## asks to hold whatever you carry || pide que le dejen sujetar lo que llevas
child ## picks at a loose tooth || se menea un diente flojo
child ## spins until dizzy || da vueltas hasta marearse
child ## follows strangers at three paces || sigue a los forasteros a tres pasos
"""

BABY_HABIT = """
baby ## grabs at anything shiny || agarra todo lo que brilla
baby ## sucks a thumb || se chupa el pulgar
baby ## pulls hair with surprising strength || tira del pelo con una fuerza asombrosa
baby ## falls asleep mid-conversation || se duerme en plena charla
baby ## kicks off every cover || se destapa a patadas
baby ## drools on whoever is holding them || babea encima de quien le tiene en brazos
baby ## clings to one finger || se aferra a un dedo
baby ## throws things to watch them fall || tira cosas para verlas caer
baby ## tries to eat buttons || intenta comerse los botones
baby ## follows lamps with the eyes || sigue las lámparas con la mirada
"""

HABIT_TAILS = """
- ## whenever money is mentioned || en cuanto se habla de dinero
- ## while you are still talking || mientras aún le hablan
- ## before saying goodbye || antes de despedirse
- ## when a door opens || cuando se abre una puerta
- ## when bored || cuando se aburre
- ## after every meal || después de cada comida
- ## when someone praises the neighbours || cuando alguien alaba a los vecinos
- ## while thinking of an excuse || mientras busca una excusa
- ## at the sound of bells || al oír campanas
- ## on meeting anyone new || al conocer a alguien
- ## when the talk turns to the past || cuando se habla del pasado
- ## as the light fades || al caer la tarde
- ## when caught out || cuando le pillan en falta
- ## while waiting || mientras espera
- ## when pleased || cuando algo le agrada
- ## on rainy days || los días de lluvia
"""

# Nervous habits of someone who hides something: the players' copy gets a plain one instead
TELLS = """
- ## glances at the door before every answer || mira la puerta antes de cada respuesta
- ## touches a pocket to make sure something is still there || se toca un bolsillo para comprobar que algo sigue ahí
- ## changes the subject by offering a drink || cambia de tema ofreciendo un trago
- ## lowers the voice when footsteps pass || baja la voz cuando suenan pasos fuera
- ## laughs a little too long at harmless questions || se ríe demasiado de preguntas inocentes
- ## closes the shutters while chatting || entorna los postigos mientras charla
- ## wipes both palms on their clothes again and again || se seca las palmas en la ropa una y otra vez
- ## asks who else has been asking questions || pregunta quién más anda haciendo preguntas
- ## burns small scraps of paper in the fire || echa papelitos al fuego
- ## swallows hard before saying a date || traga saliva antes de dar una fecha
- ## keeps one drawer locked and leans against it || guarda un cajón con llave y se apoya en él
- ## starts at a knock || se sobresalta cuando llaman
- ## repeats the question to gain time || repite la pregunta para ganar tiempo
- ## turns a ring round and round at certain names || da vueltas a un anillo al oír ciertos nombres
- ## looks out of the window at the same hour || mira por la ventana siempre a la misma hora
- ## insists a little too firmly that all is well || insiste demasiado en que todo va bien
- ## checks behind the curtain || mira detrás de la cortina
- ## cannot keep their hands still when asked where they were || no sabe dónde poner las manos si le preguntan dónde estuvo
- ## hides one hand in a sleeve || esconde una mano en la manga
- ## counts the people in the room twice || cuenta dos veces cuánta gente hay en la sala
"""
