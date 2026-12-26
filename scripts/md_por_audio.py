#!/usr/bin/env python3
"""
Arma el .md de respaldo de cada audio transcrito de `Audios Inspecciones`, con el mismo formato
que los del 08-12-2026: nombre del audio original, duración, tamaño, dónde quedó el original y el
texto completo de Whisper. Solo trabaja los .txt que tienen su audio al lado y todavía no tienen .md.

    python3 -I scripts/md_por_audio.py "<carpeta del mes>" ["<otra carpeta>"] [--respaldo "<texto>"]

Hecho el 17-12-2026 para los 44 audios de noviembre y diciembre (César: los originales van al disco
Respaldo y se borran de la Mac). Un audio `X.MP3.mpeg` se transcribe por un enlace `X.MP3`; el .md
nombra al archivo real (el .mpeg).
"""
import json
import pathlib
import subprocess
import sys

MEDIOS = (".mp3", ".wav", ".mp4", ".m4a", ".mov", ".mpeg")


def audio_de(txt: pathlib.Path):
    for p in sorted(txt.parent.iterdir()):
        if p.stem == txt.stem and p.suffix.lower() in MEDIOS and not p.name.startswith("."):
            return p.resolve()  # sigue el enlace .MP3 -> .MP3.mpeg
    return None


def dur(p: pathlib.Path) -> str:
    r = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(p)],
                       capture_output=True, text=True, timeout=60)
    s = float(json.loads(r.stdout)["format"]["duration"])
    h, m = int(s // 3600), int(s % 3600 // 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"


def main() -> None:
    args = sys.argv[1:]
    respaldo = "disco Respaldo, `Archivo de la Mac/2026-12-17 - Audios de inspecciones GAMLP/`"
    if "--respaldo" in args:
        i = args.index("--respaldo"); respaldo = args[i + 1]; del args[i:i + 2]
    hechos = 0
    for carpeta in map(pathlib.Path, args):
        for txt in sorted(carpeta.glob("*.txt")):
            md = txt.with_suffix(".md")
            a = audio_de(txt)
            if md.exists() or a is None:
                continue
            cuerpo = txt.read_text(encoding="utf-8").strip()
            mb = round(a.stat().st_size / 1e6)
            md.write_text(
                f"# {txt.stem}\n\n"
                f"- **Grabación original:** `{a.name}` · {dur(a)} · {mb:,} MB\n".replace(",", ".")
                +
                f"- **El audio original está en el {respaldo}** (copiado y verificado por SHA-256 el 17-12-2026); "
                "se borró de la Mac a pedido de César.\n"
                f"- **Mes:** {carpeta.name}\n"
                "- **Transcripción:** Whisper large-v3-turbo local, sin distinguir quién habla. "
                "Puede tener errores de nombres y cifras.\n"
                + f"- **Largo:** {len(cuerpo):,} caracteres\n\n---\n\n".replace(",", ".")
                + cuerpo + "\n", encoding="utf-8")
            hechos += 1
            print("md:", md.name)
    print(f"{hechos} .md creados")


if __name__ == "__main__":
    main()
