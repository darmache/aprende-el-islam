#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Valida las lecciones de una sección y bloquea la entrega si hay errores."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "app", "src", "main", "assets", "lessons")

EXAMPLE_HEADING = {
    "ar": "مثال عملي",
    "es": "Ejemplo práctico",
    "pt": "Exemplo prático",
}
QA_LABEL = {"ar": "أسئلة وأجوبة", "es": "Preguntas y respuestas", "pt": "Perguntas e respostas"}

LATIN = re.compile(r"[A-Za-z]{4,}")
FOREIGN = re.compile(r"[\uac00-\ud7af\u4e00-\u9fff\u0400-\u04ff\u0900-\u097f\u3040-\u30ff\u0590-\u05ff]")
ARABIC_RUN = re.compile(r"[\u0600-\u06FF]{3,}")
ARABIC_DIGITS = re.compile(r"[\u0660-\u0669\u06f0-\u06f9]")
CONTROL = re.compile(r"[\u0000-\u0008\u000b\u000c\u000e-\u001f]")
PLACEHOLDER = re.compile(r"(TODO|lorem ipsum|\?\?\?|\{\{|\}\})")
# Marcadores de idioma: nada de portugués dentro del español ni español dentro del portugués.
PT_IN_ES = re.compile(r"ção|\bvocê\b|\bnão\b|\bjá\b|\bmais\b|\bmuito\b|\bentão\b|\bfilho\b|\bóbvio\b|ã[bcilosu]|õ[es]")
ES_IN_PT = re.compile(r"ñ|¿|¡|\bción\b|\bcción\b|\btambién\b|\bpero\b|\baño\b|\bespaña\b|ión\b")
# Títulos repetidos dentro de una misma sección.
def _norm_title(text):
    return re.sub(r"\s+", " ", (text or "")).strip().lower()


def check_lesson(path, errors):
    name = os.path.basename(path)
    with open(path, encoding="utf-8") as handle:
        raw = handle.read()
    try:
        data = json.loads(raw)
    except Exception as exc:
        errors.append(f"{name}: JSON inválido: {exc}")
        return
    for control in CONTROL.findall(raw):
        errors.append(f"{name}: carácter de control U+{ord(control):04X}")
    number = data.get("n")
    for lang in ("ar", "es", "pt"):
        body = data.get(lang)
        if not isinstance(body, dict):
            if lang in ("ar", "es"):
                errors.append(f"{name}: falta el idioma {lang}")
            continue
        sections = body.get("sections") or []
        if len(sections) < 2:
            errors.append(f"{name}/{lang}: {len(sections)} secciones (se esperan al menos 2)")
        if sections and sections[-1].get("heading", "").strip() != EXAMPLE_HEADING[lang]:
            errors.append(f"{name}/{lang}: la última sección no es «{EXAMPLE_HEADING[lang]}»")
        headings = [s.get("heading", "").strip() for s in sections]
        if len(headings) != len(set(headings)):
            errors.append(f"{name}/{lang}: títulos de sección duplicados")
        qa = body.get("qa") or []
        if qa and len(qa) < 3:
            errors.append(f"{name}/{lang}: menos de 3 preguntas y respuestas")
        for field in ("title", "intro", "summary"):
            if not (body.get(field) or "").strip():
                errors.append(f"{name}/{lang}: campo vacío «{field}»")
        texts = [body.get("intro", ""), body.get("summary", "")]
        for section in sections:
            texts.append(section.get("heading", ""))
            blocks = section.get("blocks") or []
            if not blocks:
                errors.append(f"{name}/{lang}: sección «{section.get('heading','')}» sin contenido")
            seen = set()
            for block in blocks:
                kind = block.get("t")
                text = block.get("x", "")
                if kind != "img":
                    texts.append(text)
                if not text.strip():
                    errors.append(f"{name}/{lang}: bloque vacío en «{section.get('heading','')}»")
                if text.strip() in seen:
                    errors.append(f"{name}/{lang}: párrafo repetido en «{section.get('heading','')}»")
                seen.add(text.strip())
                ref = block.get("ref", "")
                if kind == "q":
                    if not re.search(r":\s*\d+", ref):
                        errors.append(f"{name}/{lang}: referencia coránica sin formato: {ref!r}")
                if kind == "h":
                    if not ref.strip():
                        errors.append(f"{name}/{lang}: hadiz sin referencia")
                    if lang == "ar" and "رواه" not in ref and "صحيح" not in ref:
                        errors.append(f"{name}/{lang}: hadiz sin fuente: {ref!r}")
                    if lang != "ar" and not re.search(r"(Sahih|Sunan|Musnad|Muwatta|Bujari|Bukhari|Muslim|Tirmidi|Tirmidhi|Abu Dawud|Nasa'i|Nasai|Ibn Maya|Ibn Mayah)", ref):
                        errors.append(f"{name}/{lang}: hadiz sin fuente: {ref!r}")
                if kind == "img" and not os.path.isfile(
                    os.path.join(ROOT, "app", "src", "main", "assets", text)
                ):
                    errors.append(f"{name}/{lang}: imagen no encontrada: {text!r}")
            for block in blocks:
                if block.get("t") == "list" and not (block.get("items") or []):
                    errors.append(f"{name}/{lang}: lista vacía en «{section.get('heading','')}»")
        all_text = " ".join(texts + [qa.get("q", "") + " " + qa.get("a", "") for qa in (body.get("qa") or [])])
        if PLACEHOLDER.search(all_text):
            errors.append(f"{name}/{lang}: texto de relleno detectado")
        if lang == "ar":
            if LATIN.search(all_text):
                errors.append(f"{name}/{lang}: palabra latina: {LATIN.search(all_text).group(0)}")
            if FOREIGN.search(all_text):
                errors.append(f"{name}/{lang}: carácter de otro alfabeto")
            if ARABIC_DIGITS.search(all_text):
                errors.append(f"{name}/{lang}: cifras orientales (se exigen occidentales)")
        else:
            if ARABIC_RUN.search(all_text):
                errors.append(f"{name}/{lang}: texto árabe inesperado")
            if lang == "es":
                mixed = PT_IN_ES.search(all_text)
                if mixed:
                    errors.append(f"{name}/{lang}: posible portugués dentro del español: {mixed.group(0)!r}")
            if lang == "pt":
                mixed = ES_IN_PT.search(all_text)
                if mixed:
                    errors.append(f"{name}/{lang}: posible español dentro del portugués: {mixed.group(0)!r}")
        if "ﷺ" in all_text and lang != "ar":
            pass
    return {"n": number, "title": {lang: (data.get(lang) or {}).get("title", "") for lang in ("ar", "es", "pt")}}


def main():
    section = sys.argv[1] if len(sys.argv) > 1 else "pillars"
    directory = os.path.join(ASSETS, section)
    files = sorted(f for f in os.listdir(directory) if f.endswith(".json") and f != "index.json")
    errors = []
    titles = {"ar": {}, "es": {}, "pt": {}}
    for name in files:
        info = check_lesson(os.path.join(directory, name), errors)
        if not info:
            continue
        for lang in ("ar", "es", "pt"):
            key = _norm_title(info["title"].get(lang))
            if not key:
                continue
            if key in titles[lang]:
                errors.append(f"{name}: título duplicado en {lang}: «{info['title'][lang]}» (ya usado en {titles[lang][key]})")
            else:
                titles[lang][key] = name
    print(f"lecciones validadas: {len(files)}")
    if errors:
        print(f"ERRORES: {len(errors)}")
        for error in errors[:100]:
            print(" -", error)
        sys.exit(1)
    print("sin errores")


if __name__ == "__main__":
    main()
