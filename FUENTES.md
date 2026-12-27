# Guía de fuentes

Qué revisar, con qué frecuencia y qué buscar en cada lugar. Lo ya revisado queda anotado en [`src/visto.json`](src/visto.json).

## Orden de preferencia

1. Documento del expediente o informe de laboratorio.
2. Gobierno: vocería diaria y Reporte Mapocho.
3. Empresa.
4. Prensa. Sirve para enterarse. Se cita solo si el dato no está en los tres anteriores.

Si dos fuentes difieren, se publican ambas en la tabla de discrepancias.

## Cada noche

| Fuente | Qué buscar |
|---|---|
| [Reporte Mapocho](https://www.gob.cl/reportemapocho/) | Manganeso en San Enrique, descargas, bocatomas, detención, consejos para agricultores. La página se sobrescribe cada día |
| [Vocerías de emergencia](https://www.youtube.com/@GobiernodeChile/streams) | Transcripción del video del día: deshielo en m³/h, ocupación de piscinas y de Pérez Caldera, proyectos terminados, bocatomas, alimentos. Se cita el minuto. Los subtítulos aparecen unas horas después |
| [SNIFA, medidas urgentes MP-016-2026](https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536) | Reporte diario de la empresa con caudales y laboratorio, cartas, resoluciones |
| [SNIFA, detención de la mina](https://snifa.sma.gob.cl/MedidaProvisional/Ficha/538) | Prórroga, respuestas a la empresa |
| [SNIFA, sanción D-310-2026](https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797) | Notificación, programa de cumplimiento, descargos |
| Segundo Tribunal Ambiental | [Rol S-87-2026](https://causas.tribunalambiental.cl/causas/401120/ver), detención: fundamentos de la prórroga. [Rol D-100-2026](https://causas.tribunalambiental.cl/causas/401146/ver), demanda del Estado: entregas de la empresa y sus plazos. [Buscador](https://causas.tribunalambiental.cl/) para causas nuevas, como la D-101-2026 de Padre Hurtado. Cada documento se abre al pulsar su nombre |
| [Laboratorio de la DGA](https://sniaqa.mop.gob.cl/informes-laboratorio-ambiental/) | Informes nuevos del Mapocho y sus canales |
| [Achipia, evaluación de riesgos](https://www.achipia.gob.cl/evaluacion-de-riesgos-durante-la-crisis-de-los-bronces/) | Minutas nuevas: suelos, hortalizas y agua de riego |
| [Sernageomin, noticias](https://www.sernageomin.cl/noticias-sernageomin/) | Clausura, tranque Pérez Caldera, exigencias |
| [Anglo American, noticias](https://chile.angloamerican.com/es-es/medios/noticias) | Comunicados sobre Los Bronces |
| Prensa del día | Una búsqueda por tema: descargas, bocatomas, tribunal, sanciones. Primero Diario Financiero, La Tercera, BioBioChile, Cooperativa, T13 y CIPER |

## Cada semana

| Fuente | Qué buscar |
|---|---|
| [Estudio de Olivares](https://gaolivaresm.github.io/mapocho-2026/) | Series horarias y pronóstico actualizados |
| [Alerta Sanitaria, tabla](https://alertasanitaria.cl/data/mediciones.csv) | Muestras nuevas, para ubicar el informe original |
| [SISS](https://www.siss.gob.cl/) | Agua potable y plantas en operación |
| [Gobierno de Santiago](https://www.gobiernosantiago.cl/) | Análisis propios del río |
| [Agronomía, Universidad de Chile](https://agronomia.uchile.cl/) | Suelos, sedimentos y cultivos |
| Congreso, Contraloría y Consejo de Defensa del Estado | Informes, demandas y plazos |

## Fechas marcadas

| Fecha | Qué revisar |
|---|---|
| 27 dic | Normalización de la planta de neutralización. Bombeo continuo desde Pérez Caldera |
| 28 dic | Vaciado de la piscina de emergencia Copihue |
| 29 y 30 dic | Mapa de zonas afectadas ante el tribunal y despeje de Los Machos |
| 31 dic a 4 ene | Primer muestreo que ordenó el tribunal |
| 7 ene | Proyecto de Los Machos. Plan ante el tribunal. Informe pedido por el Senado |
| 11 ene | Programa de cumplimiento ante la SMA |
| 13 a 18 ene | Anteproyecto para reforzar el muro Cut Off |
| 15 ene | Vence la detención de la SMA, ya prorrogada |
| 15 a 18 ene | Fin de la suspensión de Sernageomin. Proyecto de la piscina N°1 |
| 20 ene | Descargos de la empresa |
| 22 ene | Desvío temporal de Los Machos |

## Dónde va cada dato

| Dato | Lugar en `src/` |
|---|---|
| Manganeso en San Enrique | `data.json`, serie `se`, un valor por día desde el 25 de noviembre. Agregue también `[null,null,null]` a `dia`. Portada en `p1.html`, periodo completo en `p3.html`, tabla de veces en `p5.html` |
| Ocupación de depósitos | `data.json`, `oc`: nombre, valores de la empresa, valores del gobierno. Título del gráfico en `p5.html` |
| Descarga nueva | Requiere revisar volumen total, episodios, balance y gráficos. No se publica sin revisión completa |
| Metales en los canales | Tabla de riego en `p5.html` |
| Estado, calendario, vacíos y discrepancias | `p5.html` |
| Lista de lo nuevo | Sección Novedades, `p1.html` |
| Fuente nueva | `SRC` en `build.py` |

## Reglas

- Cada cifra lleva su fuente y su página o minuto.
- Solo hechos. Se indica quién lo afirma. Sin opinión ni atribución de culpa.
- No se nombra a personas ni se copian datos personales que aparezcan en los documentos.
- Lo que se cita se leyó. Si fue un resumen o un extracto, se dice.
- Frases cortas. Sin repetir lo que ya está en la página.
- Si no hay nada nuevo, no se actualiza.
