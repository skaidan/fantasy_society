"""The Spanish texts that depend on a faction, marked so that every such word agrees with it.

A Spanish option
the text as it was written is the key, and the text below, with the words that depend on the faction
marked, is what is used in its place. A mark is ``<slot:forms>`` (read ``factions.agreement`` for the
syntax); a text with its marks replaced by their first form is exactly the old option, which is what
every line is checked against. Nothing here is a new option: no list changes length or order.

One text a line; ``#`` lines and blank lines are skipped.
"""

# the reasons of the relations (``factions.relation_reasons``), with ``a`` and ``b`` for the two ends
REASONS_15 = """
<a> y <b> han acordado no meterse en los asuntos <a+b:del otro|de la otra>, y el acuerdo se mantiene.
<a> y <b> se intercambian favores en una cuenta que <a+b:ninguno|ninguna> lleva del todo limpia.
<a> <a:presta|prestan> su fuerza <b_a> en el mercado, y a cambio <b> <a:le|les> <b:presta|prestan> su nombre.
<a> <a:envía|envían> a sus miembros más jóvenes a aprender con <b>, y <b> <b:envía|envían> a los suyos a aprender con <a>.
<a> <a:salió|salieron> como garante de <b> ante quienes mandan, y <b> nunca <a:le|les> <b:ha|han> dado motivos para lamentarlo.
<a> y <b> se reparten el banquete de la cosecha: <a> <a:pone|ponen> la carne y <b> la música.
<a> <a:comparte|comparten> con <b> sus turnos de vigilancia nocturna para que cada callejón tenga una linterna encendida.
Cada año, en el día de su fundación, <a> <a:envía|envían> una hogaza a <b> y <b> <b:envía|envían> un queso a <a>.
<a> <a:apoya|apoyan> a <b> en cada votación, y [él|ella] no olvida de quién es esa voz.
<a> <a:ha|han> hecho de <b> su voz ante quienes mandan.
<a> <a:paga|pagan> las cenas de <b>, y [él|ella] lo devuelve con atenciones.
<a> <a:dio|dieron> a <b> un sitio en su mesa cuando nadie más lo hizo.
<a> <a:abrió|abrieron> su sede para la boda de <b> cuando nadie más quiso.
<b> enseña un oficio a los hijos de los miembros <a_de>, y <a> <a:paga|pagan> lo que puede.
<a> <a:pagó|pagaron> la fianza de <b> tras una noche en el calabozo, y desde entonces <b> está de su parte.
<a> <a:arregla|arreglan> las herramientas de <b> sin cobrar, y <b> elogia ese trabajo en todas las puertas.
<b> cuida de los miembros enfermos <a_de>, y <a> le <a:mantiene|mantienen> llena la despensa a cambio.
<a> <a:respaldó|respaldaron> a <b> en una disputa por un mojón, y el mojón sigue donde dijo <b>.
<b> cedió <a_a> su primera sala de reuniones, y <a> no lo <a:ha|han> olvidado.
<a> <a:envía|envían> a <b> lo primero de todo lo que <a:produce|producen>, y <b> lo paga con buena fama.
<a> <a:vigiló|vigilaron> la casa de <b> durante todo el invierno que <b> pasó fuera.
<a> <a:reserva|reservan> a <b> un asiento de honor en su fiesta anual, y nadie más puede ocuparlo.
<a> <a:comparte|comparten> sus provisiones con <b> en las semanas flacas, y <b> le cuenta lo que se oye por los caminos.
<a> <a:dio|dieron> trabajo a la familia de <b> cuando fracasó la cosecha.
<a> <a:defiende|defienden> a <b> de las habladurías allí donde beben sus miembros.
<a> <a:paga|pagan> a un maestro para los niños de la calle de <b>, y <b> le manda voluntarios cuando los pide.
<b> llevó una disputa ante <a> para que la <a:resolviera|resolvieran> y acató el fallo aunque iba en contra de su propio interés.
<a> <a:ha|han> nombrado a <b> miembro de honor, con banda y sin cuotas.
<a> <a:pagó|pagaron> la multa cuando sorprendieron a <b> en la calle pasado el toque de queda llevando sus mensajes.
<a> va {atrasado|atrasada} con un préstamo, y <b> <b:ha|han> tenido paciencia hasta ahora.
<b> <b:ayudó|ayudaron> a <a> a montar su negocio y <b:espera|esperan> que no se lo olvide.
<b> <b:pagó|pagaron> la formación de <a>, y desde entonces le <b:pide|piden> cosas.
<b> <b:guarda|guardan> las escrituras de la casa de <a> como garantía de un préstamo.
<b> <b:pagó|pagaron> el rescate que libró a <a> de unos bandidos, y <a> lo devuelve con servicios.
<b> <b:compró|compraron> herramientas nuevas para <a> tras un incendio, y <a> se las va pagando con cada encargo.
<b> <b:dio|dieron> a <a> grano de siembra a crédito tras una plaga, que vence en la próxima cosecha.
<b> <b:puede|pueden> reclamar a <a> un día de trabajo cada mes hasta que se pague una deuda.
<b> <b:sacó|sacaron> a <a> del calabozo de deudores pagando la suma, y <a> queda en deuda con <b> hasta que se la devuelva.
<a> perdió un pleito y <b> <b:pagó|pagaron> la indemnización, así que la suma está ahora a nombre de <a>.
<b> <b:envió|enviaron> a un curandero que sanó a <a>, y la tarifa sigue sin pagarse.
<b> <b:confió|confiaron> a <a> un carro de mercancías que no volvió, y la pérdida se anotó en la cuenta de <a>.
<b> <b:pagó|pagaron> la reconstrucción del granero de <a> tras un incendio, y <a> firmó un pagaré por la suma.
<b> <b:arrendó|arrendaron> una tierra a <a> con una renta que sube cada año.
El tribunal multó a <a>, <b> <b:prestó|prestaron> la suma, y los cobradores visitan ahora a <a> cada mes.
<a> <a:pidió|pidieron> mucho dinero prestado <b_a> en un mal año y aún <a:sigue|siguen> pagando.
<a> <a:debe|deben> favores <b_a> de cuando <a:era débil|eran débiles>, y <b> <b:tiene|tienen> buena memoria.
<a> <a:ocupa|ocupan> su lugar de reunión en las condiciones que fijó <b>.
<b> <b:pagó|pagaron> los entierros de los miembros <a_de> muertos en un mal año y aún no <b:ha|han> pedido que se lo devuelvan.
<a> <a:firmó|firmaron> con <b_l> un papel que ahora <a:desearía|desearían> haber leído.
<b> <b:abasteció|abastecieron> a crédito <a_a> durante un invierno duro.
<a> <a:paga|pagan> cada año una parte <b_a> y lo <a:llama|llaman> regalo.
<a> <a:prometió|prometieron> un favor <b_a> a cambio de un préstamo, y se acerca la fecha de pagarlo.
<a> <a:alquila|alquilan> su sede a <b> y <a:lleva|llevan> dos trimestres de retraso.
<a> <a:adeuda|adeudan> a <b> el grano de una mala cosecha, que debe pagarse en especie.
<b> <b:pagó|pagaron> la multa que habría disuelto a <a>, y <b:guarda|guardan> su carta como garantía.
<a> <a:compró|compraron> el derecho a usar el emblema <b_de> y lo <a:paga|pagan> cada año.
<a> aún <a:debe|deben> a <b> el coste de un banquete que <a:dio|dieron> sin poder pagarlo.
<a> <a:perdió|perdieron> un pleito contra <b> y <a:paga|pagan> la indemnización en plazos anuales.
<a> <a:tomó|tomaron> prestados a tres de los mejores miembros <b_de> durante una temporada y no <a:ha|han> pagado sus jornales.
<a> <a:paga|pagan> a <b> un tributo anual de velas que empezó siendo un pago único.
<b> <b:compró|compraron> el edificio donde se reúne <a>, y <a> <a:paga|pagan> el alquiler a plazos.
<a> aún no <a:ha|han> pagado a <b> las herramientas que <a:le|les> <b:prestó|prestaron> para reconstruir tras el incendio.
<a> <a:cedió|cedieron> a <b> los beneficios de su fiesta anual durante tres años.
<a> se <a:fundó|fundaron> con dinero de <b> que nunca se ha devuelto del todo.
<a> <a:debe|deben> enviar a <b> una docena de brazos fuertes en cada cosecha hasta pagar un viejo préstamo.
<b> <b:pagó|pagaron> las costas del último juicio <a_de>, y la cuenta sigue sin saldarse.
<a> <a:debe|deben> a <b> un barril de aceite para lámparas cada temporada por un viejo favor.
<a> <a:pidió|pidieron> prestado el estandarte <b_de> para una procesión, y la tela se perdió.
<a> <a:debe|deben> una compensación a <b> por un puesto que sus miembros destrozaron en una feria.
<a> <a:ofreció|ofrecieron> a <b> voto en su consejo como precio de un préstamo, y ese voto nunca se ha contado.
<a> <a:ha|han> pagado a <b> solo la mitad de lo acordado por usar su pozo.
<a> <a:debe|deben> a <b> treinta días de trabajo de cada uno de sus miembros, una deuda más antigua que quienes la dirigen hoy.
<a> <a:vendió|vendieron> a <b> toda su producción de un año y solo <a:ha|han> entregado la mitad.
<a> <a:prometió|prometieron> que el camino sería seguro para los carros <b_de>, y <b> aún <b:reclama|reclaman> el precio de lo perdido.
<b> <b:guarda|guardan> las llaves del almacén <a_de> en garantía de un préstamo.
<b> <b:sostiene|sostienen> que la plata entregada <a_a> fue un préstamo, y <b:tiene|tienen> testigos.
<a> <a:entrega|entregan> a <b> una parte de cada cuota que <a:cobra|cobran>, para devolver el préstamo con que <a:nació|nacieron>.
<a> <a:acordó|acordaron> enviar a su mejor cocinero a cada banquete <b_de> hasta saldar una deuda de honor.
<a> aún <a:debe|deben> a <b> la madera con que se levantó su sede.
<a> <a:hipotecó|hipotecaron> a <b> su parte del pasto común.
<a> <a:debe|deben> a <b> los intereses de un préstamo cuyo capital se perdonó hace mucho.
<a> <a:prometió|prometieron> a <b> una parte de cualquier herencia que <a:reciba|reciban>, y acaba de leerse un testamento.
<a> no <a:entregó|entregaron> la cera que <b> <b:pagó|pagaron> por adelantado.
<a> <a:debe|deben> pedir permiso a <b> antes de gastar más de diez monedas de plata, hasta devolver un préstamo.
<a> <a:acusa|acusan> <b_a> de hacer trampas y <b> <b:acusa|acusan> <a_a> de mentir; las dos partes tienen algo de razón.
<a> y <b> han pujado <a+b=1:uno contra otro|una contra otra> por todo lo que ha salido este año.
Hace años <a> se llevó a los mejores miembros <b_de>, y desde entonces <b> <b:espera|esperan> el momento justo.
Cada vez que <a> <a:cuelga|cuelgan> un rótulo nuevo, <b> <b:cuelga|cuelgan> uno más grande a su lado.
<a> <a:cierra|cierran> su puerta a quien haya comido en la mesa <b_de>.
<a> <a:prohíbe|prohíben> a sus miembros casarse con gente <b_de>, y algunos lo han hecho.
<b> <b:abrió|abrieron> una sede en la misma calle donde ya <a:tiene|tienen> la suya <a>.
<a> se <a:ha|han> puesto en contra de <b> a la menor ocasión este año.
<b> negó en público un favor a <a>, y no lo <a:ha|han> olvidado.
<b> opina que <a> <a:tiene|tienen> demasiado peso en el lugar, y lo dice.
<a> <a:querría|querrían> ver a <b> fuera de su puesto.
<a> <a:culpa|culpan> a <b> de una pérdida que nunca ha compensado.
<a> se <a:negó|negaron> a admitir a <b>, que ahora enseña el mismo oficio a otras personas.
<a> <a:ha|han> presentado dos veces a un candidato contra <b>.
<b> se ganó el favor del mecenas al que <a:cortejaba|cortejaban> <a> desde hacía años.
<a> <a:despreció|desprecieron> en público el trabajo de <b>, y <b> ha contestado con otro mejor.
<b> se niega a pagar las cuotas que <a> <a:dice|dicen> que deben pagar todos los del oficio.
<a> <a:vende|venden> por debajo del coste lo mismo que vende <b>, y <a:lleva|llevan> un año haciéndolo.
<a> <a:ha|han> superado la oferta de <b> por el mejor puesto en tres ferias seguidas.
<a> <a:dice|dicen> que la fiesta es suya, y <b> lleva diez años organizándola.
<a> <a:hizo|hicieron> saber que ninguno de sus miembros se dejaría ver con <b>.
<a> <a:pidió|pidieron> al tribunal que apartara a <b> de su cargo, y el tribunal se negó.
<a> <a:bloqueó|bloquearon> dos veces la petición de <b> ante el consejo.
<a> <a:pidió|pidieron> a sus miembros que no compren nada a <b>, y algunos aun así compran de noche.
<b> aceptó un cargo que <a> <a:ocupaba|ocupaban> desde hacía tres generaciones.
<b> dijo al consejo que <a> <a:cobra|cobran> demasiado por lo que hace.
<a> <a:conoce|conocen> una vieja deuda de <b> que [lo|la] avergonzaría ante todo el lugar.
<a> <a:guarda|guardan> un papel firmado que <b> preferiría que nadie leyera.
<a> <a:tiene|tienen> la única copia de un contrato que <b> firmó con otro nombre.
<b> pidió un favor a <a> una vez, y <a> no <a:ha|han> dejado de cobrárselo.
<a> <a:puede|pueden> probar que <b> mintió sobre dónde estaba una noche concreta.
<a> <a:paga|pagan> las deudas de <b>, y [él|ella] se las devuelve con firmas y silencio.
<a> <a:lleva|llevan> la cuenta de cada promesa que <b> ha roto y solo se la <a:enseña|enseñan> a [él|ella].
<a> <a:guarda|guardan> un registro de que <b> aceptó un soborno, y lo <a:muestra|muestran> cuando <b> se resiste.
<a> <a:pagó|pagaron> la multa que limpió el nombre de <b> y <a:conserva|conservan> el recibo como palanca.
<a> <a:descubrió|descubrieron> dónde oculta <b> sus ahorros al recaudador, y se <a:vale|valen> de ello.
<a> <a:guarda|guardan> una carta que muestra que el primer éxito de <b> fue comprado.
<a> <a:sabe|saben> que <b> faltó a su deber el día en que más importaba.
<a> <a:conserva|conservan> la declaración jurada de un testigo que vio a <b> en el lugar de un robo.
<a> <a:ha|han> ido dando crédito a <b> hasta que <b> ya no puede negarle nada.
<a> <a:sabe|saben> que la familia de <b> cambió de apellido hace mucho para ocultar un delito.
<a> <a:guarda|guardan> el rollo de juramentos donde <b> prestó lealtad a otro grupo.
<a> <a:tiene|tienen> el dibujo del sello falso que usó <b>.
<a> <a:podría|podrían> revelar que <b> sigue viendo a una persona con quien tenía prohibido encontrarse.
<a> <a:sabe|saben> que <b> mezcla paja en la harina que vende a los pobres.
<a> <a:vio|vieron> cómo <b> vendía una parte del terreno común que no le pertenecía.
<a> <a:tiene|tienen> pruebas de que <b> se quedó con un donativo destinado al santuario.
<a> <a:supo|supieron> por un antiguo criado de <b> qué hay enterrado bajo el suelo de su bodega.
<a> <a:hizo|hicieron> copias de las cartas que <b> creía haber quemado.
<a> <a:puede|pueden> demostrar que la fortuna de <b> empezó con un carro robado.
<a> <a:ha|han> anotado cada vez que <b> torció la ley en una vista.
<a> <a:sabe|saben> que <b> abandonó su puesto en pleno incendio para salvar sus cosas.
<a> <a:guarda|guardan> el anillo que <b> empeñó para pagar una deuda de juego.
<a> <a:vendió|vendieron> un favor a <b> hace tiempo, y el precio se renueva cada año.
<a> <a:sabe|saben> que <b> no es [el heredero|la heredera] que dice ser.
<a> <a:puede|pueden> probar que fue <b> quien escribió la canción que se burlaba de quienes mandan.
<a> <a:tiene|tienen> constancia de la noche en que <b> dejó abierta la celda de un preso.
<a> <a:sabe|saben> con quién se vio <b> en el camino para arreglar la venta de unas mercancías robadas.
<a> <a:posee|poseen> un contrato firmado por <b> que cede su casa si le sorprenden mintiendo.
<a> <a:ocultó|ocultaron> a <b> una semana tras una pelea que se les fue de las manos, y nunca le <a:ha|han> dejado olvidarlo.
<a> <a:sabe|saben> que <b> dio a la guardia los nombres de unos vecinos.
<a> <a:conoce|conocen> la verdad sobre las cuentas de la última cosecha que presentó <b>.
<a> <a:mantiene|mantienen> el nombre de <b> fuera de la lista de quienes eludieron la leva, a cambio de un precio.
<a> <a:guarda|guardan> la capa que <b> dejó atrás en el lugar de un incendio.
<a> <a:paga|pagan> el silencio de un testigo que podría arruinar a <b>.
<b> <b:dio|dieron> de comer a <a> en un año duro, y {él|ella} no lo ha olvidado.
<b> <b:defendió|defendieron> a <a> una vez ante todo el lugar, y {él|ella} no lo ha olvidado.
<b> <b:dio|dieron> cobijo a la familia de <a> durante un invierno duro, y <a> habla de <b> como de su propia familia.
<b> <b:enseñó|enseñaron> un oficio a <a>, y <a> lo devuelve formando a quienes vienen detrás.
<b> <b:dio|dieron> a <a> sus primeros clientes, y <a> le devuelve a cada recién llegado.
<a> <a:sigue|siguen> guardando rencor por una promesa que <b> <b:rompió|rompieron> hace una generación.
<b> se <b:quedó|quedaron> un contrato que <a> <a:llevaba|llevaban> un año intentando ganar.
<a> no <a:ha|han> perdonado <b_a> una noche en que se <a:quedó|quedaron> sin ayuda ante el problema.
<b> <b:ocupó|ocuparon> el asiento que por costumbre <a:tenía|tenían> <a> en la asamblea anual.
<a> <a:recuerda|recuerdan> que <b> <b:negó|negaron> cobijo a sus miembros durante una tormenta.
<a> <a:culpa|culpan> a <b> del incendio que destruyó su sede, aunque nada se probó.
<b> <b:vendió|vendieron> por debajo de los precios de <a> en una feria, cuando <a> más lo <a:necesitaba|necesitaban>.
<a> <a:quedó|quedaron> fuera del acuerdo que <b> <b:firmó|firmaron> con las autoridades.
<b> <b:puso|pusieron> al mecenas de <a> en su contra en una sola cena.
<a> no <a:ha|han> perdonado a <b> la condena de uno de sus miembros, que <b:pudo|pudieron> haber suavizado.
<b> <b:copió|copiaron> el oficio <a_de> y lo <b:vendió|vendieron> más barato.
<a> <a:celebró|celebraron> el funeral de un miembro al que <b> se <b:negó|negaron> a asistir.
<b> se <b:negó|negaron> a prestar su estandarte para el entierro de un fundador <a_de>.
<a> <a:perdió|perdieron> un pleito contra <b> que sus miembros aún llaman robo.
<a> <a:recuerda|recuerdan> un invierno en que <b> <b:vendió|vendieron> el grano al triple.
<b> <b:obtuvo|obtuvieron> la carta por la que <a> <a:había|habían> pagado.
<a> <a:recuerda|recuerdan> el día en que <b> <b:echó|echaron> a sus miembros de una sala alquilada de buena fe.
<a> <a:dice|dicen> que <b> <b:empezó|empezaron> la disputa con una burla a costa de sus dirigentes.
<b> <b:expulsó|expulsaron> a <a> de la sala que antes compartían, en un año de hambruna.
<b> <b:compró|compraron> la tierra para la que <a> <a:llevaba|llevaban> años ahorrando.
<a> <a:enseña|enseñan> a sus jóvenes que <b> <a:le|les> <b:hizo|hicieron> trampa, y <b> <b:enseña|enseñan> lo mismo sobre <a>.
<b> <b:quemó|quemaron> el estandarte <a_de> durante un motín.
<a> <a:envió|enviaron> el pésame a <b> tras una pérdida, y <b> <b:contestó|contestaron> con una factura.
<b> <b:dijo|dijeron> a las autoridades dónde <a:guardaba|guardaban> sus provisiones <a>.
<a> <a:guarda|guardan> rencor a <b> desde una disputa de hace años.
<a> <a:culpa|culpan> a <b> de que sus primeros planes se vinieran abajo.
<a> <a:recuerda|recuerdan> todos los insultos de <b>, que no son pocos.
<a> no <a:ha|han> perdonado a <b> un pleito que <a:le|les> costó los ingresos de un año.
<a> no <a:ha|han> perdonado a <b> un discurso en un funeral que ofendió a sus muertos.
<a> <a:recuerda|recuerdan> que <b> votó en contra en la votación que decidió su suerte.
<a> no <a:olvida|olvidan> que <b> <a:le|les> impuso un trato abusivo cuando más lo <a:necesitaba|necesitaban>.
<a> <a:culpa|culpan> a <b> de que fracasara una fiesta de la cosecha tras meses de preparativos.
<a> <a:dice|dicen> que <b> se quedó con un recuerdo que pertenece a sus muertos.
<a> <a:perdió|perdieron> un caballo de valor ante <b> en un juego y aún <a:discute|discuten> las reglas.
<b> dispersó con una broma el banquete de inauguración <a_de>, y <a> no se <a:ha|han> reído desde entonces.
<a> no <a:ha|han> olvidado que <b> puso fin por carta a una vieja amistad con sus dirigentes.
<a> <a:culpa|culpan> a <b> del frío que pasaron sus pobres tras una subida de impuestos.
A <a> todavía <a:le|les> escuece que <b> hospedara a sus rivales durante toda una temporada.
<b> dijo en el consejo que <a> nunca <a:había|habían> hecho falta.
<a> <a:lleva|llevan> la cuenta de lo que la familia de <b> <a:le|les> quitó durante tres generaciones.
<a> aún <a:canta|cantan> una canción sobre <b> que no es amable.
<b> estropeó una boda que <a> <a:llevaba|llevaban> un año preparando.
<a> nunca <a:ha|han> aceptado el fallo que dio <b> en una disputa sobre sus lindes.
<a> <a:recuerda|recuerdan> una promesa que <b> hizo en la cosecha y rompió antes del solsticio de invierno.
<a> <a:hace|hacen> responsable a <b> de la muerte de uno de sus miembros, aunque el tribunal [lo|la] absolvió.
<a> nunca <a:perdonó|perdonaron> a <b> que se marchara del banquete de fundación antes del brindis.
<b> se quedó con la llave de una sala que <a> <a:dice|dicen> que <a:le|les> correspondía.
<a> <a:culpa|culpan> a <b> de un rumor que <a:le|les> costó tres buenos miembros.
"""

# the rumours and truths about the factions (``hooks.society_rumours``), with ``f`` and ``g`` for the factions; a truth that follows a frame is here without the frame
HOOKS_15 = """
Lo que <f:quiera|quieran> <f> decide quién puede abrir taller aquí. Si nadie interviene, los talleres pequeños se comprarán o cerrarán esta misma temporada.
Alguien vende obra barata con su marca. Los compradores empiezan a dudar de cada herramienta, y <f> <f:debe|deben> encontrar al falsificador antes de que la duda <f:le|les> cueste el nombre. Un falsificador atrapado puede ser obligado a delatar a su proveedor.
<f> lo <f:pactó|pactaron> a puerta cerrada. Se puede romper el pacto o sacarle partido; los compradores que no puedan pagar acudirán a quien venda bajo cuerda.
El forastero es un agente de un gremio de otra población, en busca de un socio o de una víctima. <f> <f:debe|deben> decidir antes de la próxima feria, y una mala respuesta <f:le|les> abriría las puertas.
<f:Está|Están> acumulando género para estrangular el mercado: cuando suba el precio, <f:venderá|venderán>. Si se corta su suministro o se compra antes, se evita que medio lugar pague más este invierno.
Alguien quiere saber cuánto <f:tiene|tienen> realmente <f> antes de ofrecerse a <f=1:comprarlo|comprarla|comprarlos|comprarlas> o <f=1:hundirlo|hundirla|hundirlos|hundirlas>. Quien <f=1:lo|la|los|las> avise se ganará un aliado agradecido; quien venda lo que sabe se ganará un mecenas.
<f> <f:ha|han> empezado a pagar sus deudas antes de tiempo, a todos y en persona.
<f:Está|Están> reuniendo crédito para una gran empresa y <f:quiere|quieren> antes un nombre sin mancha. La empresa necesita socios que pregunten poco. Quien sea el socio compartirá el beneficio; quien sea el acreedor estropeará la sorpresa.
El inspector cobra de <f>, cuyos beneficios dependen de ello. Si se prueba el fraude, <f> <f:sacrificará|sacrificarán> al inspector; si no, el próximo cambio será mayor.
Un comprador de una casa mayor va señalando qué tiendas pueden comprarse. <f> <f:espera|esperan> vender caro o encabezar la venta; quien llegue antes al comprador fijará las condiciones.
<f> <f:ha|han> aireado las salas viejas y colgado los estandartes, y nadie sabe para quién.
Se espera a un invitado de rango, y <f> <f:quiere|quieren> impresionarlo por lo que <f:desea|desean>. Si la visita sale mal, la casa perderá algo más que el prestigio.
Dicen que <f> <f:ha|han> vendido sin ruido dos cuadros y un campo.
Llevaba una oferta de matrimonio o de alianza, y el rechazo no fue casual. <f> no <f:olvidará|olvidarán> la ofensa, y alguien podría sacar partido reparándola o alimentándola.
<f> <f:ha|han> empezado a prestar su carruaje a quien se lo pide.
<f:Está|Están> reparando un nombre que se había vuelto temido. El carruaje es un soborno suave, y la amabilidad se retirará a la primera señal de que nadie lo agradece. Quien agradezca en voz alta verá cuánto dura.
Fue una señal para quien la entiende. <f> <f:reúne|reúnen> a los suyos sin que el resto lo sepa, y lo que les pedirá no será poco.
Un sermón nuevo lleva a los fieles hacia lo que <f:quiere|quieren> <f>. Es sincero y peligroso; quien lo conteste con desprecio perderá a la gente, y quien lo haga con razones quizá la gane.
<f> <f:ha|han> empezado a dar de comer a los hambrientos en su puerta y no <f:pide|piden> nada a cambio.
Todavía no. <f:Está|Están> acumulando una deuda de gratitud que <f:reclamará|reclamarán> cuando <f:necesite|necesiten> a la calle. Un templo rival tratará de <f:superarlo|superarla|superarlos|superarlas>, y los pobres irán donde el pan sea mejor.
Son enviados de un cuerpo mayor que quieren ver cómo se <f:gobierna|gobiernan> <f>. Si <f=1:lo|la|los|las> complacen, <f:ganará|ganarán> rango; si no, <f=1:lo|la|los|las> intervendrán.
Alguien de dentro se queda con la diferencia, o <f> la <f:gasta|gastan> de un modo que no <f:puede|pueden> confesar. Quien lo averigüe primero tendrá en sus manos la confianza de los fieles.
La gente honrada dice que <f> <f:pasa|pasan> a cobrar el primer día de cada estación, y nadie se atreve a llamarlo impuesto.
Las cuotas son reales, y también la protección que compran. Si alguien intenta <f:ponerle|ponerla|ponerles|ponerlas> freno, <f> <f:hará|harán> pagar la molestia a todo el lugar; si se <f=1:lo|la|los|las> deja en paz, <f:irá|irán> más allá.
El aviso iba dirigido a los demás. <f> <f:prueba|prueban> hasta dónde llega el miedo antes de que alguien se resista; al primero que lo haga habrá que apoyarlo o sacrificarlo.
La bolsa era de alguien a quien <f> no <f:puede|pueden> permitirse ofender: un oficial o una persona de una casa superior. La disculpa admite que la banda puede ser descuidada. Un testigo de la escena tiene ya la atención de la banda.
<f> los <f:ahoga|ahogan> quitándoles clientela hasta que paguen. Alguien que lleva una taberna ha pensado una salida que perjudicaría a <f>; ayudar o traicionar a esa persona hará que el barrio tome partido.
<f> <f:tiene|tienen> un nuevo comprador de géneros robados, y el anterior ha desaparecido.
Es una trampa, y el cebo es un almacén que parece sin vigilancia. Si el plan funciona, <f> <f:ganará|ganarán> crédito; si falla, pagará un inocente.
Solo lo hacen uno o dos, por razones privadas; el resto es gente honrada y está furiosa. Si a los culpables los encuentra alguien de fuera, <f> <f:perderá|perderán> prestigio y los <f:castigará|castigarán> con dureza.
<f> <f:desconfía|desconfían> de alguien de dentro y <f:quiere|quieren> mantener las armas lejos de esa persona. Quien averigüe quién es tendrá algo contra ambas partes.
<f> se <f:prepara|preparan> para un peligro que no quiere nombrar, y <f:espera|esperan> que las autoridades ignoren el aviso. Si el peligro llega, los que entrenaron serán los únicos preparados; si no, el entrenamiento parecerá conspiración.
<f> <f:relevó|relevaron> todos sus puestos en una sola noche, y el barrio amaneció con caras nuevas.
<f> la <f:cortó|cortaron> para ocultar que se <f:había|habían> equivocado, y ahora <f:teme|temen> que un rival encuentre el hueco. Quien recupere la página tendrá a <f> en deuda; quien revele el hueco <f:le|les> quitará su reputación.
<f> <f:ha|han> pedido a todas las casas cartas antiguas y <f:promete|prometen> devolverlas.
<f:Busca|Buscan> una letra concreta o un registro familiar para resolver una cuestión de viejos derechos. Cuando <f:halle|hallen> el documento, no lo <f:devolverá|devolverán>. Una casa que esconda la carta conserva una ficha de negociación.
Las inscripciones atañen a lo que <f:busca|buscan> <f>, y un rival quiere las copias. Si llegan al rival, <f> <f:perderá|perderán> la ventaja; si se ponen a salvo, darán para un tratado.
<f> <f:ha|han> cambiado la cerradura de su biblioteca dos veces este mes.
Dicen que <f> se <f:reúne|reúnen> cada semana en un sótano distinto.
<f:Cambia|Cambian> de sitio no por miedo sino por costumbre, y los sótanos son de gente de confianza. Quien escuche tras una puerta oirá planes más audaces de lo que cree la gente.
<f> <f:celebra|celebran> sus reuniones en un patio distinto cada noche, y los patios siempre están llenos.
Cambiar de sitio impide que las autoridades planeen <f=1:disolverlo|disolverla|disolverlos|disolverlas>, y <f:le|les> dice a <f> qué patios tienen amigos. Un patio que <f=1:lo|la|los|las> rechace habrá tomado una decisión, y se recordará.
<f> <f:escribió|escribieron> la letra y se la <f:enseñó|enseñaron> a los niños porque a nadie se le ocurre castigar a los niños. La canción es una prueba de hasta dónde se puede llegar. Quien calle a los cantores hará que la canción suene más fuerte.
<f:Pagó|Pagaron> <f>, y al panadero le dijeron que callara para que el regalo pareciera caridad. Si se revela de dónde vino, los rivales lo llamarán soborno; si se oculta, la deuda crecerá.
Lo <f:hizo|hicieron> <f>, y media calle lo sabe. Ahora se trata de si el lema será castigado o adoptado; quien lo decida inclinará toda la calle.
<f> lo <f:ha|han> acordado entre sus miembros, y viene un segundo comprador. Si el primero toma represalias, el pueblo quedará atrapado entre ambos; si vienen los dos, saldrá ganando.
Ha desaparecido un carro de semilla del granero común, y <f> <f:ha|han> convocado una reunión.
La semilla se prestó en secreto a una familia necesitada, y <f> <f:decidirá|decidirán> si <f:perdona|perdonan> o <f:castiga|castigan>. En cualquier caso, hay que encontrar a la familia antes de la reunión.
<f> <f:está|están> desviando el agua hacia sus campos sin hacer ruido. Si se prueba, el pueblo se divide; si se oculta, <f> se <f:crecerá|crecerán>.
<f> <f:teme|temen> una emboscada en el camino y no se lo <f:ha|han> dicho a los demás. Quien avise a los otros avergonzará a <f>; quien calle verá cómo paga un comerciante.
<f> <f:ha|han> comprado el suministro por adelantado para echar a los transportistas pequeños. Si alguien rompe el acaparamiento, sobrevivirán; si no, tendrán que vender los carros.
<f> <f:busca|buscan> una ruta nueva que evite los peajes, y un guía ha prometido mostrarla. La ruta existe y es peligrosa; quien la siga encontrará un premio o una tumba.
La carga se la llevaron aquellos a quienes <f> <f:paga|pagan> por pasar sin riesgo, y se le dijo al arriero que callara. Si se sabe la pérdida, otros dejarán de pagarles; si no, <f> <f:sufre|sufren> un doble robo.
Hay un peligro en el camino, una banda o una enemistad, y <f> <f:guarda|guardan> los detalles para negociar una tarifa mayor. El peligro es en parte real. Un viajero que vaya solo podría descubrir cuánto.
Hubo una pelea junto al camino por una carga robada, y el superviviente se esconde. <f> <f:quiere|quieren> encontrarlo antes que los ladrones. La carga sigue en la mula y pertenece a alguien importante.
<f> <f:espera|esperan> que <f=1:lo|la|los|las> llamen, o <f:teme|temen> que <f=1:lo|la|los|las> olviden. Si la llamada no llega, los veteranos pueden decidir actuar sin <f=1:él|ella|ellos|ellas>.
Los nombres son reales, y también lo que quería decir: alguien vendió a la guarnición. <f> <f:quiere|quieren> callarlo antes de que se extienda, o vengar a los muertos. De un modo u otro, <f:necesita|necesitan> un protector.
Redactan una petición, y <f> la <f:respalda|respaldan>. Si se entrega, avergonzará a las autoridades; si se ignora, se leerá en voz alta en la plaza.
Es una declaración: <f> todavía <f:cuenta|cuentan>. Si se descuelga a la fuerza, los soldados se unirán en torno a ella; si se deja, atraerá reclutas.
<f> no <f:desfiló|desfilaron> este año en la fiesta antigua, y los ancianos están disgustados.
Alguien vende piezas una a una, y <f> <f:culpará|culparán> a quien esté más cerca. Si se halla al verdadero vendedor, se librará a un chivo expiatorio.
El cocinero es un informante de una casa rival, y <f> se <f:ha|han> dado cuenta pero <f:quiere|quieren> usar el canal. Si se le pasa una mentira o se le convence, el rival queda a ciegas.
Es una campaña: <f> <f:quiere|quieren> mejorar un nombre empañado antes de algo importante. Los elogios son excesivos y la gente lo ha notado. Un allegado que dijera la verdad sería un premio para un rival.
Sabían algo. El asunto ha sacudido a <f>, que <f:hace|hacen> limpieza entre los suyos, pero los despedidos hablarían por un buen precio.
Allí vive un pariente al que <f> no <f:reconoce|reconocen>, y la lámpara es una señal. Si se saca al pariente a la luz, la sucesión queda en duda.
<f> <f:presiona|presionan> a los escribientes para obtener un favor antes de una votación. Quien compre antes a los escribientes decidirá; quien denuncie las presiones perderá un aliado y ganará fama.
Se acabó el dinero, o se desvió. <f> <f:culpa|culpan> al concejo, y el concejo culpa a <f>; una revisión de las cuentas agradaría a todos menos a quienes las llevaron.
<f> <f:ha|han> pedido a todos los vecinos de la calle mayor que pinten la puerta del mismo color.
No se perdió: alguien del consejo la retuvo. <f> <f:volverá|volverán> a reunir las firmas, <f=1:más furioso|más furiosa|más furiosos|más furiosas>. Quien dé con el culpable tendrá a ambas partes.
<f> <f:duda|dudan> del porvenir del lugar, o <f:prepara|preparan> una ruptura. Quienes se queden tendrán que llenar el hueco, y alguien sacará provecho.
Un maestro común da a la liga un oído en cada casa. A <f> <f:le|les> paga el maestro para que cuente lo que dicen los niños. Los niños llevan más de lo que saben. Un maestro honrado sería una pérdida para la liga.
<f> <f:ha|han> comprado la vieja atalaya por una sola moneda.
La moneda compra el derecho a vigilar desde ella, y <f> <f:quiere|quieren> ver quién entra y sale. El vendedor está endeudado y no tuvo elección. La atalaya es buen sitio para un espía y mal sitio para un tesoro.
Dicen que <f> <f:tiene|tienen> un nuevo favorito y un viejo enemigo, y que son la misma persona.
<f> <f:corteja|cortejan> a su enemigo para atraerlo, y el favorito lo sabe y le sigue el juego. Cuando un bando ceda, alguien se quedará con la prueba.
La carta la cambió un rival <f_de>. El nuevo texto es inofensivo pero humillante. Si <f> <f:sabe|saben> que fue cambiada, provocará una disputa; si no, <f:contestará|contestarán> a un texto que nunca <f:escribió|escribieron>.
<f> <f:ha|han> empezado a vestir de un color, y los demás de la corte han empezado a vestir de otro.
En los banquetes <f> <f:cuenta|cuentan> sus votos y sus deudas. Quien se sienta cerca del anfitrión oye los precios reales; quien no, es el precio.
Los están alterando. <f> <f:espera|esperan> superar una inspección con las cuentas limpias; un escribiente que conserve los originales podría causar su ruina, o ponerles precio.
En los almacenes <f:guarda|guardan> y <f:mueve|mueven> su mercancía. Si alguien se acerca demasiado, la mercancía desaparece; si los vecinos hablan, lo pagan.
<f:Esconde|Esconden> su género a la vista y lo <f:mueve|mueven> de un lado a otro. Un carro al que se siga llevaría al almacén verdadero, y hay quien paga para impedirlo.
<f:Marca|Marcan> las casas que están bajo su protección, o bajo su amenaza, y los vecinos no saben cuál de las dos. Quien vuelva a pintar las puertas de otro color confundirá a la banda durante una semana.
En esa calle se <f:reúne|reúnen>, y no <f:puede|pueden> permitirse un testigo; las cartas son corteses por ahora.
<f:Paga|Pagan> a los suyos con moneda extranjera para que nada pueda rastrearse. Quienes aceptan la moneda pasan a formar parte de su red sin saberlo.
Les pagan por mirar a otro lado, porque <f:actúa|actúan> en esa calle esas noches. A un tercer guardia que mirara a otra parte lo reclutarían, y a uno que mirara de frente lo avisarían.
<f:Adiestra|Adiestran> perros y niños para que hagan de vigías, y el visitante era un vigilante de fuera que ahora <f:le|les> debe un favor. Si se da mejor comida a los perros, los vigías cambiarán de bando.
Dicen que <f> <f:espera|esperan> a que <b> cometa un error.
No es cierto que <f> <f:quiera|quieran> derribar a nadie: <f:quiere|quieren> <goal>, y para ello <f:necesita|necesitan> una decisión de <b>, que aún no se ha decidido. Quien llegue antes a <b> moldeará esa decisión, y <a> lo sabe.
<a> fue a pedir un favor para <f>: <goal>. <b> no dijo ni sí ni no, y el rumor de que están conchabados es lo mejor que podía <f:pasarle|pasarles> a <f>, así que <a> no lo desmiente. Un desmentido de <b> lo desharía.
<a> pertenece a <f> y lleva <p>, y las reuniones de la tarde sirven a su fin: <goal>. El local es una tapadera cómoda. Si cierra o cambia de manos, <f> <f:tendrá|tendrán> que buscar otro, y sus rivales se alegrarían.
La llave la tiene <a>, que lleva <p> y pertenece a <f>; la sala guarda lo que <f> <f:necesita|necesitan> para su fin: <goal>. Un ladrón encontraría algo valioso y algo peligroso; a un amigo le pedirían que vigile.
El plato es una contraseña: <a> lo sirve solo a los miembros, y así sabe quién asiste. <f> lo <f:hace|hacen> para <goal> sin pedir nombres. Quien pida el plato será vigilado.
<f> <f:está|están> preparando un registro de quién es lo bastante grande para pagar cuota y quién puede ser absorbido. Quien mide es un escribiente honrado que ignora el fin. Quien lo haga su amigo podrá leer el registro.
Un forastero enseña un modo nuevo de trabajar en el callejón por una moneda, y <f> no lo <f:ha|han> impedido.
<f> lo <f:permite|permiten> porque <f:quiere|quieren> aprender primero el método y prohibirlo después. El forastero sabe que es un cebo. Si se le avisa se ganará a un aliado hábil; si se calla, se verá cómo lo arruinan.
Dicen que <f> <f:subió|subieron> su cuota de ingreso de la noche a la mañana, y que tres aprendices se fueron llorando.
Dicen que <f> no <f:olvida|olvidan> nunca un agravio y que <f:guarda|guardan> un libro de nombres.
<f> <f:ha|han> colgado una campana nueva sobre su sede, y nadie recuerda haberla pagado.
<f> <f:ofreció|ofrecieron> a todas las casas del barrio un pequeño préstamo, y luego otro menor.
<f:Está|Están> comprando buena voluntad ahora y <f:cobrará|cobrarán> después. La segunda oferta, la menor, es la medida real de lo que <f:puede|pueden> permitirse. Un rival que igualara la segunda oferta rompería el hechizo.
Las balanzas nuevas son honradas, y ese es el secreto: las viejas estuvieron trucadas durante años, y <f> <f:teme|temen> una reclamación. Quien tenga las balanzas viejas tendrá una prueba y un precio.
El escribiente huyó con la prueba de una doble contabilidad. <f> lo <f:quiere|quieren> de vuelta en silencio, no muerto, y <f:ha|han> empezado a preguntar en los sitios adecuados. Quien lo encuentre primero podrá vender la prueba o al escribiente.
<f> <f:ha|han> comprado a cada productor lo mejor de su cosecha a cambio de un pequeño anticipo, y los productores se arrepienten. Un productor que rompa el trato hallará comprador en cualquier rival <f_de>.
<f> <f:ha|han> contratado tres guardias más para una carga que, según <f:dice|dicen>, es solo sal.
<f> <f:ha|han> dejado de anunciar su género, y las ventas han subido.
Ahora <f:vende|venden> por invitación privada a una lista de compradores, los que importan. La lista es un tesoro para cualquier rival. Quienes han quedado fuera empiezan a preguntarse por qué.
Un rival pagó la canción, y <a> marca el compás porque es buena. <f> <f:responderá|responderán> con una mejor o con algo peor. Un tercer cantor cobraría de las dos partes.
<f> <f:vendió|vendieron> el mismo lote de género a dos compradores y <f:entregó|entregaron> a los dos.
<f:Tenía|Tenían> dos lotes, no uno, y cada comprador cree tener el único. Los lotes difieren en calidad, y el secreto es quién recibió cuál. Quien los coteje tendrá una palanca sobre los dos compradores.
Alguien de la propia casa usa mal el sello, y <f> aún no lo <f:sabe|saben>. Quien se lo diga a <a> ganará un puesto; quien use el sello primero ganará más.
<f> <f:ha|han> dejado de pagar al cantero que cuida el panteón familiar, y el cantero sigue trabajando.
El miedo al veneno es real, tras una muerte que se declaró natural. <f> no se <f:fía|fían> de nadie salvo de su cocinero, y el cocinero es el punto débil. Quien llegue al cocinero llegará a la casa.
<f> <f:ha|han> acogido a un pupilo de padres desconocidos, y todo el mundo tiene su teoría.
<f> <f:ha|han> dejado de prestar su sala para bodas y no <f:da|dan> razones.
<f> <f:envía|envían> cada noche a un hermano con una linterna a cierto cruce de caminos.
Los niños del barrio cantan un himno que <f> nunca les <f:enseñó|enseñaron>.
<f> <f:ha|han> quitado la cerradura de su cepillo de limosnas.
<f> <f:ha|han> abierto una sala de juego donde los dados nunca caen en seis.
<f> <f:presta|prestan> mano de obra como moneda: los deudores saldan lo que deben en trabajos que a <f> <f:le|les> pagan. Es más limpio que la violencia y casi una forma de esclavitud. A un deudor que se niegue le quedan amigos que tienen que tener miedo.
Lo hizo una droga o una amenaza, y el rival no quiere hablar. El mensaje es para todos los que piensen enfrentarse a <f>. Quien lo hizo tiene un don que <f> <f:aprecia|aprecian>.
<f> <f:paga|pagan> la reparación del camino común que el consejo no quiso arreglar.
La calle lleva a un lugar que <f> <f:quiere|quieren> controlar, y cuando <f:haya|hayan> comprado todas las casas <f:podrá|podrán> cerrarla. Los propietarios que se nieguen recibirán una visita. Un amigo de un propietario reacio podría organizar la resistencia.
<f> solo <f:admite|admiten> ya reclutas con carta de un cabeza de familia.
<f:Quiere|Quieren> impedir la entrada de agentes de una banda rival, pero el sistema es fácil de aprovechar: una carta cuesta una moneda. Un vendedor de cartas se ha hecho rico, y nadie se fía de él y todos lo usan.
<f> <f:colgó|colgaron> un farol en cada esquina del callejón más pobre, por su cuenta.
<f> ya no <f:paga|pagan> a sus miembros en moneda sino en géneros.
<f:Le|Les> han recortado los fondos. Los géneros vienen de un mercader que quiere algo a cambio, y los miembros están en deuda con él sin saberlo. Quien descubra el precio del mercader tendrá al círculo en su mano.
<f> <f:ha|han> empezado a enseñar a leer a los niños sin cobrar.
<f:Quiere|Quieren> una generación que lea sus escritos, una inversión de muchos años. Hay una condición oculta: cada alumno debe copiar un texto cada año. Las copias son lo que <f> <f:quiere|quieren> de verdad.
La sala guarda un espécimen o un texto que asusta a los no preparados, y <f> lo <f:enseña|enseñan> para ver si un visitante es amigo del círculo. Este visitante no superó la prueba, y ahora puede hablar de más.
A <f> se <f:le|les> ha acabado la tinta, y <f:ha|han> cambiado de proveedor tres veces.
<f> <f:ha|han> descubierto un error en el calendario del templo y <f:decide|deciden> si <f:debe|deben> decirlo.
Es una protesta que no da motivo para detenerla: una procesión. <f> <f:eligió|eligieron> el recorrido para pasar ante la casa de alguien que debe dar explicaciones. Si se cambia el recorrido, el movimiento proclamará una victoria.
<f> <f:ha|han> empezado a contar en voz alta los días desde la última vez que se pagó el jornal a tiempo.
<f> <f:ha|han> pedido a todas las familias que cuelguen una lámpara en la ventana cierta noche.
<f:Quiere|Quieren> mostrar su fuerza sin una multitud. Las lámparas son un recuento de quién está con <f=1:él|ella|ellos|ellas>. Una familia sin lámpara será notada, y una con lámpara puede arrepentirse.
Lo <f:pagó|pagaron> <f>, con dinero de un mecenas que no debe nombrarse. El mecenas quiere influencia. El agua es buena; el nombre del mecenas, no. Un trago del pozo es un voto por alguien.
Ha desaparecido semilla del almacén común, y <f> no <f:ha|han> preguntado quién se la llevó.
<f> <f:ha|han> cavado una zanja nueva a través de un campo que nunca estuvo húmedo.
<f> <f:ha|han> empezado a traer sus muertos para enterrarlos en el cementerio del pueblo, aunque la colina siempre fue suya.
<f> <f:tiene|tienen> una canción nueva para el camino, y <f:menciona|mencionan> un lugar que no está en ningún mapa.
La caja guarda algo que los remitentes no pueden llevar ellos mismos: el tesoro de un fugitivo o una reliquia. <f> no <f:ha|han> decidido, y la oferta ya ha subido una vez. Quien abra la caja se arrepentirá o se hará rico.
Un carretero de lejos consiguió madera de un bosque cuya tala está prohibida, y los ejes son la prueba. <f> <f:dirá|dirán> que se compraron con honradez. Un inspector de maderas encontraría los tocones.
<f> <f:ha|han> subido una moneda el precio del pasaje, y los peregrinos pagan.
<f> ya no <f:comparte|comparten> su fogata con otros viajeros, y los viajeros lo resienten.
Un miembro fue robado por un compañero de viaje, y <f> ya no se <f:fía|fían> de nadie. El ladrón es un huésped respetado del lugar. Una palabra al oído adecuado, con pruebas, acabaría con la disputa y con el buen nombre del huésped.
Detrás de la negativa hay una disputa privada por una carga perdida. <f> <f:llevará|llevarán> cosas para cualquier otro, pero la negativa podría convertirse en un veto. Quien encuentre la carga perdida acabará con la disputa.
Las vende un miembro que necesita dinero, y <f> <f:siente|sienten> vergüenza. Un comprador que devolviera las medallas se ganaría la confianza, y uno que las exhibiera, el desprecio. El vendedor está en un verdadero apuro y hablará con un amigo.
El forastero se parece al camarada muerto, un desertor que se daba por muerto, o un hijo. <f> <f:quiere|quieren> averiguar cuál. Si el forastero es el hijo del desertor, hay una vieja deuda que saldar.
<f> <f:ha|han> rechazado una concesión de tierras de un señor, y nadie entiende por qué.
La plata paga las deudas de la casa, de las que los amos no saben nada. <f> los <f:protege|protegen> por lealtad. El allegado ha hecho más de lo que nadie sabe, y está cansado.
<f> <f:ha|han> contratado a una persona muy anciana para contar a los jóvenes las historias de la casa.
Las cartas revelan una intriga, y las lavanderas las venden una a una. <f> <f:quiere|quieren> comprarlas todas antes. Quien puje más que <f> <f:obtendrá|obtendrán> un secreto de la casa y su enemistad.
<f> <f:ha|han> dejado de recibir mensajes para la casa y <f:dice|dicen> que está cerrada a las visitas.
<f> <f:ha|han> empezado a celebrar sus cenas a la misma hora que el consejo.
<f> <f:ha|han> pagado un reloj que da mal la hora.
<f> <f:multó|multaron> a uno de sus miembros por tener sucio el umbral, y este pagó sonriendo.
Dicen que <f> <f:tiene|tienen> una cámara secreta bajo la casa más antigua.
<f> <f:ha|han> puesto un banco en la plaza y un aviso en el banco.
<f> <f:paga|pagan> a un poeta para que escriba versos que nadie entiende.
<f> <f:envió|enviaron> un regalo suntuoso a una casa rival, que lo devolvió sin abrir, y <f:volvió|volvieron> a enviarlo.
<f> <f:invita|invitan> a cenar a estudiosos y les <f:pregunta|preguntan> por leyes antiguas.
<f:Inicia|Inician> allí a los nuevos miembros con un canto y un juramento. El canto se oye desde la calle, y los vecinos tienen demasiado miedo para quejarse. Quien logre romper el juramento de un miembro lo hará hablar.
<f:Pagó|Pagaron> las deudas, y ahora <f=1:es dueño|es dueña|son dueños|son dueñas> del silencio del jugador. A este lo enviaron a otra población para que fuera su agente allí. Una carta del jugador revelaría dónde y para quién.
La hora oscura es cuando <f:mueve|mueven> su mercancía. Al farolero le pagan, o lo amenazan, y teme las dos cosas. Quien encienda los faroles por su cuenta hará que la banda se mude a otra calle.
Los bolsillos son para llevar mercancía, y <f:planea|planean> un trabajo que necesita muchas manos. Los clientes no se conocen entre sí. El sastre podría nombrarlos a todos, y empieza a preguntarse por qué.
Siempre que <b> da una orden, <f> <f:celebra|celebran> una pequeña fiesta a la noche siguiente.
La discusión fue real; el apretón de manos, un trato. <a> ayudará a <b> en algo que necesita, a cambio de una promesa sobre lo que <f:quiere|quieren> <f>: <goal>. La promesa no tiene testigo. Quien sea el testigo los tendrá a los dos.
Dicen que <f> <f:ha|han> comprado la lealtad del administrador de <b>.
No la ha comprado, solo alquilado: el administrador avisa a <a> cuando <b> está de buen humor, y <f> <f:aprovecha|aprovechan> el momento para pedir lo que <f:quiere|quieren>, que es <goal>. El administrador sabe que es peligroso. Quien pague mejor acabará con el trato.
<f> <f:ha|han> dejado de pagar cierta cuota, y <b> lo ha dejado pasar.
<b> se ha dado cuenta y se lo guarda. La cuota es pequeña; el ejemplo, no. <a> pone a prueba hasta dónde <f:puede|pueden> llegar <f> en su propósito, que es <goal>, antes de que <b> reaccione. Cuando <b> lo haga, será con firmeza.
<b> ha empezado a elogiar a <f> en sus discursos, y <f> no lo <f:ha|han> pedido.
Los elogios son una trampa o un cortejo: <b> alaba lo que <f> ya <f:hace|hacen> para reclamar parte del mérito cuando <f> <f:logre|logren> su propósito: <goal>. <a> desconfía y preferiría que los elogios cesaran.
<f> <f:quiere|quieren> <goal> y <a>, que lleva <p>, ha prometido el sótano como escondite. Se medía para unas estanterías. Si inspeccionan el sótano, <a> negará que haya algo guardado.
<a> lee lo que dejan los clientes, pues <f> <f:quiere|quieren> <goal> y el saber es parte de los medios. Los mensajes se entregan después, sin que falte nada. Un mensaje cifrado desconcertaría a <a> y se quedaría guardado.
Los clientes dicen que las paredes de <p> tienen oídos desde que <f> <f:empezó|empezaron> a reunirse allí.
Es cierto, y los oídos son los de <a>: escucha todas las mesas y cuenta a <f> lo que <f:necesita|necesitan> para <goal>. La clientela cae por miedo a que la oigan, y <a> lo sabe. Quien disipe el miedo hará que el local se recupere.
La fiesta, que organiza <a>, es una reunión disfrazada: <f> la <f:usa|usan> para planear lo que <f:necesita|necesitan> para <goal>. A quien cocina le han hecho jurar silencio. Un invitado que se colara en la lista oiría todo.
El cofre es <f_de>, que <f:quiere|quieren> <goal> y <f:necesita|necesitan> un lugar seguro. <a> guarda la llave. Si lo roban, <f> no <f:podrá|podrán> denunciarlo sin admitir lo que contenía.
Las velas son para un rito <f_de>, que se <f:toma|toman> en serio su propósito: <goal>. <a> no es creyente sino anfitrión, y no ve el mal. A un vecino que se queje le ofrecerán un sitio en la mesa.
<f> <f:pagó|pagaron> las deudas de <p> la primavera pasada, y <p> ya no sirve a nadie que esté en su contra.
Es cierto y <a> está inquiet{o|a}: la deuda se pagó a cambio de lealtad, y <f> <f:quiere|quieren> <goal>. La clientela de <p> baja y <a> ya no puede permitirse negarse. Un nuevo mecenas liberaría el local, a cambio de un precio.
El forastero trae una oferta para <f>, que <f:quiere|quieren> <goal>, y confía en <a> como intermediari{o|a}. La espera será larga, porque <f> <f:quiere|quieren> ver quién viene con él. Quien lo reciba primero sabrá cuál es la oferta.
"""

# the frames that open the truth about a faction (``hooks.society_factions.FRAMES``)
FRAMES_15 = """
<f>, que dirige <a>, <f:quiere|quieren> <goal>. <f:Actúa|Actúan> <method>.
<a> dirige <f> con un solo objetivo: <goal>. <f:Actúa|Actúan> <method>.
<a> dirige <f>, cuyo objetivo es <goal>. Lo <f:intenta|intentan> <method>.
Bajo <a>, <f> <f:persigue|persiguen> un fin: <goal>. Para ello <f:actúa|actúan> <method>.
<a> habla en nombre de <f>, que <f:quiere|quieren> <goal>. Lo <f:intenta|intentan> <method>.
"""

# the ties between towns that are about two factions (``world.ties_text``), with ``me`` and ``you``
TIES_15 = """
<me> <me:manda|mandan> carretas <you_a>, en <town>, cada temporada, y <me+you=1:los dos|las dos> ajustan cuentas en la feria.
<me> <me:compra|compran> y <me:vende|venden> con <you>, de <town>; casi nada de lo que se venden se encuentra más cerca.
Los géneros de <me> llegan a <town> por medio de <you>, y los de <you> llegan aquí por medio de <me>; <me+you:ambos|ambas> ganan su parte en los dos caminos.
<me> <me:vende|venden> su mejor paño <you_a>, de <town>, a buen precio, y <you> <you:vende|venden> los tintes para igualarlo.
<me> <me:presta|prestan> sus balanzas <you_a> en la feria, y <you> <you:presta|prestan> sus pesas, para que nadie pueda hablar de trampas.
<me> <me:lleva|llevan> un libro de lo que <me:debe|deben> a <you>, de <town>, en especie: tantos sacos, tantos toneles, y ni una moneda.
Las carretas de <me> vuelven de <town> cargadas con lo que <you> no <you:logró|lograron> vender, y <me> lo <me:revende|revenden> con beneficio.
<you>, de <town>, <you:compra|compran> la lana de <me> antes de la esquila, y <you:paga|pagan> lo que la temporada resulte merecer.
<me> <me:mantiene|mantienen> una enemistad con <you>, de <town>, desde que un contrato fue a parar a otras manos; <me+you:ninguno|ninguna> dice a cuáles.
Se dice que <me> <me:pasa|pasan> a <you>, de <town>, algo más que lana a través de la frontera; nadie ha podido probarlo, ni de un lado ni del otro.
Se dice que <you>, de <town>, <you:pasa|pasan> a <me> algo más que lana a través de la frontera; nadie ha podido probarlo, ni de un lado ni del otro.
Las mercancías que <me> <me:manda|mandan> a <you>, de <town>, llegan marcadas como estropeadas, y los oficiales de <yourstate> las dejan pasar sin mirar.
Las mercancías que <you>, de <town>, <you:manda|mandan> a <me> llegan marcadas como estropeadas, y los oficiales de <mystate> las dejan pasar sin mirar.
<me> <me:cambia|cambian> vino sin gravar por paño sin gravar con <you>, de <town>, y cada parte declara las mercancías de la otra como propias.
<me> <me:esconde|esconden> mercancías para <you>, de <town>, bajo su carga legal, y <me:cuenta|cuentan> con que los inspectores tengan prisa.
<me> <me:recibe|reciben> mercancías escondidas bajo la carga legal de <you>, de <town>, y <me:cuenta|cuentan> con que los inspectores tengan prisa.
<me> <me:lleva|llevan> años recortando sus pesas, y <yourleader> acaba de descubrirlo y decide qué pedir a cambio.
<you> <you:lleva|llevan> años recortando sus pesas, y <myleader> acaba de descubrirlo y decide qué pedir a cambio.
<me> <me:provocó|provocaron> la disputa a propósito, para echar a <you> de un mercado que <me:quería|querían> para sí.
<you> <you:provocó|provocaron> la disputa a propósito, para echar a <me> de un mercado que <you:quería|querían> para sí.
<me> se <me:queda|quedan> desde hace años con una parte de más, y <yourleader> finge no verlo por miedo a que se acabe el trato.
<you> se <you:queda|quedan> desde hace años con una parte de más, y <myleader> finge no verlo por miedo a que se acabe el trato.
"""

# the goals of the factions, said of the faction that has them (slot ``f``)
GOALS_15 = """
vender especias y paños a las casas que nunca <f:le|les> han comprado
comprar las granjas de las familias que <f:le|les> deben dinero
lograr que se <f:le|les> concedan las tierras que la corona dejó sin dueño
que se <f:le|les> permita aconsejar sobre las normas que dicta el lugar
cavar un túnel entre dos sótanos para mover mercancía sin ser <f=2:visto|vista|vistos|vistas>
ser <f=1:nombrado|nombrada|nombrados|nombradas> en el consejo del señor antes que la otra casa
ser <f=1:dueño|dueña|dueños|dueñas> de la calle donde viven sus deudores, casa por casa
ser <f=2:conocido|conocida|conocidos|conocidas> como los amigos de todo viajero honrado
ser <f=2:respetado|respetada|respetados|respetadas> como las manos que dan de comer a todo el lugar
ser <f=2:conocido|conocida|conocidos|conocidas> como la escuela donde se forman los mejores luchadores
ganarse la confianza del pueblo siendo <f:amable y corriente|amables y corrientes>
ser <f=2:el héroe|la heroína|los héroes|las heroínas> de la fiesta de la cosecha con una historia y un trofeo
"""

# the methods of the factions, said of the faction that has them (slot ``f``)
METHODS_15 = """
exigiendo el trato que se <f:le|les> debe por rango
bendiciendo el trabajo de quienes <f:le|les> son favorables
convocando a los fieles a la oración a la hora que más <f:le|les> conviene
velando por las costumbres funerarias que <f:le|les> dan ingresos y respeto
escondiendo lo robado en las propiedades de quienes <f:le|les> deben algo
colocando pruebas falsas a quienes se <f:le|les> cruzan
repartiendo parte del botín entre los pobres para que <f:le|les> avisen de la guardia
aguando el vino de quienes <f:le|les> deben dinero
revisando las pesas de los carros de cualquiera que <f:le|les> moleste
cambiando favores por el derecho a que se <f:le|les> deje en paz
anotando en una lista a quienes <f:le|les> deben un favor
apartándose siempre que no <f:le|les> piden hablar
haciendo la vista gorda ante los hurtos que <f:le|les> convienen
reescribiendo los viejos precedentes cuando <f:le|les> conviene
pagando a poetas para que <f:le|les> canten alabanzas y a escribas para que ridiculicen a sus rivales
recompensando a los mensajeros que <f:le|les> traen antes las noticias
pidiendo a los ancianos del lugar un sitio donde descansar y ser <f=2:escuchado|escuchada|escuchados|escuchadas>
"""

# the openings of the paragraph of a faction (``factions.lore.OPENINGS_ES``), with ``f``
OPENINGS_15 = """
<name> <f:es|son> <kind> que dirige <leader>, <prof>.
<name> <f:es|son> <kind>. A su cabeza está <leader>, <prof>.
<name>, <kind>, <f:sigue|siguen> la guía de <leader>, <prof>.
<name> <f:es|son> <kind>. Su responsable es <leader>, <prof>.
<name> <f:es|son> <kind> que lleva <leader>, <prof>.
<name> <f:es|son> <kind>, y su líder es <leader>, <prof>.
<name> <f:responde|responden> ante <leader>, <prof>. <f:Es|Son> <kind>.
"""


# The Spanish texts of the faction paragraph after its opening, marked to agree with the faction.
#
# The opening of the paragraph, and the goals, methods, reasons, rumours and ties, are marked in
# ``factions.agreement_texts``. The sentences after the opening need more: their verbs and pronouns agree
# with the name too ("Los Guardas de Stern ... Esperan mantener oculto ...").
#
# A line is ``text => marked text``. The text is the option as it was written, or its marked text of
# ``factions.agreement_texts``; the marked text is read with the marks of ``factions.agreement``. A marked
# text says the same as the text: no list changes length or order.
#
# One line a text; ``#`` lines and blank lines are skipped.

# the strengths of the faction (``STRENGTH_ES`` of ``factions.lore``): what it weighs in the place
STRENGTHS_16 = """
Apenas cuenta en el lugar. => Apenas <f:cuenta|cuentan> en el lugar.
Pocos fuera de sus puertas piensan en {él|ella}. => Pocos fuera de sus puertas piensan en <f:él|ella|ellos|ellas>.
Es una de las voces más pequeñas del lugar. => <f:Es|Son> una de las voces más pequeñas del lugar.
Apenas se hace notar en el lugar. => Apenas se <f:hace|hacen> notar en el lugar.
Pocos han oído hablar de {él|ella}, y menos aún {lo|la} toman en serio. => Pocos han oído hablar de <f:él|ella|ellos|ellas>, y menos aún <f:lo|la|los|las> toman en serio.
Cuenta poco en las calles. => <f:Cuenta|Cuentan> poco en las calles.
Es fácil no reparar en {él|ella}. => Es fácil no reparar en <f:él|ella|ellos|ellas>.
Tiene poco peso, aunque hay quien le hace caso. => <f:Tiene|Tienen> poco peso, aunque hay quien <f:le|les> hace caso.
Es {pequeño|pequeña}, pero no pasa {inadvertido|inadvertida}. => <f:Es pequeño|Es pequeña|Son pequeños|Son pequeñas>, pero no <f:pasa inadvertido|pasa inadvertida|pasan inadvertidos|pasan inadvertidas>.
Se {le|la} oye de vez en cuando y pocas veces se {le|la} obedece. => Se <f:le|la|los|las> oye de vez en cuando y pocas veces se <f:le|la|los|las> obedece.
Pocos {lo|la} temen, y unos cuantos cuentan con {él|ella}. => Pocos <f:lo|la|los|las> temen, y unos cuantos cuentan con <f:él|ella|ellos|ellas>.
Tiene algo de influencia, lo bastante para hacerse notar. => <f:Tiene|Tienen> algo de influencia, lo bastante para hacerse notar.
Algunos escuchan cuando habla, aunque la mayoría no. => Algunos escuchan cuando <f:habla|hablan>, aunque la mayoría no.
No es un gran poder, pero tampoco es nada. => <f:No es|No son> un gran poder, pero tampoco <f:es|son> nada.
Se le abren algunas puertas, y otras siguen cerradas. => Se <f:le|les> abren algunas puertas, y otras siguen cerradas.
Se hace oír, aunque sin alzar mucho la voz. => Se <f:hace|hacen> oír, aunque sin alzar mucho la voz.
Tiene su peso en el lugar. => <f:Tiene|Tienen> su peso en el lugar.
No es la voz más fuerte ni la más débil. => <f:No es|No son> la voz más fuerte ni la más débil.
Pesa lo bastante para inclinar una decisión reñida. => <f:Pesa|Pesan> lo bastante para inclinar una decisión reñida.
Es una de las voces que cuentan. => <f:Es|Son> una de las voces que cuentan.
Tiene su parte de voz en el lugar. => <f:Tiene|Tienen> su parte de voz en el lugar.
No se le puede dejar fuera, aunque no lleve la voz cantante. => No se <f:le|la|los|las> puede dejar fuera, aunque no <f:lleve|lleven> la voz cantante.
Importa en el lugar sin llegar a mandar. => <f:Importa|Importan> en el lugar sin llegar a mandar.
Es una de las voces más fuertes del lugar. => <f:Es|Son> una de las voces más fuertes del lugar.
Se {le|la} escucha en casi todas las calles. => Se <f:le|la|los|las> escucha en casi todas las calles.
Pocos se atreven a plantarle cara. => Pocos se atreven a plantar<f:le|les> cara.
Muchos esperan a saber qué opina antes de actuar. => Muchos esperan a saber qué <f:opina|opinan> antes de actuar.
Es una fuerza con la que hay que contar en el lugar. => <f:Es|Son> una fuerza con la que hay que contar en el lugar.
Todo el mundo tiene que contar con {él|ella} tarde o temprano. => Todo el mundo tiene que contar con <f:él|ella|ellos|ellas> tarde o temprano.
Tiene la última palabra en casi todo lo que importa. => <f:Tiene|Tienen> la última palabra en casi todo lo que importa.
Tiene más peso aquí que nadie. => <f:Tiene|Tienen> más peso aquí que nadie.
"""

# what the faction wants openly (``GOAL_ES``)
GOALS_16 = """
Quiere <goal>. => <f:Quiere|Quieren> <goal>.
Por ahora trabaja para <goal>. => Por ahora <f:trabaja|trabajan> para <goal>.
Se ha propuesto <goal>. => Se <f:ha|han> propuesto <goal>.
Lo que busca es <goal>. => Lo que <f:busca|buscan> es <goal>.
Pretende <goal>. => <f:Pretende|Pretenden> <goal>.
Espera <goal>. => <f:Espera|Esperan> <goal>.
No oculta que quiere <goal>. => No <f:oculta que quiere|ocultan que quieren> <goal>.
A las claras, intenta <goal>. => A las claras, <f:intenta|intentan> <goal>.
Estos días se afana en <goal>. => Estos días se <f:afana|afanan> en <goal>.
"""

# who is in the faction (``MEMBERS_ES`` and ``MEMBERS_ONE_ES``)
MEMBERS_16 = """
Cuenta con <list> entre sus miembros. => <f:Cuenta|Cuentan> con <list> entre sus miembros.
Puede contar con <list>. => <f:Puede|Pueden> contar con <list>.
Tiene entre los suyos a <list>. => <f:Tiene|Tienen> entre los suyos a <list>.
Cuenta a <list> entre los suyos. => <f:Cuenta|Cuentan> a <list> entre los suyos.
"""
