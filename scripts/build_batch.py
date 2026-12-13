# -*- coding: utf-8 -*-
"""Constructor de lotes de lecciones para cualquier sección.

Uso:
    python3 scripts/build_batch.py <seccion> <modulo> [<modulo> ...]

Cada módulo debe exponer LESSONS: una lista de diccionarios con la forma
    {"n": 1,
     "ar": {"title", "intro", "secs", "qa", "summary", "example"},
     "es": {...}, "pt": {...}}
donde secs es una lista de secciones: (titulo, [parrafos], evidencia_opcional)
y evidencia_opcional es ("q"|"h", referencia, texto).

Las lecciones se escriben en assets/lessons/<seccion>/ y el index.json se
regenera con todas las lecciones presentes en la carpeta.
"""
import importlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXAMPLE_HEADING = {
    "ar": "مثال عملي",
    "es": "Ejemplo práctico",
    "pt": "Exemplo prático",
}

_QURAN = None


def quran_verse(ref, lang):
    """Devuelve (referencia, texto) de una aleya «sura:aleya» en el idioma pedido."""
    global _QURAN
    if _QURAN is None:
        path = os.path.join(ROOT, "app", "src", "main", "assets", "quran", "quran.json")
        with open(path, encoding="utf-8") as handle:
            _QURAN = json.load(handle)["surahs"]
    surah_no, ayah_no = (int(part) for part in ref.split(":"))
    surah = _QURAN[surah_no - 1]
    ayah = next(a for a in surah["ayahs"] if a["n"] == ayah_no)
    text = ayah[lang]
    if lang == "ar":
        label = f"{surah['name_ar']}: {ayah_no}"
    elif lang == "es":
        label = f"Corán {surah_no}:{ayah_no}"
    else:
        label = f"Corão {surah_no}:{ayah_no}"
    return label, text


def build_sections(secs, example, lang):
    out = []
    for item in secs:
        heading = item[0]
        paras = item[1]
        evidence = item[2] if len(item) > 2 else None
        blocks = [{"t": "p", "x": p} for p in paras]
        if evidence:
            ev_list = evidence if isinstance(evidence[0], (list, tuple)) else [evidence]
            for ev in ev_list:
                if len(ev) == 2 and ev[0] == "q":
                    ref, text = quran_verse(ev[1], lang)
                    blocks.append({"t": "q", "ref": ref, "x": text})
                elif ev[0] == "img":
                    blocks.append({
                        "t": "img",
                        "x": ev[1],
                        "ref": ev[2] if len(ev) > 2 else "",
                    })
                else:
                    kind, ref, text = ev
                    blocks.append({"t": kind, "ref": ref, "x": text})
        out.append({"heading": heading, "blocks": blocks})
    out.append({
        "heading": EXAMPLE_HEADING[lang],
        "blocks": [{"t": "p", "x": example}],
    })
    return out


def main():
    if len(sys.argv) < 3:
        raise SystemExit("uso: build_batch.py <seccion> <modulo> [<modulo> ...]")
    section = sys.argv[1]
    out_dir = os.path.join(ROOT, "app", "src", "main", "assets", "lessons", section)
    os.makedirs(out_dir, exist_ok=True)

    lessons = []
    for name in sys.argv[2:]:
        module = importlib.import_module(name)
        lessons.extend(module.LESSONS)

    seen = set()
    for lesson in lessons:
        number = lesson["n"]
        if number in seen:
            print(f"aviso: lección {number} repetida, se omite")
            continue
        seen.add(number)
        obj = {"n": number}
        for lang in ("ar", "es", "pt"):
            if lang not in lesson:
                continue
            body = lesson[lang]
            obj[lang] = {
                "title": body["title"],
                "intro": body["intro"],
                "sections": build_sections(body["secs"], body["example"], lang),
                "qa": [{"q": q, "a": a} for q, a in body["qa"]],
                "summary": body["summary"],
            }
        path = os.path.join(out_dir, f"{number:03d}.json")
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(obj, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        print("escrito", os.path.relpath(path, ROOT))

    rebuild_index(out_dir, section)


def rebuild_index(out_dir, section):
    lessons = []
    for name in sorted(os.listdir(out_dir)):
        if not name.endswith(".json") or name == "index.json":
            continue
        with open(os.path.join(out_dir, name), encoding="utf-8") as handle:
            data = json.load(handle)
        number = data.get("n")
        if not isinstance(number, int):
            continue
        lessons.append({
            "n": number,
            "ar": data["ar"]["title"],
            "es": data["es"]["title"],
        })
    lessons.sort(key=lambda item: item["n"])
    index = {
        "section": section,
        "lang": ["ar", "es"],
        "count": len(lessons),
        "lessons": lessons,
    }
    with open(os.path.join(out_dir, "index.json"), "w", encoding="utf-8") as handle:
        json.dump(index, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(f"index escrito con {len(lessons)} lecciones")


if __name__ == "__main__":
    main()
