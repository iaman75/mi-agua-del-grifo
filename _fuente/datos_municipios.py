"""Municipios sin página propia (o con página nueva) consultados en el SINAC el 16 dic 2026.
Lo usan regiones.py (páginas de comunidad) y el hub. v = dureza de la red de referencia en ºf;
calc = True cuando la red no publica la dureza total y la calculamos con calcio y magnesio
(Ca × 2,497 + Mg × 4,118 mg/L de CaCO3)."""
FECHA_ISO = "2026-12-16"; FECHA_TXT = "16 de diciembre de 2026"

# Comunidad de cada ciudad con página propia (datos_ciudades.py)
REGION_CIUDAD = {
 "castellon": "comunitat-valenciana", "valencia": "comunitat-valenciana", "elche": "comunitat-valenciana",
 "alcoy": "comunitat-valenciana", "benidorm": "comunitat-valenciana", "alicante": "comunitat-valenciana",
 "hospitalet-de-llobregat": "cataluna", "barcelona": "cataluna",
 "murcia": "region-de-murcia", "cartagena": "region-de-murcia",
 "albacete": "castilla-la-mancha", "palma-de-mallorca": "illes-balears",
 "santander": "cantabria", "oviedo": "asturias", "gijon": "asturias", "zaragoza": "aragon",
 "almeria": "andalucia", "sevilla": "andalucia", "granada": "andalucia", "malaga": "andalucia", "cordoba": "andalucia",
 "santa-cruz-de-tenerife": "canarias", "las-palmas-de-gran-canaria": "canarias",
 "pamplona": "navarra", "valladolid": "castilla-y-leon", "burgos": "castilla-y-leon",
 "bilbao": "pais-vasco", "san-sebastian": "pais-vasco", "madrid": "comunidad-de-madrid",
 "a-coruna": "galicia", "vigo": "galicia",
}

def M(slug, nombre, prov, reg, v, red, fecha, hab="", txt=None, calc=False, nota=""):
    return dict(slug=slug, nombre=nombre, prov=prov, reg=reg, v=v, red=red, fecha=fecha, hab=hab,
                txt=txt, calc=calc, nota=nota)

MUNIS = [
 # País Vasco (datos EKUIS)
 M("vitoria-gasteiz", "Vitoria-Gasteiz", "Álava", "pais-vasco", 15.6, "Red Vitoria-Gasteiz", "09/09/2024", calc=True),
 M("barakaldo", "Barakaldo", "Bizkaia", "pais-vasco", 11.8, "Barakaldo Centro I y II (49 %)", "09/09/2019"),
 M("getxo", "Getxo", "Bizkaia", "pais-vasco", 8.8, "Getxo casco urbano", "01/07/2019"),
 M("irun", "Irun", "Gipuzkoa", "pais-vasco", 7.5, "Barrios de Irun (Buenavista, Ibaieta, San Marcial…)", "2024", txt="6,5–7,6"),
 # La Rioja y Navarra
 M("logrono", "Logroño", "La Rioja", "la-rioja", 13.9, "Red de Logroño (100 %)", "11/11/2026", calc=True),
 M("tudela", "Tudela", "Navarra", "navarra", 34.0, "Red de Tudela (100 %)", "02/05/2023"),
 # Castilla y León
 M("leon", "León", "León", "castilla-y-leon", 11.4, "Red de León (100 %)", "29/04/2026"),
 M("salamanca", "Salamanca", "Salamanca", "castilla-y-leon", 2.2, "Red de Salamanca (98 %)", "28/09/2026"),
 M("palencia", "Palencia", "Palencia", "castilla-y-leon", 9.0, "Red de Palencia (99 %)", "30/10/2026"),
 M("zamora", "Zamora", "Zamora", "castilla-y-leon", 25.5, "Red de Zamora (100 %)", "26/10/2026"),
 M("segovia", "Segovia", "Segovia", "castilla-y-leon", 1.4, "Zona baja (59 %) y zona alta (31 %)", "04/2026", txt="1,3–1,4"),
 M("avila", "Ávila", "Ávila", "castilla-y-leon", 4.1, "Redes Centro-Norte y Sur", "10/2026", txt="3–4"),
 M("soria", "Soria", "Soria", "castilla-y-leon", 6.2, "Red de Soria (100 %)", "08/09/2026"),
 M("ponferrada", "Ponferrada", "León", "castilla-y-leon", 4.7, "Red principal (90 %)", "30/11/2026"),
 # Castilla-La Mancha
 M("toledo", "Toledo", "Toledo", "castilla-la-mancha", 13.6, "Red Toledo (50 %); red Abadía, 2,8 ºf (49 %)", "29/10/2026", txt="3–14"),
 M("guadalajara", "Guadalajara", "Guadalajara", "castilla-la-mancha", 5.8, "Red Pedrosa y resto de redes", "2026", txt="5–6"),
 M("ciudad-real", "Ciudad Real", "Ciudad Real", "castilla-la-mancha", 15.0, "Red de Ciudad Real", "24/11/2026"),
 M("talavera-de-la-reina", "Talavera de la Reina", "Toledo", "castilla-la-mancha", 3.7, "Red de Talavera (100 %)", "19/10/2026"),
 # Extremadura
 M("badajoz", "Badajoz", "Badajoz", "extremadura", 4.4, "Red de Badajoz (100 %)", "25/08/2026"),
 M("caceres", "Cáceres", "Cáceres", "extremadura", 5.2, "Red de Cáceres (100 %)", "14/04/2026"),
 M("merida", "Mérida", "Badajoz", "extremadura", 15.3, "Red de Mérida (100 %)", "21/09/2026"),
 # Andalucía
 M("jerez-de-la-frontera", "Jerez de la Frontera", "Cádiz", "andalucia", 21.0, "Red de Jerez (100 %)", "04/11/2026"),
 M("cadiz", "Cádiz", "Cádiz", "andalucia", 20.8, "Red de abastecimiento de Cádiz", "08/09/2026"),
 M("algeciras", "Algeciras", "Cádiz", "andalucia", 5.6, "Red de Algeciras (100 %)", "26/10/2026"),
 M("huelva", "Huelva", "Huelva", "andalucia", 4.8, "Red zona Huelva (100 %)", "23/09/2026"),
 M("jaen", "Jaén", "Jaén", "andalucia", 33.2, "Red de Jaén (100 %)", "22/09/2026"),
 M("marbella", "Marbella", "Málaga", "andalucia", 18.1, "Red Marbella; San Pedro y Guadalmina, 47–64 ºf", "09/11/2026"),
 M("dos-hermanas", "Dos Hermanas", "Sevilla", "andalucia", 11.0, "Red de Dos Hermanas (95 %)", "14/04/2026"),
 # Aragón
 M("huesca", "Huesca", "Huesca", "aragon", 19.4, "Red de Huesca (100 %)", "06/08/2026"),
 # Lote 2 (consulta del 16 dic 2026, noche)
 M("teruel", "Teruel", "Teruel", "aragon", 28.0, "Red zona Teruel (92 %)", "01/12/2025"),
 M("cuenca", "Cuenca", "Cuenca", "castilla-la-mancha", 40.8, "Redes de la ciudad (Castillo, Villarromán, San Pedro…)", "2026", txt="33–50"),
 M("aviles", "Avilés", "Asturias", "asturias", 9.8, "Red Lleda (51 %)", "12/05/2026"),
 M("ibiza", "Eivissa (Ibiza)", "Illes Balears", "illes-balears", 4.8, "Red principal de Eivissa (95 %)", "22/09/2026"),
 M("mahon", "Maó (Mahón)", "Illes Balears", "illes-balears", 33.0, "Redes Turó, Malbuger y Favàritx", "11/2026", txt="32–34"),
 M("torrelavega", "Torrelavega", "Cantabria", "cantabria", 14.1, "Red de Torrelavega (100 %)", "08/07/2026"),
 M("badalona", "Badalona", "Barcelona", "cataluna", 11.7, "Zona D (53 %); zona E, 19,5 ºf (43 %)", "2025–2026", txt="11,7–19,5"),
 M("telde", "Telde", "Las Palmas", "canarias", 5.4, "Red Lomo Pollo II; Nareas–La Garita, 9,2 ºf", "08/2026", txt="5–9"),
 M("la-laguna", "San Cristóbal de La Laguna", "Santa Cruz de Tenerife", "canarias", 24.2, "Red Los Baldíos (49 %); Mesa Mota–Vega Lagunera, 17,3 ºf (30 %)", "19/10/2026", txt="17–26"),
 M("sabadell", "Sabadell", "Barcelona", "cataluna", 27.4, "Red CASSA-Sabadell; Ripoll–Can Armengol, 15,7 ºf", "2026", txt="16–27"),
 M("terrassa", "Terrassa", "Barcelona", "cataluna", 22.0, "Terrassa Llobregat, casco urbano (93 %)", "19/10/2026"),
 M("mataro", "Mataró", "Barcelona", "cataluna", 22.8, "Depósito Rocablanca (42 %); Aigües del Ter, 19,5 ºf (28 %)", "02/11/2026", txt="20–25"),
 M("tarragona", "Tarragona", "Tarragona", "cataluna", 38.1, "Red del casco (100 %)", "25/09/2026"),
 M("reus", "Reus", "Tarragona", "cataluna", 48.2, "Red de Reus (100 %)", "10/11/2026"),
 M("lleida", "Lleida", "Lleida", "cataluna", 16.6, "Red Lleida–Mancomunitat de Pinyana (100 %)", "18/05/2026"),
 M("girona", "Girona", "Girona", "cataluna", 17.6, "Red de Girona (100 %)", "19/10/2026"),
 M("torrevieja", "Torrevieja", "Alicante", "comunitat-valenciana", 26.6, "Red de Torrevieja (100 %)", "13/10/2026"),
 M("orihuela", "Orihuela", "Alicante", "comunitat-valenciana", 31.2, "Orihuela 1 (10,8 ºf) y Orihuela 2–Dehesa de Campoamor (31,2 ºf)", "10/2026", txt="11–31"),
 M("elda", "Elda", "Alicante", "comunitat-valenciana", 38.4, "Red de Elda (100 %)", "20/10/2026"),
 M("gandia", "Gandia", "Valencia", "comunitat-valenciana", 18.0, "Red Gandia 1 (62 %) y Playas–Grao (38 %)", "22/07/2025", txt="18–19", nota="El SINAC publica la dureza de estas redes en ºf; el calcio y el magnesio del mismo análisis dan 17–23 ºf."),
 M("sagunto", "Sagunto", "Valencia", "comunitat-valenciana", 40.0, "Red Sagunto 1 (90 %)", "16/11/2026"),
 M("torrent", "Torrent", "Valencia", "comunitat-valenciana", 53.4, "Casco urbano y Vedat (100 %)", "06/10/2026"),
 M("santiago-de-compostela", "Santiago de Compostela", "A Coruña", "galicia", 3.2, "Red Santiago I (60 %)", "06/10/2026"),
 M("lugo", "Lugo", "Lugo", "galicia", 4.3, "Red de Lugo (100 %)", "28/09/2026"),
 M("ourense", "Ourense", "Ourense", "galicia", 2.7, "Red de Ourense (65 %)", "18/08/2026"),
 M("pontevedra", "Pontevedra", "Pontevedra", "galicia", 1.0, "Red de Pontevedra (100 %)", "14/10/2026", txt="1,0", calc=True),
 M("ferrol", "Ferrol", "A Coruña", "galicia", 3.0, "Red de Emafesa (93 %)", "08/09/2026"),
 M("mostoles", "Móstoles", "Madrid", "comunidad-de-madrid", 7.6, "Red de Móstoles, Canal de Isabel II (94 %)", "27/05/2026"),
 M("alcala-de-henares", "Alcalá de Henares", "Madrid", "comunidad-de-madrid", 6.9, "Red de Alcalá (99 %)", "23/09/2026"),
 M("fuenlabrada", "Fuenlabrada", "Madrid", "comunidad-de-madrid", 4.4, "Red de Fuenlabrada, Canal de Isabel II (86 %)", "30/06/2026"),
 M("getafe", "Getafe", "Madrid", "comunidad-de-madrid", 4.6, "Red de Getafe, Canal de Isabel II (82 %)", "17/06/2026"),
 M("leganes", "Leganés", "Madrid", "comunidad-de-madrid", 3.4, "Red de Leganés, Canal de Isabel II (93 %)", "28/10/2026"),
 M("lorca", "Lorca", "Murcia", "region-de-murcia", 37.0, "Red del casco urbano", "01/07/2026"),
 M("molina-de-segura", "Molina de Segura", "Murcia", "region-de-murcia", 37.9, "Red de Molina (100 %)", "02/09/2026"),
 M("calahorra", "Calahorra", "La Rioja", "la-rioja", 19.7, "Red de Calahorra (100 %)", "22/09/2026"),
 M("arnedo", "Arnedo", "La Rioja", "la-rioja", 20.9, "Red de Arnedo (100 %)", "01/09/2026"),
 M("haro", "Haro", "La Rioja", "la-rioja", 12.5, "Red de Haro", "02/07/2026"),
 M("estella", "Estella-Lizarra", "Navarra", "navarra", 27.4, "Red de Estella (manantial)", "24/11/2026"),
 M("tafalla", "Tafalla", "Navarra", "navarra", 19.8, "Red de Tafalla (91 %)", "13/04/2026"),
 M("laredo", "Laredo", "Cantabria", "cantabria", 11.8, "Puebla Vieja y zona Puntal", "12/05/2026"),
 M("castro-urdiales", "Castro-Urdiales", "Cantabria", "cantabria", 26.0, "Red Castro Occidental (13,9 ºf) y Oriental (26 ºf)", "20/07/2026", txt="14–26"),
 M("camargo", "Camargo", "Cantabria", "cantabria", 20.2, "Red Camargo", "27/07/2026"),
 M("plasencia", "Plasencia", "Cáceres", "extremadura", 1.5, "Red de Plasencia (100 %)", "05/10/2026"),
 M("almendralejo", "Almendralejo", "Badajoz", "extremadura", 9.4, "Red de Almendralejo (100 %)", "27/11/2023"),
 M("don-benito", "Don Benito", "Badajoz", "extremadura", 10.0, "Red de Don Benito (100 %)", "06/07/2026"),
 M("calatayud", "Calatayud", "Zaragoza", "aragon", 28.9, "Red de Calatayud (97 %)", "19/08/2026"),
 M("monzon", "Monzón", "Huesca", "aragon", 14.0, "Red de Monzón", "23/11/2026"),
 M("ejea-de-los-caballeros", "Ejea de los Caballeros", "Zaragoza", "aragon", 15.7, "Red de Ejea (100 %)", "06/10/2026"),
 M("siero", "Siero", "Asturias", "asturias", 10.1, "Red 1: Pola de Siero, Lugones, El Berrón…", "18/08/2026"),
 M("langreo", "Langreo", "Asturias", "asturias", 10.0, "Red general de Langreo (90 %)", "30/06/2026"),
 M("mieres", "Mieres", "Asturias", "asturias", 12.6, "Red Mieres y otras (100 %)", "10/11/2026"),
 M("yecla", "Yecla", "Murcia", "region-de-murcia", 33.5, "Red de Yecla (90 %)", "19/10/2026"),
 M("aguilas", "Águilas", "Murcia", "region-de-murcia", 6.1, "Casco urbano (85 %)", "15/07/2026"),
]
