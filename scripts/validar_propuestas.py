"""Valida las propuestas de una tanda antes de armar la plantilla. Sin API.

    python3 -I scripts/validar_propuestas.py secretos/propuesta_*dic_*.json ...

Por cada propuesta: JSON válido, `fuente` existe y no se repite entre propuestas, siglas en el MOF,
`nro_tarea_gamlp` en la referencia (y el texto de esa tarea, para mirarlo a ojo), plazos con formato
AAAA-MM-DD, y altas sin plazo. Imprime solo lo que hay que mirar.
"""
import csv
import json
import os
import re
import sys
from collections import Counter

BASE = "/Users/cesarmerida/Documents/gamlp-dashboards/Audios Inspecciones/"
DIRS = [BASE + "11 - Noviembre/", BASE + "12 - Diciembre/"]
FUENTES = "/Users/cesarmerida/Documents/CMI_Sistema/entregas/2026-12 - Inspecciones GAMLP/02 - Fuentes/"
FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")

siglas = {r["sigla"] for r in csv.DictReader(open(FUENTES + "_ref_siglas_MOF.tsv", encoding="utf-8"), delimiter="\t")}
import os
REF = FUENTES + ("_ref_tareas_sistema_hasta_15dic.tsv" if os.path.exists(FUENTES + "_ref_tareas_sistema_hasta_15dic.tsv") else "_ref_tareas_sistema_hasta_noviembre.tsv")
tareas = {r["nro_tarea"]: r["tarea"] for r in csv.DictReader(open(REF, encoding="utf-8"), delimiter="\t")}
mostrar_enr = "--enr" in sys.argv
files = [f for f in sys.argv[1:] if not f.startswith("--")]

fuentes = Counter()
tot = Counter()
for f in files:
    nombre = os.path.basename(f)
    avisos = []
    try:
        j = json.load(open(f, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"{nombre}: JSON INVÁLIDO {e}")
        continue
    m = j["_meta"]
    fuentes[m["fuente"]] += 1
    if not any(os.path.exists(d + m["fuente"]) for d in DIRS):
        avisos.append(f"fuente no existe: {m['fuente']!r}")
    if not FECHA.match(m.get("fecha_evento", "")):
        avisos.append(f"fecha_evento: {m.get('fecha_evento')}")
    if not m.get("evento_excel"):
        avisos.append("sin evento_excel")

    def sig(s, donde):
        if s and s not in siglas:
            avisos.append(f"sigla fuera del MOF: {s} ({donde})")

    def plazo(p, donde, obligatorio):
        if p is None:
            if obligatorio:
                avisos.append(f"sin plazo: {donde}")
        elif not FECHA.match(str(p)):
            avisos.append(f"plazo raro {p!r}: {donde}")

    for n in j.get("nuevos", []):
        sig(n.get("responsable_sigla"), n["titulo"][:50])
        if not n.get("responsable_sigla"):
            avisos.append(f"alta sin responsable: {n['titulo'][:60]}")
        for a in n.get("apoyos_sugeridos", []) or []:
            sig(a.get("sigla"), "apoyo de " + n["titulo"][:40])
        plazo(n.get("plazo"), n["titulo"][:50], True)
        for s in n.get("subtareas", []) or []:
            plazo(s.get("plazo"), "sub " + s["titulo"][:45], False)
    o = j.get("operativa_agrupada")
    if o:
        sig(o.get("responsable_sigla"), "operativa")
        plazo(o.get("plazo"), "operativa", True)
        for s in o.get("subtareas", []) or []:
            sig(s.get("responsable_sigla"), "sub " + s["titulo"][:45])
            plazo(s.get("plazo"), "sub " + s["titulo"][:45], False)
    for e in j.get("enriquecimientos", []):
        nro = e.get("nro_tarea_gamlp")
        if nro is not None and str(nro) not in tareas:
            avisos.append(f"tarea {nro} no está en la referencia")
        elif nro is not None and mostrar_enr:
            avisos.append(f"enr {nro}: {tareas[str(nro)][:70]} ← {e.get('motivo', '')[:60]}")
    nsub = len(o.get("subtareas") or []) if o else 0
    filas = len(j.get("nuevos", [])) + (nsub or (1 if o else 0))
    tot.update(altas=len(j.get("nuevos", [])), operativas=nsub, enriq=len(j.get("enriquecimientos", [])),
               filas=filas, verificar=sum(1 for n in j.get("nuevos", []) if n.get("verificar")) + (1 if o and o.get("verificar") else 0))
    print(f"{nombre}: {filas} filas" + ("" if not avisos else ""))
    for a in avisos:
        print("   ", a)

for fu, k in fuentes.items():
    if k > 1:
        print(f"FUENTE REPETIDA ({k}): {fu}")
print("TOTAL", dict(tot))
