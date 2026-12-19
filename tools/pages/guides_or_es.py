"""Guías de CivicsOR en español: las 27 guías (primer grupo en noviembre de 2026,
las otras 22 en diciembre de 2026).

Mismos datos, plazos y fuentes que las guías en inglés de guides_or.py y
guides_or2.py. Cada página queda en site/es/guides/<slug>.html, con el mismo
slug que la versión en inglés. Si cambia un dato en inglés, cámbielo aquí también.

Cada guía: cat, title, lede, body (HTML), sources [(url, etiqueta)], y
opcionalmente "short" (título más corto para la pestaña) y "desc" (descripción
para buscadores, menos de 160 caracteres).

Enlaces dentro del cuerpo: "../" (el calendario), "../reps.html",
"../legislature.html" y "<slug>.html" llevan a páginas en español. Todas las
guías en inglés tienen su versión en español; si se agrega una guía nueva en
inglés antes que en español, enlácela con ../../guides/<slug>.html,
hreflang="en" y "(en inglés)". Los enlaces a sitios externos en inglés llevan
hreflang="en" y "(en inglés)".

Glosario (para mantener los términos iguales en todas las guías):
  Public Meetings Law = Ley de Reuniones Públicas; Public Records Law = Ley de
  Registros Públicos; governing body = órgano de gobierno; public hearing =
  audiencia pública; work session = sesión de trabajo; clerk = secretario
  (clerk); records officer = encargado de registros; denial = denegación;
  circuit court = corte de circuito; district attorney = fiscal de distrito;
  Attorney General = Fiscal General; drop box = buzón oficial; voters'
  pamphlet = folleto del votante; felony = delito grave; misdemeanor = delito
  menor; parole = libertad bajo palabra; probation = libertad condicional;
  school board = junta escolar; levy = impuesto local; testify = testificar;
  executive session = sesión a puerta cerrada; Legislative Days = Días
  Legislativos; Legislative Counsel = Oficina de Asesoría Legislativa; Ways and
  Means = Medios y Arbitrios; ballot title = título para la boleta; referral =
  remisión; rules (de agencias) = reglamentos; candidate = candidatura.
Personas: no se adivina el género de nadie. Para un cargo en singular se usa
"el gobernador o la gobernadora", "quien preside", "la persona que...", o el
cargo mismo ("la gobernación", "la Presidencia").
"""

G = {}

PML = "https://www.oregonlegislature.gov/bills_laws/ors/ors192.html"
OGEC_PML = "https://www.oregon.gov/ogec/Public-Meetings-Law/Pages/default.aspx"
FIND_LEG = "https://geo.maps.arcgis.com/apps/instant/lookup/index.html?appid=fd070b56c975456ea2a25f7e3f4289d1"
VOTE = "https://sos.oregon.gov/voting-elections/Pages/default.aspx"
REGISTER = "https://sos.oregon.gov/elections/Pages/registration.aspx"
EN = 'hreflang="en"'

# ---------------------------------------------------------------- empiece aquí

G["contact-your-representatives"] = dict(
    cat="Habilidades", title="Cómo comunicarse con quienes le representan",
    short="Cómo comunicarse con sus representantes",
    lede="Un mensaje corto y concreto de alguien que vive en el distrito sí se lee. Así se escoge la oficina correcta y esto es lo que debe decir el mensaje.",
    body=f"""
  <h2>Empiece con el nivel de gobierno correcto</h2>
  <p>La manera más rápida de no llegar a ningún lado es preguntarle a la oficina equivocada. Como guía general:</p>
  <ul>
    <li><strong>Ciudad:</strong> zonificación y permisos de construcción dentro de los límites de la ciudad, calles y banquetas de la ciudad, policía municipal, parques, agua y alcantarillado.</li>
    <li><strong>Condado:</strong> elecciones, avalúos e impuestos a la propiedad, el alguacil (sheriff) y la cárcel, la oficina del fiscal de distrito (district attorney), salud pública, y el uso de suelo fuera de los límites de la ciudad.</li>
    <li><strong>Metro:</strong> en el área de Portland, el gobierno regional electo se encarga del límite de crecimiento urbano (urban growth boundary), la basura y el reciclaje, los parques regionales y los servicios de vivienda con apoyo (supportive housing services).</li>
    <li><strong>Distritos especiales:</strong> los distritos de bomberos, agua, parques, transporte público, puertos y bibliotecas tienen cada uno su propia junta electa.</li>
    <li><strong>Estado:</strong> el financiamiento de las escuelas, las carreteras estatales, las prisiones, el Plan de Salud de Oregon (Oregon Health Plan), el seguro de desempleo, el DMV y las leyes estatales en general.</li>
    <li><strong>Federal:</strong> Seguro Social y Medicare, beneficios para veteranos, inmigración, pasaportes, impuestos federales, y los bosques nacionales y otras tierras federales que cubren gran parte de Oregon.</li>
  </ul>
  <p>¿No sabe quiénes le representan? Use <a href="../reps.html">Quién le representa</a>.</p>

  <h2>Qué poner en el mensaje</h2>
  <ol>
    <li><strong>Diga que es residente del distrito (constituent).</strong> Mencione su ciudad o pueblo. Las oficinas clasifican el correo según si usted vive en el distrito.</li>
    <li><strong>Haga una sola petición.</strong> "Por favor vote a favor del proyecto de ley House Bill 2001" funciona mejor que una opinión general. Incluya el número del proyecto de ley o del asunto de la agenda si lo tiene.</li>
    <li><strong>Dé su razón en pocas frases.</strong> Cómo le afecta a usted, a su familia o a su trabajo.</li>
    <li><strong>Que no pase de una página corta.</strong></li>
    <li><strong>Pida una respuesta</strong> e incluya cómo contactarle. Puede escribir en español; si lo necesita, diga que prefiere una respuesta en español.</li>
  </ol>

  <h2>Correo, teléfono o en persona</h2>
  <ul>
    <li><strong>El correo electrónico</strong> es lo más fácil de enviar y de dar seguimiento. La dirección de correo y el teléfono en el Capitolio de cada legislador están en el sitio web de la Legislatura (en inglés).</li>
    <li><strong>Una llamada</strong> es rápida. Tenga lista su única petición. Si no sabe a quién llamar, la línea de información de la Legislatura es el 1-800-332-2313.</li>
    <li><strong>Entre sesiones,</strong> los legisladores están en sus distritos. Muchos hacen reuniones comunitarias (town halls) y encuentros informales con café. A menudo es el mejor momento para que le escuchen, y el momento de llevarles una idea para un proyecto de ley.</li>
    <li><strong>En persona</strong> funciona mejor a nivel local. Vea <a href="speak-at-a-public-meeting.html">cómo hablar en una reunión pública local</a>.</li>
  </ul>

  <h2>Cuando necesita ayuda, no un voto</h2>
  <p>Si tiene un problema con una agencia de gobierno, las oficinas de los funcionarios electos a menudo pueden ayudar. Los miembros del Congreso tienen personal que atiende problemas con agencias federales. Los legisladores estatales pueden preguntarle a una agencia estatal por su caso. Llame a la oficina y pida ayuda con un asunto de residente del distrito ("constituent issue").</p>
""",
    sources=[(FIND_LEG, "Find Your Legislator, Legislatura de Oregon (en inglés)"),
             ("https://www.oregonlegislature.gov/", "Legislatura del Estado de Oregon (en inglés)")],
)

G["voting-in-oregon"] = dict(
    cat="Estado", title="Votar en Oregon, también después de una condena",
    short="Votar en Oregon",
    desc="Oregon vota por correo. Quién puede votar, cómo registrarse, cómo devolver su boleta a tiempo y qué dice la ley sobre votar con antecedentes penales.",
    lede="Oregon vota por correo. Así se registra para votar, así devuelve su boleta a tiempo, y esto es lo que dice la ley sobre votar con antecedentes penales.",
    body=f"""
  <h2>Registrarse para votar</h2>
  <ul>
    <li><strong>Para registrarse y votar, debe ser ciudadano de EE. UU.</strong> También debe vivir en Oregon y tener por lo menos 16 años para registrarse. Recibe su primera boleta para la primera elección que caiga en su cumpleaños número 18 o después. Los residentes permanentes (green card) y otras personas que no son ciudadanas no pueden registrarse ni votar en Oregon.</li>
    <li><strong>Regístrese a más tardar 21 días antes de una elección.</strong> Puede registrarse en línea con una licencia de manejo o identificación (ID) de Oregon, o por correo.</li>
    <li><strong>Muchas personas quedan registradas automáticamente</strong> cuando sacan o renuevan una licencia o ID de Oregon en el DMV, y reciben una tarjeta por correo que les pregunta a qué partido quieren pertenecer, si a alguno.</li>
    <li><strong>Actualice su registro cuando se mude,</strong> para que su boleta le llegue.</li>
  </ul>

  <h2>Su boleta</h2>
  <p>Cada votante registrado recibe una boleta por correo unas dos semanas y media antes de cada elección, junto con un folleto del votante (voters' pamphlet) para las elecciones estatales.</p>
  <ul>
    <li><strong>Devuélvala en un buzón oficial (drop box)</strong> a más tardar a las 8 p. m. del día de la elección. Es la manera más segura.</li>
    <li><strong>O envíela por correo.</strong> El franqueo ya está pagado. Una boleta enviada por correo cuenta si tiene <strong>matasellos (postmark) a más tardar el día de la elección</strong> y llega dentro de los siete días siguientes. Los matasellos se han estado retrasando, así que la Secretaría de Estado recomienda enviar su boleta por correo por lo menos una semana antes del día de la elección, o pedir en el mostrador de la oficina de correos que le pongan el matasellos a mano.</li>
    <li><strong>Firme el sobre.</strong> Su firma se compara con la de su registro. Si hay un problema, su condado se comunicará con usted y le dará tiempo para corregirlo.</li>
    <li><strong>¿Necesita ayuda o una boleta de reemplazo?</strong> Llame a la oficina de elecciones de su condado. Cada condado también tiene opciones de votación accesibles.</li>
  </ul>

  <h2>Votar con antecedentes penales</h2>
  <p>Oregon tiene una de las reglas más sencillas del país:</p>
  <ul>
    <li><strong>Solo pierde el derecho a votar mientras está en prisión por una condena por un delito grave (felony).</strong></li>
    <li><strong>Su derecho a votar vuelve automáticamente cuando sale en libertad,</strong> también si está en libertad bajo palabra (parole) o en supervisión posterior a la prisión (post-prison supervision). Sí tiene que registrarse otra vez.</li>
    <li><strong>Puede votar</strong> si está en libertad condicional (probation), si está en la cárcel en espera de juicio, o si cumple en la cárcel una sentencia por un delito menor (misdemeanor).</li>
    <li>La misma regla se aplica a las condenas federales de los residentes de Oregon.</li>
  </ul>
  <p>Si está ayudando a alguien que sale de prisión, registrarse para votar puede ir en la lista de pasos para la reintegración (reentry), junto con la identificación y los beneficios.</p>
""",
    sources=[(VOTE, "Votación y elecciones, Secretaría de Estado de Oregon (en inglés)"),
             (REGISTER, "Registrarse para votar: quién puede registrarse, Secretaría de Estado de Oregon (en inglés)"),
             ("https://sos.oregon.gov/elections/Pages/faq.aspx", "Preguntas frecuentes sobre elecciones, incluida la regla del matasellos, Secretaría de Estado de Oregon (en inglés)"),
             ("https://multco.us/info/voting-rights-oregon-person-convicted-felony-frequently-asked-questions", "Derecho al voto de las personas condenadas por un delito grave, Elecciones del Condado de Multnomah (en inglés)"),
             ("https://www.oregonlegislature.gov/bills_laws/ors/ors137.html", "ORS 137.281, derechos durante el encarcelamiento, Legislatura de Oregon (en inglés)")],
)

# ---------------------------------------------------------------- local

G["speak-at-a-public-meeting"] = dict(
    cat="Local", title="Cómo hablar en una reunión pública local",
    short="Cómo hablar en una reunión pública",
    desc="Lo que la Ley de Reuniones Públicas de Oregon le garantiza, lo que no, y cómo aprovechar sus dos o tres minutos.",
    lede="Lo que la Ley de Reuniones Públicas de Oregon le garantiza, lo que no, y cómo aprovechar bien sus dos o tres minutos.",
    body=f"""
  <h2>Lo que la ley de Oregon le garantiza</h2>
  <p>La Ley de Reuniones Públicas de Oregon (Public Meetings Law, ORS 192.610 a 192.705) se aplica a los órganos de gobierno de ciudades, condados, distritos escolares, distritos especiales y juntas estatales, y a los comités y grupos asesores que les hacen recomendaciones.</p>
  <ul>
    <li><strong>Puede asistir.</strong> Las reuniones están abiertas al público, y un quórum no puede reunirse en privado para decidir o deliberar, fuera de las pocas excepciones que permite la ley.</li>
    <li><strong>Recibe aviso.</strong> Cada reunión necesita un aviso público, con la hora y el lugar y una lista de los temas principales que el órgano espera tratar. Una reunión especial necesita por lo menos 24 horas de aviso.</li>
    <li><strong>Puede asistir desde su casa.</strong> Según una ley de 2021, los órganos de gobierno deben ofrecer, dentro de lo razonable, una manera de asistir por teléfono o video. Cuando reciben testimonio en persona, también deben dejar que la gente testifique a distancia o envíe su testimonio por escrito por correo electrónico.</li>
    <li><strong>Puede grabar.</strong> En general, en Oregon se necesita el consentimiento de todos para grabar una conversación, pero la ley hace una excepción para las reuniones y audiencias públicas de los órganos de gobierno.</li>
  </ul>

  <h2>Lo que no le garantiza</h2>
  <p><strong>La Ley de Reuniones Públicas le da el derecho a observar, no siempre el derecho a hablar.</strong> Un órgano no está obligado a recibir comentarios del público en una reunión ordinaria. La mayoría de los concejos municipales, juntas de condado y juntas escolares lo hacen por decisión propia, según sus propias reglas.</p>
  <p><strong>Las audiencias públicas son diferentes.</strong> Cuando una ley exige una audiencia, la gente tiene derecho a testificar. Eso incluye el presupuesto anual y la mayoría de las decisiones de uso de suelo. Si quiere asegurarse de que le escuchen, una audiencia pública es el lugar.</p>

  <section class="near-you" data-show="meetings" data-title="Reuniones cerca de usted" aria-label="Reuniones cerca de usted"></section>

  <h2>Antes de la reunión</h2>
  <ol>
    <li><strong>Encuentre la reunión.</strong> El <a href="../">calendario</a> muestra lo que viene cerca de usted.</li>
    <li><strong>Lea la agenda.</strong> Busque el asunto que le interesa. Fíjese si es una audiencia pública, un punto de acción (action item) o una sesión de trabajo (work session), en la que el órgano habla del tema pero por lo general no vota ni recibe testimonio. Casi todas las agendas están en inglés; puede pedirle ayuda al secretario (clerk).</li>
    <li><strong>Averigüe cómo inscribirse.</strong> Muchos órganos piden que se inscriba con anticipación, sobre todo para hablar en línea. El Condado de Multnomah, por ejemplo, cierra la inscripción a las 4 p. m. del miércoles anterior a sus reuniones de los jueves. Las reglas de inscripción suelen estar en la agenda.</li>
    <li><strong>Envíe también comentarios por escrito.</strong> El testimonio por escrito queda en el registro aunque usted no pueda quedarse, y es la manera más segura de dejar constancia de un asunto en un caso de uso de suelo.</li>
  </ol>

  <h2>En la reunión</h2>
  <ul>
    <li><strong>Diga su nombre y dónde vive.</strong></li>
    <li><strong>Haga un solo punto, y hágalo al principio.</strong> La mayoría de los órganos dan dos o tres minutos. Vea <a href="two-minute-pitch.html">cómo preparar un mensaje de dos minutos</a>.</li>
    <li><strong>Hable al órgano completo,</strong> no al personal ni al público. Por lo general, los funcionarios no contestan preguntas durante los comentarios del público, y eso es normal.</li>
    <li><strong>Deje una copia</strong> de lo que dijo con el secretario (clerk) o la persona que toma el acta.</li>
  </ul>

  <h2>Después</h2>
  <p>Revise el acta o la grabación para ver qué pasó. Dé seguimiento por correo electrónico a los miembros. Si la decisión todavía no se ha tomado, vuelva cuando esté en la agenda para votación.</p>
""",
    sources=[(PML, "ORS capítulo 192, Ley de Reuniones Públicas, Legislatura de Oregon (en inglés)"),
             (OGEC_PML, "Ley de Reuniones Públicas, Comisión de Ética del Gobierno de Oregon (en inglés)"),
             ("https://www.oregonlegislature.gov/bills_laws/ors/ors165.html", "ORS 165.540, grabación de conversaciones, Legislatura de Oregon (en inglés)"),
             ("https://multco.us/info/about-board-meetings", "Sobre las reuniones de la junta, Condado de Multnomah (en inglés)"),
             ("https://multco.us/info/public-testimony-webform", "Inscripción para dar testimonio público, Condado de Multnomah (en inglés)")],
)

G["public-records-requests"] = dict(
    cat="Local", title="Cómo pedir registros públicos en Oregon",
    lede="Cómo pedir correos electrónicos, contratos e informes, cuánto puede costar, los plazos y qué hacer si le dicen que no.",
    body="""
  <h2>Su derecho</h2>
  <p>Según la Ley de Registros Públicos de Oregon (Public Records Law, ORS 192.311 a 192.478), cualquier persona puede pedir revisar u obtener una copia de un registro público de una agencia estatal, un condado, una ciudad, un distrito escolar o un distrito especial. No tiene que decir para qué lo quiere. Un registro público es cualquier escrito sobre los asuntos públicos, en cualquier forma: correos electrónicos, mensajes de texto, hojas de cálculo, videos, mapas y más.</p>

  <h2>Cómo hacer la solicitud</h2>
  <ol>
    <li><strong>Busque la agencia correcta</strong> y a su encargado de registros (records officer). Muchas agencias tienen un formulario de solicitud en línea.</li>
    <li><strong>Hágalo por escrito.</strong> Los plazos legales empiezan cuando la agencia recibe una solicitud por escrito. Puede escribir en español, pero la respuesta y los documentos probablemente estarán en inglés.</li>
    <li><strong>Dé detalles concretos.</strong> Nombre los documentos, las personas o los temas, y un rango de fechas. "Los correos entre el administrador de la ciudad y el director de parques sobre el contrato del parque Riverside, del 1 de enero al 31 de marzo de 2026" recibe una respuesta más rápida y más barata que "todos los correos sobre el parque".</li>
    <li><strong>Pida copias electrónicas</strong> si le sirven. Por lo general cuestan menos.</li>
  </ol>

  <h2>Plazos</h2>
  <ul>
    <li><strong>Dentro de 5 días hábiles,</strong> la agencia debe confirmar que recibió su solicitud por escrito, o terminar su respuesta.</li>
    <li><strong>Dentro de los 10 días hábiles siguientes,</strong> debe terminar su respuesta o darle por escrito un cálculo de cuándo la terminará y de cualquier cobro.</li>
    <li><strong>La regla general</strong> es responder tan pronto como sea posible y sin demoras injustificadas. Las solicitudes grandes pueden tardar más; la agencia debe explicarle por qué.</li>
  </ul>

  <h2>Costos</h2>
  <p>Una agencia puede cobrar una tarifa razonable para cubrir lo que realmente le cuesta buscar, revisar y copiar los documentos, y puede pedirle que pague antes de empezar. Debe darle primero un cálculo del costo si el cobro será de más de $25. <strong>Puede pedir que le eximan del pago o se lo reduzcan</strong> si entregar los documentos es de interés público, por ejemplo porque muestran cómo está funcionando el gobierno. Explique por qué en su solicitud.</p>

  <h2>Si le dicen que no</h2>
  <ul>
    <li><strong>Pregunte en qué excepción se basan.</strong> La ley de Oregon enumera los tipos de documentos que se pueden retener, como algunos expedientes de personal y médicos y documentos sobre litigios pendientes. Muchas veces solo se puede retener una parte de un documento, y el resto se debe entregar.</li>
    <li><strong>Pida una revisión.</strong> Si una agencia estatal deniega su solicitud, puede presentar una petición de revisión ante el Fiscal General (Attorney General). Si lo hace una agencia local, puede presentarla ante el fiscal de distrito (district attorney) de ese condado. Cualquiera de los dos puede ordenar que se entreguen los documentos. También puede ir a la corte de circuito (circuit court).</li>
    <li><strong>Pida ayuda.</strong> El Defensor de Registros Públicos de Oregon (Public Records Advocate) ayuda a resolver desacuerdos sobre solicitudes a agencias estatales, y a órganos locales que acepten participar.</li>
  </ul>
""",
    sources=[("https://www.oregonlegislature.gov/bills_laws/ors/ors192.html", "ORS capítulo 192, Ley de Registros Públicos, Legislatura de Oregon (en inglés)"),
             ("https://www.doj.state.or.us/oregon-department-of-justice/public-records/", "Registros públicos, Departamento de Justicia de Oregon (en inglés)"),
             ("https://www.oregon.gov/pra/", "Oficina del Defensor de Registros Públicos (en inglés)")],
)

G["your-school-board"] = dict(
    cat="Local", title="Su junta escolar",
    desc="Las juntas escolares de Oregon se eligen en mayo y deciden el presupuesto, el plan de estudios y quién dirige el distrito.",
    lede="Las juntas escolares de Oregon se eligen en mayo, en elecciones con poca participación, y deciden el presupuesto, la política sobre el plan de estudios y quién dirige el distrito.",
    body=f"""
  <h2>Qué hace una junta escolar</h2>
  <ul>
    <li>Contrata y evalúa al superintendente.</li>
    <li>Aprueba el presupuesto, con un comité de presupuesto que incluye un número igual de residentes nombrados por la junta.</li>
    <li>Fija las políticas del distrito, aprueba los materiales del plan de estudios y los contratos laborales, y decide si pedirles a los votantes bonos o impuestos locales opcionales (local option levies).</li>
  </ul>
  <p>Las decisiones del día a día en una escuela le tocan al director o la directora y al personal del distrito, así que empiece allí si tiene un problema con un salón o un estudiante.</p>

  <h2>Elecciones</h2>
  <ul>
    <li>Los miembros de la junta tienen periodos de cuatro años y se eligen en una boleta no partidista en mayo de los años impares. Más o menos la mitad de los puestos se eligen cada vez.</li>
    <li>La próxima elección de juntas escolares es el <strong>18 de mayo de 2027</strong>. Los candidatos se inscriben en la oficina de elecciones del condado. La inscripción abre el 6 de febrero de 2027. Los miembros de la junta que fueron elegidos y se postulan otra vez deben inscribirse a más tardar el <strong>11 de marzo de 2027</strong>. Todos los demás, incluidos los miembros de la junta que fueron nombrados, tienen hasta el <strong>18 de marzo de 2027</strong>.</li>
    <li>Solo los ciudadanos de EE. UU. registrados para votar pueden votar en estas elecciones o postularse a la junta. Los residentes permanentes (green card) y otras personas que no son ciudadanas no pueden.</li>
    <li>La participación en estas elecciones suele ser baja, así que cada voto pesa más.</li>
  </ul>

  <section class="near-you" data-show="schools" data-title="Distritos escolares de su condado" aria-label="Distritos escolares de su condado"></section>

  <h2>Cómo participar</h2>
  <ul>
    <li><strong>Encuentre las reuniones.</strong> Las juntas suelen reunirse una o dos veces al mes. Las agendas se publican unos días antes, muchas veces en BoardDocs o en el sitio web del distrito, y casi siempre en inglés. Muchos distritos están en el <a href="../">calendario comunitario</a>.</li>
    <li><strong>Hable durante los comentarios del público.</strong> La mayoría de las juntas reservan un tiempo y le piden que se inscriba antes. Vea <a href="speak-at-a-public-meeting.html">cómo hablar en una reunión pública</a>.</li>
    <li><strong>Únase al comité de presupuesto</strong> o a un comité asesor del distrito.</li>
    <li><strong>Postúlese.</strong> Debe ser un votante registrado que vive en el distrito, y algunas zonas tienen sus propias reglas de residencia. Vea <a href="running-for-office.html">cómo postularse a un cargo</a>.</li>
  </ul>
""",
    sources=[("https://ballotpedia.org/Rules_governing_school_board_election_dates_and_timing_in_Oregon", "Fechas de elecciones de juntas escolares en Oregon, Ballotpedia (en inglés)"),
             ("https://sos.oregon.gov/elections/Documents/SEL190.pdf", "Inscripción de candidatos de distrito, formulario SEL 190, Secretaría de Estado de Oregon (en inglés)"),
             ("https://apps.oregon.gov/oregon-newsroom/OR/SOS/Posts/Post/candidate-filing-window-opens-today-new-deadlines", "Plazo de inscripción más temprano para quienes ya ocupan el cargo por elección, Secretaría de Estado de Oregon (en inglés)"),
             (REGISTER, "Registrarse para votar: quién puede registrarse, Secretaría de Estado de Oregon (en inglés)"),
             ("https://www.oregonlegislature.gov/bills_laws/ors/ors332.html", "ORS capítulo 332, administración local de la educación, Legislatura de Oregon (en inglés)"),
             ("https://www.osba.org/", "Asociación de Juntas Escolares de Oregon (en inglés)")],
)

# ================================================================ segundo grupo (diciembre de 2026)
# Las otras 22 guías, con los mismos datos, plazos y fuentes que las versiones
# en inglés de guides_or.py y guides_or2.py.

OLIS = "https://olis.oregonlegislature.gov/liz/"
TESTIFY = "https://www.oregonlegislature.gov/citizen_engagement/Pages/Submit-Exhibits.aspx"
TESTIFY_HELP = "https://www.oregonlegislature.gov/OLIS_help/Pages/Testimony.aspx"
SOS_IR = "https://sos.oregon.gov/elections/Pages/statelaw.aspx"
ORESTAR = "https://secure.sos.state.or.us/orestar/GotoSearchByName.do"
RUN = "https://sos.oregon.gov/elections/Pages/runforoffice.aspx"
COURTS = "https://www.courts.oregon.gov/"
BLUE = "https://sos.oregon.gov/blue-book/Pages/default.aspx"
LFO = "https://www.oregonlegislature.gov/lfo/Pages/default.aspx"
LAB = "https://www.oregonlegislature.gov/lfo/Documents/2025-2%20LAB%20Summary%202025-27.pdf"
BOARDS = "https://www.oregon.gov/gov/Pages/board-list.aspx"
BULLETIN = "https://sos.oregon.gov/archives/administrative-rules/pages/default.aspx"
OGEC = "https://www.oregon.gov/ogec/Pages/default.aspx"
LOCAL_LAW = "https://sos.oregon.gov/elections/pages/local-law.aspx"
SPARC = "https://www.washingtoncountyor.gov/oao/sparc"
FEC = "https://www.fec.gov/"
CONGRESS = "https://www.congress.gov/"

S_OLIS = (OLIS, "Sistema de Información Legislativa de Oregon (OLIS) (en inglés)")
S_TESTIFY = (TESTIFY, "Pasos para inscribirse para testificar y enviar testimonio, Legislatura de Oregon (en inglés)")
S_PML = (PML, "ORS capítulo 192, Ley de Reuniones Públicas, Legislatura de Oregon (en inglés)")
S_OGEC = (OGEC, "Comisión de Ética del Gobierno de Oregon (en inglés)")
S_FEC = (FEC, "Comisión Federal de Elecciones (en inglés)")
S_CONGRESS = (CONGRESS, "Congress.gov (en inglés)")
S_SPARC = (SPARC, "SPARC, que reemplazó a las antiguas CPO, Condado de Washington (en inglés)")

# ---------------------------------------------------------------- local

G["local-government"] = dict(
    cat="Local", title="Cómo funciona el gobierno local en Oregon",
    desc="Condados, ciudades, Metro y cientos de distritos especiales: quién hace qué en el gobierno local de Oregon, y dónde puede participar usted.",
    lede="Los condados, las ciudades, Metro y cientos de distritos especiales se encargan cada uno de una parte de la vida diaria. Esto es quién hace qué, y dónde puede participar usted.",
    body="""
  <h2>Condados</h2>
  <p>Oregon tiene 36 condados. Cada uno organiza las elecciones, hace el avalúo de las propiedades y cobra los impuestos a la propiedad, administra la cárcel por medio del alguacil (sheriff), procesa los delitos por medio del fiscal de distrito (district attorney), se encarga de la salud pública y planifica el uso de suelo fuera de los límites de las ciudades.</p>
  <ul>
    <li><strong>La mayoría de los condados los gobierna una junta de comisionados (board of commissioners)</strong> de tres a cinco miembros. En unos cuantos condados, casi todos rurales, esa función la cumple una corte del condado (county court): un juez o una jueza del condado (county judge), que también dirige los asuntos del condado, y dos comisionados.</li>
    <li><strong>Nueve condados tienen cartas orgánicas de autonomía (home rule charters),</strong> que sus propios votantes escriben y enmiendan. La carta orgánica del Condado de Multnomah, por ejemplo, establece una presidencia electa (elected chair) y cuatro comisionados de distrito.</li>
  </ul>

  <h2>Ciudades</h2>
  <p>Oregon tiene más de 240 ciudades. Un concejo municipal (city council; en algunas ciudades, una comisión) aprueba las leyes locales, fija el presupuesto y, en la mayoría de las ciudades, contrata a una persona para administrar la ciudad (city manager o city administrator). Las ciudades se encargan de la zonificación dentro de sus límites, la policía, las calles, los parques, el agua y el alcantarillado.</p>
  <p>Portland cambió su forma de gobierno en 2025. Ahora la ciudad tiene 12 concejales, tres elegidos por cada uno de cuatro distritos con voto por orden de preferencia (ranked-choice voting), y un alcalde o una alcaldesa que dirige las dependencias de la ciudad (city bureaus) pero no forma parte del concejo.</p>

  <h2>Metro</h2>
  <p>En el área de Portland, Metro es un gobierno regional elegido por los votantes de las zonas urbanas de los condados de Multnomah, Washington y Clackamas. Administra el límite de crecimiento urbano (urban growth boundary), la basura y el reciclaje, los parques y áreas naturales regionales, el Zoológico de Oregon (Oregon Zoo) y el Centro de Convenciones de Oregon (Oregon Convention Center), y el impuesto regional para los servicios de vivienda con apoyo (supportive housing services). Su concejo se reúne en público y recibe testimonio.</p>

  <h2>Distritos especiales</h2>
  <p>Oregon tiene más de mil distritos especiales, cada uno con su propia junta electa: bomberos y rescate, agua, parques y recreación, puertos, transporte público, bibliotecas, cementerios, riego y más. Los distritos escolares, los distritos de servicios educativos (education service districts) y los colegios comunitarios (community colleges) funcionan de la misma manera. Estas juntas están sujetas a la Ley de Reuniones Públicas, y muchas veces nadie compite por sus puestos. Son un buen lugar para participar y para postularse a un cargo.</p>

  <h2>Uso de suelo: el sistema de Oregon es diferente</h2>
  <p>Desde 1973, cada ciudad y cada condado de Oregon tiene que planificar según metas estatales de uso de suelo, entre ellas la participación ciudadana. Cada ciudad está dentro de un límite de crecimiento urbano que separa el terreno para construir de las granjas y los bosques. Por eso las decisiones locales de planificación importan.</p>
  <ul>
    <li><strong>Fíjese en los avisos.</strong> Quienes viven cerca de un proyecto de construcción propuesto reciben por correo un aviso de las audiencias de uso de suelo, y los avisos se colocan en el terreno.</li>
    <li><strong>Si no lo plantea, podría perderlo.</strong> Si más adelante quiere apelar una decisión de uso de suelo ante la Junta Estatal de Apelaciones de Uso de Suelo (Land Use Board of Appeals), por lo general tiene que plantear su punto, por escrito o en su testimonio, antes de que se cierre el registro de la audiencia local. Dé detalles concretos.</li>
  </ul>

  <section class="near-you" data-show="site,districts" data-title="Sus gobiernos locales" aria-label="Sus gobiernos locales"></section>

  <h2>Grupos vecinales</h2>
  <p>Muchas ciudades reconocen asociaciones de vecinos (neighborhood associations). Son una manera sencilla de enterarse de lo que viene y de que le escuchen desde el principio. El Condado de Washington tenía Organizaciones de Participación Comunitaria (Community Participation Organizations, CPO). En enero de 2026, la junta del condado las reemplazó con un nuevo programa que llama SPARC, Strengthening Participation and Reaching Communities (Fortalecer la participación y llegar a las comunidades), organizado por distrito de comisionado del condado.</p>
""",
    sources=[("https://sos.oregon.gov/blue-book/government/pages/about-counties.aspx", "Sobre los condados de Oregon, Oregon Blue Book (en inglés)"),
             ("https://www.oregonmetro.gov/", "Metro (en inglés)"),
             ("https://www.oregon.gov/lcd/op/pages/goals.aspx", "Metas estatales de planificación del uso de suelo de Oregon, Departamento de Conservación y Desarrollo de Tierras (DLCD) (en inglés)"),
             ("https://www.portland.gov/council/agenda", "Agendas del Concejo Municipal de Portland (en inglés)"),
             S_SPARC],
)

G["public-meetings-law"] = dict(
    cat="Local", title="La Ley de Reuniones Públicas de Oregon, en lenguaje sencillo",
    short="La Ley de Reuniones Públicas de Oregon",
    lede="El aviso, las sesiones a puerta cerrada, las actas y qué hacer cuando una junta no cumple las reglas.",
    body="""
  <h2>A quién se aplica</h2>
  <p>La ley (ORS 192.610 a 192.705) se aplica al órgano de gobierno de cualquier entidad pública: concejos municipales, juntas y cortes de condado, juntas escolares, juntas de distritos especiales, juntas y comisiones estatales, y los comités, subcomités y grupos asesores que toman decisiones o les hacen recomendaciones. Se aplica siempre que un quórum se reúne para decidir o deliberar sobre asuntos públicos, en persona, por teléfono, en línea o por medio de una cadena de correos electrónicos o mensajes entre los miembros.</p>

  <h2>Aviso</h2>
  <ul>
    <li><strong>Cada reunión necesita un aviso</strong> que, dentro de lo razonable, llegue al público y a las personas interesadas, con la hora, el lugar y una lista de los temas principales que el órgano espera tratar.</li>
    <li><strong>Una reunión especial</strong> necesita por lo menos 24 horas de aviso. Una reunión de emergencia se puede convocar con menos aviso, pero el acta debe explicar por qué.</li>
    <li><strong>Las reuniones deben hacerse dentro del área</strong> a la que sirve el órgano, en un lugar accesible para personas con discapacidad, y no donde se practique la discriminación.</li>
  </ul>

  <h2>Sesiones a puerta cerrada</h2>
  <p>Un órgano de gobierno puede reunirse en una sesión a puerta cerrada (executive session) solo por las razones que enumera la ley, como:</p>
  <ul>
    <li>contratar a una persona para un cargo o empleo público, o considerar quejas sobre una de esas personas;</li>
    <li>negociar la compra o venta de bienes inmuebles, y las negociaciones laborales;</li>
    <li>consultar a su asesoría legal sobre litigios actuales o probables;</li>
    <li>revisar documentos que están exentos de divulgación pública.</li>
  </ul>
  <p>El órgano debe anunciar la razón legal. Los medios de comunicación por lo general pueden asistir a las sesiones a puerta cerrada, aunque se les puede pedir que no informen sobre ciertos temas. <strong>No se puede tomar ninguna acción ni decisión final en una sesión a puerta cerrada.</strong> La votación tiene que ser en público.</p>

  <h2>Actas y grabaciones</h2>
  <p>Cada reunión debe tener un acta escrita o una grabación de sonido, video o digital que muestre quiénes estuvieron presentes, las mociones y propuestas, los resultados de las votaciones y cómo votó cada miembro, y lo esencial de la discusión. El acta o la grabación debe estar a disposición del público dentro de un tiempo razonable.</p>

  <h2>Cuando una junta no cumple las reglas</h2>
  <ol>
    <li><strong>Presente una queja formal por escrito (grievance) ante la entidad pública</strong> dentro de los 30 días siguientes a la presunta violación. Incluya su nombre y sus datos de contacto, la fecha y lo que pasó. Muchas ciudades y condados publican un formulario de queja.</li>
    <li><strong>La entidad pública tiene 21 días para responder</strong> por escrito, y debe enviar su queja y su respuesta a la Comisión de Ética del Gobierno de Oregon (Oregon Government Ethics Commission).</li>
    <li><strong>Después puede presentar una denuncia (complaint) ante la Comisión de Ética,</strong> que se encarga de hacer cumplir la Ley de Reuniones Públicas desde 2024. Los miembros que hayan violado la ley pueden recibir sanciones.</li>
    <li><strong>También puede ir a la corte.</strong> En algunos casos, una decisión tomada en violación de la ley se puede anular.</li>
  </ol>
  <p>Antes de presentar una queja, muchas veces ayuda plantear el problema directamente con el secretario (clerk) o la persona que toma el acta. Muchos problemas son errores que se corrigen la próxima vez.</p>
""",
    sources=[S_PML,
             (OGEC_PML, "Denuncias sobre la Ley de Reuniones Públicas, Comisión de Ética del Gobierno de Oregon (en inglés)"),
             ("https://www.portland.gov/attorney/public-meeting-grievance", "Quejas sobre reuniones públicas, Ciudad de Portland (en inglés)")],
)

G["your-neighborhood"] = dict(
    cat="Local", title="Participe en su vecindario",
    lede="El sistema de uso de suelo de Oregon exige que cada ciudad y cada condado haga participar al público. Muchas veces eso empieza en los grupos vecinales.",
    body="""
  <h2>Por qué Oregon tiene grupos vecinales</h2>
  <p>La primera de las 19 metas estatales de planificación del uso de suelo de Oregon, la Meta 1 (Goal 1), exige que cada ciudad y cada condado tenga un programa de participación ciudadana, para que los residentes puedan participar en cada etapa de la planificación. Las ciudades la cumplen de distintas maneras, y muchas dependen de asociaciones de vecinos o de grupos parecidos.</p>

  <h2>Cómo es donde usted vive</h2>
  <ul>
    <li><strong>Portland</strong> tiene 94 asociaciones de vecinos, agrupadas en distritos con oficinas de coalición de distrito (district coalition offices), con el apoyo de la Oficina de Vida Comunitaria y Cívica (Office of Community &amp; Civic Life).</li>
    <li><strong>El Condado de Washington</strong> reemplazó en 2026 sus antiguas Organizaciones de Participación Comunitaria (Community Participation Organizations, CPO). El 27 de enero de 2026, la junta del condado aprobó un nuevo programa que llama SPARC, Strengthening Participation and Reaching Communities (Fortalecer la participación y llegar a las comunidades). El condado lo describe como un programa de participación comunitaria alineado con los distritos, organizado en cuatro áreas, una por cada distrito de comisionado del condado.</li>
    <li><strong>Muchas otras ciudades</strong>, desde Eugene y Salem hasta Beaverton y Bend, reconocen asociaciones de vecinos y les avisan sobre las solicitudes de uso de suelo cercanas.</li>
  </ul>
  <p>Busque "neighborhood associations" (asociaciones de vecinos) en el sitio web de su ciudad. En las zonas rurales, el departamento de planificación de su condado o una organización comunitaria de planificación es el lugar para empezar.</p>

  <h2>Qué hacen los grupos vecinales</h2>
  <ul>
    <li>Reciben aviso de las solicitudes de uso de suelo y pueden comentar, presentarse en las audiencias o apelar las decisiones.</li>
    <li>Le plantean a la ciudad temas de seguridad vial, parques, preparación para emergencias y otras preocupaciones locales.</li>
    <li>Organizan limpiezas, eventos y pequeñas subvenciones.</li>
  </ul>

  <section class="near-you" data-show="site" data-title="Los sitios web de su ciudad y su condado" aria-label="Los sitios web de su ciudad y su condado"></section>

  <h2>Cómo empezar</h2>
  <ul>
    <li>Vaya a una reunión. Por lo general, cualquier persona que vive, tiene una propiedad o trabaja en la zona puede participar.</li>
    <li>Fíjese en los avisos de uso de suelo: los letreros que se colocan en una propiedad y los avisos que se envían por correo a los vecinos. Indican la fecha límite para comentar.</li>
    <li>Conozca a quien le representa en el concejo municipal. Vea <a href="../reps.html">quién le representa</a>.</li>
  </ul>
""",
    sources=[("https://www.oregon.gov/lcd/op/pages/goal-1.aspx", "Meta 1: Participación ciudadana, Departamento de Conservación y Desarrollo de Tierras (en inglés)"),
             ("https://www.portland.gov/civic/myneighborhood/about-neighborhood-system", "Sobre las asociaciones de vecinos y las oficinas de distrito, Ciudad de Portland (en inglés)"),
             S_SPARC],
)

G["local-ballot-measures"] = dict(
    cat="Local", title="Medidas locales en la boleta: bonos, impuestos locales y leyes locales",
    short="Medidas locales: bonos, impuestos y leyes",
    desc="Casi todo en una boleta de Oregon en mayo es local: bonos escolares, impuestos locales para bomberos, distritos de bibliotecas. Así se leen.",
    lede="Casi todo lo que aparece en una boleta de Oregon en mayo es local: bonos escolares, impuestos locales para distritos de bomberos, distritos de bibliotecas. Así se leen.",
    body="""
  <h2>Los tipos que verá</h2>
  <ul>
    <li><strong>Los bonos de obligación general (general obligation bonds)</strong> piden dinero prestado para edificios y equipo, como escuelas o estaciones de bomberos nuevas. Se pagan con un impuesto a la propiedad durante un número fijo de años.</li>
    <li><strong>Los impuestos locales opcionales (local option levies)</strong> agregan un impuesto a la propiedad para la operación, como maestros, bomberos u horarios de biblioteca, por hasta cinco años (hasta diez para proyectos de capital). Muchos son renovaciones de un impuesto local que ya existe.</li>
    <li><strong>Distritos nuevos</strong> con una tasa de impuesto permanente, como un distrito de bibliotecas o de bomberos.</li>
    <li><strong>Leyes locales y enmiendas a la carta orgánica (charter)</strong> que remite un concejo o una comisión, o que los votantes ponen en la boleta por medio de una iniciativa o un referéndum local.</li>
  </ul>

  <h2>Las reglas que les dan forma</h2>
  <ul>
    <li><strong>Límites al impuesto a la propiedad.</strong> Las Medidas 5 y 50 (Measures 5 and 50) de la década de 1990 ponen un tope a los impuestos a la propiedad, así que muchos gobiernos locales dependen de impuestos locales y bonos que aprueban los votantes.</li>
    <li><strong>Doble mayoría (double majority).</strong> Una medida de impuesto a la propiedad en una boleta de mayo o de noviembre necesita una mayoría simple. En cualquier otra elección, también tiene que votar por lo menos la mitad de los votantes registrados, así que la mayoría de las medidas de impuestos van en las boletas de mayo o de noviembre.</li>
  </ul>

  <h2>Cómo leer una medida</h2>
  <ul>
    <li>El folleto del votante de su condado tiene el título de cada medida en la boleta (ballot title), una declaración explicativa y argumentos a favor y en contra.</li>
    <li>En una medida de impuestos, busque la tasa estimada por cada $1,000 de valor tasado (assessed value) y cuánto tiempo dura.</li>
    <li>Pídale al distrito sus planes y sus auditorías anteriores, y vea cómo votó para poner la medida en la boleta. El <a href="../">calendario comunitario</a> muestra las reuniones donde se toman estas decisiones.</li>
  </ul>

  <h2>Cómo poner una medida en la boleta por su cuenta</h2>
  <p>Los condados, las ciudades y los distritos tienen su propio proceso de iniciativa y referéndum. Vea <a href="state-initiatives.html">las iniciativas y los referendos</a> y pregunte en la oficina de elecciones de su condado.</p>
""",
    sources=[("https://www.oregon.gov/DOR/forms/FormsPubs/tax-election-ballot-measures_504-421.pdf", "Medidas en la boleta en elecciones de impuestos, Departamento de Hacienda de Oregon (Oregon Department of Revenue) (en inglés)"),
             (LOCAL_LAW, "Iniciativas y referendos locales, Secretaría de Estado de Oregon (en inglés)"),
             ("https://ballotpedia.org/Oregon_Measure_56,_Eliminate_Voter_Turnout_Requirement_for_Property_Tax_Elections_Amendment_(2008)", "Medida 56 (2008), la doble mayoría, Ballotpedia (en inglés)")],
)

# ---------------------------------------------------------------- estado

G["legislature"] = dict(
    cat="Estado", title="Cómo funciona la Legislatura de Oregon",
    lede="Quiénes la forman, cuándo se reúne, cómo avanza un proyecto de ley y dónde cuenta su voz.",
    body="""
  <h2>Quiénes la forman</h2>
  <ul>
    <li><strong>El Senado</strong> tiene 30 miembros, elegidos para periodos de cuatro años.</li>
    <li><strong>La Cámara de Representantes (House)</strong> tiene 60 miembros, elegidos para periodos de dos años.</li>
    <li>Cada distrito del Senado está formado por dos distritos de la Cámara, así que cada habitante de Oregon tiene un senador o senadora estatal y un o una representante estatal. No hay límite de periodos. <a href="../reps.html">Encuentre a quienes le representan</a>.</li>
  </ul>

  <h2>Cuándo se reúne</h2>
  <ul>
    <li><strong>Las sesiones largas</strong> empiezan en enero de los años impares y pueden durar hasta 160 días. En ellas se escribe el presupuesto estatal de dos años.</li>
    <li><strong>Las sesiones cortas</strong> empiezan en febrero de los años pares y pueden durar hasta 35 días.</li>
    <li><strong>Entre sesiones,</strong> los comités se reúnen durante los Días Legislativos (Legislative Days), unos cuantos días cada dos meses más o menos, para estudiar temas y escuchar informes. En esas audiencias muchas veces toman forma los proyectos de ley de la siguiente sesión. La <a href="../legislature.html">página de la Legislatura</a> las muestra.</li>
  </ul>

  <h2>Cómo avanza un proyecto de ley</h2>
  <ol>
    <li><strong>Un miembro de la Legislatura o un comité pide un borrador.</strong> La Oficina de Asesoría Legislativa (Legislative Counsel) lo redacta, muchas veces meses antes de la sesión.</li>
    <li><strong>Se presenta</strong> y se envía a un comité.</li>
    <li><strong>Audiencia pública (public hearing).</strong> El comité escucha testimonios. Este es el lugar principal para que el público opine.</li>
    <li><strong>Sesión de trabajo (work session).</strong> El comité discute, enmienda y vota. Por lo general no recibe testimonio del público en una sesión de trabajo. Muchos proyectos de ley nunca llegan a una sesión de trabajo, y así es como muere la mayoría.</li>
    <li><strong>Votación en el pleno (floor vote),</strong> y luego los mismos pasos en la otra cámara.</li>
    <li><strong>El gobernador o la gobernadora</strong> lo firma, lo veta o deja que se convierta en ley sin su firma.</li>
  </ol>
  <p>La sesión tiene plazos: los proyectos de ley que no reciben una votación en comité para cierta fecha en su primera cámara por lo general ya no pueden avanzar en esa sesión.</p>

  <h2>Algunas reglas de Oregon que conviene conocer</h2>
  <ul>
    <li><strong>Quórum:</strong> cada cámara necesita que estén presentes dos tercios de sus miembros para trabajar. Desde que los votantes aprobaron la Medida 113 (Measure 113) en 2022, un miembro de la Legislatura con 10 ausencias injustificadas en una sesión no puede ocupar el cargo en el siguiente periodo.</li>
    <li><strong>Impuestos:</strong> los proyectos de ley que aumentan los ingresos necesitan el voto de tres quintas partes de cada cámara.</li>
    <li><strong>Cláusula de emergencia (emergency clause):</strong> un proyecto de ley que declara una emergencia entra en vigor de inmediato, y los votantes no pueden llevarlo a la boleta por referéndum.</li>
  </ul>
  <p>¿Quiere opinar? Vea <a href="weigh-in-on-a-state-bill.html">cómo opinar sobre un proyecto de ley estatal</a>.</p>
""",
    sources=[("https://www.oregonlegislature.gov/", "Legislatura del Estado de Oregon (en inglés)"),
             S_OLIS],
)

G["weigh-in-on-a-state-bill"] = dict(
    cat="Estado", title="Cómo opinar sobre un proyecto de ley estatal",
    short="Cómo opinar sobre un proyecto de ley",
    lede="Cuatro maneras de decirle a la Legislatura de Oregon lo que piensa, y los plazos que toman a la gente por sorpresa.",
    body=f"""
  <h2>1. Testifique en una audiencia pública, en persona o a distancia</h2>
  <ol>
    <li>Busque el proyecto de ley en <a href="{OLIS}" rel="noopener" {EN}>OLIS (en inglés)</a>, el sitio web de la Legislatura para los proyectos de ley y los comités.</li>
    <li>Cuando el proyecto de ley tenga programada una audiencia pública, elija <strong>Register to Testify</strong> (inscribirse para testificar). No puede inscribirse antes de que esté programada.</li>
    <li>Elija testificar en persona en el Capitolio en Salem, o a distancia por video o por teléfono. Recibirá un correo electrónico con las instrucciones para conectarse.</li>
    <li>Inscríbase con tiempo. La inscripción se cierra poco antes de que empiece la reunión.</li>
    <li>Sea breve: quién es usted, dónde vive y cómo le afectaría el proyecto de ley. Quien preside el comité muchas veces limita a cada persona a dos o tres minutos.</li>
  </ol>

  <h2>2. Envíe testimonio por escrito</h2>
  <p>En la página del proyecto de ley en OLIS, elija <strong>Submit Testimony</strong> (enviar testimonio). Puede enviarlo desde que el proyecto de ley tiene programada una audiencia pública hasta <strong>48 horas después de la hora programada de inicio de la audiencia</strong>. El testimonio por escrito cuenta, y es una buena manera de agregar detalles que no caben en dos minutos.</p>
  <p><strong>Todo lo que envíe es público</strong> y se puede buscar en internet, incluidos su nombre y todo lo que diga el documento. No incluya su dirección, su número de teléfono ni nada más que no quiera que se publique.</p>

  <h2>3. Comuníquese con quienes le representan</h2>
  <p>Escriba o llame a su senador o senadora y a su representante estatal, sobre todo antes de una votación en comité o en el pleno. Vea <a href="contact-your-representatives.html">cómo comunicarse con quienes le representan</a>.</p>

  <h2>4. Siga el proyecto de ley</h2>
  <p>Inscríbase en <strong>Capitol e-Subscribe</strong> para recibir un correo electrónico cuando cambie un proyecto de ley o la agenda de un comité. La <a href="../legislature.html">página de la Legislatura</a> de este sitio muestra lo que está viendo cada comité.</p>

  <h2>Los plazos que toman a la gente por sorpresa</h2>
  <ul>
    <li><strong>Las audiencias se programan con poco aviso.</strong> Las agendas de los comités muchas veces se publican apenas unos días antes.</li>
    <li><strong>Audiencia pública o sesión de trabajo.</strong> En la audiencia pública es donde se testifica. En la sesión de trabajo, el comité ya está votando, así que comuníquese con sus miembros antes.</li>
    <li><strong>El plazo de la primera cámara.</strong> La mayoría de los proyectos de ley que no han tenido una votación en comité para cierta fecha al principio de la sesión ya no avanzan ese año.</li>
  </ul>
  <p>¿Tiene preguntas? La línea de información de la Legislatura es el 1-800-332-2313.</p>
""",
    sources=[S_TESTIFY,
             (TESTIFY_HELP, "Ayuda con el testimonio, OLIS (en inglés)"),
             S_OLIS],
)

G["state-budgets"] = dict(
    cat="Estado", title="Cómo se hacen los presupuestos de Oregon y dónde puede opinar",
    short="Los presupuestos de Oregon y dónde opinar",
    lede="El estado escribe un presupuesto de dos años, y cada ciudad, condado, distrito escolar y distrito especial escribe el suyo, con miembros del público en la mesa.",
    body="""
  <h2>El presupuesto estatal</h2>
  <ul>
    <li><strong>Dos años a la vez.</strong> Oregon hace su presupuesto para un bienio (biennium) que empieza el 1 de julio de un año impar. La Legislatura lo adopta durante la sesión larga.</li>
    <li><strong>Qué tan grande es.</strong> El presupuesto 2025-27 que adoptó la Legislatura en junio de 2025 suma unos $139 mil millones, de los cuales unos $37 mil millones son del Fondo General (General Fund), que viene sobre todo del impuesto sobre la renta personal. El resto es dinero de la lotería, fondos federales y tarifas.</li>
    <li><strong>Adónde va.</strong> La educación es el mayor uso del Fondo General y del dinero de la lotería, seguida de los servicios humanos, la seguridad pública y la salud.</li>
    <li><strong>Quién lo escribe.</strong> El gobernador o la gobernadora propone un presupuesto en diciembre, antes de la sesión larga. El Comité Conjunto de Medios y Arbitrios (Joint Committee on Ways and Means) y sus subcomités hacen audiencias sobre el presupuesto de cada agencia, y la Legislatura puede ajustarlo en la sesión corta.</li>
    <li><strong>El reembolso "kicker".</strong> Cuando los ingresos del impuesto sobre la renta personal superan en más de 2 por ciento lo pronosticado, el excedente se devuelve a los contribuyentes como un crédito.</li>
  </ul>

  <h2>Cómo opinar sobre el presupuesto estatal</h2>
  <ul>
    <li>Ways and Means hace audiencias públicas en distintas partes del estado, por lo general en la primavera de la sesión larga. Aparecen en la <a href="../legislature.html">página de la Legislatura</a> cuando se programan.</li>
    <li>Testifique o envíe testimonio por escrito sobre el proyecto de ley de presupuesto de una agencia, igual que con cualquier otro proyecto de ley.</li>
    <li>Dígales a quienes le representan en la Legislatura lo que le importa antes de que el presupuesto sea final. Vea <a href="contact-your-representatives.html">cómo comunicarse con quienes le representan</a>.</li>
  </ul>

  <h2>Presupuestos locales: un lugar para el público</h2>
  <p>La Ley de Presupuestos Locales de Oregon (Local Budget Law) les da a los residentes un papel muy directo, algo poco común. Cada ciudad, condado, distrito escolar y distrito especial tiene un <strong>comité de presupuesto (budget committee)</strong> formado por su junta electa más un número igual de residentes nombrados por esa junta. Todos los miembros tienen el mismo voto. El comité revisa el presupuesto propuesto en reuniones públicas, recibe comentarios del público y aprueba un presupuesto antes de que el órgano de gobierno lo adopte, por lo general en mayo y junio.</p>
  <ul>
    <li><strong>Solicite un puesto.</strong> Cada gobierno local publica sus vacantes para miembros del público, muchas veces en invierno.</li>
    <li><strong>Comente.</strong> Las reuniones del comité de presupuesto son abiertas, y hay una audiencia pública antes de que se adopte el presupuesto.</li>
  </ul>
""",
    sources=[(LAB, "Resumen del presupuesto adoptado por la Legislatura para 2025-27 (Legislatively Adopted Budget), Oficina Fiscal Legislativa (en inglés)"),
             (LFO, "Oficina Fiscal Legislativa (Legislative Fiscal Office) (en inglés)"),
             ("https://www.oregonlegislature.gov/bills_laws/ors/ors294.html", "ORS capítulo 294, Ley de Presupuestos Locales, Legislatura de Oregon (en inglés)")],
)

G["state-agencies"] = dict(
    cat="Estado", title="Cómo tratar con las agencias estatales y comentar sobre sus reglamentos",
    short="Las agencias estatales y sus reglamentos",
    lede="Las agencias estatales escriben los reglamentos que aplican las leyes de Oregon, y antes tienen que recibir comentarios del público.",
    body="""
  <h2>Cómo se hacen los reglamentos</h2>
  <p>Cuando la Legislatura aprueba una ley, la agencia a cargo muchas veces escribe reglamentos administrativos (administrative rules) para aplicarla. La Ley de Procedimientos Administrativos de Oregon (Administrative Procedures Act, ORS capítulo 183) fija los pasos:</p>
  <ul>
    <li><strong>Aviso.</strong> La agencia publica un aviso del reglamento propuesto en el <strong>Oregon Bulletin</strong>, que sale el primer día hábil de cada mes, por lo menos 21 días antes de que el reglamento entre en vigor. El aviso explica por qué se necesita el reglamento, cuánto cuesta y la fecha límite para enviar comentarios.</li>
    <li><strong>Comentarios.</strong> Cualquier persona puede enviar comentarios por escrito antes de la fecha límite.</li>
    <li><strong>Audiencias.</strong> Una agencia hace una audiencia pública si así lo decide, o si diez o más personas, o un grupo que represente a diez o más, la piden a tiempo.</li>
    <li><strong>Comités asesores.</strong> Muchas agencias forman comités asesores para los reglamentos (rulemaking advisory committees) con miembros del público antes de proponer un reglamento.</li>
  </ul>

  <h2>Cómo recibir avisos</h2>
  <ul>
    <li>Cada agencia debe tener una lista de correo de las personas que piden que se les avise sobre sus reglamentos. Pídale a la persona que coordina sus reglamentos (rules coordinator) que le agregue.</li>
    <li>Consulte los reglamentos propuestos en el Oregon Bulletin, en el sitio web de la Secretaría de Estado.</li>
  </ul>

  <h2>Cómo escribir un comentario que cuente</h2>
  <ul>
    <li>Nombre el reglamento y la sección que está comentando.</li>
    <li>Explique cómo le afectaría a usted, a su trabajo o a su comunidad, con detalles concretos.</li>
    <li>Sugiera un cambio. Las agencias tienen que responder al contenido de los comentarios, no contarlos.</li>
  </ul>

  <h2>Cuando su trámite con una agencia está detenido</h2>
  <ul>
    <li>Pregunte en la oficina del defensor (ombudsman) o de atención al cliente de la agencia, si tiene una.</li>
    <li>Comuníquese con su senador o senadora estatal o con su representante estatal. Sus oficinas ayudan a los residentes del distrito con las agencias estatales. Vea <a href="../reps.html">quién le representa</a>.</li>
    <li>Pida documentos según la Ley de Registros Públicos. Vea <a href="public-records-requests.html">cómo pedir registros públicos</a>.</li>
  </ul>
""",
    sources=[(BULLETIN, "Reglamentos Administrativos de Oregon y el Oregon Bulletin, Secretaría de Estado de Oregon (en inglés)"),
             ("https://www.oregonlegislature.gov/bills_laws/ors/ors183.html", "ORS capítulo 183, Ley de Procedimientos Administrativos, Legislatura de Oregon (en inglés)"),
             ("https://sos.oregon.gov/archives/administrative-rules/Documents/permanent-rulemaking-overview.pdf", "Resumen del proceso para reglamentos permanentes, Secretaría de Estado de Oregon (en inglés)")],
)

G["state-initiatives"] = dict(
    cat="Estado", title="Cómo funcionan las iniciativas y los referendos en Oregon",
    short="Iniciativas y referendos en Oregon",
    lede="Los votantes de Oregon escriben sus propias leyes desde 1902. Así es como una medida llega a la boleta.",
    body="""
  <h2>Tres maneras de llegar a la boleta estatal</h2>
  <ul>
    <li><strong>Iniciativa (initiative):</strong> los votantes proponen por petición una ley nueva o una enmienda a la constitución.</li>
    <li><strong>Referéndum (referendum):</strong> los votantes piden por petición que una ley que la Legislatura acaba de aprobar vaya a la boleta, para que el pueblo la apruebe o la rechace. Las leyes aprobadas con una cláusula de emergencia no se pueden someter a referéndum de esta manera.</li>
    <li><strong>Remisión (referral):</strong> la Legislatura misma envía una medida a los votantes. Cada enmienda a la constitución que propone la Legislatura va a los votantes.</li>
  </ul>

  <h2>Cuántas firmas</h2>
  <p>El número de firmas se basa en el total de votos emitidos para la gobernación (governor) en la última elección para ese cargo:</p>
  <ul>
    <li><strong>Iniciativa para cambiar una ley:</strong> 6 por ciento.</li>
    <li><strong>Iniciativa para enmendar la Constitución de Oregon:</strong> 8 por ciento.</li>
    <li><strong>Referéndum:</strong> 4 por ciento.</li>
  </ul>
  <p>La elección para la gobernación de noviembre de 2026 cambia estos números para el ciclo de 2028. La Secretaría de Estado publica las cifras exactas.</p>

  <h2>Los pasos para una iniciativa</h2>
  <ol>
    <li><strong>Presente una petición preliminar (prospective petition)</strong> ante la Secretaría de Estado, con el texto de la medida.</li>
    <li><strong>Obtenga un título para la boleta (ballot title).</strong> El Fiscal General (Attorney General) escribe el título corto y el resumen que verán los votantes. Cualquier persona puede comentar el borrador, y se puede apelar ante la Corte Suprema de Oregon (Oregon Supreme Court).</li>
    <li><strong>Junte firmas</strong> de votantes registrados de Oregon, siguiendo las reglas del estado para quienes recogen firmas (circulators).</li>
    <li><strong>Entréguelas</strong> a más tardar cuatro meses antes de la elección general de noviembre, es decir, a principios de julio. Las oficinas de elecciones de los condados las verifican.</li>
  </ol>

  <h2>Lo que reciben los votantes</h2>
  <p>Cada hogar recibe un folleto del votante (voters' pamphlet) con el texto de cada medida, una declaración explicativa escrita por un comité que incluye a personas a favor y en contra, un cálculo de su costo, y argumentos a favor y en contra presentados por cualquier persona que pague la tarifa o junte firmas.</p>
  <p>Oregon también tiene una <strong>Revisión Ciudadana de Iniciativas (Citizens' Initiative Review)</strong>. Cuando revisa una medida, un panel de votantes escogidos al azar pasa varios días escuchando a ambas partes y a especialistas, y luego escribe una declaración que va en el folleto del votante. No revisa todas las medidas.</p>

  <h2>Medidas locales</h2>
  <p>Los condados, las ciudades y los distritos tienen su propio proceso de iniciativa y referéndum. En un condado, una iniciativa requiere firmas equivalentes al 6 por ciento de los votos del condado para la gobernación, y un referéndum, al 4 por ciento. La oficina de elecciones de su condado le puede explicar las reglas.</p>
""",
    sources=[(SOS_IR, "Iniciativas, referendos y remisiones estatales, Secretaría de Estado de Oregon (en inglés)"),
             (LOCAL_LAW, "Iniciativas y referendos locales, Secretaría de Estado de Oregon (en inglés)"),
             ("https://www.oregonlegislature.gov/bills_laws/ors/ors250.html", "ORS capítulo 250, iniciativa y referéndum, y la Revisión Ciudadana de Iniciativas (en inglés)")],
)

G["constitution"] = dict(
    cat="Estado", title="La Constitución de Oregon",
    desc="La constitución de Oregon es más antigua que el estado, y sus votantes la cambian a menudo. Qué hace y cómo cambia.",
    lede="La constitución de Oregon es más antigua que el propio estado, y los votantes de Oregon la cambian más a menudo que los de la mayoría de los estados. Esto es lo que hace y cómo cambia.",
    body="""
  <h2>Qué es</h2>
  <p>Los votantes aprobaron la constitución de Oregon en 1857, y entró en vigor cuando Oregon se convirtió en estado el 14 de febrero de 1859. Establece la Legislatura, la gobernación y los demás cargos de todo el estado, y las cortes, y limita lo que pueden hacer el gobierno estatal y los gobiernos locales.</p>

  <h2>Partes que conviene conocer</h2>
  <ul>
    <li><strong>Artículo I, la Declaración de Derechos (Bill of Rights).</strong> La libertad de expresión, la libertad de culto, los derechos de las personas acusadas de delitos, y más. Las cortes de Oregon a veces interpretan estas protecciones de manera más amplia que las de la Constitución de EE. UU.</li>
    <li><strong>Artículo IV, la Legislatura.</strong> Desde 1902, también le reserva al pueblo el poder de proponer leyes y enmiendas por iniciativa y de llevar leyes a la boleta por referéndum.</li>
    <li><strong>Artículo XI, el gobierno local y los impuestos.</strong> Aquí están los límites al impuesto a la propiedad que los votantes agregaron en la década de 1990, incluida la regla de que las medidas sobre el impuesto a la propiedad en elecciones que no sean en mayo o noviembre necesitan que vote por lo menos la mitad de los votantes registrados.</li>
  </ul>

  <h2>Cómo cambia</h2>
  <ul>
    <li><strong>La Legislatura puede remitir una enmienda</strong> a la boleta. Los votantes tienen que aprobarla.</li>
    <li><strong>Los votantes pueden proponer una enmienda por iniciativa.</strong> Requiere firmas equivalentes al 8 por ciento de los votos emitidos para la gobernación en la última elección, y luego la mayoría de los votantes. Vea <a href="state-initiatives.html">cómo funcionan las iniciativas</a>.</li>
  </ul>
  <p>Como enmendarla es relativamente fácil, la constitución de Oregon se ha cambiado muchas veces, y algunas de las reglas más importantes sobre impuestos y elecciones vienen de iniciativas de los votantes.</p>

  <h2>Léala por su cuenta</h2>
  <p>La Legislatura publica el texto completo vigente, y el Oregon Blue Book tiene una breve historia.</p>
""",
    sources=[("https://www.oregonlegislature.gov/bills_laws/Pages/OrConst.aspx", "Constitución de Oregon, Legislatura de Oregon (en inglés)"),
             (BLUE, "Oregon Blue Book, Secretaría de Estado de Oregon (en inglés)"),
             (SOS_IR, "Iniciativas, referendos y remisiones estatales, Secretaría de Estado de Oregon (en inglés)")],
)

G["courts"] = dict(
    cat="Estado", title="Las cortes de Oregon y cómo participar",
    lede="Los jueces de Oregon se eligen, sus salas están abiertas al público, y servir en un jurado es una de las maneras más directas de participar.",
    body="""
  <h2>Cómo se organizan las cortes</h2>
  <ul>
    <li><strong>Las cortes de circuito (circuit courts)</strong> son donde empiezan los casos: delitos graves (felonies) y delitos menores (misdemeanors), demandas, divorcio y custodia, casos de menores de edad (juvenile), reclamos menores (small claims), casos entre propietarios e inquilinos, y más. Hay una corte de circuito en cada condado, organizadas en 27 distritos judiciales.</li>
    <li><strong>La Corte Tributaria de Oregon (Oregon Tax Court)</strong> ve los casos sobre las leyes tributarias del estado, incluidos los impuestos a la propiedad.</li>
    <li><strong>La Corte de Apelaciones (Court of Appeals)</strong> ve la mayoría de las apelaciones de las cortes de circuito y muchas decisiones de agencias estatales. Tiene 13 jueces.</li>
    <li><strong>La Corte Suprema de Oregon (Oregon Supreme Court)</strong> es la corte más alta del estado. Sus siete magistrados escogen a una persona de entre ellos para la presidencia de la corte (Chief Justice), y esa persona también dirige el sistema de cortes del estado.</li>
    <li><strong>Las cortes municipales de las ciudades y las cortes de justicia de los condados (justice courts)</strong> ven muchas multas de tránsito, infracciones y algunos delitos menores. Las administran los gobiernos locales, no el estado.</li>
  </ul>

  <h2>Los jueces se eligen</h2>
  <p>Todos los jueces estatales de Oregon, desde las cortes de circuito hasta la Corte Suprema, se eligen para periodos de seis años en elecciones no partidistas. Cuando un puesto queda vacante a mitad de un periodo, el gobernador o la gobernadora nombra a alguien para ocuparlo hasta la siguiente elección general, así que muchos jueces llegan al cargo por primera vez por nombramiento. Las elecciones judiciales están en sus boletas de mayo y de noviembre; lea el folleto del votante.</p>

  <h2>Maneras de participar</h2>
  <ul>
    <li><strong>Sirva en un jurado.</strong> Si recibe una citación (summons), responda. Muchas veces las cortes pueden cambiar la fecha de su servicio si esa fecha no le funciona.</li>
    <li><strong>Observe.</strong> La mayoría de las audiencias y los juicios están abiertos al público. Los argumentos ante la Corte Suprema de Oregon y la Corte de Apelaciones también se transmiten y se graban en internet.</li>
    <li><strong>Busque ayuda con su propio caso.</strong> Cada edificio de la corte tiene recursos para quienes no tienen representación legal, y el sitio web del Departamento Judicial de Oregon (Oregon Judicial Department) tiene formularios y guías. Si le acusan de un delito y no puede pagar representación legal, pídale a la corte que se la asigne.</li>
    <li><strong>Opine sobre el sistema.</strong> Los presupuestos de las cortes, el número de jueces y el financiamiento de la defensa pública los fija la Legislatura. Vea <a href="weigh-in-on-a-state-bill.html">cómo opinar sobre un proyecto de ley estatal</a>.</li>
  </ul>
""",
    sources=[(COURTS, "Departamento Judicial de Oregon (en inglés)"),
             ("https://www.courts.oregon.gov/about/Documents/StateCourtsOverview.pdf", "Panorama de las cortes estatales de Oregon, Departamento Judicial de Oregon (en inglés)"),
             ("https://sos.oregon.gov/blue-book/government/Pages/supreme.aspx", "Corte Suprema de Oregon, Oregon Blue Book (en inglés)")],
)

G["boards-and-commissions"] = dict(
    cat="Estado", title="Sirva en una junta o comisión",
    desc="Cientos de juntas públicas de Oregon están formadas por residentes. No hace falta ser especialista, y muchos puestos quedan vacíos.",
    lede="Cientos de juntas públicas en Oregon están formadas por residentes. No hace falta ser especialista para solicitar un puesto, y muchos puestos quedan vacíos porque nadie los solicita.",
    body="""
  <h2>Juntas y comisiones estatales</h2>
  <p>El gobernador o la gobernadora nombra a los miembros de más de 250 juntas y comisiones estatales, desde las juntas que otorgan licencias hasta las comisiones que supervisan agencias importantes. Muchos puestos están reservados para miembros del público, o para personas de una región o de un origen en particular.</p>
  <ul>
    <li><strong>Presente su solicitud en línea</strong> en la página de Juntas y Comisiones del Gobernador (Governor's Boards and Commissions). Usted crea una cuenta, busca la junta y presenta su solicitud. Incluya un currículum y una breve declaración de interés.</li>
    <li><strong>Algunos nombramientos necesitan la confirmación del Senado.</strong> El Comité de Reglas del Senado (Senate Committee on Rules) los revisa durante los Días Legislativos (Legislative Days) y la sesión, y el público puede enviar testimonio.</li>
    <li><strong>Esté pendiente de las vacantes.</strong> La Oficina del Gobernador (Office of the Governor) publica listas de los periodos que están por vencer.</li>
  </ul>

  <h2>Juntas de ciudades, condados y distritos</h2>
  <p>Las ciudades y los condados tienen sus propios comités asesores: comisiones de planificación, comités de presupuesto, juntas de parques, juntas de bibliotecas, comités de equidad y de seguridad pública, y más. Los distritos especiales y los distritos escolares también tienen comités de presupuesto con miembros residentes. Busque "boards and commissions" (juntas y comisiones) o "volunteer opportunities" (oportunidades de voluntariado) en el sitio web de su ciudad o de su condado.</p>

  <h2>Qué esperar</h2>
  <ul>
    <li>La mayoría de las juntas se reúnen una vez al mes o menos, y sus reuniones siguen la Ley de Reuniones Públicas de Oregon. Vea <a href="public-meetings-law.html">la Ley de Reuniones Públicas</a>.</li>
    <li>Es posible que los miembros tengan que presentar cada año una declaración de intereses económicos (statement of economic interest) ante la Comisión de Ética del Gobierno de Oregon y evitar conflictos de interés.</li>
    <li>Muchas juntas no pagan, pero algunas reembolsan los gastos o pagan viáticos (per diem).</li>
  </ul>
""",
    sources=[(BOARDS, "Juntas y comisiones, Oficina del Gobernador (en inglés)"),
             S_OGEC,
             ("https://www.oregonlegislature.gov/OLIS_help/Pages/ExecAppt.aspx", "Nombramientos del Ejecutivo en OLIS, Legislatura de Oregon (en inglés)")],
)

G["campaign-finance"] = dict(
    cat="Estado", title="Siga el dinero de las campañas en Oregon",
    desc="Cada campaña de Oregon informa su dinero a la Secretaría de Estado, y cualquiera puede consultarlo. En 2027 Oregon limita las contribuciones por primera vez.",
    lede="Cada candidatura y cada campaña de Oregon informa su dinero a la Secretaría de Estado, y cualquier persona puede consultarlo. A partir de 2027, Oregon también limita las contribuciones por primera vez.",
    body="""
  <h2>Búsquelo en ORESTAR</h2>
  <p>ORESTAR es el sistema de financiamiento de campañas de la Secretaría de Estado. Las candidaturas y los comités políticos presentan allí sus contribuciones y sus gastos, tanto en las contiendas estatales como en las locales, sin importar dónde se haya inscrito la candidatura.</p>
  <ul>
    <li>Busque por el nombre de la candidatura o del comité para ver quién dio dinero, cuánto y cuándo, y cómo se gastó.</li>
    <li>Busque por donante para ver a quiénes les ha dado dinero una persona o un negocio.</li>
    <li>Oregon usa informes continuos (continuous reporting), así que las transacciones aparecen durante toda la campaña, no solo en unas cuantas fechas límite.</li>
  </ul>

  <h2>Los límites a las contribuciones empiezan en 2027</h2>
  <p>Durante la mayor parte de su historia, Oregon no tuvo límites a las contribuciones de campaña. El proyecto de ley House Bill 4024 (2024) fija límites a las contribuciones a candidatos y comités, que se empiezan a hacer cumplir el <strong>1 de enero de 2027</strong>, y agrega nuevos requisitos de divulgación en años posteriores. El House Bill 4018 (2026) cambió partes del HB 4024. A partir de finales de 2028, la Secretaría de Estado ajusta los límites según el costo de vida cada dos años. El HB 4018 también cambió la fecha límite del panel web de financiamiento de campañas del estado (campaign finance dashboard) al 1 de enero de 2032. Los gobiernos locales pueden fijar límites más bajos para sus propias elecciones, y algunos, como Portland y el Condado de Multnomah, ya los tienen. El Manual de Financiamiento de Campañas (Campaign Finance Manual) de la Secretaría de Estado tiene los montos vigentes.</p>

  <h2>Otros lugares donde buscar</h2>
  <ul>
    <li><strong>Las contiendas federales</strong> (el Congreso y la Presidencia) informan a la Comisión Federal de Elecciones (Federal Election Commission) en fec.gov, no a ORESTAR.</li>
    <li><strong>El cabildeo (lobbying)</strong> ante la Legislatura se registra y se informa a la Comisión de Ética del Gobierno de Oregon.</li>
    <li><strong>Las finanzas de los funcionarios.</strong> Muchos funcionarios públicos presentan cada año declaraciones de intereses económicos ante la Comisión de Ética.</li>
  </ul>

  <h2>Si ve un problema</h2>
  <p>Puede presentar una queja sobre una posible violación de las reglas de financiamiento de campañas ante la División de Elecciones (Elections Division) de la Secretaría de Estado.</p>
""",
    sources=[(ORESTAR, "Búsqueda de financiamiento de campañas en ORESTAR, Secretaría de Estado de Oregon (en inglés)"),
             ("https://sos.oregon.gov/elections/campaign-finance/pages/campaign-finance-legislation.aspx", "Leyes de financiamiento de campañas, HB 4024, Secretaría de Estado de Oregon (en inglés)"),
             ("https://olis.oregonlegislature.gov/liz/2026R1/Measures/Overview/HB4018", "HB 4018 (2026), cambios a la ley de financiamiento de campañas, Legislatura de Oregon (en inglés)"),
             S_OGEC,
             S_FEC],
)

G["running-for-office"] = dict(
    cat="Estado", title="Cómo postularse a un cargo en Oregon",
    lede="Miles de cargos de Oregon están en la boleta cada dos años, y en muchos nadie se postula. Así se inscribe una candidatura.",
    body="""
  <h2>Qué cargo y cuándo</h2>
  <ul>
    <li><strong>Los cargos estatales, de condado y de ciudad</strong> y el Congreso: la elección primaria es en mayo de los años pares y la elección general es en noviembre. Los cargos partidistas tienen primarias de partido; los cargos no partidistas, como los de juez y la mayoría de los cargos de condado y de ciudad, se pueden decidir en mayo si una candidatura gana la mayoría.</li>
    <li><strong>Las juntas escolares y los distritos especiales</strong> (bomberos, agua, parques, puertos, colegios comunitarios y más): se eligen en mayo de los años impares. La próxima elección es el 18 de mayo de 2027.</li>
  </ul>

  <h2>Cómo inscribirse</h2>
  <ul>
    <li><strong>Revise los requisitos</strong> en los manuales para candidatos de la Secretaría de Estado: por lo general, tener registro de votante y vivir en el distrito, a veces durante cierto tiempo. Quien se postula para un cargo partidista debe haberse registrado con ese partido 180 días antes de la fecha límite de inscripción.</li>
    <li><strong>Inscríbase en la oficina correcta.</strong> Las candidaturas estatales y federales se inscriben ante la Secretaría de Estado, en línea por medio de ORESTAR. Las candidaturas de condado, de ciudad y de distrito se inscriben en la oficina de elecciones del condado o en la oficina del secretario municipal (city recorder).</li>
    <li><strong>Pague la cuota de inscripción o, en su lugar, junte firmas.</strong> Muchos cargos locales no tienen cuota.</li>
    <li><strong>Fíjese en la fecha límite.</strong> Para la primaria de mayo de 2026, la inscripción abrió en septiembre de 2025 y cerró en marzo de 2026. Desde 2026, quienes ocupan un cargo por elección y se postulan otra vez deben inscribirse una semana antes que los demás; quienes ocupan el cargo por nombramiento usan la fecha límite normal.</li>
  </ul>

  <h2>Dinero</h2>
  <ul>
    <li>La mayoría de las candidaturas deben crear un comité de candidatura (candidate committee) e informar en ORESTAR sus contribuciones y sus gastos. Vea <a href="campaign-finance.html">siga el dinero</a>.</li>
    <li>Los nuevos límites a las contribuciones empiezan el 1 de enero de 2027.</li>
  </ul>

  <h2>Cómo aparecer en el folleto del votante</h2>
  <p>Las candidaturas pueden presentar una declaración y una foto para el folleto del votante pagando una tarifa o juntando firmas, antes de una fecha límite posterior a la fecha límite de inscripción.</p>
""",
    sources=[(RUN, "Postularse a un cargo, Secretaría de Estado de Oregon (en inglés)"),
             ("https://sos.oregon.gov/elections/Documents/statecandidates.pdf", "Manual para candidatos estatales (State Candidate Manual), Secretaría de Estado de Oregon (en inglés)"),
             ("https://apps.oregon.gov/oregon-newsroom/OR/SOS/Posts/Post/candidate-filing-window-opens-today-new-deadlines", "Nuevas fechas límite de inscripción para quienes ya ocupan el cargo, Secretaría de Estado de Oregon (en inglés)")],
)

# ---------------------------------------------------------------- federal

G["federal-offices"] = dict(
    cat="Federal", title="Las elecciones federales y quién puede postularse",
    lede="Oregon envía a ocho personas al Congreso y participa en la elección presidencial. Esto es quién puede postularse a cada cargo y cada cuánto se elige.",
    body="""
  <h2>Los cargos</h2>
  <ul>
    <li><strong>Cámara de Representantes de EE. UU.</strong> Oregon tiene seis miembros en la Cámara, cada uno elegido por un distrito del Congreso para un periodo de dos años. Todos los escaños están en la boleta cada año par.</li>
    <li><strong>Senado de EE. UU.</strong> Oregon tiene dos miembros en el Senado, elegidos en todo el estado para periodos de seis años. Sus periodos están escalonados, así que los escaños se eligen en años diferentes.</li>
    <li><strong>Presidencia y Vicepresidencia.</strong> Se eligen cada cuatro años. Los votos electorales de Oregon van a la fórmula que gana el voto popular del estado.</li>
  </ul>

  <h2>Quién puede postularse (según la Constitución de EE. UU.)</h2>
  <ul>
    <li><strong>Cámara:</strong> tener por lo menos 25 años, tener la ciudadanía de EE. UU. desde hace por lo menos siete años y vivir en el estado. Los miembros no tienen que vivir en el distrito que representan.</li>
    <li><strong>Senado:</strong> tener por lo menos 30 años, tener la ciudadanía de EE. UU. desde hace por lo menos nueve años y vivir en el estado.</li>
    <li><strong>Presidencia:</strong> tener por lo menos 35 años, tener la ciudadanía por nacimiento (natural-born citizen) y haber vivido en EE. UU. por lo menos 14 años. Nadie puede ganar la elección presidencial más de dos veces.</li>
  </ul>

  <h2>Cómo organiza Oregon estas elecciones</h2>
  <ul>
    <li>Las candidaturas a la Cámara y al Senado se escogen en la primaria de mayo de Oregon. Las primarias de los partidos principales son cerradas: solo quienes tienen registro con el partido reciben su boleta. Quienes votan sin afiliación a un partido (nonaffiliated) igual pueden votar en las contiendas no partidistas y en las medidas.</li>
    <li>La primaria presidencial de Oregon se hace al mismo tiempo, en mayo de los años de elección presidencial.</li>
    <li>Las candidaturas al Congreso se inscriben ante la Secretaría de Estado e informan el dinero de su campaña a la Comisión Federal de Elecciones (Federal Election Commission).</li>
  </ul>

  <h2>Cómo seguir a sus miembros del Congreso</h2>
  <ul>
    <li>Encuéntrelos con <a href="../reps.html">Quién le representa</a>.</li>
    <li>Siga sus votos y sus proyectos de ley en Congress.gov (en inglés).</li>
    <li>Vea quién financia sus campañas en fec.gov (en inglés).</li>
  </ul>
""",
    sources=[("https://constitution.congress.gov/constitution/", "La Constitución de los Estados Unidos, Congress.gov (en inglés)"),
             S_CONGRESS,
             S_FEC,
             (VOTE, "Votación y elecciones, Secretaría de Estado de Oregon (en inglés)")],
)

G["federal-agencies"] = dict(
    cat="Federal", title="Cómo tratar con las agencias federales",
    desc="Las agencias federales administran más de la mitad de la tierra de Oregon y programas que mucha gente necesita. Cómo avanzar cuando una le afecta.",
    lede="Las agencias federales administran más de la mitad de la tierra de Oregon y programas de los que dependen millones de personas en Oregon. Cuando un trámite está detenido, va lento, o una agencia está por cambiar una regla que le afecta, hay maneras de avanzar.",
    body="""
  <h2>Cuando su trámite con una agencia está detenido</h2>
  <p>Pida ayuda a su miembro del Congreso. Cada oficina de la Cámara de Representantes y del Senado tiene personal que atiende casos (caseworkers) y ayuda a los residentes con las agencias federales, incluidos el Seguro Social, Medicare, los beneficios para veteranos, el IRS, los pasaportes y los casos de inmigración.</p>
  <ul>
    <li>Llame o llene el formulario en línea de la oficina. Encuentre a sus miembros con <a href="../reps.html">Quién le representa</a>.</li>
    <li>Prepárese para firmar una autorización de privacidad (privacy release), que permite que la agencia comparta su caso con la oficina.</li>
    <li>Lleve los números de caso y copias de las cartas.</li>
  </ul>

  <h2>Tierras públicas</h2>
  <p>El Servicio Forestal de EE. UU. (U.S. Forest Service) y la Oficina de Administración de Tierras (Bureau of Land Management, BLM) administran gran parte de los bosques y los pastizales de Oregon. Antes de tomar decisiones importantes, como los planes forestales, las ventas de madera, los permisos de pastoreo y la gestión de caminos y vehículos (travel management), por lo general reciben comentarios del público según la Ley Nacional de Política Ambiental (National Environmental Policy Act). Inscríbase en las listas de proyectos del bosque nacional o del distrito del BLM cercano a usted para enterarse.</p>

  <h2>Comente sobre una regla propuesta</h2>
  <ul>
    <li>Busque las reglas propuestas en el Registro Federal (Federal Register).</li>
    <li>Comente en Regulations.gov antes de la fecha límite.</li>
    <li>Dé detalles concretos. Las agencias tienen que considerar el contenido de los comentarios, no contarlos. Explique cómo le afectaría la regla y sugiera un cambio.</li>
  </ul>

  <h2>Pida registros</h2>
  <p>La Ley de Libertad de Información (Freedom of Information Act, FOIA) permite que cualquier persona pida registros a las agencias federales. FOIA.gov explica cómo hacerlo y tiene enlaces a la página de solicitudes de cada agencia.</p>

  <h2>Reporte un problema</h2>
  <p>La mayoría de las agencias tienen una oficina del Inspector General (Inspector General) que investiga el fraude, el desperdicio y el abuso, y recibe denuncias del público, y muchas tienen un defensor (ombudsman) que ayuda a resolver quejas.</p>
""",
    sources=[("https://www.regulations.gov/", "Regulations.gov (en inglés)"),
             ("https://www.federalregister.gov/", "Registro Federal (Federal Register) (en inglés)"),
             ("https://www.foia.gov/", "FOIA.gov (en inglés)"),
             ("https://www.fs.usda.gov/r06", "Región del Pacífico Noroeste, Servicio Forestal de EE. UU. (en inglés)")],
)

G["federal-budget"] = dict(
    cat="Federal", title="El presupuesto federal y dónde puede opinar",
    desc="El dinero federal paga gran parte del presupuesto estatal de Oregon, desde la cobertura de salud hasta las carreteras. Cómo se hace y dónde opinar.",
    lede="El dinero federal paga gran parte de lo que hace el presupuesto estatal de Oregon, desde la cobertura de salud hasta las carreteras. Así se hace el presupuesto federal y aquí es donde cabe la participación del público.",
    body="""
  <h2>Dos tipos de gasto</h2>
  <ul>
    <li><strong>El gasto obligatorio (mandatory spending)</strong> lo fijan leyes que ya existen y no necesita un voto cada año. Incluye el Seguro Social, Medicare y la mayor parte de Medicaid. Es la parte más grande.</li>
    <li><strong>El gasto discrecional (discretionary spending)</strong> lo decide el Congreso cada año por medio de proyectos de ley de asignaciones presupuestarias (appropriations bills). Cubre la defensa y la mayoría de las agencias, subvenciones y programas federales.</li>
  </ul>

  <h2>El ciclo anual</h2>
  <ul>
    <li>El año fiscal federal va del 1 de octubre al 30 de septiembre.</li>
    <li>A principios del año, la Presidencia envía al Congreso una solicitud de presupuesto. Es una propuesta, no una ley.</li>
    <li>En la primavera y el verano, los subcomités de asignaciones de la Cámara de Representantes y del Senado escriben los proyectos de ley de gasto anual, por lo general 12.</li>
    <li>Para el 1 de octubre, el Congreso debería aprobarlos. Cuando no lo hace, por lo general aprueba una resolución de continuidad (continuing resolution). Si no se aprueba ninguna de las dos cosas, partes del gobierno cierran.</li>
  </ul>

  <h2>Dónde puede opinar</h2>
  <ul>
    <li><strong>Comuníquese con sus miembros del Congreso</strong> sobre los programas que le importan, sobre todo en la primavera, mientras se escriben los proyectos de ley de asignaciones.</li>
    <li><strong>Proyectos comunitarios.</strong> Los miembros del Congreso pueden pedir fondos para proyectos específicos en su distrito o estado. Los gobiernos locales, las organizaciones sin fines de lucro y las tribus se los piden a sus miembros, por lo general a finales del invierno o a principios de la primavera.</li>
    <li><strong>El presupuesto estatal también importa.</strong> Los fondos federales son casi una tercera parte del presupuesto estatal de Oregon. Vea <a href="state-budgets.html">los presupuestos de Oregon</a>.</li>
  </ul>

  <h2>Cómo seguir el dinero</h2>
  <p>La Oficina de Presupuesto del Congreso (Congressional Budget Office) publica resúmenes del presupuesto en lenguaje sencillo, y USAspending.gov muestra adónde va el dinero federal, hasta el nivel del condado.</p>
""",
    sources=[("https://www.cbo.gov/topics/budget", "El presupuesto federal, Oficina de Presupuesto del Congreso (en inglés)"),
             ("https://www.usaspending.gov/", "USAspending.gov (en inglés)"),
             S_CONGRESS,
             (LAB, "Resumen del presupuesto adoptado por la Legislatura para 2025-27 (Legislatively Adopted Budget), Oficina Fiscal Legislativa (en inglés)")],
)

# ---------------------------------------------------------------- habilidades

G["two-minute-pitch"] = dict(
    cat="Habilidades", title="Prepare un mensaje de dos minutos para su causa",
    short="Prepare un mensaje de dos minutos",
    desc="Un comentario público, una charla en la Legislatura, una reunión con el condado: casi todas las oportunidades de defender su causa duran unos dos minutos.",
    lede="Un comentario público, una conversación de pasillo con alguien de la Legislatura, una reunión con alguien de la comisión del condado: casi todas las oportunidades de defender su causa duran unos dos minutos. Así se aprovechan.",
    body="""
  <h2>La forma de un buen mensaje</h2>
  <ol>
    <li><strong>Quién es usted (10 segundos).</strong> Su nombre, dónde vive y por qué le importa el tema: "Tengo hijos y vivo en Gresham", "Tengo un pequeño negocio en Bend".</li>
    <li><strong>El problema (30 segundos).</strong> Una frase clara sobre lo que está mal, y luego un ejemplo breve y concreto. Una historia real vale más que una estadística, y una historia con un solo número vale más que las dos.</li>
    <li><strong>La solución (30 segundos).</strong> Lo que quiere que se haga, lo más concreto posible: un número de proyecto de ley, una línea del presupuesto, un punto de la agenda, un cambio a una política.</li>
    <li><strong>Por qué vale la pena (30 segundos).</strong> A quién beneficia, cuánto cuesta o cuánto ahorra, y quién más lo apoya.</li>
    <li><strong>La petición (10 segundos).</strong> Diga exactamente qué quiere que haga esa persona: votar a favor, copatrocinar el proyecto, reunirse con usted, ponerlo en una agenda.</li>
  </ol>

  <h2>Cómo lograr que convenza</h2>
  <ul>
    <li><strong>Conozca a su público.</strong> ¿Qué le importa a esa persona? ¿Qué ha dicho o cómo ha votado antes? Relacione su tema con eso.</li>
    <li><strong>Una petición, no cinco.</strong> Escoja lo que más importa en este momento.</li>
    <li><strong>Practique en voz alta y mida el tiempo.</strong> Dos minutos son unas 250 palabras habladas. Quienes presiden los comités muchas veces limitan los testimonios a dos o tres minutos y le van a cortar la palabra.</li>
    <li><strong>Deje algo por escrito.</strong> Un resumen de una página con sus datos de contacto, o testimonio por escrito en el registro.</li>
    <li><strong>Haga seguimiento.</strong> Mande un agradecimiento dentro de un día y repita su petición.</li>
  </ul>

  <h2>Cómo contar su propia historia</h2>
  <p>Si habla de su experiencia personal, comparta solo lo que no le moleste dejar en el registro público. Las reuniones por lo general se graban y se publican en internet, las audiencias de la Legislatura se transmiten en vivo, y el testimonio por escrito ante la Legislatura se publica donde los buscadores lo pueden encontrar.</p>
""",
    sources=[S_TESTIFY],
)

G["read-a-bill-or-agenda"] = dict(
    cat="Habilidades", title="Cómo leer un proyecto de ley o la agenda de una reunión",
    short="Cómo leer un proyecto de ley o una agenda",
    lede="Los números de los proyectos de ley, la negrita y los corchetes, las enmiendas, y las partes de una agenda que le dicen cuándo ir.",
    body="""
  <h2>Los números de los proyectos de ley de Oregon</h2>
  <ul>
    <li><strong>HB y SB:</strong> proyectos de ley de la Cámara de Representantes (House Bill) y del Senado (Senate Bill), que se convierten en ley si se aprueban y se firman.</li>
    <li><strong>HJR y SJR:</strong> resoluciones conjuntas (joint resolutions), que se usan para enviar enmiendas a la constitución a los votantes.</li>
    <li><strong>HJM y SJM:</strong> memoriales conjuntos (joint memorials), mensajes al Congreso o al gobierno federal.</li>
    <li><strong>HCR y SCR:</strong> resoluciones concurrentes (concurrent resolutions), muchas veces para rendir homenaje a alguien o para fijar reglas de la Legislatura.</li>
    <li><strong>LC:</strong> un concepto legislativo (legislative concept), el borrador de un proyecto de ley antes de que se presente. Los comités que se reúnen entre sesiones (interim committees) muchas veces hablan de los LC meses antes de la sesión.</li>
  </ul>

  <h2>Cómo leer el texto</h2>
  <ul>
    <li><strong>La negrita es lo nuevo.</strong> Cuando un proyecto de ley cambia una ley que ya existe, las palabras en <strong>negrita</strong> son las que se agregan.</li>
    <li><strong>[Las palabras en cursiva entre corchetes] se quitan.</strong></li>
    <li><strong>Empiece con el resumen</strong> de arriba. Es una descripción sencilla que escribe la Oficina de Asesoría Legislativa (Legislative Counsel), y se actualiza a medida que cambia el proyecto de ley.</li>
    <li><strong>Revise la versión.</strong> "A-Engrossed" quiere decir que el proyecto de ley se enmendó una vez en comité, "B-Engrossed" dos veces, y así sucesivamente. "Enrolled" es la versión final que aprobaron las dos cámaras.</li>
    <li><strong>Lea el análisis de la medida.</strong> En OLIS, cada proyecto de ley tiene un resumen de la medida que prepara el personal (staff measure summary), y declaraciones de impacto fiscal y de ingresos (fiscal and revenue impact statements) que calculan cuánto cuesta.</li>
    <li><strong>Las enmiendas</strong> están numeradas, como -1 y -2. Un comité puede adoptar una, varias o ninguna.</li>
  </ul>

  <h2>Cómo leer una agenda local</h2>
  <ul>
    <li><strong>Agenda de consentimiento (consent agenda):</strong> asuntos de rutina que se aprueban juntos en una sola votación, sin discusión a menos que un miembro saque alguno. Préstele atención; a veces aquí caen cosas importantes.</li>
    <li><strong>Audiencia pública (public hearing):</strong> el asunto en el que el público puede testificar. Muchas audiencias son obligatorias por ley, como las de los presupuestos y las decisiones de uso de suelo.</li>
    <li><strong>Punto de acción (action item):</strong> el órgano espera votar.</li>
    <li><strong>Sesión de trabajo o de estudio (work session o study session):</strong> una discusión con el personal, por lo general sin votaciones ni testimonio del público. Muestra hacia dónde va un tema.</li>
    <li><strong>Sesión a puerta cerrada (executive session):</strong> cerrada al público por una razón que permite la ley. Ahí no se pueden tomar decisiones finales.</li>
    <li><strong>El paquete de documentos (packet):</strong> los informes del personal y los documentos que respaldan cada asunto, que por lo general se publican con la agenda. Muchas veces lo que se aprueba es la recomendación del informe del personal.</li>
  </ul>
""",
    sources=[S_OLIS, S_PML],
)

G["media-literacy"] = dict(
    cat="Habilidades", title="Alfabetización mediática: cómo distinguir la buena información de la mala",
    short="Alfabetización mediática",
    desc="Antes de compartir algo o ir a una reunión, vale la pena saber si es cierto. Estos hábitos toman un minuto y detectan la mayoría de los problemas.",
    lede="Antes de compartir algo, discutirlo o ir a una reunión, vale la pena saber si lo que leyó es cierto. Estos hábitos toman un minuto y detectan la mayoría de los problemas.",
    body="""
  <h2>Antes de creerlo</h2>
  <ul>
    <li><strong>Revise la fuente.</strong> ¿Quién lo publicó? ¿Tiene buena trayectoria y corrige sus errores? Un sitio desconocido que parece un medio de noticias puede no serlo.</li>
    <li><strong>Lea más allá del titular.</strong> Los titulares se escriben para atraer clics y muchas veces exageran lo que dice la nota.</li>
    <li><strong>Busque el original.</strong> Si una publicación cita un estudio, una ley o una frase, busque el original. Los proyectos de ley, las agendas, los presupuestos y los expedientes de las cortes por lo general son públicos.</li>
    <li><strong>Revise la fecha.</strong> Las noticias viejas se vuelven a compartir como si fueran nuevas.</li>
    <li><strong>Vea quién más lo está reportando.</strong> Si una afirmación grande aparece en un solo lugar, espere.</li>
  </ul>

  <h2>Tenga cuidado con esto</h2>
  <ul>
    <li><strong>Las emociones fuertes.</strong> El contenido hecho para enojarle o asustarle es el que más rápido se difunde. Esa es una señal para ir más despacio.</li>
    <li><strong>Imágenes y videos editados o falsos,</strong> incluidos los hechos con inteligencia artificial. Fíjese en detalles raros y busque la imagen para ver dónde apareció primero.</li>
    <li><strong>Falta de contexto.</strong> Un video o un número real puede engañar cuando está recortado.</li>
    <li><strong>Resúmenes hechos por grupos de defensa.</strong> Grupos de todos los lados resumen los proyectos de ley y las medidas en la boleta. Lea el texto de la medida y el folleto del votante antes de confiar en la descripción que haga cualquiera.</li>
  </ul>

  <h2>Las noticias locales importan</h2>
  <p>Los reporteros locales cubren los concejos municipales, las juntas escolares y las decisiones del condado que los medios nacionales nunca van a cubrir. Muchas comunidades de Oregon han perdido su periódico local o lo han visto reducirse. Apoyar las noticias locales que todavía tiene, y leerlas, es una de las maneras más fáciles de estar al tanto de las decisiones que se toman cerca de usted.</p>

  <h2>Vaya a la fuente cuando se trata del gobierno</h2>
  <p>Para las decisiones locales y estatales, las fuentes originales casi siempre están en internet: las agendas y grabaciones de las reuniones, las páginas de los proyectos de ley de la Legislatura y su video en vivo en OLIS, y los informes de las agencias. El <a href="../">calendario</a> tiene un enlace a la página oficial de cada reunión. Para las elecciones, la oficina de elecciones de su condado y la Secretaría de Estado son la palabra oficial sobre fechas, buzones oficiales (drop boxes) y resultados.</p>
""",
    sources=[("https://www.newslit.org/", "News Literacy Project (en inglés)"),
             (VOTE, "Votación y elecciones, Secretaría de Estado de Oregon (en inglés)"),
             S_OLIS],
)

# ---------------------------------------------------------------- resolver problemas y vida diaria

G["problem-to-policy"] = dict(
    cat="Resolver problemas", title="Cómo convertir un problema personal en una propuesta de política pública",
    short="De un problema personal a una propuesta",
    lede="Muchas leyes empezaron con la mala experiencia de una sola persona. Así puede saber si su problema tiene una solución del gobierno, y cómo pedirla.",
    body="""
  <h2>¿Es un problema personal o del gobierno?</h2>
  <p>Hágase tres preguntas:</p>
  <ul>
    <li><strong>¿Le está pasando también a otras personas?</strong> Si sus vecinos, sus compañeros de trabajo o gente en internet describen lo mismo, puede ser un patrón, no mala suerte.</li>
    <li><strong>¿Lo causa una regla, o una regla no lo evita?</strong> Una tarifa, un plazo, un servicio que falta, una ley que no corresponde a cómo vive la gente.</li>
    <li><strong>¿Hay una entidad de gobierno responsable de esa regla?</strong> Si es así, tiene a quién pedirle.</li>
  </ul>

  <h2>Encuentre el nivel correcto</h2>
  <ul>
    <li><strong>Empiece con la agencia que administra el programa.</strong> Muchos problemas tienen que ver con cómo se aplica una regla, no con la regla misma, y la agencia los puede resolver.</li>
    <li><strong>Si el problema es la regla misma,</strong> averigüe quién la escribió: un concejo municipal, una junta de condado, la junta de un distrito, Metro, la Legislatura, los reglamentos de una agencia estatal o el Congreso. Vea <a href="contact-your-representatives.html">cómo comunicarse con quienes le representan</a>.</li>
    <li><strong>Los reglamentos de las agencias estatales tienen sus propios periodos de comentarios.</strong> Los reglamentos propuestos se publican cada mes en el Oregon Bulletin de la Secretaría de Estado, con una fecha límite para los comentarios del público y muchas veces una audiencia.</li>
  </ul>

  <h2>Dele forma a la petición</h2>
  <ol>
    <li><strong>Describa el problema en una frase.</strong></li>
    <li><strong>Muestre que no le pasa solo a usted.</strong> Reúna algunas historias más, y cualquier dato que pueda encontrar.</li>
    <li><strong>Proponga un cambio concreto.</strong> "Que se pueda renovar en línea", "extender el plazo a 30 días", "agregar una exención para quienes no pueden pagar". No necesita un lenguaje legal perfecto.</li>
    <li><strong>Busque aliados.</strong> Organizaciones sin fines de lucro, sindicatos, grupos empresariales, comunidades de fe o asociaciones de vecinos pueden estar trabajando ya en el tema.</li>
    <li><strong>Busque a alguien que defienda la idea.</strong> Una sola persona electa que lleve la idea adelante vale más que diez que estén de acuerdo de pasada. En la Legislatura, un proyecto de ley necesita quien lo patrocine y que quien preside un comité acepte darle una audiencia.</li>
  </ol>

  <h2>Tenga en cuenta el calendario</h2>
  <p>Los miembros de la Legislatura le piden a la Oficina de Asesoría Legislativa (Legislative Counsel) que redacte sus proyectos de ley en los meses antes de la sesión, y muchos los presentan temprano. El momento de llevarle una idea a un miembro de la Legislatura es de la primavera al otoño del año anterior a una sesión, cuando está en su distrito y haciendo planes. Una vez que empieza la sesión, los plazos corren rápido, sobre todo en las sesiones cortas de 35 días de los años pares.</p>

  <h2>Prepárese para un camino largo</h2>
  <p>La mayoría de los cambios toman más de un intento. Muchas veces los proyectos de ley tardan varias sesiones en aprobarse, y los cambios locales pueden esperar al siguiente presupuesto. Lleve un registro de cada conversación, mantenga informados a sus aliados, y vuelva.</p>
  <p>Cuando llegue el momento de presentar su caso en persona, use <a href="two-minute-pitch.html">cómo preparar un mensaje de dos minutos</a>.</p>
""",
    sources=[("https://sos.oregon.gov/archives/administrative-rules/Pages/publications-reports.aspx", "Oregon Bulletin, reglamentos propuestos de las agencias estatales, Secretaría de Estado de Oregon (en inglés)"),
             S_TESTIFY],
)

G["volunteer-and-public-service"] = dict(
    cat="Vida diaria", title="Voluntariado y trabajos en el servicio público",
    lede="Algunas de las maneras más directas de participar no tienen nada que ver con votar. Así puede encontrar puestos de voluntariado y empleos públicos en Oregon.",
    body="""
  <h2>Voluntariado</h2>
  <ul>
    <li><strong>OregonServes</strong>, la comisión de servicio del estado, apoya los programas de AmeriCorps en todo Oregon y promueve el voluntariado y la participación cívica.</li>
    <li><strong>Los gobiernos locales</strong> tienen voluntariado en parques, bibliotecas, centros para personas mayores y programas de preparación para emergencias, incluidos los Equipos Comunitarios de Respuesta a Emergencias (Community Emergency Response Teams). Revise el sitio web de su ciudad o de su condado.</li>
    <li><strong>Elecciones.</strong> Las oficinas de elecciones de los condados contratan personal temporal y reciben con gusto a quienes quieran observar en cada elección.</li>
    <li><strong>Las juntas y los comités</strong> también son servicio voluntario. Vea <a href="boards-and-commissions.html">sirva en una junta o comisión</a>.</li>
  </ul>

  <h2>Done con cuidado</h2>
  <ul>
    <li>Investigue una organización benéfica antes de donar. La Sección de Actividades Benéficas (Charitable Activities Section) del Departamento de Justicia de Oregon mantiene un registro de organizaciones benéficas en el que se puede buscar, con sus informes financieros.</li>
    <li>Los grupos comunitarios pequeños muchas veces hacen más con menos.</li>
  </ul>

  <h2>Trabajos en el servicio público</h2>
  <ul>
    <li><strong>Los empleos estatales</strong> se publican en el sitio de empleos del Estado de Oregon.</li>
    <li><strong>Los empleos federales</strong> se publican en USAJOBS.</li>
    <li><strong>Los empleos de ciudades, condados, distritos escolares y distritos especiales</strong> se publican en el sitio web de cada gobierno.</li>
    <li><strong>Las pasantías (internships)</strong> las ofrecen la Legislatura, las agencias estatales y muchos gobiernos locales.</li>
  </ul>
  <p>Los empleos públicos van desde la ingeniería y la enfermería hasta la planificación, la mecánica, el análisis y el trabajo de oficina, y muchos califican para el programa federal de Condonación de Préstamos por Servicio Público (Public Service Loan Forgiveness).</p>
""",
    sources=[("https://www.oregon.gov/oregonserves/Pages/default.aspx", "OregonServes (en inglés)"),
             ("https://www.oregon.gov/jobs/Pages/index.aspx", "Empleos del Estado de Oregon (en inglés)"),
             ("https://www.usajobs.gov/", "USAJOBS (en inglés)"),
             ("https://www.doj.state.or.us/charitable-activities/", "Actividades benéficas, Departamento de Justicia de Oregon (en inglés)")],
)
