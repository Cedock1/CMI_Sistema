# Entrega: compromisos del 17 al 30 de noviembre y del 2 al 15 de diciembre de 2026 → plantilla de carga del GAMLP

**26 de diciembre de 2026.** Cubre las **60 grabaciones** que faltaban:
- las 13 de noviembre que César pasó el 17-12 (del 17 al 30-11, casi todas «Alcalde con la gente»);
- las 17 de diciembre del 02 al 06-12, transcritas el 08-12;
- las 31 del 07 al 15-12.

`03-12-26 Firma de convenio Google` es la misma grabación que la del 02-12, así que no cuenta dos veces.

El esquema es el de `Entrega_inspecciones_noviembre_GAMLP.md`. Es **una sola plantilla**, con el complemento de noviembre primero y diciembre después. La numeración sigue después de la entrega del 05-12 (inspección 175, tarea 1024), así que el GAMLP no vuelve a cargar lo de noviembre que ya tiene. El relato de la sesión está en `CLAUDE.md`, entradas del 17-12 y del 26-12.

## 1 · Los entregables

En `entregas/2026-12 - Inspecciones GAMLP/01 - Entregables/`, una carpeta que **no se versiona**:

| Archivo | Qué es |
|---|---|
| `Plantilla_Carga_Inspecciones_GAMLP.xlsx` | Hoja `CARGA` con **45 inspecciones (Nº 176–220) y 212 tareas (Nº 1025–1236)**: 10 inspecciones y 126 tareas del 17 al 29-11, y 35 inspecciones y 86 tareas del 02 al 15-12. `CATALOGOS` e `INSTRUCCIONES` quedan como venían |
| `Transcripciones visitas diciembre.md` | Las 48 transcripciones de diciembre |

Las 13 de noviembre se sumaron a `entregas/2026-11 …/01 - Entregables/Transcripciones visitas noviembre.md`, que pasó de 29 a 42 transcripciones. La versión del 05-12 quedó en `_archivo/`. La plantilla de noviembre del 05-12 **no se tocó**.

**Fuentes** (`02 - Fuentes/`):
- la plantilla vacía;
- `Respaldo_GAMLP_2026-10-05.csv`;
- `_ref_siglas_MOF.tsv`;
- **`_ref_tareas_sistema_hasta_noviembre.tsv`**: 1023 tareas, que son las 626 de la DGEG, las 333 de octubre y las 65 de noviembre. Contra ese archivo se cotejó cada compromiso.

## 2 · De dónde salen las filas

Hay una propuesta por grabación en `secretos/propuesta_<DD><mes>_<evento>.json`: 58 propuestas, escritas sin API. Las escribieron 22 subagentes en paralelo, con el brief común `docs/Brief_propuestas_nov_dic_tanda_26-12.md`, y se revisaron acá.

`secretos/plantilla_diciembre_eventos.json` fija el orden, el nombre de cada evento y los ajustes. Lo arma `secretos/armar_eventos_diciembre.py`, que en su encabezado tiene escritas las decisiones del cruce.

- **184 compromisos y 106 instrucciones suman 290. Se quitan 78 repetidos o ya cargados, y quedan 212 filas.**
- **176 enriquecimientos**, que no generan filas: el Alcalde volvió sobre **88 tareas que ya estaban en el sistema**. Las que más se repiten:

  | Tarea | Tema | Veces |
  |---|---|---|
  | 984 | Tinglados al 100 % | 10 |
  | 210 | La Paz Iluminada | 9 |
  | 828 | limpieza de ríos | 6 |
  | 853 | Navidad | 6 |
  | 142 | mobiliario escolar | 5 |
  | 628 | piloto SUBE | 5 |

- **330 descartes**, cada uno con su motivo escrito. En las audiencias casi todos son pedidos de vecinos que nadie asumió.
- **13 grabaciones no dejan filas.** Son entrevistas y actos donde el Alcalde repasó lo ya cargado (perdonazo, El Niño, tarifas, Navidad) o actos protocolares: el Desayuno Solidario, la Banda Popó, el Desfile Navideño y Panetones, donde habla la Intendencia. Por eso hay 45 inspecciones y no 58.

### Las audiencias «Alcalde con la gente»

En cada una de las 12 audiencias (de 2 h 40 min a 4 h) el Alcalde repite el mismo discurso: incentivos de POA, cámaras, sensores, Derechos Reales, centro odontológico y transbordo. Cada tema queda **una vez**, en la primera audiencia que lo trae con un objeto claro. Lo que sumaron las demás va a su `OBSERVACION`, que tienen 16 filas.

| Compromiso | Queda | Se quitó de |
|---|---|---|
| Más POA para las juntas que mancomunen, paguen y fiscalicen | Max Paredes (18-11) | Sur, San Antonio, Periférica ×2, Centro, Cotahuma; plataforma de San Antonio (08-12) ×2 |
| Plan de seguridad con tecnología: fibra, mil cámaras con IA y centro de control | San Antonio (21-11) | Max Paredes (21-11), Centro ×2, Periférica (29-11) ×2, San Antonio (03-12) |
| Sensores de movimiento del suelo | San Antonio (21-11) | firma con Google (02-12), San Antonio (03-12) |
| Centro odontológico | Max Paredes (18-11) | San Antonio (21-11), Periférica (22-11) |
| Derechos Reales con el Consejo de la Magistratura | Max Paredes (18-11) | Periférica (22-11), plataforma de San Antonio (08-12); la de Plaza Luis Uría es la tarea 885 |
| Cobro del transbordo | Max Paredes (18-11) | San Antonio (21-11) |
| Rutas del Puma Katari | plan integral de SETRAM (15-12) | Periférica (29-11), San Antonio (03-12) |
| Parque 3600 | Mallasa (17-11) | San Antonio (21-11) |
| Ley de condonación (perdonazo) | — tarea 939 del sistema | Centro (27-11), Fides, RTP, entrevista del 08-12, BID (10-12) |
| Antitrameaje y GPS | — tarea 171 | Mallasa, Max Paredes (18-11), San Antonio ×2, Periférica (29-11) |

Salieron por estar ya en el sistema:
- mobiliario (142), tinglados (984) y mochila (857);
- Mil Parques (678 y 777) y millón de árboles (391);
- hospital Peludito (851);
- hospitales móviles (307 y 1007) y horarios de los centros de salud (366);
- turismo de altura (185) y fibra óptica en las unidades educativas (1011);
- tarifa del Puma Katari (1003) y Gran Poder (1012 y 1013);
- salud a domicilio (209) y filas en la calle (310).

### La audiencia del 27-11 en el Centro, grabada dos veces

`27-11 Centro` y `Centro 2` (un equipo) y `27-11 Sub Centro` (otro equipo) son **la misma audiencia**: Sub Centro tiene el 85 % del texto de Centro y el 80 % del de Centro 2. Queda Sub Centro, que es la más completa. Recibió las dos filas que solo tenían las otras: el traslado de luminarias de la Av. Illampo y el repintado de los túneles. Las citas de esas dos filas también están en su transcripción. Lo registra `_meta.nota_fusion` de su propuesta.

### Cómo se trabajaron las grabaciones largas

Una «Alcalde con la gente» tiene de 7000 a 11 800 líneas. Leída de una vez no entra en la memoria de un subagente: dos se cortaron así.

El método quedó en el brief, §6: se lee por **tramos de 600 líneas** y se anota después de cada tramo. Seis audiencias tuvieron un segundo pase completo por tramos, porque la primera había dejado la operativa corta:
- Mallasa;
- San Antonio (21-11, 28-11 y 03-12);
- Periférica (29-11);
- Centro, que tuvo una ampliación.

Con el segundo pase, por ejemplo, San Antonio del 03-12 pasó de 2 a 14 instrucciones y Mallasa de 3 a 10. Las notas por tramo están en `secretos/_notas_tanda_26-12/`.

### Comprobaciones

- **Citas:** las **547** citas (`antecedente` y `cita`) son literales en su `.txt`, según `scripts/comprobar_citas.py`, que ahora busca en noviembre y en diciembre.
- **Propuestas:** `scripts/validar_propuestas.py` es nuevo y revisa siglas en el MOF, tareas citadas que existan en la referencia, fechas y fuentes únicas. No marcó nada.
- **Títulos:** en la revisión fila por fila se reescribieron 20 títulos: los que no empezaban con verbo, los que no decían el lugar y uno que nombraba a una persona.
- **Responsables:** las cuatro filas de EMAVERDE pasaron a EMAVERDE.
- **Macrodistrito:** «Max Paredes» se corrigió a `MAXIMILIANO PAREDES`.

## 3 · Cómo se llenó cada columna

Se llenó igual que en octubre (`Entrega_inspecciones_octubre_GAMLP.md` §3). Esto se verificó sobre el archivo escrito:

| Comprobación | Resultado |
|---|---|
| Numeración 176–220 y 1025–1236 | correlativa, sin saltos |
| Plazos anteriores al inicio | 0 |
| Filas sin unidad o sin dependencia | 0 |
| Estado | `NO REPORTADA` en las 212 |
| Filas sin macrodistrito | 33: conferencias, entrevistas y reuniones sin lugar en el audio |
| Filas sin nombre de responsable | 1: el incentivo agroindustrial (DDECI), porque esa dirección no tiene titular en el RRHH del 29-09 |

## 4 · Qué revisar antes de cargar

1. **164 de las 212 filas llevan `verificar` en su propuesta.** La transcripción no distingue quién habla, y en las audiencias responden también el subalcalde y los secretarios. Las más dudosas:
   - las altas de Cristo Rey, porque las luces LED las prometió el subalcalde;
   - la reunión con Achocalla, donde se mezclan los dos alcaldes;
   - la Zona Sur y Cotacota, por las discotecas.
2. **28 plazos ya vencidos al 26-12.** Hay que confirmar si se cumplieron antes de cargarlos como `NO REPORTADA`:
   - el aguinaldo del GAMLP (17-12) y el de EMAVERDE (20-12);
   - la calle México (16-12);
   - la mesa de la Av. Vázquez (16-12);
   - la carta a la Gobernación (23-11);
   - el informe del callejón Viacha (30-11);
   - la cancha de Los Almendros (30-11);
   - los informes de EMAVERDE (14-12);
   - las mesas del 50-50 (14-12).
3. **F10 (03-12) contradice la tarea 217:** el Alcalde dijo que no habría árbol ni feria en la Plaza San Francisco «hasta ordenar el lugar». Hay que decidir cuál vale.
4. **Recapeos que pueden ser el mismo:** la Av. Tumusla (Centro, 27-11) y la calle México (10-12) dicen el mismo tramo, de la Plaza Guino a la Plaza del Estudiante. Quedaron las dos.
5. **Dirección de Asuntos Jurídicos y Dirección de Gobernanza del Territorio como unidad:** no están en `CATALOGOS`. Se dejan como en el sistema de la DGEG (D58).

## 5 · Cómo se regenera

```bash
cd ~/Documents/CMI_Sistema
python3 -I secretos/armar_eventos_diciembre.py
xargs python3 -I scripts/comprobar_citas.py < <(python3 -c "import json;print('\n'.join('secretos/'+e['propuesta'] for e in json.load(open('secretos/plantilla_diciembre_eventos.json'))['eventos']))")
python3 scripts/llenar_plantilla_gamlp.py --mes 12 --revisar
python3 scripts/llenar_plantilla_gamlp.py --mes 12
```

`llenar_plantilla_gamlp.py` necesita `openpyxl`, que no carga con `python3 -I`: va sin `-I`.

## 6 · Tiempo medido

Las propuestas, el cruce y la plantilla se hicieron el 26-12 en unos 25 minutos de reloj, de 13:14 a 13:40. Trabajaron 22 subagentes en paralelo, más 7 pases de completado, y la revisión fila por fila se hizo en la sesión principal.

## 7 · Qué NO incluye

- Los compromisos no están cargados en el CMI: `registrar_inspecciones.py` no conoce octubre, noviembre ni diciembre.
- No hay grabaciones del 16 al 31 de diciembre.

## Actualización del 30-12-2026 · diciembre del 15 al 24 (20 grabaciones más)

César bajó de MEGA los 20 audios que faltaban (15 al 24-12) y pidió el Excel de todo diciembre para enviarlo.

- **Transcripción:** 16,2 h de audio, Whisper large-v3-turbo local, de 08:15 a ~08:50. Sin bucles (la línea más
  repetida es «Hola.» ×53, saludos sueltos). Originales en `Audios Inspecciones/12 - Diciembre/` (el disco Respaldo
  no estaba conectado: pasan allá cuando se conecte, con SHA-256, y recién entonces se borran de la Mac).
- **Propuestas:** 20 (`docs/Brief_propuestas_dic_tanda_30-12.md`, referencia `_ref_tareas_sistema_hasta_15dic.tsv` =
  1023 del sistema + 212 de la plantilla del 26-12). 58 altas, 38 enriquecimientos, 124/124 citas literales.
- **Cruce (sesión principal), 17 altas omitidas:** odontológico Camacho (1048) ×2, Salud a un Paso repetido, parqueo
  tarifado (843), interciudad repetido, mobiliario (142/984), fibra (1011), energía 2030 (632), planta repetida,
  centro de neurodivergencia repetido, tarifa del Puma Katari (1003) ×2, 7 mil luminarias (210) ×2, POA por pago
  (desde 18-11), flujo de caja SITRAM (no lo asume el Alcalde), visita al Cuéretón (agenda pasada).
- **Plantilla:** los eventos nuevos van al final; las filas del 26-12 no cambian (comprobado: 212 filas idénticas).
  Total **63 inspecciones (176–238) · 253 tareas (1025–1277)**; nuevas: 18 inspecciones (221–238), 41 tareas
  (1237–1277). Sin filas: 20-12 Zapatitos y 23-12 Cena Albergue (solo saludos y agradecimientos).
- **Para revisar:** 52 altas con `verificar` (Whisper no separa voces; casi todos los plazos son propuestos);
  plazos ya vencidos al 30-12: Saavedra (17-12), Rosario (16-12), San Pedro (19-12), encuentro neurodivergente
  (21-12), hundimiento de la Av. del Poeta (27-12).
- **Transcripciones visitas diciembre.md:** 68 (48 + 20). Las versiones del 26-12 quedaron en `_archivo/`.
