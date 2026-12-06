# Lote de ciudades añadido el 6 dic 2026 (datos SINAC consultados ese día).
# Uso: python3 _fuente/ciudades.py _fuente/ciudades4.py
FECHA_ISO="2026-12-06"; FECHA_TXT="6 de diciembre de 2026"; FECHA_DMY="06/12/2026"
CITIES=[]
CITIES.append(dict(slug="palma-de-mallorca",nombre="Palma de Mallorca",prov="Illes Balears",
 titulo="Dureza del agua en Palma de Mallorca: 25–31 ºf (2026)",
 desc="¿El agua de Palma es dura? Dureza de las redes de EMAYA según el SINAC (2026): entre 25 y 31 ºf en casi toda la ciudad. Qué poner en el lavavajillas y si compensa un descalcificador.",
 resumen=["El agua de Palma es <strong>medianamente dura, casi dura</strong>: <strong>25–26 ºf</strong> en las dos grandes arterias de distribución de EMAYA (Levante y Poniente).","En zonas altas como <strong>Son Gual o Gènova</strong> el último análisis da <strong>31 ºf</strong> (dura), y en una red de Son Vida llega a 38 ºf.","En el lavavajillas, unos <strong>14–17 ºdH</strong>. Un descalcificador es opcional en el centro y suele compensar en las zonas de 30 ºf o más."],
 gestor="EMAYA (Empresa Municipal d'Aigües i Clavegueram)",
 filas=[("Arteria Levante / Son Tugores (Son Ferriol, Coll d'en Rabassa, Can Pastilla, Sant Jordi…)",260,"09/06/2026","52.725 hab. de Palma (16 %) + barrios del Levante"),("Arteria Poniente / Son Anglada (Sant Agustí, La Vileta–Son Rapinya, Gènova…)",250,"11/06/2026","52.725 hab. de Palma (16 %) + barrios del Poniente"),("Red Son Gual",310,"19/05/2026","16.477 hab. (5 %)"),("Red ParcBit",280,"04/06/2026","3.295 hab. (1 %)"),("Red Gènova",310,"18/05/2026","1.286 hab."),("Red Son Vida Bóvedas",380,"05/03/2026","248 hab."),("Red Son Vida Superior",280,"08/06/2026","83 hab.")],
 nota_tabla="Redes de EMAYA que lista el SINAC para el municipio de Palma, con la población que declara cada una. EMAYA registra la dureza en grados franceses; la hemos pasado a mg/L y la hemos comprobado con el calcio y el magnesio del mismo análisis (por ejemplo, 72 mg/L de calcio y 20 de magnesio en Levante equivalen a unos 262 mg/L).",
 porque="""<p>EMAYA abastece Palma mezclando agua de orígenes muy distintos. Según el SINAC, sus redes principales reciben agua de <strong>embalses</strong> (los de Cúber y Gorg Blau, en la Serra de Tramuntana), de <strong>manantiales</strong> y galerías, de unas <strong>treinta captaciones de pozo</strong> y de <strong>agua de mar desalada</strong>.</p>
<p>Mallorca es una isla mayoritariamente caliza: el agua de los pozos y manantiales atraviesa rocas que se disuelven y se carga de calcio y magnesio. El agua desalada, en cambio, sale casi sin minerales (luego se remineraliza). La mezcla de ambas es lo que da los 25–31 ºf actuales; en épocas en que entra más agua desalada, la dureza baja, y cuando pesan más los pozos, sube.</p>""",
 beber="Sí, cumple la normativa. Mucha gente en Mallorca prefiere agua embotellada o filtrada por el sabor, que viene del cloro y de la mineralización, no de un problema sanitario. Una jarra con filtro de carbón quita el sabor a cloro.",
 lavav="Arterias Levante y Poniente: <strong>14 ºdH</strong>. Son Gual, Gènova y ParcBit: <strong>16–17 ºdH</strong>. Son Vida Bóvedas: <strong>21 ºdH</strong>.",
 desc_txt="En las zonas de 25–26 ºf es <strong>opcional</strong>: ayuda a cuidar el termo y la mampara, pero no es imprescindible. En las de 30 ºf o más (Son Gual, Gènova, Son Vida) <strong>suele merecer la pena</strong>, sobre todo con termo eléctrico.",
 extra=""))

CITIES.append(dict(slug="las-palmas-de-gran-canaria",nombre="Las Palmas de Gran Canaria",prov="Las Palmas",
 titulo="Dureza del agua en Las Palmas de Gran Canaria: 5–16 ºf",
 desc="¿El agua de Las Palmas de Gran Canaria es dura? No: casi toda la ciudad recibe agua desalada muy blanda (5–8 ºf). Dureza por redes de EMALSA según el SINAC (2026).",
 resumen=["El agua de Las Palmas de Gran Canaria es <strong>blanda</strong>: <strong>5,3 ºf</strong> en la red Gran Depósito (29 % de la población) y unos 6 ºf en Lomo del Polvo (15 %).","Viene sobre todo de <strong>agua de mar desalada</strong> por ósmosis inversa, que sale casi sin cal.","Más dura, pero todavía <strong>medianamente dura</strong>, en Las Brujas (15,5 ºf) y en barrios altos como El Batán o Lomo Blanco (10–11 ºf). Un descalcificador <strong>no hace falta</strong>."],
 gestor="EMALSA (Emalsa, Empresa Mixta de Aguas de Las Palmas)",
 filas=[("Red Gran Depósito",530,"13/07/2026","87.672 hab. (29 %)"),("Red Las Brujas",1550,"09/02/2026","51.394 hab. (17 %)"),("Red Lomo del Polvo",620,"02/03/2026","45.347 hab. (15 %)"),("Red La Paterna I",800,"02/03/2026","33.255 hab. (11 %)"),("Red Casablanca",570,"22/09/2025","12.093 hab. (4 %)"),("Red Miller",590,"22/09/2025","9.069 hab. (3 %)"),("Red El Batán",1060,"05/10/2026","6.046 hab. (2 %)"),("Red Lomo Blanco",1030,"05/10/2026","3.023 hab. (1 %)"),("Red Ciudad del Campo",970,"14/04/2026","Ciudad del Campo"),("Red Tafira (La Piconera)",720,"13/07/2026","Tafira Alta")],
 nota_tabla="Selección de las redes de EMALSA con más población según el SINAC (la ciudad tiene más de 40 redes). La red de El Toscón, con agua de pozo, da 43,9 ºf, pero abastece a menos de 800 personas.",
 porque="""<p>Gran Canaria tiene muy poca agua dulce, así que la capital se abastece sobre todo de <strong>agua de mar desalada</strong> por ósmosis inversa. Esa agua sale casi sin minerales; se le añade un poco de calcio para que no sea agresiva con las tuberías, pero sigue siendo muy blanda. Por eso las redes que dependen solo de la desaladora (Gran Depósito, Lomo del Polvo, Casablanca…) dan unos 5–6 ºf.</p>
<p>En los barrios altos y en algunas redes del interior, EMALSA mezcla el agua desalada con agua de <strong>pozos, galerías y embalses</strong> de la isla, que atraviesa terrenos volcánicos y lleva más sales. Ahí la dureza sube a 8–16 ºf, que sigue siendo poca cal comparado con la Península.</p>""",
 beber="Sí, cumple la normativa. El agua desalada tiene un sabor neutro; si notas sabor a cloro, deja una jarra abierta en la nevera unas horas o usa un filtro de carbón activado.",
 lavav="Gran Depósito, Lomo del Polvo, Casablanca y Miller: el nivel <strong>más bajo</strong> (3–4 ºdH). Las Brujas: <strong>9 ºdH</strong>. Barrios altos (El Batán, Lomo Blanco, Ciudad del Campo): <strong>5–6 ºdH</strong>.",
 desc_txt="<strong>No hace falta.</strong> Con 5–16 ºf apenas se forma cal; un descalcificador sería un gasto de sal y agua sin beneficio.",
 extra="<h3>Agua muy blanda</h3><p>Con agua desalada hace mucha espuma y cuesta aclarar el jabón: usa algo menos de detergente que lo que indica el envase para agua dura.</p>"))

CITIES.append(dict(slug="bilbao",nombre="Bilbao",prov="Bizkaia",
 titulo="Dureza del agua en Bilbao: 6–10 ºf, agua blanda",
 desc="¿El agua de Bilbao es dura? No: es blanda, entre 6 y 10 ºf según los análisis oficiales por barrios (SINAC / EKUIS). Qué poner en el lavavajillas y por qué no necesitas descalcificador.",
 datos="SINAC (datos de EKUIS, Gobierno Vasco)",
 resumen=["El agua de Bilbao es <strong>blanda</strong>: entre <strong>6 y 10,5 ºf</strong> en las redes de los barrios.","La más blanda es la red <strong>Rekalde–Centro–Casco Viejo</strong> (6 ºf); las zonas altas como Txurdinaga, Otxarkoaga, Peñascal o Begoña rondan los <strong>10 ºf</strong>.","Viene sobre todo de <strong>embalses</strong>, con muy poca cal. Un descalcificador <strong>no hace falta</strong>."],
 gestor="el Consorcio de Aguas Bilbao Bizkaia",
 intro_tabla="En el País Vasco, el SINAC recoge los datos del sistema EKUIS del Gobierno Vasco. Estos son los últimos análisis de dureza que publica para las redes de los barrios de Bilbao (en algunas redes el dato más reciente es de 2022–2024):",
 filas=[("Rekalde – Centro – Casco Viejo",590,"24/04/2023"),("Altamira – Masustegui – Kobetas",830,"07/11/2022"),("Arraiz",850,"14/11/2022"),("Deusto – San Ignacio",830,"22/11/2022"),("Artxanda",860,"05/06/2023"),("Buia",870,"17/10/2022"),("Kastrejana",880,"14/11/2022"),("Canal Miguel de la Vía",880,"07/11/2022"),("San Justo",980,"09/07/2024"),("Begoña – Santutxu",1000,"17/10/2022"),("Begoña – Ciudad Jardín",1010,"22/11/2022"),("Monte Caramelo – Uretamendi",1010,"24/10/2022"),("Peñascal",1030,"17/10/2022"),("Santa Marina",1030,"17/10/2022"),("Txurdinaga – Otxarkoaga",1050,"07/11/2022")],
 nota_tabla="Redes de distribución de Bilbao según el SINAC, con la fecha del último análisis de dureza publicado. Como el agua viene de los mismos embalses desde hace años, la dureza apenas cambia de un año a otro.",
 porque="""<p>Bilbao bebe sobre todo agua de <strong>embalses</strong>: el sistema del Consorcio de Aguas toma agua de los embalses del Zadorra (en Álava) y de otros embalses y manantiales de Bizkaia, y la potabiliza antes de llevarla a la ciudad. Según el SINAC, las redes de Bilbao reciben agua de río o embalse y de manantiales.</p>
<p>Las cuencas de las que sale esa agua tienen mucha lluvia y el agua pasa poco tiempo en contacto con rocas que se disuelven, así que llega con poco calcio y magnesio. Por eso el agua de Bilbao es de las más blandas de España, parecida a la de Madrid o Galicia.</p>""",
 beber="Sí, y es un agua ligera, con poca mineralización. Si notas algo de sabor a cloro, deja una jarra abierta en la nevera unas horas.",
 lavav="Pon el nivel <strong>bajo</strong> de tu lavavajillas: unos <strong>4–6 ºdH</strong>.",
 desc_txt="<strong>No compensa.</strong> Con 6–10 ºf la cal apenas se nota; un descalcificador sería un gasto de sal y agua sin beneficio.",
 extra=""))

CITIES.append(dict(slug="valladolid",nombre="Valladolid",prov="Valladolid",
 titulo="Dureza del agua en Valladolid: 10 ºf, agua blanda (2026)",
 desc="¿El agua de Valladolid es dura? Según el último análisis oficial del SINAC (noviembre de 2026), unos 10 ºf: agua blanda. De dónde viene, lavavajillas y descalcificador.",
 resumen=["El agua de Valladolid es <strong>blanda</strong>: <strong>10 ºf</strong> (100 mg/L) en el último análisis de la red de la ciudad (6 de noviembre de 2026).","Una sola red, gestionada por <strong>Aquavall</strong>, abastece al 100 % de la población.","Deja poca cal: en el lavavajillas basta con unos <strong>6 ºdH</strong> y un descalcificador <strong>no compensa</strong>."],
 gestor="Aquavall",
 filas=[("Red Valladolid (toda la ciudad)",100,"06/11/2026","296.712 hab. (100 %)"),("Urbanización El Pinarillo (pozo propio)",380,"22/10/2026","98 hab.")],
 nota_tabla="Redes que lista el SINAC para el municipio de Valladolid. En la red de la ciudad, el último análisis de calcio y magnesio (14/10/2026) equivale a unos 110 mg/L, coherente con el dato de dureza.",
 porque="""<p>Valladolid se abastece de agua de <strong>río</strong>: Aquavall capta sobre todo agua del Duero, que llega por el Canal del Duero, y tiene además una toma en el Pisuerga; la potabiliza antes de distribuirla. Según el SINAC, la red de la ciudad recibe agua de río o canal y, en menor medida, de un pozo.</p>
<p>El agua de río que llega a Valladolid procede en gran parte de lluvia y nieve de las montañas que rodean la cuenca del Duero y pasa relativamente poco tiempo en contacto con rocas calizas, así que su dureza es moderada. La urbanización El Pinarillo, que tiene pozo propio, es la excepción: allí el agua sube a 38 ºf porque el agua subterránea de la zona sí atraviesa terrenos calizos.</p>""",
 beber="Sí, cumple la normativa y es un agua de mineralización baja. Si notas sabor a cloro, una jarra con filtro de carbón lo quita.",
 lavav="Ciudad: unos <strong>6 ºdH</strong>. El Pinarillo: <strong>21 ºdH</strong>.",
 desc_txt="En la ciudad <strong>no compensa</strong>: con 10 ºf apenas hay cal. En El Pinarillo (38 ºf) sí puede merecer la pena.",
 extra=""))

CITIES.append(dict(slug="vigo",nombre="Vigo",prov="Pontevedra",
 titulo="Dureza del agua en Vigo: 1,5 ºf, de las más blandas",
 desc="¿El agua de Vigo es dura? Al contrario: es de las más blandas de España, 1,5 ºf según el SINAC (2026). Por qué, qué poner en el lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de Vigo es <strong>muy blanda</strong>: <strong>1,5 ºf</strong> (15 mg/L) en la red principal, que abastece a toda la ciudad.","Viene del <strong>embalse de Eiras</strong>, con agua que corre sobre granito y casi no arrastra cal.","En algunas parroquias con traídas propias (Beade, Bembrive) sigue siendo muy blanda (1,7–2,1 ºf); solo la red de Bouciña, con pozos, llega a 9 ºf."],
 gestor="Aqualia (concesionaria del Concello de Vigo)",
 filas=[("Red Casal – Eiras/Zamáns (toda la ciudad)",15,"31/08/2026","201.482 hab. (100 %)"),("Red Beade – Presas",21,"03/08/2026","Beade (Coutada, Gándara…)"),("Red Beade – Quintián",18,"31/08/2026","Beade (Babío, Balde…)"),("Red Bembrive",17,"31/08/2026","Bembrive (Carballal, Mosteiro…)"),("Red Bouciña (pozos y manantial)",93,"22/09/2026","Bouciña")],
 nota_tabla="Redes que lista el SINAC para el municipio de Vigo. Las pequeñas redes de parroquia se abastecen de manantiales o captaciones propias.",
 porque="""<p>Vigo se abastece sobre todo del <strong>embalse de Eiras</strong>, en el río Oitavén, y potabiliza el agua en la planta de O Casal. Toda esa cuenca es de <strong>granito</strong>, una roca que casi no se disuelve, y además llueve mucho: el agua llega con muy poco calcio y magnesio.</p>
<p>Es lo mismo que pasa en casi toda Galicia: el agua es de las más blandas de España. La red de Bouciña es la excepción porque se abastece de pozos, donde el agua pasa más tiempo en contacto con el terreno.</p>""",
 beber="Sí, cumple la normativa y es un agua muy ligera. Con agua tan blanda, si notas sabor suele ser el cloro: deja una jarra abierta en la nevera unas horas.",
 lavav="Pon el nivel <strong>más bajo</strong> de tu lavavajillas (0–1 ºdH). Bouciña: unos <strong>5 ºdH</strong>.",
 desc_txt="<strong>No tiene sentido.</strong> Con 1,5 ºf no hay cal que quitar.",
 extra="<h3>Un detalle con agua tan blanda</h3><p>El agua muy blanda hace mucha espuma y cuesta aclarar el jabón: usa menos detergente del que indica el envase. Si tienes caldera o tuberías de cobre antiguas, no conviene \"ablandarla\" más con ningún equipo.</p>"))

CITIES.append(dict(slug="cordoba",nombre="Córdoba",prov="Córdoba",
 titulo="Dureza del agua en Córdoba: 6 ºf, agua blanda (2026)",
 desc="¿El agua de Córdoba es dura? No: es blanda, unos 6 ºf en la red de la ciudad según el SINAC (septiembre de 2026). Dureza por barriadas, lavavajillas y descalcificador.",
 resumen=["El agua de Córdoba es <strong>blanda</strong>: <strong>6,1 ºf</strong> en la red integrada de la ciudad (septiembre de 2026).","Las barriadas periféricas con red propia de EMACSA (Alcolea, Santa Cruz, Cerro Muriano, Medina Azahara) dan entre 7 y 9 ºf.","La excepción es <strong>Santa María de Trassierra</strong>, que bebe de pozo: 42 ºf (muy dura)."],
 gestor="EMACSA (Empresa Municipal de Aguas de Córdoba)",
 filas=[("Red de Córdoba integrada (ciudad)",610,"14/09/2026","145.040 hab. según el SINAC"),("Alcolea – Los Ángeles",930,"24/08/2026","Alcolea"),("Santa Cruz",850,"25/11/2026","Santa Cruz"),("Carrera del Caballo",790,"21/04/2026","Torreblanca"),("Cerro Muriano",690,"28/09/2026","Cerro Muriano"),("Medina Azahara (manantial)",920,"15/10/2026","Diseminado Medina Azahara"),("Santa María de Trassierra (pozo)",4210,"14/10/2026","Santa María de Trassierra")],
 nota_tabla="Redes de EMACSA que lista el SINAC para el municipio de Córdoba. Hay además pequeñas redes privadas de urbanizaciones (Las Jaras, Campoalegre) con unos 10–11 ºf.",
 porque="""<p>Córdoba se abastece de <strong>embalses de Sierra Morena</strong>, como el de Guadalmellato, que EMACSA potabiliza antes de distribuir. Según el SINAC, la red de la ciudad recibe agua de embalse o canal.</p>
<p>Sierra Morena está formada sobre todo por pizarras, granitos y otras rocas antiguas que apenas se disuelven, así que el agua llega con muy poco calcio y magnesio. Por eso el agua de Córdoba es mucho más blanda que la de otras ciudades andaluzas del valle o de la costa. Santa María de Trassierra es la excepción: se abastece de un pozo cuyo agua sí pasa por terrenos calizos.</p>""",
 beber="Sí, cumple la normativa y es un agua de mineralización baja. Si notas sabor a cloro, una jarra con filtro de carbón lo quita.",
 lavav="Ciudad: <strong>3–4 ºdH</strong> (el nivel más bajo de casi todos los lavavajillas). Barriadas: <strong>4–5 ºdH</strong>. Trassierra: <strong>24 ºdH</strong> o el máximo de tu aparato.",
 desc_txt="En la ciudad <strong>no compensa</strong>: con 6 ºf apenas hay cal. En Santa María de Trassierra (42 ºf) <strong>sí suele merecer la pena</strong>.",
 extra=""))

CITIES.append(dict(slug="a-coruna",nombre="A Coruña",prov="A Coruña",
 titulo="Dureza del agua en A Coruña: 3,3 ºf, muy blanda (2026)",
 desc="¿El agua de A Coruña es dura? No: es muy blanda, 3,3 ºf según el SINAC (junio de 2026). De dónde viene, qué poner en el lavavajillas y por qué no necesitas descalcificador.",
 resumen=["El agua de A Coruña es <strong>muy blanda</strong>: <strong>3,3 ºf</strong> (33 mg/L) en la red de la ciudad (junio de 2026).","Una sola red, la de <strong>A Telva</strong>, abastece al 100 % de la población.","Con tan poca cal, pon el lavavajillas en el nivel más bajo y olvídate del descalcificador."],
 gestor="EMALCSA (Empresa Municipal de Aguas de La Coruña)",
 filas=[("Red La Telva – zona de abastecimiento A Coruña",330,"16/06/2026","214.816 hab. (100 %)")],
 nota_tabla="Red que lista el SINAC para el municipio de A Coruña. El calcio y el magnesio del mismo análisis equivalen a unos 34 mg/L, coherente con el dato de dureza.",
 porque="""<p>A Coruña bebe agua del <strong>río Mero</strong>, embalsada en <strong>Cecebre</strong> y tratada en la potabilizadora de A Telva. La cuenca del Mero está formada por granitos y esquistos, rocas que casi no se disuelven, y en Galicia llueve mucho: el agua llega con muy poco calcio y magnesio.</p>
<p>Es lo que ocurre en casi toda Galicia, donde el agua del grifo es de las más blandas de España.</p>""",
 beber="Sí, cumple la normativa y es un agua muy ligera. Si notas sabor a cloro, deja una jarra abierta en la nevera unas horas.",
 lavav="El nivel <strong>más bajo</strong> de tu lavavajillas: unos <strong>2 ºdH</strong>.",
 desc_txt="<strong>No tiene sentido.</strong> Con 3 ºf no hay cal que quitar.",
 extra="<h3>Un detalle con agua tan blanda</h3><p>Hace mucha espuma y cuesta aclarar el jabón: usa menos detergente del que indica el envase.</p>"))

CITIES.append(dict(slug="granada",nombre="Granada",prov="Granada",
 titulo="Dureza del agua en Granada: 8–12 ºf, agua blanda (2026)",
 desc="¿El agua de Granada es dura? Es blanda: entre 8 y 12 ºf según los últimos análisis oficiales del SINAC (2026), gracias al agua de Sierra Nevada. Lavavajillas y descalcificador.",
 resumen=["El agua de Granada es <strong>blanda a medianamente blanda</strong>: <strong>12 ºf</strong> en el último dato de dureza (junio de 2026) y unos 8 ºf según el calcio y el magnesio de noviembre.","Una sola red de EMASAGRA abastece al 100 % de la ciudad.","Viene sobre todo de <strong>Sierra Nevada</strong>. Deja poca cal y un descalcificador <strong>no compensa</strong>."],
 gestor="EMASAGRA",
 filas=[("Red de distribución Granada – dureza medida",1200,"01/06/2026","230.254 hab. (100 %)"),("Red de distribución Granada – calculada con calcio y magnesio",790,"12/11/2026","230.254 hab. (100 %)")],
 nota_tabla="El SINAC lista una única red para el municipio de Granada. La segunda fila es la dureza equivalente al calcio y el magnesio del análisis más reciente; la diferencia refleja cómo cambia la mezcla de orígenes a lo largo del año.",
 porque="""<p>Granada se abastece sobre todo de agua de <strong>Sierra Nevada</strong>, que llega por los ríos Genil y Aguas Blancas a los embalses de Canales y Quéntar, y se completa con pozos y manantiales de la vega. Según el SINAC, la red recibe agua de embalse, de pozos y de manantiales.</p>
<p>El agua de deshielo de Sierra Nevada atraviesa sobre todo esquistos y otras rocas que se disuelven poco, así que llega con poca cal. Cuando pesan más los pozos de la vega, la dureza sube unos grados.</p>""",
 beber="Sí, cumple la normativa y tiene buena fama por su sabor ligero.",
 lavav="Unos <strong>5–7 ºdH</strong>.",
 desc_txt="<strong>No compensa.</strong> Con 8–12 ºf la cal apenas se nota.",
 extra=""))

CITIES.append(dict(slug="gijon",nombre="Gijón",prov="Asturias",
 titulo="Dureza del agua en Gijón por barrios: 8–12 ºf (2026)",
 desc="¿El agua de Gijón es dura? No: es blanda, entre 8 y 12 ºf según el calcio y el magnesio de los análisis oficiales de cada barrio (SINAC). Lavavajillas y descalcificador.",
 resumen=["El agua de Gijón es <strong>blanda</strong>: entre <strong>8 y 12 ºf</strong> según el barrio.","Centro, El Llano, Natahoyo, La Arena y Contrueces rondan los <strong>11–12 ºf</strong>; La Calzada y Nuevo Roces, unos 8–10 ºf.","Un descalcificador <strong>no compensa</strong>; en el lavavajillas, unos 5–7 ºdH."],
 gestor="EMA (Empresa Municipal de Aguas de Gijón)",
 intro_tabla="En la mayoría de las redes de Gijón el SINAC no publica la dureza directamente, pero sí el calcio y el magnesio. A partir de ellos hemos calculado la dureza equivalente de cada barrio (último análisis disponible):",
 filas=[("Centro",1200,"18/11/2025"),("La Arena",1160,"18/11/2025"),("El Llano",1150,"22/09/2026"),("Natahoyo",1150,"19/08/2025"),("Contrueces",1140,"24/02/2026"),("Nuevo Roces",950,"09/06/2026"),("La Calzada",830,"21/04/2026")],
 nota_tabla="Selección de las redes de EMA Gijón que lista el SINAC (hay más de 40, una por barrio o parroquia). Dureza calculada con la fórmula estándar: Ca × 2,5 + Mg × 4,1. En las parroquias rurales se mueve en el mismo rango (8–12 ºf).",
 porque="""<p>Gijón se abastece de agua de <strong>embalses</strong> del centro de Asturias, a través del Consorcio de Aguas de Asturias, y de <strong>manantiales y pozos</strong> propios. Según el SINAC, las redes de la ciudad reciben agua de embalse, manantial y pozo.</p>
<p>La mayor parte del agua viene de cuencas de montaña con mucha lluvia, donde pasa poco tiempo en contacto con rocas que se disuelven. Por eso llega con poca cal, como en casi todo el norte de España.</p>""",
 beber="Sí, cumple la normativa y es un agua de mineralización baja.",
 lavav="Centro, El Llano, La Arena, Natahoyo: unos <strong>7 ºdH</strong>. La Calzada y Nuevo Roces: <strong>5 ºdH</strong>.",
 desc_txt="<strong>No compensa.</strong> Con 8–12 ºf la cal apenas se nota.",
 extra=""))

# Corrección: en estas fichas los valores de "filas" se escribieron en décimas de ºf; se pasan a mg/L.
for _c in CITIES:
    if _c["slug"] in ("las-palmas-de-gran-canaria","bilbao","cordoba","a-coruna","granada","gijon"):
        _c["filas"]=[(f[0],round(f[1]/10))+tuple(f[2:]) for f in _c["filas"]]
