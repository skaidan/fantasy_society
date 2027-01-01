"""The other faiths and what the game master knows (the format of ``pieces``).

A row of ``MINOR`` is followed by where its people meet. The secrets and hooks may ask for
``clergy`` ({priest} is the name of someone of the sheet who serves the faith) or ``!home``.
"""

MINOR = """
!ancestors || A few families still set a plate for their dead and call it no religion at all. || Unas familias aún ponen un plato a sus muertos y dicen que eso no es religión.
!spirits || Some old people leave crumbs for the spirits of the place and deny it when asked. || Algunos viejos dejan migas a los espíritus del lugar y lo niegan si se les pregunta.
!underground || Watchers of the sky keep a count of stars and read luck in it. || Unos observadores del cielo llevan la cuenta de las estrellas y leen en ella la suerte.
!underground || A handful greet the rising sun bareheaded and ask nothing of it. || Un puñado saluda descubierto al sol naciente y no le pide nada.
!teaching || A circle of readers holds that the gods are only good advice with faces. || Un círculo de lectores sostiene que los dioses no son más que buenos consejos con cara.
!saint || Followers of a wandering healer keep a stick and a bowl as relics. || Los seguidores de una curandera errante guardan como reliquias un palo y un cuenco.
- || The knot-tiers bind a thread for every wish and never say which. || Quienes anudan atan un hilo por cada deseo y nunca dicen cuál.
- || Those of the Closed Book keep one holy text that none of them has opened. || Los del Libro Cerrado custodian un texto santo que ninguno ha abierto.
- || A luck-rite of coins and salt survives among gamblers and carriers. || Entre jugadores y arrieros sobrevive un rito de la suerte con monedas y sal.
- || A small fellowship of widows keeps its own prayers and admits nobody else. || Una pequeña hermandad de viudas tiene sus rezos propios y no admite a nadie más.
- || Midwives keep old words for a birth that the clergy have never approved. || Las parteras guardan para los partos unas palabras antiguas que el clero nunca aprobó.
- || The Barefoot own nothing they cannot carry and preach on corners. || Los Descalzos no tienen nada que no puedan cargar y predican en las esquinas.
river|coast || Boat folk tip the first mouthful over the side for the Drowned Mother. || La gente de las barcas echa el primer bocado por la borda para la Madre Ahogada.
forest || Charcoal burners honour a horned shadow they prefer not to describe. || Los carboneros honran a una sombra con cuernos que prefieren no describir.
mountain|mine|underground || Miners keep a bearded figure of clay and give it a share of every meal. || Los mineros tienen una figura barbuda de barro y le dan parte de cada comida.
farm !underground || At sowing, some bury a doll of straw as their grandparents did. || Al sembrar, algunos entierran un muñeco de paja como hacían sus abuelos.
underground || Those of the Echo whisper their wishes into a crack and wait for the answer. || Los del Eco susurran sus deseos en una grieta y aguardan la respuesta.
trade|post|city || Foreign traders have brought a quiet rite of scales and incense. || Mercaderes de fuera han traído un rito discreto de balanzas e incienso.
trade|post|city || Carters from far off honour a road spirit with a ribbon on the axle. || Carreteros de lejos honran a un espíritu del camino con una cinta en el eje.
fort|war || Some soldiers swear by a lucky sergeant long dead and carry his buttons. || Algunos soldados juran por un sargento con suerte muerto hace mucho y llevan botones suyos.
city|capital || Scholars meet to honour Doubt, with a candle and rather too much wine. || Unos eruditos se juntan a honrar a la Duda con una vela y bastante vino.
city|capital || A fashionable circle of the well-off consults a sleeper who talks. || Un círculo de gente pudiente, muy de moda, consulta a una durmiente que habla.
city|capital|post || Exiles keep the feasts of a homeland most of them have never seen. || Unos exiliados guardan las fiestas de una patria que casi ninguno ha visto.
desert || Some follow the Well Sleeper and will not draw water at noon. || Algunos siguen al Durmiente del Pozo y no sacan agua a mediodía.
cold|snow || A few feed the Winter Guest, who is asked each year to leave early. || Unos cuantos dan de comer al Huésped del Invierno, a quien cada año piden que se vaya pronto.
"""

SECRETS = """
clergy || {priest} no longer believes a word and goes on because people need it said. || {priest} ya no cree ni una palabra y sigue porque la gente necesita oírlo.
clergy || {priest} has been keeping two accounts of the offerings, and only one is shown. || {priest} lleva dos cuentas de las ofrendas y solo enseña una.
clergy || {priest} heard a confession of murder and has told no one. || {priest} oyó en confesión un asesinato y no se lo ha contado a nadie.
clergy || {priest} was never properly ordained; the letter of appointment is forged. || {priest} nunca recibió las órdenes como es debido: la carta de nombramiento es falsa.
clergy || {priest} sends money every month to a child nobody here knows about. || {priest} manda dinero cada mes a una criatura de la que aquí nadie sabe.
clergy || {priest} has had the same dream for a month and fears it is a summons. || {priest} lleva un mes con el mismo sueño y teme que sea una llamada.
clergy || {priest} secretly keeps the rites of an older faith after the others leave. || {priest} celebra a escondidas los ritos de una fe anterior cuando los demás se van.
clergy !home || {priest} has pawned one of the sacred vessels and put a copy in its place. || {priest} ha empeñado uno de los vasos sagrados y ha puesto una copia.
!home || The relic honoured on holy days is a sheep bone, and one keeper knows it. || La reliquia que se venera en los días santos es un hueso de oveja, y alguien que la guarda lo sabe.
!home || Beneath the floor of the house of prayer lies a grave with no name and a sword. || Bajo el suelo de la casa de oración hay una tumba sin nombre y con una espada.
!home || The oldest holy text has a page cut out, and the page is not lost. || Al texto santo más antiguo le falta una hoja cortada, y la hoja no se ha perdido.
!home || Part of the offerings pays off a band that threatened to burn the house down. || Parte de las ofrendas paga a una cuadrilla que amenazó con quemar la casa.
!home || The famous miracle of the weeping stone is a cracked pipe. || El famoso milagro de la piedra que llora es una cañería rajada.
!home || The store of the faith holds weapons, left there for a day that was never named. || El almacén de la fe esconde armas, dejadas allí para un día que nunca se dijo.
!home || A fugitive has slept behind the altar since the last holy day. || Un prófugo duerme detrás del altar desde el último día santo.
!home || The register of births was altered to make an heir legitimate. || El registro de nacimientos se retocó para hacer legítimo a un heredero.
!home || The sacred flame went out last winter and was relit with kitchen embers. || La llama sagrada se apagó el invierno pasado y se volvió a encender con brasas de cocina.
!home || The land under the house of prayer was never given; the deed names another owner. || El suelo de la casa de oración nunca fue donado: la escritura nombra a otro dueño.
!home || Letters from higher in the faith order the house closed, and they have not been opened in public. || Unas cartas de más arriba ordenan cerrar la casa, y no se han leído en público.
!home || Alms meant for the poor have been lent out at interest for years. || Las limosnas para los pobres llevan años prestadas a interés.
- || The words everybody repeats were changed a generation ago, on purpose. || Las palabras que todos repiten se cambiaron hace una generación, a propósito.
- || The holy day falls on the anniversary of a massacre that the faith was part of. || El día santo cae en el aniversario de una matanza en la que la fe tuvo parte.
- || The figure that everybody honours was, in life, on the other side. || La figura que todos honran estuvo, en vida, en el otro bando.
- || One family has always been paid to play the part of the sign from above. || A una familia se le ha pagado siempre por hacer de señal del cielo.
- || Someone is writing the new revelations at night and leaving them to be found. || Alguien escribe de noche las nuevas revelaciones y las deja para que las encuentren.
- || The quarrel about the rites is fed by one person who gains from both sides. || La riña por los ritos la atiza una sola persona que gana con los dos bandos.
- || The founding vow included a yearly payment that has not been made in decades. || El voto fundacional incluía un pago anual que lleva décadas sin hacerse.
- || Several of the most devout belong to another faith and keep up appearances. || Varios de los más devotos son de otra fe y guardan las apariencias.
- || The healing water everyone praises makes the weak ill. || El agua que cura, tan alabada, enferma a los débiles.
- || The first teacher of the faith here fled a debt, not a persecution. || Quien primero enseñó aquí la fe huía de una deuda y no de una persecución.
"""

HOOKS = """
- || The thing carried on the holy day has vanished a week before it is needed. || Lo que se lleva en el día santo ha desaparecido a una semana de necesitarlo.
- || Someone must fetch a blessed flame from far away without letting it die. || Alguien tiene que traer de lejos una llama bendita sin dejar que se apague.
- || A stranger claims to be the saint returned and is eating very well. || Un forastero asegura ser la figura santa que vuelve, y come estupendamente.
- || A child has begun reciting words that only the dead clergy knew. || Una criatura ha empezado a recitar palabras que solo sabía un clero ya muerto.
- || Two groups mean to hold the same rite in the same place at the same hour. || Dos grupos piensan celebrar el mismo rito en el mismo sitio a la misma hora.
- || An heir wants a dead parent's gift to the faith back, and the papers are missing. || Quien hereda quiere recuperar el donativo de un difunto a la fe, y faltan los papeles.
- || Offerings left at night are being taken, and the thief leaves thanks in writing. || Alguien se lleva de noche las ofrendas y deja las gracias por escrito.
- || An envoy of the faith is due to inspect, and something must be put right before then. || Va a llegar un visitador de la fe y hay algo que arreglar antes.
- || A dying person asks for a rite that has been forbidden for years. || Una persona moribunda pide un rito que lleva años prohibido.
- || The bell rang at night with no one near the rope. || La campana sonó de noche sin nadie cerca de la cuerda.
- || A convert needs safe passage away from a family that will not accept it. || Alguien que ha cambiado de fe necesita salir a salvo de una familia que no lo admite.
- || The only one who knows the long chant has gone missing on the road. || La única persona que sabe el canto largo ha desaparecido en el camino.
- || Bones have turned up where a new wall was to go, and two faiths claim them. || Han salido huesos donde iba un muro nuevo, y dos fes los reclaman.
- || A painting of the holy figure has acquired a face everyone recognises. || A una pintura de la figura santa le ha salido una cara que todos reconocen.
- || Someone offers good money to have a holy day moved by a week. || Alguien ofrece buen dinero por correr una semana un día santo.
- || The food for the feast has been bought up by a single hand. || Una sola mano ha acaparado la comida de la fiesta.
- || A pilgrim left a sealed box to be collected, and three people have come for it. || Un peregrino dejó una caja sellada para que la recogieran, y han venido tres.
- || A vow made long ago falls due, and nobody wants to be the one to keep it. || Vence un voto antiguo y nadie quiere ser quien lo cumpla.
- || The clergy ask for discreet help with a blessing that went wrong. || El clero pide ayuda discreta con una bendición que salió mal.
- !home || A thief has taken sanctuary and will come out for one person only. || Un ladrón se ha acogido a sagrado y solo saldrá ante una persona.
clergy || {priest} wants an escort to a meeting that must not be known about. || {priest} quiere escolta para una reunión de la que nadie debe enterarse.
clergy || {priest} asks for someone to find out who has been sending threats. || {priest} pide que alguien averigüe quién envía amenazas.
clergy || {priest} needs a witness from outside for something found in a wall. || {priest} necesita un testigo de fuera para algo hallado en una pared.
clergy || {priest} has named no successor and three people are behaving oddly. || {priest} no ha nombrado sucesor y tres personas se comportan de forma rara.
- || A sign everybody saw last night will be argued over until someone explains it. || La señal que todos vieron anoche se discutirá hasta que alguien la explique.
"""

# What ties a hook to the rest of the sheet
TIE_NOTICE = (
    ("The notice “{title}” may be the way in.", "El anuncio «{title}» puede ser la puerta de entrada."),
    ("Whoever answers the notice “{title}” will stumble on it.", "Quien responda al anuncio «{title}» se topará con ello."),
)  # fmt: skip

TIE_LEGEND = (
    ("Some link it to the tale told about {place}.", "Hay quien lo une a lo que se cuenta {de_place}."),
    ("The old tale about {place} gives a clue.", "La vieja historia sobre {place} da una pista."),
)  # fmt: skip

TIE_FACTION = (
    ("There is a faction with its eye on it: {faction}.", "Hay una facción pendiente del asunto: {faction}."),
    ("Also meddling: {faction}.", "También anda metiendo mano: {faction}."),
)  # fmt: skip
