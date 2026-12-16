"""Texto propio de cada página de comunidad autónoma (r-*.html).
Lo usa _fuente/regiones.py. Cada comunidad: slug, nombre, nombre corto para frases ("en Galicia"),
intro, porque (por qué el agua es así: geología y abastecimiento), zonas (consejo por tipo de zona),
preguntas propias (FAQ) y la lista de municipios (slugs de datos_municipios / datos_ciudades)."""

REGIONES = [
dict(slug="andalucia", nombre="Andalucía", en="en Andalucía",
 intro="Andalucía tiene casi de todo: agua muy blanda en las ciudades que beben de Sierra Morena, agua de dureza media en el valle del Guadalquivir y agua dura donde mandan los acuíferos calizos o la mezcla con agua desalada en la costa oriental.",
 porque="""<p>La clave en Andalucía es de qué sierra viene el agua. <strong>Sierra Morena</strong>, al norte, está hecha sobre todo de pizarras, granitos y cuarcitas, rocas que casi no se disuelven: los embalses que la recogen dan agua muy blanda. Es el caso de Córdoba y, en buena parte, de Sevilla, que bebe de embalses de la Sierra Norte y de la sierra de Huelva.</p>
<p>Las <strong>cordilleras Béticas</strong>, al sur y al este, tienen mucha más caliza y dolomía. El agua que pasa por ellas, o la que sale de sus acuíferos, se carga de calcio y magnesio. Por eso los pozos y manantiales de muchas zonas de Jaén, Granada o Almería dan aguas más duras que las de los embalses de montaña.</p>
<p>En la costa, sobre todo en Almería y en parte de Málaga, entra además <strong>agua desalada</strong>, que llega casi sin minerales y rebaja la dureza de la mezcla. Málaga, por ejemplo, trata parte de su agua con ósmosis inversa en la potabilizadora de El Atabal.</p>""",
 zonas=[("Ciudades de embalse de sierra (Córdoba, Sevilla, Cádiz…)","Agua blanda o casi blanda. Nivel bajo en el lavavajillas y nada de descalcificador."),
        ("Zonas con pozos en terreno calizo","El agua puede pasar de 30 ºf. Mira la red de tu barrio: en el mismo municipio hay diferencias enormes (en Córdoba, de 6 ºf en la ciudad a 42 ºf en Trassierra)."),
        ("Costa con agua desalada","La dureza cambia según la mezcla de cada mes. Ajusta el lavavajillas al valor alto de tu red.")],
 preguntas=[("¿Dónde está el agua más blanda de Andalucía?","Entre las ciudades que analizamos, en Córdoba (unos 6 ºf), seguida de Granada y Málaga (8–12 ºf). Son ciudades que beben de embalses de sierra con poca caliza."),
            ("¿Por qué en un mismo municipio andaluz hay redes tan distintas?","Porque muchas pedanías y urbanizaciones tienen pozos propios en terreno calizo, mientras que la ciudad bebe de embalses. Por eso mostramos todas las redes y no un único número.")]),

dict(slug="aragon", nombre="Aragón", en="en Aragón",
 intro="En Aragón el agua del grifo es, en general, de dureza media: ni tan blanda como en Galicia ni tan cargada de cal como en el Mediterráneo. La gran diferencia la marca si la ciudad bebe agua de los ríos del Pirineo o de acuíferos del Sistema Ibérico.",
 porque="""<p>El <strong>Pirineo</strong> aporta agua de deshielo con pocos minerales. Zaragoza, que durante décadas bebió casi solo del Ebro por el Canal Imperial, recibe desde hace años agua del Pirineo a través del sistema de Yesa y el Canal de Bardenas, y por eso su agua es hoy más suave que antes.</p>
<p>Más al sur, en el <strong>Sistema Ibérico</strong>, dominan las calizas y los yesos. El agua que nace o se capta allí suele tener más calcio y, a veces, más sulfatos. En el valle medio del Ebro, los terrenos yesíferos también endurecen las aguas subterráneas.</p>""",
 zonas=[("Ciudades con agua pirenaica","Dureza media-baja. Lavavajillas en un nivel medio-bajo; descalcificador innecesario."),
        ("Pueblos con pozos en caliza o yeso","Puede haber bastante más cal; consulta la red de tu municipio en el SINAC.")],
 preguntas=[("¿El agua de Zaragoza es dura?","No especialmente: entre 15 y 21 ºf según la red, medianamente dura. Tienes el detalle en su página."),
            ("¿Por qué el agua de Zaragoza ha mejorado?","Porque mezcla agua del Pirineo, más blanda, con la del Ebro. La proporción depende del sistema de abastecimiento de cada momento."),
            ("¿Dónde tiene más cal el agua en Aragón?","Entre los municipios analizados, en Calatayud (28,9 ºf) y Teruel (28 ºf), en el Sistema Ibérico. Monzón (14 ºf) y Ejea (15,7 ºf), con agua de canales pirenaicos, tienen bastante menos.")]),

dict(slug="asturias", nombre="Asturias", en="en Asturias",
 intro="Asturias tiene agua de blanda a medianamente dura. Casi toda el área central bebe del mismo sistema de embalses, gestionado por el Consorcio de Aguas de Asturias, y las diferencias vienen de los pozos y manantiales locales.",
 porque="""<p>Oviedo, Gijón y Avilés se abastecen en gran parte del <strong>Consorcio de Aguas de Asturias (CADASA)</strong>, que lleva agua de los embalses de Tanes y Rioseco, en el río Nalón, y de otras captaciones de montaña. Es agua de lluvia que recorre terrenos con pizarras, areniscas y algo de caliza, y llega con poca cal.</p>
<p>La <strong>caliza de montaña</strong> es muy abundante en la región (Picos de Europa, sierra del Aramo), y los manantiales que nacen en ella dan aguas más duras. Por eso, dentro de un mismo concejo, los barrios que reciben agua de manantial pueden tener más dureza que los abastecidos desde el embalse.</p>""",
 zonas=[("Área central (agua del Consorcio)","Blanda o casi blanda. Nivel bajo en el lavavajillas."),
        ("Barrios y parroquias con manantial propio","Puede subir a 20 ºf o más. Mira la red concreta.")],
 preguntas=[("¿El agua de Asturias tiene cal?","Poca en general. Avilés, Siero y Langreo rondan los 10 ºf, Mieres 12,6 ºf y Gijón 8–12 ºf. Oviedo, con 18–23 ºf en parte de la ciudad, es la que más tiene."),
            ("¿Necesito descalcificador en Asturias?","Normalmente no. Solo podría compensar en redes concretas que pasen de 30 ºf.")]),

dict(slug="illes-balears", nombre="Illes Balears", en="en las Illes Balears",
 intro="Las Baleares tienen agua dura en casi todas partes: las islas son mayoritariamente calizas y el agua de pozo se carga de calcio y magnesio. Solo el agua desalada, cada vez más presente, rebaja la dureza.",
 porque="""<p>Mallorca, Menorca e Ibiza tienen muy pocos ríos y dependen sobre todo de <strong>acuíferos</strong> en roca caliza. El agua de lluvia se filtra por esa roca durante años y sale con mucho calcio y magnesio: por eso el agua de pozo de las islas suele estar por encima de 30 ºf.</p>
<p>Para cubrir la demanda, las islas usan cada vez más <strong>agua de mar desalada</strong>, que sale prácticamente sin minerales. En Palma, EMAYA mezcla embalses de la Serra de Tramuntana, pozos, manantiales y desalada; en Ibiza la desalación es la base del suministro. El resultado depende de la proporción de cada origen.</p>""",
 zonas=[("Redes con mucha agua desalada","Dureza media; el lavavajillas, en un nivel intermedio."),
        ("Redes que dependen de pozos","Agua dura o muy dura: un descalcificador suele compensar, sobre todo con termo eléctrico.")],
 preguntas=[("¿Por qué el agua de Baleares sabe tan mineral?","Por la caliza de los acuíferos y, en algunas zonas, por la salinidad de pozos cercanos a la costa. No es un problema sanitario."),
            ("¿Se puede beber el agua del grifo en Baleares?","Sí, si la red está calificada como apta en el SINAC. Mucha gente prefiere filtrarla por el sabor."),
            ("¿Por qué el agua de Ibiza es más blanda que la de Menorca?","Porque la red de Eivissa recibe sobre todo agua desalada (4,8 ºf en la red principal), mientras que Maó bebe de pozos en roca caliza (32–34 ºf).")]),

dict(slug="canarias", nombre="Canarias", en="en Canarias",
 intro="Canarias es un caso aparte: islas volcánicas, casi sin ríos, donde gran parte del agua del grifo es agua de mar desalada. Por eso, en las ciudades grandes, el agua suele ser blanda.",
 porque="""<p>En <strong>Gran Canaria, Lanzarote y Fuerteventura</strong> la desalación es la principal fuente de agua de consumo. El agua desalada por ósmosis inversa sale casi sin minerales; se remineraliza un poco para proteger las tuberías, pero sigue siendo muy blanda.</p>
<p>En <strong>Tenerife y La Palma</strong> pesa mucho el agua subterránea de galerías y pozos, que atraviesa rocas volcánicas. Esa agua no suele llevar mucha cal, pero sí puede llevar bicarbonato, sodio y, en algunas zonas, flúor. La mezcla con agua desalada varía mucho de un barrio a otro.</p>""",
 zonas=[("Redes de agua desalada","Muy blanda: nivel mínimo en el lavavajillas y usa poco detergente."),
        ("Redes de galería o pozo","Dureza variable; revisa el análisis de tu red.")],
 preguntas=[("¿El agua de Canarias tiene cal?","Poca en las redes de agua desalada: Las Palmas de Gran Canaria (5,3 ºf) o Telde (5–9 ºf). En La Laguna, que bebe de galerías y pozos, sube a 17–26 ºf, sobre todo por el magnesio de las rocas volcánicas."),
            ("¿Por qué en Canarias se bebe tanta agua embotellada?","Sobre todo por costumbre y sabor. El agua de red apta cumple la normativa; si notas sabor, una jarra con filtro de carbón ayuda.")]),

dict(slug="cantabria", nombre="Cantabria", en="en Cantabria",
 intro="En Cantabria el agua del grifo es de blanda a medianamente dura. La lluvia abundante y los ríos cortos dan aguas poco mineralizadas, aunque la caliza de la región se nota en algunas captaciones.",
 porque="""<p>Santander y buena parte de la costa beben de ríos como el <strong>Pas</strong> y el Pisueña y de captaciones de montaña, reforzadas en verano por el sistema de abastecimiento regional. Son aguas de lluvia con un recorrido corto, que no tienen tiempo de cargarse de minerales.</p>
<p>Al mismo tiempo, gran parte de Cantabria es <strong>caliza</strong> (de ahí sus cuevas). Los manantiales kársticos dan aguas con más calcio, y por eso la dureza puede subir en los municipios que dependen de ellos.</p>""",
 zonas=[("Santander y la costa","Dureza media. Lavavajillas en un nivel medio."),
        ("Municipios con manantiales kársticos","Algo más de cal; consulta tu red.")],
 preguntas=[("¿El agua de Santander es dura?","Medianamente dura: unos 20 ºf en toda la ciudad."),
            ("¿Necesito descalcificador en Cantabria?","En general no: Laredo (11,8 ºf), Torrelavega (14,1 ºf) o Santander (20,4 ºf) tienen poca o media cal. En la zona oriental de Castro-Urdiales (26 ºf) podría ser una opción.")]),

dict(slug="castilla-y-leon", nombre="Castilla y León", en="en Castilla y León",
 intro="Castilla y León tiene algunas de las aguas más blandas de España. Muchas capitales beben de ríos y embalses que nacen en sierras de granito, pizarra o cuarcita, rocas que casi no aportan cal.",
 porque="""<p>La comunidad está rodeada de montañas silíceas: la <strong>Cordillera Cantábrica</strong> al norte, el <strong>Sistema Central</strong> (Gredos y Guadarrama) al sur y la <strong>Sierra de la Demanda</strong> al este. El agua que nace en ellas llega a los embalses con muy poco calcio y magnesio. Es lo que pasa en Burgos, con agua de la Demanda, o en Segovia y Ávila, que beben de la vertiente norte del Sistema Central.</p>
<p>En el centro de la meseta, en cambio, hay arcillas, margas y calizas de páramo. Los pueblos que dependen de pozos en esos terrenos pueden tener agua bastante más dura que la capital de su provincia.</p>""",
 zonas=[("Capitales con agua de embalse de sierra","Blanda o muy blanda: nivel mínimo en el lavavajillas y nada de descalcificador."),
        ("Pueblos con pozos en la meseta","Puede haber más cal y, a veces, nitratos; revisa la red de tu municipio.")],
 preguntas=[("¿Dónde está el agua más blanda de Castilla y León?","Entre las ciudades analizadas, en las que beben de sierras de granito o cuarcita. Burgos, por ejemplo, ronda los 4–5 ºf."),
            ("¿Por qué hace tanta espuma el jabón en Castilla y León?","Porque el agua muy blanda disuelve mejor el jabón. Usa menos detergente del que indica el envase.")]),

dict(slug="castilla-la-mancha", nombre="Castilla-La Mancha", en="en Castilla-La Mancha",
 intro="Castilla-La Mancha mezcla extremos: ciudades con agua de embalse muy blanda y otras, sobre todo en La Mancha, que dependen de acuíferos calizos con agua dura.",
 porque="""<p>En el norte y el oeste de la región, muchas ciudades se abastecen de <strong>embalses</strong> alimentados por ríos de sierras silíceas o de mancomunidades que traen agua de lejos. Esa agua suele ser blanda o de dureza media.</p>
<p>En la llanura manchega, en cambio, bajo el suelo hay grandes <strong>acuíferos en calizas</strong>, como el de la Mancha Oriental que abastece a Albacete. El agua de esos acuíferos se carga de calcio y magnesio y supera con facilidad los 25–30 ºf, y en algunas pedanías con pozo propio llega a más de 45 ºf.</p>""",
 zonas=[("Ciudades con agua de embalse","Agua blanda o media. Nivel bajo o medio en el lavavajillas."),
        ("La Mancha con agua de pozo","Agua dura: un descalcificador suele compensar, sobre todo con termo eléctrico.")],
 preguntas=[("¿El agua de Albacete es dura?","Sí, medianamente dura tirando a dura: unos 28 ºf en la ciudad y más en algunas pedanías."),
            ("¿Por qué el agua cambia tanto entre ciudades manchegas?","Porque unas beben de embalses y otras de acuíferos calizos, con mucha más cal.")]),

dict(slug="cataluna", nombre="Cataluña", en="en Cataluña",
 intro="En Cataluña predomina el agua medianamente dura o dura. El área de Barcelona depende de la mezcla de los ríos Ter y Llobregat y del agua desalada, y en el resto la dureza depende del río o el acuífero de cada comarca.",
 porque="""<p>El área metropolitana de Barcelona bebe del sistema <strong>Ter-Llobregat</strong>. El <strong>Llobregat</strong> atraviesa terrenos calizos y salinos y aporta un agua dura y mineralizada; el <strong>Ter</strong>, que baja del Pirineo oriental por terrenos más silíceos, es bastante más suave. A eso se suman las desaladoras del Prat y de la Tordera, con agua casi sin minerales. La dureza de cada barrio depende de qué mezcla le llega.</p>
<p>El <strong>Camp de Tarragona</strong> recibe agua del Ebro a través del Consorci d'Aigües de Tarragona, de dureza media-alta. En <strong>Lleida</strong> y la llanura de poniente se usa agua de los canales que vienen del Segre y del Pirineo, y en <strong>Girona</strong> pesa el Ter. En muchas comarcas del interior, el agua de pozo en caliza es dura.</p>""",
 zonas=[("Área de Barcelona","Entre 20 y 43 ºf según la zona y la época. Mira tu red y ajusta el lavavajillas al valor alto."),
        ("Camp de Tarragona","Dura o muy dura (38–48 ºf): el descalcificador suele compensar, sobre todo con termo eléctrico."),
        ("Lleida y Girona","Medianamente dura (16–18 ºf): lavavajillas en un nivel medio; descalcificador opcional.")],
 preguntas=[("¿Por qué el agua de Barcelona sabe distinto según la época?","Porque cambia la proporción de Ter, Llobregat y agua desalada, sobre todo en sequía."),
            ("¿Dónde está el agua más dura de Cataluña?","Entre los municipios analizados, en el Camp de Tarragona: Reus (48,2 ºf) y Tarragona (38,1 ºf), que beben agua del Ebro y de pozos. En el área de Barcelona destacan L'Hospitalet (40 ºf) y la zona B de Barcelona (42,7 ºf)."),
            ("¿Y la más blanda?","Badalona, con 11,7 ºf en la zona que abastece a la mitad de la ciudad. Lleida (16,6 ºf) y Girona (17,6 ºf), con agua del Pirineo por el Segre y el Ter, también quedan por debajo de la media catalana.")]),

dict(slug="comunitat-valenciana", nombre="Comunitat Valenciana", en="en la Comunitat Valenciana",
 intro="La Comunitat Valenciana concentra algunas de las aguas más duras de España. Castellón, Valencia, L'Horta y gran parte de Alicante superan con frecuencia los 30 o 40 ºf; solo las zonas que reciben mucha agua desalada bajan de 20 ºf.",
 porque="""<p>Casi todo el territorio valenciano está sobre <strong>calizas, dolomías y margas</strong>. El agua de los acuíferos de la Plana de Castellón y de las sierras litorales se carga de calcio y magnesio, y los ríos <strong>Turia</strong> y <strong>Júcar</strong>, que abastecen a Valencia, también llegan duros tras atravesar terrenos calizos.</p>
<p>En el sur de Alicante, la <strong>Mancomunidad de los Canales del Taibilla</strong> reparte una mezcla de agua del río Taibilla, del trasvase Tajo-Segura y de varias desaladoras. Cuanta más agua desalada lleva la mezcla, más blanda sale; por eso la dureza de Alicante, Elche o Torrevieja puede cambiar mucho de un análisis a otro. En la Marina Baixa, el consorcio comarcal combina embalses y acuíferos, con un agua de dureza media.</p>""",
 zonas=[("Castellón, Valencia y L'Horta","Agua dura o muy dura (40–53 ºf en las redes principales). Un descalcificador suele compensar."),
        ("Sur de Alicante (Taibilla)","Variable según la mezcla: ajusta el lavavajillas al valor alto de tu red."),
        ("Marina Baixa y Alcoià","Dureza media (17–26 ºf); el descalcificador es opcional.")],
 preguntas=[("¿Cuál es el agua más dura de la Comunitat Valenciana?","Entre los municipios analizados, Torrent (53,4 ºf) y Castellón (52,8 ºf), seguidos de Valencia (42 ºf), Sagunto (40 ºf) y Elda (38,4 ºf)."),
            ("¿Hay alguna zona con agua menos dura?","Sí: la Marina Baixa (Benidorm, 17–21 ºf), Gandia (18–19 ºf) y las redes del sur de Alicante que reciben mucha agua desalada, como Orihuela 1 (10,8 ºf) o la Playa de San Juan en Alicante (4,2 ºf)."),
            ("¿El agua de Valencia es dura por estar cerca del mar?","No: es dura por la caliza de la que vienen el Turia y el Júcar. Lo explicamos en el mito del vídeo y en la página de Valencia.")]),

dict(slug="extremadura", nombre="Extremadura", en="en Extremadura",
 intro="Extremadura tiene, en general, agua blanda. Casi toda la región está sobre pizarras y granitos, rocas que apenas se disuelven, y las ciudades beben de embalses.",
 porque="""<p>El suelo extremeño está dominado por <strong>pizarras, cuarcitas y granitos</strong>. El agua de lluvia que corre por ellos hasta los embalses arrastra muy poco calcio y magnesio, así que las ciudades suelen tener aguas blandas o muy blandas.</p>
<p>Las excepciones aparecen en algunas zonas con calizas, como la comarca de Tierra de Barros o el entorno de Zafra, y en pueblos que dependen de pozos, donde la dureza puede ser mayor.</p>""",
 zonas=[("Ciudades con agua de embalse","Agua blanda. Nivel mínimo en el lavavajillas."),
        ("Pueblos con pozos en caliza","Revisa la red de tu municipio.")],
 preguntas=[("¿El agua de Extremadura tiene cal?","Poca en las ciudades: Plasencia tiene 1,5 ºf, Badajoz 4,4 ºf y Cáceres 5,2 ºf. Mérida, con 15,3 ºf, es la que más cal tiene de las analizadas."),
            ("¿Quién gestiona el agua de Cáceres?","Según el SINAC, el Canal de Isabel II, la empresa pública del agua de Madrid, que gestiona el abastecimiento de Cáceres desde hace años."),
            ("¿Necesito descalcificador en Extremadura?","Casi nunca en las ciudades.")]),

dict(slug="galicia", nombre="Galicia", en="en Galicia",
 intro="Galicia tiene el agua más blanda de España. El granito y la lluvia hacen que en Vigo o A Coruña la dureza se quede en 1–3 ºf, prácticamente sin cal.",
 porque="""<p>Casi toda Galicia se asienta sobre <strong>granitos, gneis y pizarras</strong>, rocas que el agua apenas disuelve. Además llueve mucho y los ríos son cortos, así que el agua no tiene tiempo de cargarse de minerales. A Coruña bebe del embalse de Cecebre y Vigo de los de Eiras y Zamáns: en ambos casos, agua casi sin calcio ni magnesio.</p>
<p>Esa agua tan blanda tiene un efecto curioso: es algo agresiva con las tuberías de cobre y metal si no se corrige el pH, y por eso las potabilizadoras la ajustan. En casa, lo que notarás es mucha espuma con el jabón.</p>""",
 zonas=[("Casi todas las ciudades gallegas","Agua muy blanda: nivel mínimo en el lavavajillas, menos detergente y nada de descalcificador."),
        ("Pequeñas zonas de caliza (sur de Lugo, O Courel)","Algo más de dureza; mira tu red.")],
 preguntas=[("¿Cuál es el agua más blanda de España?","Entre los municipios analizados, la de Pontevedra (alrededor de 1 ºf) y Vigo (1,5 ºf). Ourense, Ferrol, Santiago, A Coruña y Lugo están todas entre 2,7 y 4,3 ºf."),
            ("¿Es malo beber agua tan blanda?","No. Cumple la normativa; simplemente aporta muy poco calcio.")]),

dict(slug="comunidad-de-madrid", nombre="Comunidad de Madrid", en="en la Comunidad de Madrid",
 intro="En casi toda la Comunidad de Madrid el agua del grifo es blanda o muy blanda, porque la abastece una sola empresa, el Canal de Isabel II, con agua de embalses de la sierra de Guadarrama y Somosierra.",
 porque="""<p>El <strong>Canal de Isabel II</strong> gestiona el abastecimiento de casi todos los municipios de la región. Su agua sale sobre todo de embalses en la <strong>sierra de Guadarrama y Somosierra</strong>, que recogen lluvia y nieve sobre granito y gneis. El resultado es un agua muy ligera: en muchos distritos de Madrid capital el análisis da 0 ºf.</p>
<p>En épocas de sequía, el Canal también usa <strong>pozos</strong> en los acuíferos del centro y el sur de la región, con algo más de cal, y por eso algunos municipios del sur pueden dar valores un poco más altos en ciertos análisis. Aun así, la región sigue estando entre las de agua más blanda del país.</p>""",
 zonas=[("Casi toda la región","Agua blanda: nivel mínimo en el lavavajillas y nada de descalcificador."),
        ("Municipios con aportes de pozo","Puede subir algunos grados; revisa tu red.")],
 preguntas=[("¿El agua de toda la Comunidad de Madrid es igual?","Muy parecida, porque casi toda viene del Canal de Isabel II. En los municipios que analizamos va de 3,4 ºf en Leganés a 7,6 ºf en Móstoles: siempre blanda."),
            ("¿El agua del sur de Madrid tiene más cal que la de la capital?","Un poco, porque algunas redes del sur reciben también agua de pozo. Aun así, Getafe (4,6 ºf), Fuenlabrada (4,4 ºf) o Móstoles (7,6 ºf) siguen siendo agua blanda."),
            ("¿Merece la pena un descalcificador en Madrid?","No. Con agua tan blanda sería un gasto sin beneficio.")]),

dict(slug="region-de-murcia", nombre="Región de Murcia", en="en la Región de Murcia",
 intro="En la Región de Murcia el agua del grifo suele ser medianamente dura o dura. Casi toda viene de la Mancomunidad de los Canales del Taibilla, que mezcla agua de río, del trasvase y de desaladoras.",
 porque="""<p>La <strong>Mancomunidad de los Canales del Taibilla</strong> abastece a la mayoría de los municipios murcianos con una mezcla de tres orígenes: el río Taibilla, el <strong>trasvase Tajo-Segura</strong> y el agua de sus <strong>desaladoras</strong>. Las dos primeras atraviesan terrenos calizos y llegan duras; la desalada llega casi sin minerales.</p>
<p>Por eso la dureza en Murcia depende del momento: cuando entra más agua desalada baja, y cuando pesa más el trasvase o los pozos, sube. Las pedanías y zonas con <strong>pozos propios</strong> en caliza suelen tener agua más dura que el casco urbano.</p>""",
 zonas=[("Cascos urbanos con agua del Taibilla","Medianamente dura, variable: ajusta el lavavajillas al valor alto."),
        ("Pedanías con pozo","Dura (33–40 ºf): el descalcificador suele compensar.")],
 preguntas=[("¿El agua de Murcia y Cartagena es igual?","No: Cartagena ronda los 12,5 ºf en la red principal y Murcia ciudad unos 28 ºf, por la distinta mezcla de orígenes."),
            ("¿Por qué el agua de Murcia cambia de un mes a otro?","Porque varía la proporción de agua desalada en la mezcla."),
            ("¿Dónde tiene más cal el agua en la Región de Murcia?","Entre los municipios analizados, en Molina de Segura (37,9 ºf) y Lorca (37 ºf). Cartagena, con 12,5 ºf en su red principal, es la excepción.")]),

dict(slug="navarra", nombre="Navarra", en="en Navarra",
 intro="En Navarra el agua del grifo es blanda o de dureza media-baja. La Comarca de Pamplona bebe de embalses pirenaicos, con poca cal; la Ribera depende más del Ebro y de canales.",
 porque="""<p>La <strong>Mancomunidad de la Comarca de Pamplona</strong> se abastece sobre todo del embalse de <strong>Eugi</strong>, en el río Arga, y del sistema de Itoiz y el Canal de Navarra. Es agua del Pirineo con poco calcio: por eso Pamplona ronda los 12–13 ºf.</p>
<p>En la <strong>Ribera</strong>, al sur, el paisaje cambia: hay más yesos, margas y calizas, y el agua de los ríos y acuíferos de la zona suele llevar más minerales.</p>""",
 zonas=[("Comarca de Pamplona","Agua blanda-media: nivel bajo en el lavavajillas."),
        ("Ribera","Dureza mayor; revisa tu red.")],
 preguntas=[("¿El agua de Pamplona es dura?","No: 12,7 ºf, en el límite entre blanda y medianamente dura."),
            ("¿Necesito descalcificador en Navarra?","En la Comarca de Pamplona, no. En la Ribera puede compensar: Tudela tiene 34 ºf. Estella, que bebe de un manantial, ronda los 27 ºf.")]),

dict(slug="pais-vasco", nombre="País Vasco", en="en el País Vasco",
 intro="El País Vasco tiene agua blanda en casi todas partes. Bizkaia, Gipuzkoa y Álava se abastecen sobre todo de embalses, con agua de lluvia poco mineralizada.",
 porque="""<p>El <strong>Consorcio de Aguas Bilbao Bizkaia</strong> abastece al Gran Bilbao con agua de los embalses del sistema <strong>Zadorra</strong> (Ullibarri-Gamboa y Urrunaga), en Álava, y del de Ordunte, entre otros. En Gipuzkoa, el área de San Sebastián bebe del embalse de <strong>Añarbe</strong>. Son embalses que recogen agua de lluvia abundante y con poco recorrido por roca soluble.</p>
<p>En el País Vasco, el SINAC recoge los datos del sistema <strong>EKUIS</strong> del Gobierno Vasco. Muchas redes no publican la dureza total, pero sí el calcio y el magnesio, y con ellos se calcula la dureza (lo explicamos en la metodología).</p>""",
 zonas=[("Gran Bilbao y Donostialdea","Agua blanda: nivel mínimo en el lavavajillas."),
        ("Pueblos con manantial en caliza","Más dureza en algunas redes pequeñas.")],
 preguntas=[("¿Cuál es el agua más blanda del País Vasco?","Entre las ciudades analizadas, San Sebastián (5–6 ºf)."),
            ("¿Por qué algunas redes vascas no tienen dato de dureza?","Porque EKUIS no siempre la publica; en ese caso la calculamos con el calcio y el magnesio del mismo análisis.")]),

dict(slug="la-rioja", nombre="La Rioja", en="en La Rioja",
 intro="La Rioja tiene agua de dureza media en sus ciudades. Logroño bebe sobre todo de embalses de la sierra, y los pueblos de la Rioja Baja dependen más de pozos y del Ebro.",
 porque="""<p>Las sierras riojanas (Cameros, la Demanda) tienen areniscas, conglomerados y pizarras, que aportan poca cal; los embalses que las recogen dan agua de dureza baja o media. En el valle del Ebro, en cambio, hay margas, yesos y calizas, y el agua subterránea de esas zonas suele ser más dura.</p>""",
 zonas=[("Logroño","Agua medianamente dura en el lado suave (unos 14 ºf): lavavajillas en nivel bajo-medio."),
        ("Rioja Baja","Más cal en general.")],
 preguntas=[("¿El agua de Logroño es dura?","Medianamente dura, pero en el lado suave: unos 14 ºf, calculados con el calcio (44 mg/L) y el magnesio (7 mg/L) del análisis de noviembre de 2026."),
            ("¿Necesito descalcificador en Logroño?","No. Con unos 14 ºf basta con poner el lavavajillas en un nivel bajo-medio (unos 8 ºdH).")]),
]
