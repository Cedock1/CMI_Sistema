# Entrega: compromisos de los actos del 18 al 27 de noviembre de 2026 → plantilla de carga del GAMLP

**5 de diciembre de 2026.** Cubre las **29 grabaciones** que César pasó el 05-12 (del 18 al 27-11; «son los que tengo
hasta ahora»). Mismo esquema que `Entrega_inspecciones_octubre_GAMLP.md`. La numeración sigue después de la entrega
de octubre (inspección 151, tarea 959). El relato de la sesión está en `CLAUDE.md` (entrada del 05-12).

## 1 · Los entregables

En `entregas/2026-11 - Inspecciones GAMLP/01 - Entregables/` (esa carpeta **no se versiona**):

| Archivo | Qué es |
|---|---|
| `Plantilla_Carga_Inspecciones_GAMLP.xlsx` | Hoja `CARGA` con **24 inspecciones (Nº 152–175) y 65 tareas (Nº 960–1024)**. `CATALOGOS` e `INSTRUCCIONES` como venían |
| `Transcripciones visitas noviembre.md` | Las **29 transcripciones** completas (769 mil caracteres), con índice, fecha y duración |

**Fuentes** (`02 - Fuentes/`): la plantilla vacía, `Respaldo_GAMLP_2026-10-05.csv` (unidades y responsables del
sistema de la DGEG), `_ref_siglas_MOF.tsv` y **`_ref_tareas_sistema_DGEG_y_octubre.tsv`**: las 626 tareas del
sistema de la DGEG más las 333 de la entrega de octubre. Contra ese archivo se cotejó cada compromiso, para no
volver a dar de alta lo que octubre ya entregó.

Los audios están en `gamlp-dashboards/Audios Inspecciones/11 - Noviembre/` (18 h 19 min, 18 GB), junto a sus `.txt`.

## 2 · De dónde salen las filas

Una propuesta por grabación en `secretos/propuesta_<DD>nov_<evento>.json` (29 archivos, sin API), escritas por
subagentes en 8 tandas a medida que salían las transcripciones y revisadas acá. `secretos/plantilla_noviembre_eventos.json`
(lo arma `secretos/armar_eventos_noviembre.py`) fija el orden, el nombre de cada evento y los ajustes.

- **64 compromisos + 15 instrucciones = 79; menos 14 repetidos entre eventos = 65 filas.**
- **93 enriquecimientos, que no generan filas:** el Alcalde volvió sobre **53 tareas que ya estaban en el sistema**
  (las que más: mobiliario escolar, nº 142, seis veces; La Paz Iluminada, nº 210, cinco; la ley de condonación,
  nº 939, becas, nº 285, y mochilas, nº 857, cuatro cada una) y 7 veces sobre altas de esta misma entrega.
- **158 descartes**, con su motivo escrito.
- **Cinco grabaciones sin filas:** las entrevistas en ATB y RTP (repaso de los 65 proyectos y del alivio tributario, ya
  cargado), la reunión con la delegación de Medellín (el Alcalde deja la cooperación como pregunta, sin acción), la
  inauguración de la Feria Navideña y el showroom Warmi Ch'amapa (actos protocolares). Por eso son 24 inspecciones.

### Lo repetido entre eventos: 14 filas menos

Queda la fila del evento donde nació el compromiso; lo que sumó el evento repetido va a su `OBSERVACION` (10 filas).

| Compromiso | Queda | Se quitó de |
|---|---|---|
| Talud de Calacoto: paralización, familias evacuadas, muros críticos | inspección del talud (20-11) | conferencia de prensa del mismo día |
| Carrera de las defensorías (SLIM y DNA) | conferencia (20-11) | Control Social (20-11), Bajo Pampahasi (25-11) |
| Tinglados al 100 % | Control Social, mañana (20-11) | Niño Jesús (20-11), El Pedregal (27-11) |
| Desayuno escolar 2027 (Bs 70 MM) | Control Social, mañana (20-11) | Niño Jesús (20-11), El Pedregal (27-11) |
| Tarifa del PumaKatari sin incremento | Cámara de Industrias (24-11) | HELVETAS (24-11), COEM (26-11) |
| Diésel ante el Gobierno nacional | Cámara de Industrias (24-11) | HELVETAS (24-11, revisión de la fórmula) |
| Devolución en 2027 de los POA usados en riesgos | Control Social, tarde (20-11) | COEM (26-11) |
| 20 mil mesas y 40 mil sillas | — es la tarea 142 del sistema | El Pedregal (27-11) |

### Otras correcciones

- **`27-11-26 Jornadas de preparación para atención de desastres`** es el Encuentro Nacional de Primera Respuesta
  (GAEM y rescatistas). Un subagente leyó por error la transcripción de El Pedregal en su lugar; se rehizo con el
  archivo correcto.
- **Las cuatro entrevistas del 18-11** llegaron sin nombre de evento: se lo puso `armar_eventos_noviembre.py`.
- **Instrucciones que no se entendían sin el evento al lado** (Aspiazu, Bajo Pampahasi): el texto ahora nombra la
  unidad educativa o el centro de salud.
- **`23-11-206 Mobiliario U.E. Kalajahuira`**: el año del nombre es un error de tipeo; `compilar_transcripciones.py`
  ahora lee tres cifras como 2026 (antes ordenaba ese acto primero).
- **Citas textuales:** cada `antecedente` y cada `cita` se comprobó contra su `.txt` con un script. En la primera
  pasada, 17 de 74 eran paráfrasis; se corrigieron copiando el pasaje. Todas son literales.

## 3 · Cómo se llenó cada columna

Igual que en octubre (`Entrega_inspecciones_octubre_GAMLP.md` §3). Verificado sobre el archivo escrito: numeración
152–175 y 960–1024 correlativa; 0 responsables vacíos; 0 plazos anteriores al inicio; estado `NO REPORTADA` en las 65;
**38 filas sin macrodistrito** (conferencias, entrevistas, reuniones sin lugar en el audio).

## 4 · Qué revisar antes de cargar

1. **63 de los 79 compromisos e instrucciones llevan `verificar`** en su propuesta (sin diarización; varios «vamos a
   ver»). Los que más pesan: el presupuesto propio del FAC para los controles sociales y el aumento del POA de los
   barrios (Control Social), la reunión con los ministros por el diésel (no consta si se hizo), el programa de las 65
   obras como una sola fila, y las 5 promesas de la presentación del Gran Poder (varios oradores; solo el último
   discurso es del Alcalde).
2. **7 plazos ya vencidos al 05-12** (el talud de Calacoto del 20 al 22-11, el reporte de maquinaria del 26-11, el COEM
   de la semana del 03-12, el campeonato de vóleibol del 30-11 al 04-12, la reunión con los ministros): confirmar si se
   cumplieron antes de cargarlos como `NO REPORTADA`.
3. **Dirección de Asuntos Jurídicos como unidad** (3 filas): no está en `CATALOGOS`; se deja como en el sistema de la DGEG
   (D58). Si la carga la rechaza, va con un `unidad_por_sigla` en `armar_eventos_noviembre.py`.
4. **Reunión con Medellín (24-11):** la primera parte (líneas 1–1500) se revisó por palabras clave, no línea por línea.
5. **Cifras que no coinciden con lo cargado:** luminarias (el Alcalde dice 100.000; la tarea 210, más de 130.000), becas
   (~1.500 contra más de 1.200 de la tarea 285), pares de zapatos (528 o 522).

## 5 · Las transcripciones

Las 29 con Whisper `large-v3-turbo` en la GPU (`~/Transcriptor/transcribir_mlx.py`, con detector de voz): 18 h 19 min de
audio en 33 min, entre las 18:48 y las 19:21 del 05-12. Restos típicos en actos con música («Gracias.» hasta 121 veces en
la Feria Navideña, «¡Suscríbete al canal!» en Músicos y El Pedregal); ninguno pasó del 8 % de las líneas, así que no se
rehízo ninguna.

**No se actualizó la compilación general** (`Compilacion_Transcripciones_Inspecciones_GAMLP_2026.md`): está en el disco
Respaldo desde el 21-11. Se agrega con `compilar_transcripciones.py` cuando el disco esté conectado.

## 6 · Cómo se regenera

```bash
cd ~/Documents/CMI_Sistema
python3 -I secretos/armar_eventos_noviembre.py
python3 scripts/llenar_plantilla_gamlp.py --mes 11 --revisar
python3 scripts/llenar_plantilla_gamlp.py --mes 11
python3 scripts/compilar_mes.py 11 "entregas/2026-11 - Inspecciones GAMLP/01 - Entregables/Transcripciones visitas noviembre.md"
```

## 7 · Qué NO incluye

- Los compromisos no están cargados en el CMI (`registrar_inspecciones.py` no conoce octubre ni noviembre).
- Los audios siguen en la Mac (18 GB): pasan al disco Respaldo cuando esté conectado.
- No hay grabaciones del 1 al 17 de noviembre ni del 28 al 30.
