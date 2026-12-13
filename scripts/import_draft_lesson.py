from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_content as vc  # noqa: E402

QURAN_REF_AR = re.compile(r"(?:سورة\s*)?[\u0600-\u06FF ]+\s*[:：]\s*\d+|^\d+\s*[:：]\s*\d+$")
HADITH_REF_AR = ("صحيح", "سنن", "مسند", "موطأ", "رواه", "البخاري", "مسلم", "الترمذي", "أبو داود", "النسائي", "ابن ماجه")
HADITH_REF_ES = ("sahih", "sunan", "musnad", "muwatta", "bujari", "bukhari", "muslim", "tirmidi", "tirmidhi", "abu dawud", "nasai", "nasa'i", "ibn maya", "ibn mayah")


def fail(msg):
    print(f"ERROR: {msg}")
    raise SystemExit(1)


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def clean(s):
    return " ".join((s or "").strip().split())


def is_quran(content, source, lang):
    text = content or ""
    ref = source or ""
    if "﴿" in text or "﴾" in text:
        return True
    if lang == "ar":
        if any(k in text for k in ("قال الله", "قال تعالى")) and (":" in ref or "سورة" in ref):
            return True
        if QURAN_REF_AR.search(ref.strip()) and not any(k in ref for k in HADITH_REF_AR):
            return True
    else:
        low = (text + " " + ref).lower()
        if any(k in low for k in ("allah el altisimo dijo", "allah, el altisimo dijo")):
            if re.search(r"\d+\s*[:：]\s*\d+", ref) and not any(k in ref.lower() for k in HADITH_REF_ES):
                return True
        if re.search(r"^\s*[A-Za-zÁÉÍÓÚÜÑ'\\-]+:\s*\d+\s*$", ref) and not any(k in ref.lower() for k in HADITH_REF_ES):
            return True
    return False


def is_hadith(content, source, lang):
    ref = (source or "").strip()
    if not ref:
        return False
    if lang == "ar":
        if any(k in ref for k in HADITH_REF_AR):
            return True
        if any(k in text for k in ("قال رسول", "قال النبي", "رسول الله", "النبي", "صلى الله عليه وسلم", "ﷺ")):
            return True
    else:
        low = ref.lower()
        if any(k in low for k in HADITH_REF_ES):
            return True
        t = text.lower()
        if "mensajero de allah" in t or "profeta" in t:
            return True
    return False


def blocks_for_section(section, lang):
    blocks = []
    title = (section.get("title") or "").strip()
    content = (section.get("content") or "").strip()
    source = clean(section.get("source"))
    if title:
        blocks.append({"t": "h2", "x": title})
    if not content:
        return blocks
    if source and is_quran(content, source, lang):
        blocks.append({"t": "q", "x": content, "ref": source})
        return blocks
    if source and is_hadith(content, source, lang):
        blocks.append({"t": "h", "x": content, "ref": source})
        return blocks
    blocks.append({"t": "p", "x": content})
    if source:
        blocks.append({"t": "p", "x": f"[{source}]" if lang == "es" else f"[{source}]"})
    return blocks


def to_parts(src, lang):
    lesson_text = (src.get("lesson") or "").strip()
    summary_text = (src.get("summary") or "").strip()
    explanation = src.get("explanation") or []
    if not isinstance(explanation, list):
        raise Exception(f"{lang}: explanation must be list")
    lesson_blocks = [{"t": "p", "x": lesson_text}] if lesson_text else []
    summary_blocks = [{"t": "p", "x": summary_text}] if summary_text else []
    explanation_blocks = []
    for i, section in enumerate(explanation, 1):
        if not isinstance(section, dict):
            raise Exception(f"{lang}: explanation[{i}] invalid")
        explanation_blocks.extend(blocks_for_section(section, lang))
    return {"lesson": {lang: lesson_blocks}, "explanation": {lang: explanation_blocks}, "summary": {lang: summary_blocks}}


def merge_parts(ar_parts, es_parts):
    merged = {}
    for name in ("lesson", "explanation", "summary"):
        merged[name] = {
            "ar": ar_parts[name]["ar"],
            "es": es_parts[name]["es"],
        }
    return merged


def assert_same(ar, es):
    for key in ("schemaVersion", "id", "windowId", "number"):
        if ar.get(key) != es.get(key):
            raise Exception(f"{key} mismatch")
    for lang, src in (("ar", ar), ("es", es)):
        if src.get("language") != lang:
            raise Exception(f"{lang}: language mismatch")
        if not str(src.get("title") or ""):
            raise Exception(f"{lang}: missing title")
        if not str(src.get("lesson") or ""):
            raise Exception(f"{lang}: missing lesson")
        if not str(src.get("summary") or ""):
            raise Exception(f"{lang}: missing summary")
        exp = src.get("explanation")
        if not isinstance(exp, list) or not exp:
            raise Exception(f"{lang}: explanation must be non-empty list")
    if len(ar["explanation"]) != len(es["explanation"]):
        raise Exception("different number of sections")
    for i, (a, e) in enumerate(zip(ar["explanation"], es["explanation"]), 1):
        a_source = bool(str(a.get("source") or "").strip())
        e_source = bool(str(e.get("source") or "").strip())
        if a_source != e_source:
            raise Exception(f"section {i} has source mismatch")
        if not str(a.get("title") or "").strip() or not str(e.get("title") or "").strip():
            raise Exception(f"section {i} missing title in one language")
        if not str(a.get("content") or "").strip() or not str(e.get("content") or "").strip():
            raise Exception(f"section {i} missing content in one language")


def build_internal(ar, es):
    return {"schemaVersion": 1,
            "id": ar["id"], "windowId": ar["windowId"], "number": ar["number"], "status": "draft",
            "titles": {"ar": ar["title"].strip(), "es": es["title"].strip()},
            "parts": merge_parts(to_parts(ar, "ar"), to_parts(es, "es"))}


def main(argv):
    if len(argv) < 4 or argv[2] != "--es":
        fail("uso: import_draft_lesson.py entrada.ar.json --es entrada.es.json [--assets ruta]")
    ar = load(argv[1])
    es = load(argv[3])
    assets = Path(argv[5]) if len(argv) > 5 and argv[4] == "--assets" else Path("app/src/main/assets/content")
    assert_same(ar, es)
    lesson = build_internal(ar, es)
    errors = []
    vc.validate_lesson(lesson, lesson["windowId"], lesson["id"], errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        fail("validation failed; nothing written")
    window_id = lesson["windowId"]
    lesson_id = lesson["id"]
    window_dir = assets / window_id
    if not window_dir.is_dir():
        raise Exception(f"ventana {window_id} no existe")
    index_path = window_dir / "index.json"
    index = vc.load_json(index_path, []) or {"schemaVersion": 1, "windowId": window_id, "count": 0, "lessons": []}
    entries = index.setdefault("lessons", [])
    if any(e.get("number") == lesson["number"] and e.get("id") != lesson_id for e in entries):
        raise Exception(f"number {lesson['number']} already used in {window_id}")
    if any(e.get("id") == lesson_id and e.get("status") == "published" for e in entries):
        raise Exception(f"{lesson_id} ya publicada")
    entry = {"id": lesson_id, "number": lesson["number"], "status": "draft", "titles": lesson["titles"]}
    replaced = False
    for i, e in enumerate(entries):
        if e.get("id") == lesson_id:
            entries[i] = entry
            replaced = True
            break
    if not replaced:
        entries.append(entry)
    entries.sort(key=lambda e: e.get("number", 0))
    index["count"] = len(entries)
    index["schemaVersion"] = 1
    index["windowId"] = window_id
    window_dir.mkdir(parents=True, exist_ok=True)
    (window_dir / f"{lesson_id}.json").write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"LECCION_GUARDADA: {window_dir / (lesson_id + '.json')}")
    print(f"INDICE: {index_path}")
    print(f"ESTADO: draft (no publicada)")
    print(f"SECCIONES_EXPLICACION_AR: {len(ar['explanation'])}")
    print(f"SECCIONES_EXPLICACION_ES: {len(es['explanation'])}")
    return vc.main(["validate_content.py", str(assets)])


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv))
