"""General hooks: they assert nothing about the settlement, so every one is always valid.

No building, landscape, trade or office is named here, because a general hook must hold in a
village, in a fort and in a cave dwelling alike. People are only ever mentioned by role.
"""

from .hook_more_general import extend
from .hook_types import ALL, HookTemplate, hook, say

GENERAL: tuple[HookTemplate, ...] = (
    hook(
        "old_coin",
        ALL,
        say(
            "A traveller paid for supper with a coin nobody here had ever seen, then asked who "
            "still remembers the old tolls.",
            "Una viajera pagó la cena con una moneda que nadie había visto jamás, y luego preguntó "
            "quién se acuerda todavía de los viejos portazgos.",
            "The traveller is the agent of a distant family that lost a strongbox near here "
            "generations ago; the coin is bait to find someone who knows the old routes. She pays "
            "well for guides, but a rival with the same clue and fewer scruples is a day behind "
            "her. If nobody helps her, he will dig alone, and whatever is buried goes to the "
            "highest bidder.",
            "La viajera es enviada de una familia lejana que perdió un cofre por aquí cerca hace "
            "generaciones; la moneda es un cebo para dar con alguien que conozca los caminos "
            "viejos. Paga bien a los guías, pero un rival con la misma pista y menos escrúpulos "
            "la sigue a un día de distancia. Si nadie la ayuda, él excavará solo, y lo que haya "
            "enterrado será para quien más pague.",
        ),
    ),
    hook(
        "humming",
        ALL,
        say(
            "Half the people here have woken humming a tune nobody can name, and its last line "
            "changes every night.",
            "La mitad de la gente se ha despertado tarareando una melodía que nadie sabe "
            "nombrar, y el último verso cambia cada noche.",
            "A sleeper who cannot be woken, kept in a locked room by a family ashamed of the "
            "illness, is singing in dreams, and the tune is the way to something the family "
            "buried long ago. The family wants the sleeper left alone, the hummers want the song "
            "finished, and if the last line is ever sung the sleeper may stop breathing.",
            "Una durmiente que no despierta, encerrada por una familia que se avergüenza de su "
            "mal, canta en sueños, y la melodía es el camino hacia algo que la familia enterró "
            "hace mucho. La familia quiere que la dejen en paz, quienes tararean quieren que la "
            "canción se acabe, y si alguien llega a cantar el último verso, la durmiente podría "
            "dejar de respirar.",
        ),
    ),
    hook(
        "debts_paid",
        ALL,
        say(
            "Somebody is paying off other people's debts in the dead of night, always to the "
            "exact coin and never with a word.",
            "Alguien salda las deudas ajenas en plena noche, siempre hasta el último céntimo y "
            "sin decir una palabra.",
            "The payer is a former swindler who ruined several households and is racing a "
            "fatal illness to put right the list in his ledger. Only one debt is left, the "
            "largest, owed to a man who would rather see him dead and has hired people to do it. "
            "He needs someone to carry the last payment, or to make the creditor listen.",
            "Quien paga es un antiguo estafador que arruinó a varias familias y corre contra una "
            "enfermedad mortal para enmendar la lista de su libro de cuentas. Solo le queda una "
            "deuda, la mayor, con un hombre que preferiría verlo muerto y ha contratado a "
            "quien lo haga. Necesita a alguien que lleve el último pago, o que obligue al "
            "acreedor a escucharlo.",
        ),
    ),
    hook(
        "unclaimed_letter",
        ALL,
        say(
            "A sealed letter has gone unclaimed for a month, and everyone who reads the name "
            "on it sees a different one.",
            "Una carta lacrada lleva un mes sin que nadie la reclame, y quien lee el nombre del "
            "sobre ve uno distinto.",
            "The ink shows each reader the name of the person they most owe. It comes from an "
            "old creditor who means to collect every debt in the place at once, and he will "
            "arrive in person at the end of the month. People can settle their debts quietly "
            "before then, or someone can find him first and bargain for all of them.",
            "La tinta muestra a cada lector el nombre de la persona a quien más debe. La envía "
            "un viejo acreedor que pretende cobrar de golpe todas las deudas del lugar, y "
            "llegará en persona a final de mes. Cada cual puede saldar lo suyo en silencio antes "
            "de eso, o alguien puede dar con él primero y negociar por todos.",
        ),
    ),
    hook(
        "tally_marks",
        ALL,
        say(
            "Somebody chalks a tally mark on a doorpost every morning, one more each day, and "
            "nobody admits to having seen who does it.",
            "Alguien dibuja con tiza una raya en un marco de puerta cada mañana, una más cada "
            "día, y nadie reconoce haber visto quién es.",
            "The marks count the days to the end of a bargain struck long ago with something "
            "that comes to collect. The one who chalks them is a clerk who made the bargain on "
            "everybody's behalf and is too ashamed to say so. The last day is close: the place "
            "can renegotiate, hand over what was promised, or flee.",
            "Las rayas cuentan los días que faltan para el final de un pacto sellado hace "
            "tiempo con algo que viene a cobrar. Quien las traza es un escribiente que cerró "
            "el trato en nombre de todos y le da vergüenza confesarlo. El último día se acerca: "
            "se puede renegociar, entregar lo prometido o huir.",
        ),
    ),
    hook(
        "young_claimant",
        ALL,
        say(
            "A young stranger insists that he is owed a share of everything here, and offers "
            "a ring as proof.",
            "Un joven forastero asegura que le corresponde una parte de todo lo de aquí, y "
            "ofrece un anillo como prueba.",
            "The ring is genuine, but he is the grandchild of an exile, not the heir of a "
            "lord, and the family that stayed has enjoyed the exile's inheritance for three "
            "generations. He is honest and naive; a schemer is steering his claim to cause "
            "trouble. Win him justice, buy him off, or unmask the schemer first.",
            "El anillo es auténtico, pero el joven es nieto de un desterrado, no heredero de "
            "ningún señor, y la familia que se quedó ha disfrutado la herencia del desterrado "
            "durante tres generaciones. Es honrado e ingenuo; un intrigante dirige su "
            "reclamación para sembrar discordia. Hay que hacerle justicia, comprarle el "
            "silencio o desenmascarar antes al intrigante.",
        ),
    ),
    hook(
        "shared_dream",
        ALL,
        say(
            "Three people who have never spoken swear they dreamed the same door last night, "
            "and each describes it down to the scratches.",
            "Tres personas que jamás se han dirigido la palabra juran haber soñado anoche la "
            "misma puerta, y cada una la describe hasta el último arañazo.",
            "The door is real and hidden in plain sight, behind something everyone passes "
            "daily. The families of the dreamers helped seal it two generations ago, and the "
            "seal is failing. If nobody opens it and deals with what waits inside, the dreams "
            "will spread to more people, and then the thing will wake.",
            "La puerta existe y está a la vista de todos, detrás de algo ante lo que se pasa "
            "cada día. Las familias de los soñadores ayudaron a sellarla hace dos generaciones, "
            "y el sello se debilita. Si nadie la abre y se enfrenta a lo que espera dentro, los "
            "sueños llegarán a más gente, y entonces aquello despertará.",
        ),
    ),
    hook(
        "stray_dog",
        ALL,
        say(
            "A scrawny stray has taken to tugging people by the sleeve and leading them away, "
            "but only when they are alone.",
            "Un perro callejero esquelético tira de la manga a la gente para llevársela, pero "
            "solo cuando va sola.",
            "The dog belonged to a hermit who died in a fall, and it is leading people to the "
            "body, which lies beside a ledger of old debts the hermit kept. The hermit's heirs, "
            "a quarrelsome pair, have heard of it and want the dog gone before anyone looks. "
            "Whoever follows it finds the ledger first and chooses whom to tell.",
            "Era de un ermitaño que murió en una caída, y guía a la gente hasta el "
            "cadáver, que aún custodia un libro de viejas deudas que el ermitaño llevaba. Los "
            "herederos, una pareja pendenciera, se han enterado y quieren quitarse el perro de "
            "encima antes de que alguien mire. Quien lo siga encontrará el libro primero y "
            "decidirá a quién se lo cuenta.",
        ),
    ),
    hook(
        "feuding_households",
        ALL,
        say(
            "Two households have stopped speaking, and each says the other stole something, "
            "though neither will say what.",
            "Dos familias han dejado de hablarse, y cada una dice que la otra le robó algo, "
            "aunque ninguna quiere decir qué.",
            "Both were robbed by the same peddler, who played them against each other; what he "
            "took is one half each of a pair that is worth a fortune only when joined. The feud "
            "is turning violent. It ends if someone catches the peddler, or reunites the pair "
            "and decides which family keeps it.",
            "A las dos las robó el mismo buhonero, que las enfrentó entre sí; se llevó la mitad "
            "de un par que solo vale una fortuna unido. La disputa se vuelve violenta. Se acaba "
            "si alguien atrapa al buhonero, o reúne las dos mitades y decide en qué casa se "
            "queda el conjunto.",
        ),
    ),
    hook(
        "triple_performer",
        ALL,
        say(
            "A travelling performer was seen in three places at the same hour, doing the same "
            "trick each time.",
            "Un artista ambulante fue visto a la misma hora en tres sitios distintos, haciendo "
            "cada vez el mismo truco.",
            "They are three siblings who share one act and one debt, and they split up to "
            "hide from a creditor who is almost upon them. One has already been caught and is "
            "being held for ransom. The others will pay everything they have, but they would "
            "rather someone paid the creditor in their name.",
            "Son tres hermanos que comparten un número y una deuda, y se separan para esconderse "
            "de un acreedor que casi los alcanza. Uno ya ha caído y lo retienen a cambio de "
            "rescate. Los otros darán todo lo que tienen, pero prefieren que alguien pague al "
            "acreedor en su nombre.",
        ),
    ),
    hook(
        "wager",
        ALL,
        say(
            "People are laying odds on which household will be the first to leave before the "
            "month is out, and the odds shift every day.",
            "La gente apuesta a qué familia será la primera en marcharse antes de que acabe el "
            "mes, y las cuotas cambian a diario.",
            "The one who takes the bets is a swindler who has paid someone to frighten the "
            "favourite household into leaving. The family does not know why it is being "
            "menaced. Unmask him and they stay; ignore it and a good family goes while he "
            "pockets the winnings.",
            "Quien recoge las apuestas es un tramposo que ha pagado a alguien para asustar a la "
            "familia favorita y que se vaya. La familia no sabe por qué la acosan. Si lo "
            "desenmascaran, se queda; si lo dejan correr, una buena familia se marcha y él se "
            "embolsa las ganancias.",
        ),
    ),
    hook(
        "whistler",
        ALL,
        say(
            "Whoever walks alone after dark says someone whistles a few steps behind, and the "
            "whistling stops when they turn.",
            "Quien camina solo de noche dice que alguien silba unos pasos por detrás, y que el "
            "silbido se corta en cuanto se vuelve.",
            "A deserter is hiding nearby and whistles to keep his courage up. He is terrified, "
            "not dangerous, and he knows of a plot to ambush someone important that he is too "
            "afraid to report. Hand him in and he may hang; hear him out and the victim can be "
            "warned, but the plotters will come looking for him.",
            "Un desertor se esconde por aquí cerca y silba para darse ánimos. Está aterrado, no "
            "es peligroso, y conoce un plan para tender una emboscada a alguien importante que "
            "no se atreve a denunciar. Si lo entregan quizá lo ahorquen; si lo escuchan, se "
            "puede avisar a la víctima, pero los conspiradores irán a buscarlo.",
        ),
    ),
    hook(
        "wedding",
        ALL,
        say(
            "A wedding has been announced between two households that have hated each other "
            "for years, and everyone is waiting for the catch.",
            "Se ha anunciado una boda entre dos familias que se odian desde hace años, y todo "
            "el mundo espera a ver dónde está la trampa.",
            "Both families are secretly ruined and the match is the only way to pool what is "
            "left, but the couple love other people. A guest who knows the truth is blackmailing "
            "both houses. The wedding can go ahead, be stopped, or be turned into a trap for the "
            "blackmailer.",
            "Las dos familias están arruinadas en secreto y el enlace es la única manera de "
            "juntar lo que les queda, pero los novios aman a otras personas. Un invitado que "
            "conoce la verdad chantajea a ambas casas. La boda puede seguir adelante, "
            "estropearse o convertirse en una trampa para el chantajista.",
        ),
    ),
    hook(
        "night_stall",
        ALL,
        say(
            "They say a stall appears for one night each month and sells only things that "
            "were lost, and that it is gone by morning.",
            "Dicen que una vez al mes aparece por una noche un puesto que vende solo cosas "
            "perdidas, y que al amanecer ya no está.",
            "The stall belongs to a ring of thieves who sell stolen goods back to their owners "
            "to avoid being hunted. They deal with anyone who comes alone and keeps quiet. "
            "This month they also hold something a powerful visitor wants back at any price, "
            "and that visitor will not be gentle.",
            "El puesto es de una banda de ladrones que revende lo robado a sus dueños para que "
            "nadie los persiga. Tratan con quien llega solo y sabe callar. Este mes, además, "
            "tienen algo que un visitante poderoso quiere recuperar a cualquier precio, y ese "
            "visitante no será amable.",
        ),
    ),
)

# Content version 4: more variants of these templates, and new templates (appended, never edited)
GENERAL = extend(GENERAL)
