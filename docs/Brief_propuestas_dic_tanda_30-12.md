# Brief común · propuestas de diciembre (15 al 24) · tanda del 30-12-2026

Lo recibe cada subagente que escribe propuestas de esta tanda. **No se llama a ninguna API**: todo se razona leyendo.

## 1 · Lo que tienes que leer antes de escribir

1. `~/Documents/CMI_Sistema/docs/Instrucciones_propuestas_inspecciones.md`: el instructivo completo. Manda sobre todo
   lo demás, salvo las rutas de abajo, que lo actualizan.
2. Dos ejemplos de noviembre, con las mismas claves y el mismo orden:
   - `~/Documents/CMI_Sistema/secretos/propuesta_25nov_pampahasi.json` (acto con discurso largo);
   - `~/Documents/CMI_Sistema/secretos/propuesta_20nov_control_social_manana.json` (reunión con dirigentes).
3. **Lo que ya está en el sistema** (para el cotejo del §5 del instructivo, en lugar del TSV que nombra):
   `~/Documents/CMI_Sistema/entregas/2026-12 - Inspecciones GAMLP/02 - Fuentes/_ref_tareas_sistema_hasta_15dic.tsv`.
   Son 1235 tareas: las 626 de la DGEG (mayo a septiembre), las 333 de octubre, las 65 de noviembre entregadas el
   05-12 (estado `NOVIEMBRE 05-12`) y las 212 de la plantilla del 26-12 (estado `PLANTILLA 26-12 …`, del 17-11 al 15-12). Haz dos o tres `grep -i` distintos antes de cada alta: el lugar, el objeto y la unidad.
4. **Siglas:** `~/Documents/CMI_Sistema/entregas/2026-12 - Inspecciones GAMLP/02 - Fuentes/_ref_siglas_MOF.tsv`.
   Solo siglas que existan ahí.

Las transcripciones están en `~/Documents/gamlp-dashboards/Audios Inspecciones/11 - Noviembre/` y `12 - Diciembre/`.
Léelas enteras, por partes si hace falta (Read con offset y limit). No resumas a partir de un tramo.

## 2 · Las «Alcalde con la gente»

Son audiencias de 2 h 40 a 4 h en un macrodistrito. Los vecinos y dirigentes pasan uno por uno con su pedido, y
responden el Alcalde y sus secretarios o directores. Es donde más compromisos hay y donde más fácil es atribuir mal.

- **Es compromiso** lo que el Alcalde promete o instruye ahí («mañana va el equipo», «secretario, para el lunes»,
  «eso lo vamos a hacer el próximo año»). También lo que dice un secretario cuando el Alcalde lo **asume, lo valida
  o le pone plazo**.
- **No es compromiso** el pedido del vecino que nadie asumió, ni lo que un secretario dice por su cuenta sin que el
  Alcalde lo tome. Eso va a `descartado` con su motivo.
- Las respuestas cortas y concretas a un vecino (mandar una cuadrilla, revisar un poste, una visita técnica) van
  como **subtareas** de la `operativa_agrupada`, una por pedido atendido, cada una con su `responsable_sigla` y su
  cita. El título de la operativa las resume («Atender los pedidos de los vecinos del macrodistrito X en la audiencia
  del DD-MM»). Una audiencia puede tener 10 a 30 subtareas: está bien.
- Las obras, los proyectos y las normas con objeto propio van como alta en `nuevos`.
- El lugar de la calle, la zona o la obra va siempre en el título.
- Los vecinos no se nombran; se pone la zona o la organización («la junta vecinal de X»).
- El macrodistrito es el de la audiencia, salvo que un pedido sea claramente de otro.

## 3 · Citas: literales y comprobadas

En noviembre los subagentes parafrasearon 17 de 74 citas. **Cada `antecedente`, cada cita de subtarea y cada `cita` de
enriquecimiento se copian del `.txt`**, tal cual, sin corregir. Para unir dos tramos separados se usa «…».

Al terminar cada propuesta, comprueba:

    python3 -I ~/Documents/CMI_Sistema/scripts/comprobar_citas.py ~/Documents/CMI_Sistema/secretos/<tu_propuesta>.json

Tiene que dar todas las citas literales («N/N»). Si alguna sale «NO», corrígela copiándola del `.txt` y vuelve a
correrlo. No entregues una propuesta con una cita que no pase.

## 4 · Nombres y fechas

- El nombre del archivo de propuesta te lo da tu encargo. **No escribas ningún otro archivo** ni toques nada más.
- `_meta.fuente` es el nombre exacto del `.txt`, letra por letra. Algunos nombres tienen dobles espacios o un espacio
  antes de `.txt`. Sácalo con `ls`, no lo escribas de memoria.
- `fecha_evento` es la fecha real del evento. `21-11-12 … San Antonio` es del **2026-11-21** (el año está mal escrito)
  y `29--11-26` es del 2026-11-29.
- Los plazos dictados se calculan desde la fecha del evento. Hoy es 30-12-2026. Si un plazo dictado ya venció, se deja
  igual y se dice en `nota_de_duda` con `verificar: true`.

## 5 · Qué devuelves

Una respuesta corta, sin pegar el JSON:
- una línea por propuesta: archivo · altas · subtareas de la operativa · enriquecimientos · descartes · `verificar` ·
  resultado de `comprobar_citas.py`;
- las dudas que no pudiste resolver, en una línea cada una.

## 6 · Transcripciones largas (más de 2000 líneas): por tramos, con notas

Una «Alcalde con la gente» tiene unas 10 000 líneas. Leída de una vez, no entra en tu memoria y el trabajo se corta.

1. `wc -l` del `.txt` para saber cuántas líneas tiene.
2. Léelo en tramos de **600 líneas** (Read con `offset` y `limit: 600`), en orden, hasta el final.
3. **Después de cada tramo**, agrega al archivo de notas
   `~/Documents/CMI_Sistema/secretos/_notas_tanda_30-12/<nombre de tu propuesta sin .json>.md`
   lo que encontraste, con su cita literal copiada del tramo. Por ejemplo:
   `- [líneas 1200-1800] PEDIDO zona X: muro caído · Alcalde: «…cita…» · ¿lo asume? sí · responsable probable: DGGR`.
   También anota los descartes, en una línea cada uno.
4. No vuelvas a leer un tramo ya anotado. Si tu memoria se compacta, sigue desde el archivo de notas: la última línea
   dice hasta qué línea llegaste.
5. Cuando termines de leer, escribe la propuesta **a partir de las notas**. El cotejo con el TSV de referencia hazlo
   con `grep`, sin abrir el TSV entero.
6. Corre `comprobar_citas.py` y corrige con `grep -n` sobre el `.txt` lo que no pase.
