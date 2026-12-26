# Descargas de Los Bronces al río Mapocho

Informe técnico interactivo sobre las descargas de la mina Los Bronces a los ríos San Francisco y Mapocho, noviembre y diciembre de 2026. Cada cifra enlaza a su fuente. Los cálculos propios muestran fórmula, datos y origen.

Página: https://nic0villegasc.github.io/derrame-analisis/

Actualizado el 26 de diciembre de 2026. [Historial de cambios](CHANGELOG.md).

## Aviso

Para saber si el agua se puede usar, consulte la [información oficial](https://www.gob.cl/reportemapocho/).

- **Independiente.** Es un trabajo personal, sin fines de lucro y sin relación con Anglo American, las autoridades ni las personas o entidades citadas.
- **Hecho con ayuda de inteligencia artificial.** Se usó Claude, de Anthropic, para leer los documentos, calcular, redactar, dibujar y programar. Puede haber errores. Cada cifra enlaza a su fuente para que se pueda verificar.
- **Información general.** Se entrega tal como está, sin garantía de que sea exacta o completa. No es un peritaje ni asesoría legal, técnica o de salud. Quien la use para decidir lo hace bajo su responsabilidad. Si algo difiere del documento original, vale el original.
- **No atribuye culpas.** Resume lo que dicen documentos públicos e indica quién lo afirma. Los cargos de la autoridad son preliminares y la empresa puede defenderse. No nombra a las personas involucradas.
- **Correcciones.** Cualquier persona, la empresa o una autoridad puede pedir una corrección en [GitHub](https://github.com/nic0villegasc/derrame-analisis/issues). Las correcciones quedan en el historial.
- **Licencia.** Los textos y gráficos propios se pueden reutilizar citando la fuente, con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El código usa licencia [MIT](https://github.com/nic0villegasc/derrame-analisis/blob/main/LICENSE). Ambas los entregan sin garantía y limitan la responsabilidad del autor.
- **Marcas y contenidos de terceros.** Pertenecen a sus dueños. Aquí solo identifican a quién corresponde cada dato.

## Estructura

- `index.html`: la página.
- `img/`: imágenes satelitales.
- `fonts/`: tipografía Overpass, con licencia [OFL](fonts/OFL.txt). Se ajustó su altura de línea.
- `src/`: partes de la página, datos y programas que la arman.
- `FUENTES.md`: guía de fuentes para mantener la página al día.
- `src/visto.json`: documentos que ya se revisaron en cada expediente.

## Cómo actualizar

Las fuentes que se revisan y con qué frecuencia están en [FUENTES.md](FUENTES.md). Cada día se trabaja en una rama `actualizacion-AAAA-MM-DD`. La página pública cambia al unirla con `main`.

1. Edite `src/p1.html` a `src/p5.html`, el código `src/js2.html` o los datos `src/data.json`.
2. Agregue la actualización al inicio de la sección Novedades, en `src/p1.html`. Cambie la fecha y agregue la entrada en el historial, en el aviso al final de `src/p5.html` y en `CHANGELOG.md`. El aviso vuelve a mostrarse a cada lector cuando cambia la fecha.
3. Ejecute `cd src && python3 build.py`. Solo requiere Python 3 y escribe `index.html`.

En el texto, `{{sma:14:e}}` cita la página 14 de la fuente `sma` y `{{k:n26}}` abre el cálculo `n26` de `src/calcs.py`. Las fuentes y los términos están en `src/build.py`. `src/maps.py` y `src/maps2.py` generan los mapas y requieren `numpy`, `pillow` y `pyproj`.

## Licencia

- Código: [MIT](LICENSE).
- Textos y gráficos propios: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.es). Al reutilizarlos, cite a nic0villegasc, enlace esta página e indique los cambios.

Ambas licencias entregan el contenido tal como está, sin garantía, y limitan la responsabilidad del autor. No cubren los datos de terceros, que conservan su propia licencia, ni los documentos citados.

## Datos de terceros

- Series horarias y modelo del pulso: G. A. Olivares, [mapocho-2026](https://gaolivaresm.github.io/mapocho-2026/), CC BY 4.0.
- Imágenes: contiene datos Copernicus Sentinel modificados, 2026.
- Ríos: © colaboradores de OpenStreetMap, ODbL.
- Posiciones de las instalaciones: mapa digital entregado por la empresa a la autoridad, en el expediente público.
- Documentos del caso: expediente de la Superintendencia del Medio Ambiente en [SNIFA](https://snifa.sma.gob.cl/Sancionatorio/Ficha/4797).
