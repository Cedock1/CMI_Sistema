"""Comprueba que cada antecedente y cita de las propuestas esté literal en su transcripción (fragmentos separados por «…»).

    python3 -I scripts/comprobar_citas.py [secretos/propuesta_XX.json ...]   # sin argumentos: todas las de noviembre
"""
import json,glob,re,sys,os,unicodedata
BASE="/Users/cesarmerida/Documents/gamlp-dashboards/Audios Inspecciones/"
DIRS=[BASE+"11 - Noviembre/",BASE+"12 - Diciembre/"]
def fuente(n):
    for d in DIRS:
        if os.path.exists(d+n): return d+n
    raise SystemExit("no encuentro la fuente: "+n)
def norm(s):
    s=unicodedata.normalize("NFC",s).lower()
    return re.sub(r"[^\wáéíóúñü]+"," ",s).strip()
files=sys.argv[1:] or sorted(glob.glob("/Users/cesarmerida/Documents/CMI_Sistema/secretos/propuesta_*nov_*.json")+glob.glob("/Users/cesarmerida/Documents/CMI_Sistema/secretos/propuesta_*dic_*.json"))
for f in files:
    j=json.load(open(f)); t=norm(open(fuente(j["_meta"]["fuente"]),encoding="utf-8").read())
    citas=[]
    for n in j["nuevos"]:
        citas.append(("alta",n["titulo"],n.get("antecedente","")))
        for s in n.get("subtareas",[]):
            if s.get("antecedente"): citas.append(("sub",s["titulo"],s["antecedente"]))
    o=j.get("operativa_agrupada")
    if o:
        citas.append(("op",o["titulo"],o.get("antecedente","")))
        for s in o.get("subtareas",[]):
            if s.get("antecedente"): citas.append(("opsub",s["titulo"],s["antecedente"]))
    for e in j.get("enriquecimientos",[]): citas.append(("enr",str(e.get("nro_tarea_gamlp") or e.get("titulo_propuesta")),e.get("cita","")))
    mal=[]
    for k,tit,c in citas:
        # admite citas con «…» : cada fragmento debe estar
        frs=[norm(x) for x in re.split(r"\.\.\.|…|\[[^\]]*\]",c) if len(norm(x))>12]
        if not frs or any(fr not in t for fr in frs): mal.append((k,tit,c[:90]))
    print(f"{os.path.basename(f)}: {len(citas)-len(mal)}/{len(citas)} citas literales")
    for m in mal: print("   NO:",m)
