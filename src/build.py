import re,json,html
from calcs import CALC,html_
SRC={
'ifa':('https://snifa.sma.gob.cl/General/Descargar/1104458097','SMA. Informe de fiscalización DFZ-2026-3207-XIII-RCA','16 de diciembre de 2026, 161 páginas en el PDF.'),
'sma':('https://snifa.sma.gob.cl/General/Descargar/2060100101657','SMA. Formulación de cargos, Res. Ex. N°1, Rol D-310-2026','17 de diciembre de 2026, 58 páginas.'),
'mut':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte diario de medidas urgentes y transitorias, 19 de diciembre','19 de diciembre de 2026, 23 páginas. Archivo: Reporte diario MUT Res 3291-2026 SMA.pdf. Los informes de laboratorio están en sus anexos 1 y 2.'),
'bal':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte de balance hídrico diario','19 de diciembre de 2026, 18 páginas. Archivo: Reporte Balance Hidrico Diario 19-12-2026.pdf.'),
'm02':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte diario N°1 de medidas urgentes y transitorias, 2 de diciembre','Incluye la carta conductora y la planilla de flujos del 1 de diciembre.'),
'm05':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte diario de medidas urgentes y transitorias, 5 de diciembre','12 páginas. Sus caudales del 3 al 5 de diciembre se corrigieron después.'),
'm22':('https://snifa.sma.gob.cl/General/Descargar/2071200009413','Anglo American Sur. Reporte diario de medidas urgentes y transitorias, 22 de diciembre','23 páginas. Los informes de laboratorio están en sus anexos 1 y 2.'),
'm23':('https://snifa.sma.gob.cl/General/Descargar/2071400009425','Anglo American Sur. Reporte diario de medidas urgentes y transitorias, 23 de diciembre','23 páginas. Los informes de laboratorio están en sus anexos 1 y 2.'),
'mem':('https://snifa.sma.gob.cl/General/Descargar/2061200101769','SMA. Memorándum DSC N°679, solicita medidas provisionales','19 de diciembre de 2026, 9 páginas. Documento escaneado.'),
'm20':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte diario de medidas urgentes y transitorias, 20 de diciembre','25 páginas. Los informes de laboratorio están en sus anexos 1 y 2.'),
'm21':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte diario de medidas urgentes y transitorias, 21 de diciembre','23 páginas. Rectifica el reparto entre PLS y neutralizada del día anterior.'),
'cop':('https://snifa.sma.gob.cl/General/Descargar/1107458100','Anglo American Sur. Control de pH y conductividad de Operaciones STP, Anexo 9.1','25 de noviembre a 4 de diciembre de 2026. Mediciones manuales de la empresa, sin laboratorio. Está en el Anexo 2 del informe de fiscalización.'),
'tel':('https://snifa.sma.gob.cl/General/Descargar/1107458100','Anglo American Sur. Telemetría 2026 de la estación Paso Marchant, Anexo 2 del punto 11','Datos cada 30 minutos, hasta el 1 de diciembre de 2026. Está en el Anexo 2 del informe de fiscalización.'),
'etf':('https://snifa.sma.gob.cl/General/Descargar/1107458100','Laboratorio CEA (acreditado). Informes de los ríos y esteros, Anexos 8.1 y 8.2','Muestras del 3 al 30 de noviembre de 2026. Está en el Anexo 2 del informe de fiscalización.'),
'i26':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Respuesta al acta de inspección del 26 de noviembre','25 páginas. Anexo 2 del informe de fiscalización.'),
'i12':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Respuesta al acta de inspección del 1 de diciembre','34 páginas. Anexo 3 del informe de fiscalización.'),
'i03':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Respuesta al acta de inspección del 3 de diciembre','10 páginas. Anexo 4 del informe de fiscalización.'),
'e54':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Resumen de la falla eléctrica, Anexo 5.4','4 páginas. Está en el Anexo 2 del informe de fiscalización.'),
'inc':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Reporte de contingencia, 25 de noviembre','4 páginas. Anexo 6 del informe de fiscalización.'),
'aa':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Aguas Andinas. Consolidado de datos del río Mapocho y San Enrique','18 al 30 de noviembre de 2026. Anexo 8 del informe de fiscalización, archivo A3.'),
'wsp':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','WSP para Anglo American Sur. Pronóstico de deshielo, Botadero San Francisco','17 de diciembre de 2026, 27 páginas. Anexo 6 del reporte del 21 de diciembre.'),
'wspx':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','WSP para Anglo American Sur. Planilla de resultados del pronóstico de caudales','Anexo 6 del reporte del 21 de diciembre. Incluye registros de 2022 a 2024.'),
'uc':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Centro de Cambio Global UC para Anglo American Sur. Duración del deshielo','10 de diciembre de 2026, 128 páginas. Anexo 6 del reporte del 21 de diciembre.'),
'balx':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Planilla del balance hídrico con datos horarios PI','24 de noviembre a 21 de diciembre de 2026. Archivos: Balance diario BSF.xlsx del 19 y del 21 de diciembre.'),
'efe':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','ECOS para Anglo American Sur. Evaluación de efectos del 25 de noviembre, Anexo 12 c','Diciembre de 2026, 47 páginas. Archivo: PROY-1023_Anexo_12c_Evaluacion_Efectos_Req12_SMA_RevC.pdf.'),
'turno':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Registro de turno de la Planta de Cátodos, 25 de noviembre','2 páginas. Anexo 12.4.'),
'lab':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Laboratorio CEA (acreditado). Informes de PLS y agua neutralizada','Muestras del 3 al 9 de diciembre de 2026, 14 informes entre el 66967 y el 68933. Anexo 3 de la respuesta 12 b.'),
'pvo':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Programa de vigilancia operacional','19 de diciembre de 2026. Archivo: Programa_Vigilancia_Operacional_Formato_AA.pdf.'),
'plan':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Plan de emergencia PNP.DLBPLSTP.1009, versión 3.1','Vigente desde el 1 de octubre de 2024, 15 páginas.'),
'acta':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','SMA. Acta de inspección del 11 de diciembre','8 páginas. Archivo: Acta-IA-Los-Bronces-11-12-2026.pdf.'),
'r3375':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','SMA. Res. Ex. N°3375 y respuesta de la empresa','10 de diciembre de 2026, 4 y 2 páginas. La página citada es de la resolución.'),
'r6h':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Reporte de las 23:00 del 13 de diciembre','Reporte de cada 6 horas a la SMA.'),
'a12':('https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797','Anglo American Sur. Anexo 12 a, respuesta al requerimiento 12','Diciembre de 2026.'),
'met':('https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','Anglo American Sur. Reporte meteorológico del 19 de diciembre, 17:30','2 páginas. Archivo: 191226_1730.pdf.'),
'gob':('https://www.gob.cl/reportemapocho/','Gobierno de Chile. Reporte Mapocho','Copia en PDF del 25 de diciembre de 2026, 13 páginas. La página se actualiza a diario.'),
'g26':('https://www.gob.cl/reportemapocho/','Gobierno de Chile. Reporte Mapocho, 26 de diciembre','La página se actualiza a diario. Se leyó el 26 de diciembre de 2026.'),
'v24':('https://www.youtube.com/watch?v=zm6C4p6Rgs4','Gobierno de Chile. Vocería de emergencia, 24 de diciembre','Video de 42 minutos. Se leyó la transcripción automática. Se cita el minuto.'),
'v25':('https://www.youtube.com/watch?v=TmI2OAChhLA','Gobierno de Chile. Vocería de emergencia, 25 de diciembre','Video de 34 minutos. Se leyó la transcripción automática. Se cita el minuto.'),
'v26':('https://www.youtube.com/watch?v=ZDoZjL7_Hf0','Gobierno de Chile. Vocería de emergencia, 26 de diciembre','Video de 50 minutos. Se leyó la transcripción automática. Se cita el minuto.'),
'cer':('https://causas.tribunalambiental.cl/causas/401120/ver','Segundo Tribunal Ambiental. Certificado que autoriza extender la detención, Rol S-87-2026','26 de diciembre de 2026, 1 página, foja 106 del expediente.'),
'aut':('https://causas.tribunalambiental.cl/causas/401120/ver','Segundo Tribunal Ambiental. Autoriza la detención por 10 días, Rol S-87-2026','21 de diciembre de 2026, 7 páginas, fojas 34 a 40 del expediente.'),
'lob':('https://causas.tribunalambiental.cl/causas/401120/ver','Municipalidad de Lo Barnechea. Solicitud para participar en la causa, Rol S-87-2026','26 de diciembre de 2026, 10 páginas, fojas 96 a 105 del expediente. No se leyeron sus anexos.'),
'ren':('https://causas.tribunalambiental.cl/causas/401120/ver','SMA. Solicitud para renovar la detención, Rol S-87-2026','26 de diciembre de 2026, 15 páginas, fojas 41 a 55 del expediente. No se leyeron sus anexos.'),
'cau':('https://causas.tribunalambiental.cl/causas/401146/ver','Segundo Tribunal Ambiental. Medidas cautelares, Rol D-100-2026','24 de diciembre de 2026, 8 páginas, fojas 3170 a 3177 del expediente.'),
'dda':('https://causas.tribunalambiental.cl/causas/401146/ver','Segundo Tribunal Ambiental. Admite la demanda del Estado, Rol D-100-2026','24 de diciembre de 2026, 3 páginas, fojas 4149 a 4151 del expediente.'),
'an6':('https://chile.angloamerican.com/es-es/medios/noticias/pr-2026/2026-12-26','Anglo American. Estabilidad física del tranque Pérez Caldera','26 de diciembre de 2026. Datos al 25 de diciembre.'),
'an7':('https://chile.angloamerican.com/es-es/medios/noticias/pr-2026/2026-12-26a','Anglo American. Coordinación con el gobierno','26 de diciembre de 2026, segundo comunicado del día.'),
'elm':('https://www.elmostrador.cl/noticias/pais/2026/12/26/ministro-mas-llega-a-tranque-perez-caldera-y-militares-instalaran-puesto-de-mando-en-los-bronces/','El Mostrador. Visita del ministro de Minería a Los Bronces','26 de diciembre de 2026. Se leyó un resumen.'),
'acl':('https://snifa.sma.gob.cl/General/Descargar/2070700009420','SMA. Rechaza la solicitud de aclaración de la Res. Ex. N°3473','23 de diciembre de 2026, 10 páginas.'),
'c24':('https://snifa.sma.gob.cl/General/Descargar/2071300009426','Anglo American Sur. Carta que complementa la del 21 de diciembre','24 de diciembre de 2026, 8 páginas. Datos al 23 de diciembre.'),
'r09':('https://snifa.sma.gob.cl/General/Descargar/2073300009422','SMA. Res. Ex. N°3509, Aguas Cordillera como parte interesada','23 de diciembre de 2026, 7 páginas. Resume la solicitud de la sanitaria, del 16 de diciembre.'),
'res':('https://snifa.sma.gob.cl/General/Descargar/2061200101770','SMA. Medidas provisionales, Res. Ex. N°3473','19 de diciembre de 2026.'),
'sng':('https://www.sernageomin.cl/con-equipos-permanentes-en-los-bronces-ministerio-de-mineria-y-sernageomin-dan-plazo-hasta-el-22-de-diciembre-para-cumplir-medidas/','Sernageomin. Resumen de fiscalizaciones y exigencias','19 de diciembre de 2026.'),
'cap':('https://snifa.sma.gob.cl/General/Descargar/2071100009409','Anglo American Sur. Carta a la SMA sobre capacidad de almacenamiento','21 de diciembre de 2026.'),
'ag24':('https://chile.angloamerican.com/es-es/medios/noticias/pr-2026/2026-12-24','Anglo American. Actualización Los Bronces','24 de diciembre de 2026.'),
'oli':('https://gaolivaresm.github.io/mapocho-2026/','G. A. Olivares. Balance de masa y pronóstico, versión 1','Datos al 24 de diciembre de 2026. Estudio independiente, sin revisión de pares. Incluye las series de la DGA. Datos y código en github.com/gaolivaresm/mapocho-2026.'),
'csv':('https://alertasanitaria.cl/data/mediciones.csv','Alerta Sanitaria. Tabla de análisis de laboratorio','Proyecto ciudadano que recopila los anexos de la empresa. Las muestras del 19 de diciembre coinciden con los informes originales. Las demás no se verificaron.'),
'bcn':('https://www.bcn.cl/leychile/navegar?idNorma=197226','Ministerio de Salud. Reglamento de los servicios de agua destinados al consumo humano, Decreto 735','Su artículo 8 fija 0,1 mg/L como máximo de manganeso.'),
'red':('https://www.redimin.cl/gobierno-buscara-prolongar-por-30-dias-la-paralizacion-de-los-bronces-y-evalua-asistencia-internacional-para-recuperar-el-mapocho','Redimin. Solicitud para prolongar la detención de Los Bronces','25 de diciembre de 2026.'),
'mdpi':('https://www.mdpi.com/2073-4441/10/4/516','Water, 10(4), 516. Confluencia Yerba Loca y San Francisco','Artículo científico, 2018. Se leyó el resumen.'),
'usbm':('https://stacks.cdc.gov/view/cdc/219736','U.S. Bureau of Mines. Estabilidad de lodos de drenaje minero con manganeso','Se leyó un extracto.'),
'gore':('https://www.gobiernosantiago.cl/2026/12/15/informe-del-gobierno-de-santiago-revela-que-el-manganeso-en-el-rio-mapocho-alcanzo-casi-94-veces-el-limite-para-riego/','Gobierno de Santiago. Análisis del 4 de diciembre','15 de diciembre de 2026.'),
'dsc':('https://eldesconcierto.cl/reportajes/antes-del-ultimo-derrame-los-bronces-sernageomin-registro-otra-descarga-afluente-del-mapocho-y-alerto-riesgo-rebalse-del-tranque-n5465073','El Desconcierto. Acta de Sernageomin del 18 de diciembre','Medio de prensa.'),
'lt':('https://www.latercera.com/nacional/noticia/sernageomin-ordena-clausura-temporal-de-los-bronces-hasta-que-cumpla-exigencias-solicitadas/','La Tercera. Clausura temporal de Los Bronces','23 de diciembre de 2026.'),
'df':('https://www.df.cl/empresas/mineria/sernageomin-decreta-clausura-de-los-bronces-ministro-mas-dijo-que-no-se','Diario Financiero. Suspensión por 15 días hábiles','24 de diciembre de 2026.'),
'bbio':('https://www.biobiochile.cl/especial/bbcl-investiga/noticias/articulos/2026/12/17/los-bronces-arriesga-clausura-sma-formula-cargo-gravisimo-a-anglo-american-tras-derrame-minero.shtml','BioBioChile. Formulación de cargos','17 de diciembre de 2026.'),
'uch':('https://agronomia.uchile.cl/noticias/248759/descargas-de-los-bronces-al-rio-mapocho-implicancias-para-la-agricultura-','Universidad de Chile, Ciencias Agronómicas. Descargas de Los Bronces al río Mapocho','22 de diciembre de 2026. Se leyó un extracto.'),
'dfc':('https://www.df.cl/empresas/mineria/los-bronces-cronologia-de-las-fallas-riesgos-y-posibles-sanciones','Diario Financiero. Cronología, riesgos y fechas que vienen','23 de diciembre de 2026.'),
'sen':('https://www.latercera.com/politica/noticia/los-bronces-senado-aprueba-por-unanimidad-acuerdo-que-pide-al-presidente-kast-exigir-reparacion-ambiental-e-indemnizaciones-a-los-afectados/','La Tercera. Acuerdo del Senado sobre Los Bronces','23 de diciembre de 2026. Pide el informe en 15 días corridos.'),
'adm':('https://aguadelmapocho.com/','¿Puedo usar el agua del Mapocho? Recopilación de fuentes','Página de un particular. Cita al director de Obras Hidráulicas, 22 de diciembre.'),
'ciper':('https://www.ciperchile.cl/2026/12/23/sma-confirma-que-investiga-a-anglo-american-por-contaminacion-de-agua-con-arsenico-y-manganeso-en-2025/','CIPER. Informe de la DGA de 2025','23 de diciembre de 2026.')}
K=dict(e='empresa',a='autoridad',r='permiso',n='norma',m='medido',x='estimado',p='prensa',t='estudio')
num={}
used=set()
def no(k): return num.setdefault(k,len(num)+1)
KN=dict(e='Empresa',a='Autoridad',r='Permiso',n='Norma',m='Medición',x='Estimación de terceros',p='Prensa',t='Estudio')
def chip(m):
    s=m.group(1)
    if s[0]=='c' and s[1:2] in('','|'): return f'<a class="r" href="#fuentes" data-c="{html.escape(s[2:] or "Operación con las cifras citadas.")}" aria-label="Ver cálculo">[c]</a>'
    if s[:2]=='k:':
        assert s[2:] in CALC,s; used.add(s[2:]); return f'<a class="r" href="#fuentes" data-q="{s[2:]}" aria-label="Ver cálculo: {CALC[s[2:]][0]}">[c]</a>'
    if s in('FUENTES','GLOSARIO','SCENE'): return m.group(0)
    if s[0]=='#': return 'F%d'%no(s[1:])
    f,pg,k=s.split(':'); n=no(f); lbl=pg.replace(',',', ')
    return f'<a class="r" href="#f{n}" data-k="{KN[k]}" data-p="{lbl}" aria-label="Fuente {n}, {KN[k].lower()}{(", minuto "+pg[4:] if pg.startswith("min") else ", página "+lbl) if pg else ""}">[{n}]</a>'
# Términos: patrón, definición y alcance. a: cada sección y episodio. s: cada sección. p: una vez en la página
TERMS={
'PLS':(r'PLS','Líquido ácido que escurre del botadero, con cobre, manganeso y otros metales disueltos. La sigla viene de pregnant leach solution.','a'),
'SMA':(r'SMA','Superintendencia del Medio Ambiente. Fiscaliza los permisos ambientales y puede sancionar.','a'),
'DGA':(r'DGA','Dirección General de Aguas. Mide y fiscaliza los ríos.','a'),
'Sernageomin':(r'Sernageomin','Servicio Nacional de Geología y Minería. Fiscaliza la seguridad de las minas.','a'),
'Refino':(r'[Rr]efino','Líquido ácido que queda después de sacarle el cobre. Vuelve al botadero.','a'),
'Solución neutralizada':(r'[Ss]olución neutralizada|[Nn]eutralizada|agua tratada','Líquido tratado con cal para bajar su acidez. Conserva manganeso y otros metales disueltos.','a'),
'Botadero':(r'[Bb]otadero','Cerro de roca con poco cobre, apilada. Aquí se riega con ácido para disolver el metal.','a'),
'Clarificador':(r'[Cc]larificador','Estanque ancho donde los sólidos caen al fondo y el agua tratada sale por arriba.','a'),
'Muro Cut Off':(r'muro Cut Off','Muro en la quebrada, bajo el botadero. Recoge lo que las piscinas no captan. Es la última barrera antes del río.','a'),
'Reactor':(r'[Rr]eactor(?:es)?\b','Estanque con agitador donde el líquido ácido se mezcla con cal.','a'),
'Sentina':(r'[Ss]entina','Estación de bombeo que recibe el agua tratada y la envía a la Romana.','a'),
'Romana':(r'Romana','Estación de bombeo que impulsa el agua hasta el Embalse Los Bronces.','a'),
'Embalse Los Bronces':(r'[Ee]mbalse(?: Los Bronces)?\b','Embalse de la mina, junto al rajo. Guarda agua para el proceso y es el destino normal del agua tratada.','a'),
'Tranque Las Tórtolas':(r'(?:[Tt]ranque )?Las Tórtolas','Tranque de relaves de la mina, en la comuna de Colina. Recibe la pulpa de yeso por tubería. Un tranque es un depósito cerrado por un muro.','a'),
'Tranque Pérez Caldera':(r'(?:[Tt]ranque )?Pérez Caldera','Tranque de relaves junto al río San Francisco. Se usó como destino de emergencia. Un tranque es un depósito cerrado por un muro.','a'),
'Los Machos':(r'(?:[Qq]uebrada |[Cc]anal )?Los Machos','Quebrada con agua de deshielo limpia, al sur del botadero. Un canal debe desviarla para que no lo toque.','a'),
'Pulpa de yeso':(r'[Pp]ulpa(?: de yeso)?\b|descarga yeso','Mezcla de agua y sólidos que se forma al tratar el líquido con cal. Contiene yeso y metales.','a'),
'San Enrique':(r'San Enrique','Toma de agua potable de Aguas Andinas en el Mapocho, en Lo Barnechea, 32 km bajo la descarga.','a'),
'Paso Marchant':(r'Paso Marchant','Estación de medición en el río San Francisco, 8 km bajo la descarga.','a'),
'Los Almendros':(r'Los Almendros','Estación de medición en el río Mapocho, a la entrada de Santiago.','a'),
'Yerba Loca':(r'(?:[Ee]stero )?Yerba Loca','Estero que se une al San Francisco 19 km bajo la descarga. No recibe la descarga y sirve de comparación.','a'),
'Estero Dolores':(r'(?:[Ee]stero )?Dolores(?! Involucrado)','Estero, o curso de agua menor, que forma el río San Francisco. Pasa aguas arriba de la planta.','a'),
'Túnel Dolores':(r'[Tt]únel Dolores','Túnel por donde pasan las dos tuberías que llevan agua tratada al embalse.','a'),
'VTO':(r'VTO','Punto de muestreo de la empresa en el río San Francisco, 0,7 km bajo la descarga.','a'),
'Piscinas':(r'[Pp]iscinas(?: de PLS)?\b(?! 2)','Dos estanques abiertos, N°2 y N°3, que guardan el PLS. Juntas tienen capacidad para unos 86.000 m³.','a'),
'Planta de cátodos':(r'[Pp]lanta de [Cc]átodos','Edificio donde se saca el cobre del PLS y se deposita en placas, llamadas cátodos.','a'),
'Planta de neutralización':(r'[Pp]lanta de [Nn]eutralización','Reactores y clarificador. Trata con cal el líquido que sobra.','a'),
'Bombas de refino':(r'[Bb]ombas de refino','Devuelven el refino a la parte alta del botadero.','a'),
'Río San Francisco':(r'[Rr]ío San Francisco','Nace junto a la planta y recibe la descarga. Más abajo se une al río Molina y forma el Mapocho.','a'),
'Río Molina':(r'(?:[Rr]ío )?Molina\b','Río que se une al San Francisco. De esa unión nace el Mapocho.','s'),
'Río Mapocho':(r'[Rr]ío Mapocho','Río que cruza Santiago y desemboca en el Maipo.','s'),
'Quebrada Valenzuela':(r'[Qq]uebrada Valenzuela','Quebrada 2 km al sur de la planta, junto a la canaleta que va al tranque Pérez Caldera.','a'),
'Quebrada':(r'[Qq]uebradas?\b(?! Los| Valenzuela)','Valle angosto por donde baja agua, a veces solo con lluvia o deshielo.','s'),
'Tranque':(r'[Tt]ranques?\b(?! Las| Pérez)','Depósito cerrado por un muro donde la mina guarda relaves.','s'),
'Relaves':(r'[Rr]elaves','Mezcla de roca molida y agua que queda después de sacar el mineral.','s'),
'Canaleta':(r'[Cc]analetas?\b','Canal angosto por donde el líquido corre por su propio peso.','a'),
'Diques':(r'[Dd]iques?\b','Muros bajos de tierra que contienen líquido.','a'),
'Lixiviación':(r'[Ll]ixiviación','Riego de la roca con ácido para disolver el metal.','s'),
'Unidades hidráulicas':(r'[Uu]nidades hidráulicas','Equipos auxiliares que trabajan con aceite a presión. Las bombas de refino los necesitan para funcionar.','p'),
'Bloqueo automático':(r'[Bb]loqueo automático|[Bb]loqueo de seguridad|[Ee]nclavamiento','Sistema que detiene un equipo si falta una condición de seguridad.','s'),
'Interruptor':(r'[Ii]nterruptor(?:es)?\b','Equipo que corta la energía cuando la corriente pasa un límite.','s'),
'Compresor':(r'[Cc]ompresor\b','Equipo que entrega aire a presión. Ese aire también mueve el equipo que prepara la cal.','s'),
'Trampa de Piedra':(r'[Tt]rampa de [Pp]iedras?','Obra en el cauce, bajo la planta, donde se detienen piedras y sólidos.','a'),
'Estero El Plomo':(r'(?:[Ee]stero )?El Plomo','Estero que se junta con el Dolores aguas arriba de la planta.','a'),
'Slaker':(r'Slaker','Equipo que mezcla cal con agua para preparar la lechada que se agrega al reactor.','s'),
'Junta de Vigilancia':(r'Junta de Vigilancia','Organización de quienes tienen derechos de agua en el río.','p'),
'Aguas Andinas':(r'Aguas Andinas','Empresa sanitaria que abastece de agua potable a Santiago.','p'),
'Olivares':(r'Olivares','G. A. Olivares, autor de un estudio independiente y abierto sobre el evento. No tiene revisión de pares.','s'),
'WSP':(r'WSP','Consultora de ingeniería que modela el agua del botadero para la empresa.','p'),
'UC':(r'UC\b','Pontificia Universidad Católica de Chile.','s'),
'CE':(r'CE\b','Conductividad eléctrica del agua. Sube con las sales y metales disueltos.','s'),
'Cámara colectora':(r'[Cc]ámara colectora(?: final)?','Cámara que recibe el PLS de las piscinas y lo envía a la planta de cátodos.','a'),
'mg/L':(r'mg/L','Miligramos de una sustancia por litro de agua.','p'),
'L/s':(r'(?<=\d )L/s|(?<=\d\u00a0)L/s','Litros por segundo. 1.000 L/s son 1 m³/s.','p'),
'mS/cm':(r'mS/cm','Unidad de conductividad eléctrica. 1 mS/cm son 1.000 µS/cm.','p'),
'µS/cm':(r'µS/cm','Unidad de conductividad eléctrica. 1.000 µS/cm son 1 mS/cm.','p'),
'pH':(r'pH','Escala de acidez. 7 es neutro. Cada punto menos es diez veces más ácido.','s'),
'Conductividad':(r'[Cc]onductividad','Capacidad del agua para conducir corriente. Sube con las sales y metales disueltos.','s'),
'Falla a tierra':(r'[Ff]alla a tierra','Contacto accidental de un conductor eléctrico con tierra.','p'),
'Agua de proceso':(r'[Aa]gua de proceso','Agua usada dentro de la mina. No es PLS ni solución neutralizada.','p'),
'Mediana':(r'[Mm]ediana','Valor central de una serie ordenada. La mitad de los datos queda por debajo.','p'),
'NCh 1333':(r'NCh 1333','Norma chilena de calidad del agua. Fija límites para el agua de riego.','p'),
'Bocatoma':(r'[Bb]ocatomas?','Obra que saca agua del río hacia un canal.','p'),
'UTA':(r'UTA','Unidad tributaria anual. Se usa para fijar multas.','p'),
'Descargos':(r'[Dd]escargos','Defensa escrita de la empresa frente a los cargos.','s'),
'Programa de cumplimiento':(r'[Pp]rograma de cumplimiento','Plan que la empresa puede proponer para corregir las infracciones. Si se aprueba y cumple, evita la sanción.','s'),
'Tribunal Ambiental':(r'Tribunal Ambiental','Tribunal especializado que revisa casos de daño ambiental.','p'),
'SNIFA':(r'SNIFA','Sistema público de expedientes de la SMA.','p'),
'DOH':(r'DOH','Dirección de Obras Hidráulicas.','p'),
'STR':(r'\bSTR\b','Sistema de Transporte de Relaves. Tubería que lleva pulpa de yeso al tranque Las Tórtolas.','s')}
MAPK={'PLS': 'plan:bot pis:dp', 'Refino': 'plan:bom cat:sr rd', 'Solución neutralizada': 'plan:rea cla:nc cs eb', 'Clarificador': 'plan:cla:', 'Muro Cut Off': 'plan:cut:', 'Reactor': 'plan:rea:', 'Sentina': 'plan:imp:eb', 'Romana': 'plan:imp:eb', 'Cámara colectora': 'plan:ccf:', 'Pulpa de yeso': 'plan:cla tor:cy', 'Botadero': 'mina:bot', 'Embalse Los Bronces': 'mina:emb', 'Tranque Pérez Caldera': 'mina:per', 'Los Machos': 'mina:mac', 'Estero Dolores': 'mina:dol', 'Túnel Dolores': 'mina:tun', 'VTO': 'mina:vto', 'Tranque Las Tórtolas': 'reg:tor', 'San Enrique': 'alta:pse', 'Paso Marchant': 'alta:pma', 'Piscinas': 'plan:pis:', 'Planta de cátodos': 'plan:cat:ps', 'Planta de neutralización': 'plan:rea cla:', 'Bombas de refino': 'plan:bom:rd', 'Río San Francisco': 'alta:sfr', 'Río Molina': 'alta:mol', 'Río Mapocho': 'alta:map', 'Quebrada Valenzuela': 'mina:val', 'Trampa de Piedra': 'mina:tra', 'Estero El Plomo': 'mina:plo', 'Los Almendros': 'alta:alm', 'Yerba Loca': 'alta:yer'}
assert set(MAPK)<=set(TERMS)
btn=lambda key,txt,c="":f'<span role="button" tabindex="0" class="tm"'+(f' data-g="{MAPK[key]}"' if key in MAPK else '')+f' data-d="{html.escape(TERMS[key][1])}">'+' '.join(txt.split(' ')[:-1]+[f'<span class="q">{txt.split(" ")[-1]}<i></i>{c}</span>'])+'</span>'
def gloss(t):
    """Marca la primera aparición de cada término según su alcance. No toca títulos, gráficos, botones ni enlaces."""
    out=[]; skip=[]; seenS=set(); seenA=set(); seenP=set(); box=[]; void={'br','img','input','meta','link','hr','path','circle','rect','line','image','use','ellipse'}
    SK={'h1','h2','h3','h4','h5','svg','script','style','template','button','a','summary','time','th','head','title','header','nav','code','dialog','footer'}
    for tok in re.split(r'(<[^>]+>)',t):
        if tok.startswith('<'):
            m=re.match(r'</?([a-zA-Z0-9]+)',tok)
            if m:
                q=m[1].lower()
                if box and q==box[-1][0]:
                    box[-1][1]+=-1 if tok.startswith('</') else 1
                    if box[-1][1]==0: _,_,seenS,seenA,seenP=box.pop()
                    elif box[-1][0]=='div' and box[-1][1]==2 and not tok.startswith('</'): seenS,seenA,seenP=set(),set(),set()
                elif q=='details' and not tok.startswith('</') and 'id="toc"' not in tok: box.append(['details',1,seenS,seenA,seenP]); seenS,seenA,seenP=set(seenS),set(seenA),set(seenP)
                elif not box and q=='div' and 'class="cap"' in tok: box.append(['div',1,seenS,seenA,seenP]); seenS,seenA,seenP=set(),set(),set()
            if m:
                n=m[1].lower()
                if tok.startswith('</'):
                    if skip and skip[-1]==n: skip.pop()
                elif n in SK and not tok.endswith('/>') and n not in void: skip.append(n)
                elif skip and n==skip[-1]: skip.append(n)
                if n=='section' and tok.startswith('<section'): seenS=set(); seenA=set()
                if 'class="ep"' in tok: seenA=set()
                if n=='li' and 'data-y=' in tok: seenS=set(); seenA=set()
            out.append(tok); continue
        if skip or not tok.strip(): out.append(tok); continue
        hits=[]
        for k,(rx,d,sc) in TERMS.items():
            if k in (seenP if sc=='p' else seenS if sc=='s' else seenA): continue
            m=re.search(r'(?<![\wÁÉÍÓÚáéíóú/])(?:'+rx+r')(?![\wáéíóú])',tok)
            if m: hits.append((m.start(),m.end(),k,sc))
        hits.sort(); last=0; s=''
        for a,b,k,sc in hits:
            if a<last: continue
            (seenP if sc=='p' else seenS if sc=='s' else seenA).add(k); m=re.match(r'[,.:)]+',tok[b:]); c=m[0] if m else ''; s+=tok[last:a]+btn(k,tok[a:b],c); last=b+len(c)
        out.append(s+tok[last:])
    return ''.join(out)
def term(m):
    k,_,x=m.group(1).partition('|'); return x or k
t=''.join(open(x,encoding='utf8').read() for x in('p1.html','p2.html','p3.html','p4.html','p5.html','js2.html'))
k=t.index('<script id="dat"'); q=re.sub(r'\s+(\{\{(?!FUENTES|GLOSARIO|SCENE|#))',r'\1',t[:k]); q=re.sub(r'(\d) (m³|L/s|mg/L|t\b|%|km\b|µS/cm|mm\b|g/s|h\b|min\b|dic\b|nov\b)','\\1\u00a0\\2',q); t=q+t[k:]
t=re.sub(r'\{\{([^}]+)\}\}',chip,t)
k=t.index('<script id="dat"'); t=gloss(re.sub(r'\[\[([^\]]+)\]\]',term,t[:k]))+t[k:]
print('calculos sin usar:',set(CALC)-used); t=t.replace('<script id="dat"',html_(SRC,no)+'<script id="dat"',1).replace('{{SCENE}}',open('scene.svg').read())
t=t.replace('{{GLOSARIO}}',''.join(f'<dt>{k}</dt><dd>{v[1]}</dd>' for k,v in sorted(TERMS.items(),key=lambda q:q[0].lower().replace('µ','mu'))))
fu=''.join(f'<li id="f{n}"><b>F{n}</b><span>'+(f'<a href="{SRC[k][0]}" target="_blank" rel="noopener">{html.escape(SRC[k][1])}</a>' if SRC[k][0] else html.escape(SRC[k][1]))+f'. {SRC[k][2]}</span></li>' for k,n in num.items())
t=t.replace('{{FUENTES}}',fu).replace('__DATA__',open('data.json',encoding='utf8').read())
k=t.index('<script id="dat"'); t=re.sub(r'(</span>|[^\s>])(<a class="r")','\\1\u2060\\2',t[:k])+t[k:]
open('../index.html','w',encoding='utf8').write(t)
print(len(t),'unused:',set(SRC)-set(num))
v=re.sub(r'<(script|style)[\s\S]*?</\1>','',t); v=html.unescape(re.sub(r'<[^>]+>',' ',v))
print('punto y coma:',v.count(';'),'raya:',v.count('—')+v.count('–'), [v[max(0,m.start()-30):m.end()+20] for m in re.finditer('[;—]',v)][:6])
sen=[re.sub(r'\s+',' ',x).strip() for x in re.split(r'(?<=[.:?])\s+(?=[A-ZÁÉÍÓÚ])',re.sub(r'(empresa|autoridad|permiso|norma|medido|estimado|prensa), F\d+( p\. [\d, ]+)?|calculado','',v))]
print('frases largas:'); [print(len(x.split()),x[:170]) for x in sen if 27<len(x.split())<70]
