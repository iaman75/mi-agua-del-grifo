# Lote de ciudades añadido el 16 dic 2026 (datos SINAC consultados ese día).
# Uso: python3 _fuente/ciudades.py _fuente/ciudades5.py
FECHA_ISO="2026-12-16"; FECHA_TXT="16 de diciembre de 2026"; FECHA_DMY="16/12/2026"
CITIES=[]

CITIES.append(dict(slug="vitoria-gasteiz",nombre="Vitoria-Gasteiz",prov="Álava",
 titulo="Dureza del agua en Vitoria-Gasteiz: unos 16 ºf (2026)",
 desc="¿El agua de Vitoria-Gasteiz es dura? Es medianamente dura, en el lado suave: unos 16 ºf según el calcio y el magnesio que publica el SINAC (datos EKUIS). Pueblos con agua distinta, lavavajillas y descalcificador.",
 datos="SINAC (datos de EKUIS, Gobierno Vasco)",
 resumen=["El agua de la ciudad de Vitoria-Gasteiz es <strong>medianamente dura, en el lado suave</strong>: unos <strong>15,6 ºf</strong>.","El SINAC no publica la dureza total de esta red, pero sí el calcio (56 mg/L) y el magnesio (4 mg/L): con ellos sale ese valor.","Algunos pueblos del municipio con red propia son muy distintos: Aberasturi ronda los 9,5 ºf y Mandojana–Guereña–Legarda pasa de 50 ºf."],
 gestor="AMVISA (Aguas Municipales de Vitoria-Gasteiz)",
 intro_tabla="En el País Vasco, el SINAC recoge los datos del sistema EKUIS del Gobierno Vasco. Para las redes de Vitoria-Gasteiz publica el calcio y el magnesio, y con ellos calculamos la dureza (calcio × 2,497 + magnesio × 4,118):",
 filas=[("Red de Vitoria-Gasteiz (ciudad)",156,"09/09/2024","Toda la ciudad"),("Red de Aberasturi",95,"15/01/2024","Aberasturi y pueblos del este"),("Red de Andollu",115,"13/03/2023","Andollu"),("Red de Ullibarri de los Olleros",351,"12/09/2022","Ullibarri de los Olleros"),("Red de Mandojana–Guereña–Legarda",505,"09/05/2022","Mandojana, Guereña y Legarda")],
 nota_tabla="Dureza calculada a partir del calcio y el magnesio del último análisis que publica el SINAC para cada red. En la red de la ciudad, el dato más reciente disponible es de septiembre de 2024; como el origen del agua es estable, la dureza apenas cambia de un año a otro.",
 porque="""<p>Vitoria-Gasteiz bebe sobre todo de los <strong>embalses del Zadorra</strong> (Ullibarri-Gamboa y Urrunaga), en la propia Álava, los mismos que también aportan agua al Gran Bilbao. Según el SINAC, la red de la ciudad recibe agua de río o embalse. Es agua de lluvia que pasa poco tiempo en contacto con rocas solubles, así que llega con una cantidad moderada de calcio y casi nada de magnesio.</p>
<p>Los pueblos pequeños del municipio que tienen captaciones propias son otra historia. En la Llanada alavesa abundan las calizas y margas, y los manantiales que nacen en ellas dan aguas mucho más duras: por eso Mandojana, Guereña o Legarda superan los 50 ºf mientras la ciudad se queda en 16.</p>""",
 beber="Sí, cumple la normativa y es un agua de mineralización moderada. Si notas sabor a cloro, deja una jarra abierta en la nevera unas horas.",
 lavav="Ciudad: unos <strong>9 ºdH</strong>. Aberasturi y Andollu: <strong>5–6 ºdH</strong>. Mandojana, Guereña y Legarda: el máximo de tu aparato.",
 desc_txt="En la ciudad <strong>no compensa</strong>: con 16 ºf la cal es poca. En los pueblos con más de 30 ºf, como Mandojana o Ullibarri de los Olleros, <strong>sí puede merecer la pena</strong>.",
 extra=""))

CITIES.append(dict(slug="logrono",nombre="Logroño",prov="La Rioja",
 titulo="Dureza del agua en Logroño: unos 14 ºf (2026)",
 desc="¿El agua de Logroño es dura? Es medianamente dura, en el lado suave: unos 14 ºf según el análisis de noviembre de 2026 del SINAC. Qué poner en el lavavajillas y si compensa un descalcificador.",
 resumen=["El agua de Logroño es <strong>medianamente dura, en el lado suave</strong>: unos <strong>13,9 ºf</strong> (análisis del 11 de noviembre de 2026).","Una sola red abastece a <strong>toda la ciudad</strong>; las redes pequeñas de El Cortijo, La Grajera y Valdegastea dan valores muy parecidos (11–14 ºf).","En el lavavajillas basta con unos <strong>8 ºdH</strong> y un descalcificador <strong>no compensa</strong>."],
 gestor="el Ayuntamiento de Logroño",
 filas=[("Red de distribución de Logroño",139,"11/11/2026","149.336 hab. (100 %)"),("Red El Cortijo",141,"04/11/2026","229 hab."),("Red La Grajera",143,"21/10/2026","La Grajera"),("Red Valdegastea",110,"07/10/2026","Valdegastea")],
 nota_tabla="Redes que lista el SINAC para el municipio de Logroño. No publican la dureza total, así que la calculamos con el calcio y el magnesio del mismo análisis (en la red de la ciudad, 44 mg/L de calcio y 7 de magnesio).",
 porque="""<p>Según el SINAC, todas las redes de Logroño reciben agua de <strong>río o embalse</strong>, potabilizada antes de llegar a la ciudad. Es agua que procede en buena parte de las sierras riojanas, donde dominan areniscas, conglomerados y pizarras que aportan poca cal.</p>
<p>El valle del Ebro, en cambio, está lleno de margas, yesos y calizas, y el agua de pozo de la zona suele ser bastante más dura. Por eso municipios cercanos que dependen de pozos, como Calahorra o Arnedo, pasan de 19–21 ºf, mientras Logroño se queda en unos 14.</p>""",
 beber="Sí, cumple la normativa. Si notas sabor a cloro, una jarra con filtro de carbón lo quita.",
 lavav="Unos <strong>8 ºdH</strong> en toda la ciudad.",
 desc_txt="<strong>No compensa.</strong> Con 14 ºf la cal se limpia fácilmente con vinagre o ácido cítrico de vez en cuando.",
 extra=""))

CITIES.append(dict(slug="leon",nombre="León",prov="León",
 titulo="Dureza del agua en León: 11,4 ºf, agua blanda (2026)",
 desc="¿El agua de León es dura? No: es blanda, 11,4 ºf en la red que abastece a toda la ciudad según el SINAC (2026). De dónde viene, lavavajillas y descalcificador.",
 resumen=["El agua de León es <strong>blanda</strong>, en el límite con medianamente dura: <strong>11,4 ºf</strong> (114 mg/L) en el último análisis (abril de 2026).","Una sola red, gestionada por <strong>Aguas de León</strong>, abastece al 100 % de la población.","Deja poca cal: en el lavavajillas, unos <strong>6 ºdH</strong>, y nada de descalcificador."],
 gestor="Aguas de León (sociedad mixta)",
 filas=[("Red de abastecimiento de León",114,"29/04/2026","124.091 hab. (100 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de León. El calcio (34 mg/L) y el magnesio (5 mg/L) del mismo análisis equivalen a unos 106 mg/L, coherente con el dato de dureza.",
 porque="""<p>Según el SINAC, la red de León recibe agua de <strong>río</strong> (tres captaciones), de una <strong>galería</strong> y de un pozo. Es agua que baja de la <strong>montaña leonesa</strong>, en la Cordillera Cantábrica, por ríos de corto recorrido sobre pizarras, areniscas y cuarcitas que se disuelven poco.</p>
<p>Por eso León tiene un agua parecida a la de Palencia (9 ºf) o Burgos (4,6 ºf) y mucho más blanda que la de Zamora (25,5 ºf), que bebe del Duero tras un largo recorrido por la meseta.</p>""",
 beber="Sí, cumple la normativa y es un agua ligera. Si notas sabor a cloro, deja una jarra abierta en la nevera unas horas.",
 lavav="Unos <strong>6 ºdH</strong>, el nivel bajo de casi todos los lavavajillas.",
 desc_txt="<strong>No compensa.</strong> Con 11 ºf apenas se forma cal.",
 extra=""))

CITIES.append(dict(slug="salamanca",nombre="Salamanca",prov="Salamanca",
 titulo="Dureza del agua en Salamanca: 2,2 ºf, muy blanda (2026)",
 desc="¿El agua de Salamanca es dura? Al contrario: es de las más blandas de España, 2,2 ºf según el SINAC (septiembre de 2026). Por qué, qué poner en el lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de Salamanca es <strong>muy blanda</strong>: <strong>2,2 ºf</strong> (22 mg/L) en la red de la ciudad (septiembre de 2026).","Esa red abastece al <strong>98 %</strong> de la población.","Con tan poca cal, pon el lavavajillas en el nivel más bajo, usa menos detergente y olvídate del descalcificador."],
 gestor="Aqualia (concesionaria del Ayuntamiento de Salamanca)",
 filas=[("Red de Salamanca",22,"28/09/2026","139.818 hab. (98 %)")],
 nota_tabla="Red principal que lista el SINAC para el municipio de Salamanca. El calcio del mismo análisis es de solo 6 mg/L y el magnesio de 1 mg/L.",
 porque="""<p>Salamanca bebe agua del <strong>río Tormes</strong>, regulado aguas arriba por el embalse de Santa Teresa. Según el SINAC, la red recibe agua de río o embalse y de varios pozos de apoyo. El Tormes nace en la sierra de Gredos y recorre sobre todo <strong>granitos</strong> y pizarras, rocas que casi no se disuelven.</p>
<p>El resultado es un agua con apenas 6 mg/L de calcio, de las más blandas de España, al nivel de Segovia, Ávila o las ciudades gallegas.</p>""",
 beber="Sí, cumple la normativa y es un agua muy ligera, casi sin sabor mineral.",
 lavav="El nivel <strong>más bajo</strong> de tu lavavajillas (0–1 ºdH).",
 desc_txt="<strong>No tiene sentido.</strong> Con 2 ºf no hay cal que quitar.",
 extra="<h3>Un detalle con agua tan blanda</h3><p>Hace mucha espuma y cuesta aclarar el jabón: usa menos detergente y suavizante del que indica el envase.</p>"))

CITIES.append(dict(slug="jerez-de-la-frontera",nombre="Jerez de la Frontera",prov="Cádiz",
 titulo="Dureza del agua en Jerez de la Frontera: 21 ºf (2026)",
 desc="¿El agua de Jerez es dura? Es medianamente dura: 21 ºf en la red que abastece a toda la ciudad según el SINAC (noviembre de 2026). De dónde viene, lavavajillas y descalcificador.",
 resumen=["El agua de Jerez es <strong>medianamente dura</strong>: <strong>21 ºf</strong> (210 mg/L) en el análisis del 4 de noviembre de 2026.","Una sola red, gestionada por <strong>Aqualia</strong>, abastece al 100 % de la población.","En el lavavajillas, unos <strong>12 ºdH</strong>. Un descalcificador es opcional."],
 gestor="Aqualia (concesionaria del Ayuntamiento de Jerez)",
 filas=[("Red de Jerez de la Frontera",210,"04/11/2026","211.938 hab. (100 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de Jerez. El calcio (66 mg/L) y el magnesio (11 mg/L) del mismo análisis equivalen a unos 210 mg/L.",
 porque="""<p>Jerez forma parte del sistema de abastecimiento de la <strong>Zona Gaditana</strong>, que reparte agua de embalses de la provincia entre Jerez, Cádiz y otros municipios. Según el SINAC, la red de Jerez recibe agua de río o embalse, de un pozo y de dos manantiales.</p>
<p>Los embalses gaditanos recogen agua de sierras con calizas y margas, así que llega con más calcio que el agua de Sierra Morena. Por eso Jerez y Cádiz (20,8 ºf) tienen un agua bastante más dura que Sevilla (12 ºf) o Huelva (4,8 ºf).</p>""",
 beber="Sí, cumple la normativa. Si te molesta el sabor, una jarra con filtro de carbón quita el cloro.",
 lavav="Unos <strong>12 ºdH</strong>.",
 desc_txt="<strong>Opcional.</strong> Con 21 ºf la cal se nota en mamparas y grifos, pero se controla bien con limpieza. Puede compensar si tienes termo eléctrico y familia numerosa.",
 extra=""))

CITIES.append(dict(slug="huelva",nombre="Huelva",prov="Huelva",
 titulo="Dureza del agua en Huelva: 4,8 ºf, agua blanda (2026)",
 desc="¿El agua de Huelva es dura? No: es blanda, 4,8 ºf según el SINAC (septiembre de 2026). De dónde viene, qué poner en el lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de Huelva es <strong>blanda</strong>: <strong>4,8 ºf</strong> (48 mg/L) en el análisis de septiembre de 2026.","Una sola red, gestionada por <strong>EMAHSA</strong>, abastece al 100 % de la ciudad.","Pon el lavavajillas en el nivel más bajo (unos 3 ºdH). Un descalcificador <strong>no hace falta</strong>."],
 gestor="EMAHSA (Aguas de Huelva)",
 filas=[("Red zona Huelva",48,"23/09/2026","143.409 hab. (100 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de Huelva. El calcio (10 mg/L) y el magnesio (6 mg/L) del mismo análisis equivalen a unos 50 mg/L.",
 porque="""<p>Según el SINAC, la red de Huelva recibe agua de <strong>río o embalse</strong>. La provincia se abastece sobre todo de embalses del Andévalo y de la sierra, que recogen agua sobre <strong>pizarras</strong> y otras rocas antiguas de la Faja Pirítica y Sierra Morena, muy poco solubles.</p>
<p>Por eso Huelva tiene un agua mucho más blanda que la de Cádiz o Jerez (20–21 ºf), aunque estén a poca distancia.</p>""",
 beber="Sí, cumple la normativa y es un agua de mineralización baja. Si notas sabor a cloro, deja una jarra abierta en la nevera.",
 lavav="El nivel <strong>bajo</strong> de tu lavavajillas: unos <strong>3 ºdH</strong>.",
 desc_txt="<strong>No compensa.</strong> Con 5 ºf no hay cal que quitar.",
 extra=""))

CITIES.append(dict(slug="jaen",nombre="Jaén",prov="Jaén",
 titulo="Dureza del agua en Jaén: 33 ºf, agua dura (2026)",
 desc="¿El agua de Jaén es dura? Sí: 33,2 ºf en la red de la ciudad según el SINAC (septiembre de 2026), de las más duras de Andalucía. Por qué, lavavajillas y si compensa un descalcificador.",
 resumen=["El agua de Jaén es <strong>dura</strong>: <strong>33,2 ºf</strong> (332 mg/L) en la red de la ciudad (septiembre de 2026).","Es de las más duras de Andalucía, junto a la de algunas pedanías: Galapagar–Puente Tablas da 36,7 ºf y la red de Jabalcuz, 44 ºf.","En el lavavajillas, unos <strong>19 ºdH</strong>. Un descalcificador <strong>suele compensar</strong>."],
 gestor="Aqualia (concesionaria del Ayuntamiento de Jaén)",
 filas=[("Red de Jaén",332,"22/09/2026","107.161 hab. (100 %)"),("Red Galapagar (Puente Tablas)",367,"24/11/2025","731 hab."),("Red Puente de la Sierra",327,"08/06/2026","496 hab."),("Red Puente Nuevo",356,"26/04/2026","450 hab."),("Red Las Infantas",333,"26/01/2026","386 hab."),("Red Puente Jontoya",52,"24/02/2025","730 hab."),("Red Jabalcuz (pozo)",444,"16/08/2026","Jabalcuz")],
 nota_tabla="Redes que lista el SINAC para el municipio de Jaén. En la red de la ciudad, el calcio (92 mg/L) y el magnesio (25 mg/L) del mismo análisis equivalen a unos 333 mg/L. Puente Jontoya, con otro origen, es la excepción blanda.",
 porque="""<p>Jaén está rodeada de <strong>sierras calizas</strong> (Jabalcuz, la Pandera, Sierra Sur), parte de las cordilleras Béticas. Según el SINAC, su red mezcla agua de <strong>embalses</strong>, de siete <strong>pozos</strong> y de tres <strong>manantiales</strong>. Los pozos y manantiales que nacen en esa caliza dan un agua muy cargada de calcio y magnesio, y eso sube la dureza de la mezcla.</p>
<p>Es el contraste típico de Andalucía: las ciudades que beben de embalses de Sierra Morena, como Córdoba (6 ºf) o Huelva (4,8 ºf), tienen agua blanda; las que dependen de acuíferos béticos, como Jaén, la tienen dura.</p>""",
 beber="Sí, cumple la normativa. Su sabor mineral se nota más; una jarra con filtro de carbón o, para un agua más ligera, la ósmosis inversa son las opciones habituales.",
 lavav="Ciudad: unos <strong>19 ºdH</strong>. Jabalcuz: el máximo de tu aparato. Puente Jontoya: unos 3 ºdH.",
 desc_txt="Con 33 ºf <strong>suele compensar</strong>, sobre todo con termo eléctrico: para 3 personas, un equipo de unos 14 litros de resina.",
 extra=""))

CITIES.append(dict(slug="badajoz",nombre="Badajoz",prov="Badajoz",
 titulo="Dureza del agua en Badajoz: 4,4 ºf, agua blanda (2026)",
 desc="¿El agua de Badajoz es dura? No: es blanda, 4,4 ºf en la red de la ciudad según el SINAC (agosto de 2026). Pedanías, lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de Badajoz es <strong>blanda</strong>: <strong>4,4 ºf</strong> (44 mg/L) en la red de la ciudad (agosto de 2026).","Las pedanías con red propia (Gévora, Villafranco, Valdebótoa, Novelda, Sagrajas) dan valores casi iguales: 3,9–4,9 ºf.","Pon el lavavajillas en el nivel más bajo y olvídate del descalcificador."],
 gestor="Aqualia (concesionaria del Ayuntamiento de Badajoz)",
 filas=[("Red de Badajoz",44,"25/08/2026","124.459 hab. (100 %)"),("Red de Gévora",39,"17/11/2026","2.303 hab."),("Red de Villafranco del Guadiana",41,"18/05/2026","1.496 hab."),("Red de Valdebótoa",49,"23/06/2026","1.125 hab."),("Red de Novelda del Guadiana",43,"22/09/2026","876 hab."),("Red de Sagrajas",43,"25/08/2026","554 hab.")],
 nota_tabla="Redes que lista el SINAC para el municipio de Badajoz (selección de las que abastecen a más población).",
 porque="""<p>Según el SINAC, todas las redes de Badajoz reciben agua de <strong>río o embalse</strong> y la potabiliza Aqualia antes de distribuirla. Extremadura está dominada por <strong>pizarras, cuarcitas y granitos</strong>, rocas que apenas se disuelven, y el agua que recogen sus embalses llega con muy poco calcio (12 mg/L en el último análisis).</p>
<p>Es lo mismo que pasa en Cáceres (5,2 ºf) o Plasencia (1,5 ºf). Mérida, con 15 ºf, es la excepción entre las ciudades extremeñas que hemos analizado.</p>""",
 beber="Sí, cumple la normativa y es un agua ligera. Si notas sabor a cloro, deja una jarra abierta en la nevera unas horas.",
 lavav="El nivel <strong>más bajo</strong> de tu lavavajillas (2–3 ºdH).",
 desc_txt="<strong>No compensa.</strong> Con 4 ºf no hay cal que quitar.",
 extra=""))

CITIES.append(dict(slug="mostoles",nombre="Móstoles",prov="Madrid",
 titulo="Dureza del agua en Móstoles: 7,6 ºf, agua blanda (2026)",
 desc="¿El agua de Móstoles es dura? No: es blanda, 7,6 ºf según el SINAC (mayo de 2026). Viene del Canal de Isabel II. Lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de Móstoles es <strong>blanda</strong>: <strong>7,6 ºf</strong> (76 mg/L) en la red del municipio (mayo de 2026).","La gestiona el <strong>Canal de Isabel II</strong>, como en casi toda la Comunidad de Madrid.","Tiene algo más de cal que Madrid capital, pero muy poca: lavavajillas en nivel bajo y sin descalcificador."],
 gestor="el Canal de Isabel II",
 filas=[("Red de Móstoles (Canal de Isabel II)",76,"27/05/2026","177.692 hab. (94 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de Móstoles. El calcio (25 mg/L) y el magnesio (3 mg/L) del mismo análisis equivalen a unos 75 mg/L.",
 porque="""<p>Móstoles recibe agua del sistema general del <strong>Canal de Isabel II</strong>: según el SINAC, de ocho captaciones de río o embalse y un pozo. Casi toda esa agua procede de los embalses de la sierra de Guadarrama y Somosierra, sobre granito y gneis, y por eso es muy blanda.</p>
<p>La diferencia con Madrid capital (0–5 ºf) se debe a la mezcla concreta que llega a cada zona y a los aportes de pozo que el Canal usa en el sur de la región. Aun así, 7,6 ºf sigue siendo agua blanda.</p>""",
 beber="Sí, y es de las aguas más ligeras de España. Si notas sabor, suele ser el cloro: deja una jarra abierta en la nevera unas horas.",
 lavav="Unos <strong>4 ºdH</strong>, el nivel bajo de tu lavavajillas.",
 desc_txt="<strong>No compensa.</strong> Con 7,6 ºf apenas se forma cal.",
 extra=""))

CITIES.append(dict(slug="alcala-de-henares",nombre="Alcalá de Henares",prov="Madrid",
 titulo="Dureza del agua en Alcalá de Henares: 6,9 ºf, blanda (2026)",
 desc="¿El agua de Alcalá de Henares es dura? No: es blanda, 6,9 ºf según el SINAC (septiembre de 2026). Quién la gestiona, lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de Alcalá de Henares es <strong>blanda</strong>: <strong>6,9 ºf</strong> (69 mg/L) en el análisis de septiembre de 2026.","Una sola red abastece al <strong>99 %</strong> de la población; la gestiona <strong>Aguas de Alcalá</strong>.","Lavavajillas en nivel bajo (unos 4 ºdH) y nada de descalcificador."],
 gestor="Aguas de Alcalá",
 filas=[("Red de Alcalá de Henares",69,"23/09/2026","198.320 hab. (99 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de Alcalá de Henares. El calcio (22 mg/L) y el magnesio (3 mg/L) del mismo análisis equivalen a unos 67 mg/L.",
 porque="""<p>Alcalá de Henares no gestiona su agua con el Canal de Isabel II directamente, sino a través de <strong>Aguas de Alcalá</strong>, pero el origen es el mismo tipo de agua: según el SINAC, la red recibe agua de <strong>río o embalse</strong> (tres captaciones), procedente de las sierras del norte de la región.</p>
<p>Son embalses sobre rocas silíceas que aportan muy poca cal, por eso el agua de Alcalá es casi tan blanda como la de Madrid capital, aunque el valle del Henares tenga terrenos yesíferos y margosos.</p>""",
 beber="Sí, cumple la normativa y es un agua ligera. Si notas sabor a cloro, una jarra con filtro de carbón lo quita.",
 lavav="Unos <strong>4 ºdH</strong>.",
 desc_txt="<strong>No compensa.</strong> Con 7 ºf la cal apenas se nota.",
 extra=""))

CITIES.append(dict(slug="terrassa",nombre="Terrassa",prov="Barcelona",
 titulo="Dureza del agua en Terrassa: 22 ºf (2026)",
 desc="¿El agua de Terrassa es dura? Es medianamente dura: 22 ºf en el casco urbano según el SINAC (octubre de 2026). Redes con más cal, lavavajillas y descalcificador.",
 resumen=["El agua del casco urbano de Terrassa es <strong>medianamente dura</strong>: <strong>22 ºf</strong> (220 mg/L) en el análisis de octubre de 2026.","Esa red abastece al <strong>93 %</strong> de la población. La red de Les Fonts da 35,9 ºf y la de Minats, 41,8 ºf.","En el lavavajillas, unos <strong>12 ºdH</strong> en el casco urbano. Un descalcificador es opcional."],
 gestor="Terrassa Cicle de l'Aigua (empresa pública municipal)",
 filas=[("Terrassa Llobregat (casco urbano)",220,"19/10/2026","197.054 hab. (93 %)"),("Les Fonts",359,"14/07/2026","1.121 hab."),("Minats",418,"17/11/2026","588 hab. (5 %)"),("Can Parellada",197,"09/11/2026","Can Parellada"),("Can Guitard",350,"09/11/2026","Can Guitard")],
 nota_tabla="Redes que lista el SINAC para el municipio de Terrassa. En la red del casco urbano, el calcio (65 mg/L) y el magnesio (14 mg/L) equivalen a unos 220 mg/L.",
 porque="""<p>Como indica el propio nombre de su red principal, Terrassa bebe sobre todo agua del <strong>Llobregat</strong>. Según el SINAC, el casco urbano recibe agua de río o embalse, de una desaladora, de una galería y de pozos. El Llobregat atraviesa terrenos calizos y salinos en su cuenca media y llega con bastante calcio y magnesio.</p>
<p>Las redes pequeñas que dependen de pozos o minas propias (Minats, Les Fonts) tienen aún más cal, porque el agua subterránea del Vallès pasa mucho tiempo en contacto con la roca.</p>""",
 beber="Sí, cumple la normativa. Si te molesta el sabor, una jarra con filtro de carbón activado lo mejora mucho.",
 lavav="Casco urbano: <strong>12 ºdH</strong>. Les Fonts y Can Guitard: <strong>20 ºdH</strong>. Minats: <strong>23 ºdH</strong>.",
 desc_txt="En el casco urbano es <strong>opcional</strong>. En Les Fonts, Can Guitard o Minats, con más de 35 ºf, <strong>suele merecer la pena</strong>.",
 extra=""))

CITIES.append(dict(slug="sabadell",nombre="Sabadell",prov="Barcelona",
 titulo="Dureza del agua en Sabadell por zonas: 16–27 ºf (2026)",
 desc="¿El agua de Sabadell es dura? Medianamente dura: 27,4 ºf en la red principal y 15,7 ºf en Ripoll–Can Armengol, según el SINAC (2026). Lavavajillas y descalcificador.",
 resumen=["En la red principal de Sabadell el agua es <strong>medianamente dura, casi dura</strong>: <strong>27,4 ºf</strong> (marzo de 2026).","En la red <strong>Ripoll–Can Armengol</strong>, que según el SINAC abastece a más de 34.000 personas, baja a <strong>15,7 ºf</strong>.","En el lavavajillas, entre <strong>9 y 15 ºdH</strong> según tu zona."],
 gestor="CASSA (Companyia d'Aigües de Sabadell)",
 filas=[("Red CASSA-Sabadell",274,"05/03/2026","85.532 hab."),("Red Ripoll–Can Armengol",157,"22/04/2026","34.103 hab."),("Red Ribatallada",114,"23/07/2026","507 hab.")],
 nota_tabla="Redes que lista el SINAC para el municipio de Sabadell, con la población que declara cada una. El SINAC no detalla en la ficha qué barrios corresponden a cada red; tu compañía puede decírtelo.",
 porque="""<p>Según el SINAC, Sabadell mezcla agua de <strong>río o embalse</strong>, de una <strong>desaladora</strong>, de galerías y de pozos. En la práctica, llega agua de los dos grandes ríos del sistema de Barcelona: el <strong>Ter</strong>, más blando, y el <strong>Llobregat</strong>, más duro. La proporción de cada origen que llega a cada red es lo que marca la diferencia de cal.</p>
<p>Por eso dos vecinos de Sabadell pueden tener una dureza muy distinta: 15,7 ºf en una zona y 27,4 ºf en otra.</p>""",
 beber="Sí, cumple la normativa. El sabor depende de la mezcla; una jarra con filtro de carbón activado lo mejora.",
 lavav="Red principal: <strong>15 ºdH</strong>. Ripoll–Can Armengol: <strong>9 ºdH</strong>. Ribatallada: <strong>6 ºdH</strong>.",
 desc_txt="En la red principal (27 ºf) es <strong>opcional</strong> y puede compensar con termo eléctrico. En Ripoll–Can Armengol <strong>no hace falta</strong>.",
 extra=""))

CITIES.append(dict(slug="badalona",nombre="Badalona",prov="Barcelona",
 titulo="Dureza del agua en Badalona por zonas: 12–20 ºf (2026)",
 desc="¿El agua de Badalona es dura? Menos que en Barcelona: 11,7 ºf en la zona D y 19,5 ºf en la zona E, según el SINAC. Lavavajillas y si compensa un descalcificador.",
 resumen=["En la <strong>zona D</strong>, que abastece a algo más de la mitad de la ciudad, el agua es <strong>blanda: 11,7 ºf</strong>.","En la <strong>zona E</strong> (43 % de la población) es <strong>medianamente dura: 19,5 ºf</strong> (septiembre de 2026).","En el lavavajillas, entre <strong>7 y 11 ºdH</strong>. Un descalcificador <strong>no hace falta</strong>."],
 gestor="Aigües de Barcelona",
 filas=[("Badalona – Zona D",117,"16/06/2025","64.300 hab. (53 %)"),("Badalona – Zona E",195,"16/09/2026","42.324 hab. (43 %)")],
 nota_tabla="Redes y porcentajes de población según el SINAC. El SINAC no detalla en la ficha qué barrios corresponden a cada zona; Aigües de Barcelona puede decírtelo con tu número de contrato.",
 porque="""<p>Badalona está dentro del sistema de abastecimiento de <strong>Aigües de Barcelona</strong>, el mismo que abastece a Barcelona y L'Hospitalet. Según el SINAC, sus zonas reciben agua de río o embalse, de la desaladora y de numerosos pozos. La diferencia está en la mezcla que llega a cada zona: el agua del <strong>Ter</strong> y la desalada son mucho más blandas que la del <strong>Llobregat</strong>, y cada depósito recibe una proporción distinta.</p>
<p>Por eso Badalona tiene, en buena parte de la ciudad, el agua más blanda del área metropolitana, mientras L'Hospitalet ronda los 40 ºf.</p>""",
 beber="Sí, cumple la normativa. Si notas sabor a cloro, una jarra con filtro de carbón lo quita.",
 lavav="Zona D: <strong>7 ºdH</strong>. Zona E: <strong>11 ºdH</strong>.",
 desc_txt="<strong>No compensa</strong> en ninguna de las dos zonas: con 12–20 ºf la cal se controla con limpieza normal.",
 extra=""))

CITIES.append(dict(slug="tarragona",nombre="Tarragona",prov="Tarragona",
 titulo="Dureza del agua en Tarragona: 38 ºf, agua dura (2026)",
 desc="¿El agua de Tarragona es dura? Sí: 38,1 ºf en el casco urbano según el SINAC (septiembre de 2026). Marge Dret, Llevant, lavavajillas y si compensa un descalcificador.",
 resumen=["El agua de Tarragona es <strong>dura</strong>: <strong>38,1 ºf</strong> (381 mg/L) en la red del casco (septiembre de 2026).","La red de <strong>Llevant</strong> da lo mismo (38,3 ºf); la del <strong>Marge Dret</strong>, algo menos (26,3 ºf).","En el lavavajillas, unos <strong>21 ºdH</strong>. Un descalcificador <strong>suele compensar</strong>."],
 gestor="EMATSA (Empresa Municipal Mixta d'Aigües de Tarragona)",
 filas=[("Red del casco de Tarragona",381,"25/09/2026","96.745 hab."),("Red Marge Dret",263,"01/04/2026","38.017 hab."),("Red Llevant",383,"24/09/2026","7.244 hab."),("Red Rodolat",328,"11/08/2026","409 hab.")],
 nota_tabla="Redes que lista el SINAC para el municipio de Tarragona. En la red del casco, el calcio (106 mg/L) y el magnesio (28 mg/L) equivalen a unos 380 mg/L.",
 porque="""<p>Tarragona recibe agua del <strong>Ebro</strong> a través del Consorci d'Aigües de Tarragona, que la capta en el delta y la potabiliza para buena parte del Camp de Tarragona. Según el SINAC, la red del casco también usa agua de galerías y de un pozo.</p>
<p>El Ebro llega a su desembocadura después de recorrer cientos de kilómetros por terrenos calizos, margosos y yesíferos, así que su agua lleva mucho calcio, magnesio y sulfatos. Por eso todo el Camp de Tarragona tiene agua dura: Reus, a pocos kilómetros, llega a 48 ºf.</p>""",
 beber="Sí, cumple la normativa. Su sabor mineral es lo que más se nota; una jarra con filtro de carbón ayuda y la ósmosis inversa da un agua mucho más ligera.",
 lavav="Casco y Llevant: <strong>21 ºdH</strong>. Marge Dret: <strong>15 ºdH</strong>.",
 desc_txt="Con 38 ºf <strong>suele compensar</strong>, sobre todo con termo eléctrico: para 3 personas, un equipo de unos 16 litros de resina. En el Marge Dret es opcional.",
 extra=""))

CITIES.append(dict(slug="reus",nombre="Reus",prov="Tarragona",
 titulo="Dureza del agua en Reus: 48 ºf, muy dura (2026)",
 desc="¿El agua de Reus es dura? Sí, muy dura: 48,2 ºf según el SINAC (noviembre de 2026), de las más duras de España. Por qué, lavavajillas y por qué el descalcificador suele compensar.",
 resumen=["El agua de Reus es <strong>muy dura</strong>: <strong>48,2 ºf</strong> (482 mg/L) en la red que abastece a toda la ciudad (noviembre de 2026).","Es de las más duras de España entre los municipios que hemos analizado, por detrás solo de Torrent y Castellón.","En el lavavajillas, el <strong>máximo</strong> de tu aparato (unos 27 ºdH). Un descalcificador <strong>casi siempre compensa</strong>."],
 gestor="Aigües de Reus (empresa municipal)",
 filas=[("Red de Reus",482,"10/11/2026","107.129 hab. (100 %)"),("Polígono CIM El Camp",417,"09/10/2026","Polígono industrial")],
 nota_tabla="Redes que lista el SINAC para el municipio de Reus. En la red de la ciudad, el calcio (132 mg/L) y el magnesio (37 mg/L) equivalen a unos 482 mg/L.",
 porque="""<p>Según el SINAC, Reus mezcla agua de <strong>río</strong> (el agua del Ebro que reparte el Consorci d'Aigües de Tarragona), de una captación costera y de <strong>pozos</strong> propios. Tanto el agua del Ebro como la de los acuíferos del Camp de Tarragona atraviesan calizas y margas, y llegan muy cargadas de calcio y magnesio.</p>
<p>Reus tiene incluso más cal que Tarragona (38 ºf): en su mezcla entra también agua de pozos propios, que suele estar todavía más mineralizada.</p>""",
 beber="Sí, cumple la normativa: la dureza no tiene límite sanitario. Su sabor es muy mineral; mucha gente usa una jarra con filtro o un equipo de ósmosis inversa para beber.",
 lavav="El <strong>máximo</strong> de tu aparato (unos <strong>27 ºdH</strong>) y revisa a menudo el depósito de sal.",
 desc_txt="<strong>Casi siempre compensa</strong>, sobre todo con termo eléctrico o caldera: para 3 personas, un equipo de unos 20 litros de resina.",
 extra="<h3>Cuidado con el termo</h3><p>Con 48 ºf el termo eléctrico acumula cal muy deprisa. Si no tienes descalcificador, vacíalo y revisa el ánodo al menos una vez al año.</p>"))

CITIES.append(dict(slug="lleida",nombre="Lleida",prov="Lleida",
 titulo="Dureza del agua en Lleida: 16,6 ºf (2026)",
 desc="¿El agua de Lleida es dura? Es medianamente dura, en el lado suave: 16,6 ºf según el SINAC (mayo de 2026). De dónde viene, lavavajillas y descalcificador.",
 resumen=["El agua de Lleida es <strong>medianamente dura</strong>: <strong>16,6 ºf</strong> (166 mg/L) en la red que abastece a toda la ciudad (mayo de 2026).","Viene del <strong>canal de Pinyana</strong>, con agua del Pirineo.","En el lavavajillas, unos <strong>9 ºdH</strong>. Un descalcificador <strong>no suele compensar</strong>."],
 gestor="Aqualia (concesionaria del Ayuntamiento de Lleida)",
 filas=[("Red Lleida – Mancomunitat de Pinyana",166,"18/05/2026","140.750 hab. (100 %)"),("Red Suchs",167,"28/04/2026","503 hab."),("Red Golf Raïmat",136,"05/05/2025","Raïmat")],
 nota_tabla="Redes que lista el SINAC para el municipio de Lleida. En la red de la ciudad, el calcio (55 mg/L) y el magnesio (7 mg/L) equivalen a unos 166 mg/L.",
 porque="""<p>Lleida se abastece a través de la <strong>Mancomunitat de Pinyana</strong>, que toma agua del canal de Pinyana, alimentado por el río <strong>Noguera Ribagorçana</strong> desde el Pirineo. Según el SINAC, la red recibe agua de once captaciones de río o canal y de un pozo.</p>
<p>El agua de deshielo pirenaica pasa por algunas calizas en su recorrido, pero llega con menos cal que la del Ebro: por eso Lleida (16,6 ºf) tiene un agua mucho más suave que Tarragona (38 ºf) o Reus (48 ºf).</p>""",
 beber="Sí, cumple la normativa. Si notas sabor a cloro, deja una jarra abierta en la nevera unas horas.",
 lavav="Unos <strong>9 ºdH</strong>.",
 desc_txt="<strong>No suele compensar.</strong> Con 17 ºf la cal se controla con limpieza normal.",
 extra=""))

CITIES.append(dict(slug="girona",nombre="Girona",prov="Girona",
 titulo="Dureza del agua en Girona: 17,6 ºf (2026)",
 desc="¿El agua de Girona es dura? Es medianamente dura, en el lado suave: 17,6 ºf según el SINAC (octubre de 2026). Viene del Ter. Lavavajillas y descalcificador.",
 resumen=["El agua de Girona es <strong>medianamente dura</strong>: <strong>17,6 ºf</strong> (176 mg/L) en la red que abastece a toda la ciudad (octubre de 2026).","Viene sobre todo del <strong>río Ter</strong>.","En el lavavajillas, unos <strong>10 ºdH</strong>. Un descalcificador <strong>no suele compensar</strong>."],
 gestor="Cicle de l'Aigua del Ter",
 filas=[("Red de Girona",176,"19/10/2026","108.352 hab. (100 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de Girona. El calcio (54 mg/L) y el magnesio (10 mg/L) del mismo análisis equivalen a unos 176 mg/L.",
 porque="""<p>Según el SINAC, la red de Girona recibe agua de <strong>río o embalse</strong> (dos captaciones) y de un pozo. El río es el <strong>Ter</strong>, que baja del Pirineo oriental y está regulado por los embalses de Sau y Susqueda antes de llegar a la ciudad.</p>
<p>El Ter recorre más terrenos silíceos que el Llobregat, así que su agua tiene menos cal. Es el mismo río que suaviza el agua de parte del área de Barcelona.</p>""",
 beber="Sí, cumple la normativa. Si notas sabor a cloro, una jarra con filtro de carbón lo quita.",
 lavav="Unos <strong>10 ºdH</strong>.",
 desc_txt="<strong>No suele compensar.</strong> Con 17,6 ºf basta con limpiar la cal de vez en cuando.",
 extra=""))

CITIES.append(dict(slug="torrent",nombre="Torrent",prov="Valencia",
 titulo="Dureza del agua en Torrent: 53 ºf, muy dura (2026)",
 desc="¿El agua de Torrent es dura? Muchísimo: 53,4 ºf en el casco urbano y El Vedat según el SINAC (octubre de 2026), la más dura de las que hemos analizado. Lavavajillas y descalcificador.",
 resumen=["El agua de Torrent es <strong>muy dura</strong>: <strong>53,4 ºf</strong> (534 mg/L) en la red del casco urbano y El Vedat, que abastece a casi toda la población (octubre de 2026).","Es la más dura de todos los municipios que hemos analizado, por encima de Castellón (52,8 ºf).","En el lavavajillas, el <strong>máximo</strong> de tu aparato. Un descalcificador <strong>casi siempre compensa</strong>."],
 gestor="Aigües de l'Horta (empresa mixta)",
 filas=[("Torrent 1 – Casco urbano y El Vedat",534,"06/10/2026","86.756 hab. (99,8 %)"),("Urbanización Cumbres de Calicanto",539,"23/10/2026","1.127 hab."),("Urbanización Tros Alt",433,"19/02/2026","Tros Alt"),("Urbanización El Bosque",383,"05/11/2026","El Bosque")],
 nota_tabla="Redes que lista el SINAC para el municipio de Torrent. En la red principal, el calcio (142 mg/L) y el magnesio (43 mg/L) equivalen a unos 532 mg/L.",
 porque="""<p>Según el SINAC, la red principal de Torrent mezcla agua de <strong>río</strong> (tres captaciones) con la de <strong>diez pozos</strong>. Los acuíferos del entorno de Valencia están en calizas y dolomías, y el agua que sale de ellos lleva muchísimo calcio y magnesio. En Torrent pesa mucho esa agua de pozo, y por eso supera incluso a Valencia (42 ºf).</p>
<p>Las urbanizaciones con pozo propio, como Cumbres de Calicanto, están en valores parecidos o mayores.</p>""",
 beber="Sí, cumple la normativa: la dureza no tiene límite sanitario. Su sabor es muy mineral; para beber, mucha gente usa ósmosis inversa o agua embotellada.",
 lavav="El <strong>máximo</strong> de tu aparato (unos 30 ºdH) y revisa a menudo la sal.",
 desc_txt="<strong>Casi siempre compensa</strong>: para 3 personas, un equipo de unos 22 litros de resina. Sin él, el termo y las resistencias se llenan de cal en poco tiempo.",
 extra="<h3>Cuidado con el termo</h3><p>Con más de 50 ºf, vacía el termo eléctrico y revisa el ánodo al menos una vez al año si no tienes descalcificador.</p>"))
