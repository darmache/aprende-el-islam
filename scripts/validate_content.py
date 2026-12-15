#!/usr/bin/env python3
"""Valida el contenido educativo empaquetado en assets/content.

Uso:
    python3 scripts/validate_content.py [ruta_assets_content]

Comprueba, sin depender del código de la aplicación:
  - windows.json: versión, límites, 15 ventanas como máximo, ids y títulos.
  - cada <ventana>/index.json: ventana correcta, ids únicos y estado.
  - cada <ventana>/<id>.json: tres partes, dos idiomas, bloques válidos,
    referencias coránicas y fuentes de hadiz.
  - duplicados de id y de número dentro de una ventana.
  - presupuesto total: 1800 lecciones y 120 por ventana.

Una lección solo se considera publicable si su estado es "published" y pasa
todas las comprobaciones. El script devuelve código 1 si hay errores.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SCHEMA_VERSION = 1
MAX_WINDOWS = 15
MAX_PER_WINDOW = 120
MAX_TOTAL = 1800
LANGS = ("ar", "es")
PART_NAMES = ("lesson", "explanation", "summary")
BLOCK_TYPES = ("p", "h2", "list", "q", "h", "img")
STATUSES = ("draft", "published", "hidden")

WINDOW_ID = re.compile(r"^[a-z0-9_]{2,32}$")
LESSON_ID = re.compile(r"^[a-z0-9_]{2,32}-\d{4}$")
QURAN_REF = re.compile(r"[\w\u0600-\u06FF][\w\u0600-\u06FF\s'’._-]*[:：]?\s*\d+")

# Controles de guion: el texto debe ser árabe puro o español puro.
CJK_TEXT = re.compile(r"[\u3000-\u9FFF\uF900-\uFAFF]")
LATIN_TEXT = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]")
ARABIC_TEXT = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")  # letras árabes reales; la ligadura ﷺ se permite

AR_SOURCES = (
    "صحيح", "سنن", "رواه", "مسند", "موطأ", "البخاري", "مسلم",
    "الترمذي", "أبو داود", "النسائي", "ابن ماجه",
)
ES_SOURCES = (
    "sahih", "sunan", "musnad", "muwatta", "bujari", "bukhari",
    "muslim", "tirmidi", "abu dawud", "nasai", "ibn maya", "ibn mayah",
)


def load_json(path: Path, errors: list[str]):
    try:
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        errors.append(f"falta el archivo {path}")
    except json.JSONDecodeError as exc:
        errors.append(f"{path}: JSON mal formado ({exc})")
    return None


def validate_titles(obj, where: str, errors: list[str]) -> None:
    if not isinstance(obj, dict):
        errors.append(f"{where}: faltan los títulos")
        return
    for lang in LANGS:
        value = obj.get(lang)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{where}: falta el título en {lang}")


def validate_block(block, where: str, lang: str, errors: list[str]) -> None:
    if not isinstance(block, dict):
        errors.append(f"{where}: bloque inválido")
        return
    kind = block.get("t")
    if kind not in BLOCK_TYPES:
        errors.append(f"{where}: tipo de bloque desconocido {kind!r}")
        return
    text = block.get("x", "")
    ref = block.get("ref", "")

    # El texto debe estar íntegramente en el idioma del bloque: nada de
    # palabras latinas sueltas en árabe, ni árabes sueltas en español,
    # ni caracteres de otros alfabetos (chino, japonés, coreano...).
    if kind != "img":
        samples = [text, ref] + list(block.get("items") or [])
        for sample in samples:
            if not isinstance(sample, str):
                continue
            if CJK_TEXT.search(sample):
                errors.append(f"{where}: caracteres de otro alfabeto no permitidos")
            if lang == "ar" and LATIN_TEXT.search(sample):
                errors.append(f"{where}: hay palabras en otro idioma dentro del texto árabe")
            if lang == "es" and ARABIC_TEXT.search(sample):
                errors.append(f"{where}: hay palabras en otro idioma dentro del texto español")
    if kind == "p" or kind == "h2":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: texto vacío")
    elif kind == "list":
        items = block.get("items")
        if not isinstance(items, list) or not items or any(
            not isinstance(item, str) or not item.strip() for item in items
        ):
            errors.append(f"{where}: lista vacía o con elementos vacíos")
    elif kind == "img":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: imagen sin ruta")
    elif kind == "q":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: aleya vacía")
        if not isinstance(ref, str) or not QURAN_REF.search(ref):
            errors.append(f"{where}: referencia coránica inválida")
    elif kind == "h":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: hadiz vacío")
        if not isinstance(ref, str) or not ref.strip():
            errors.append(f"{where}: hadiz sin fuente")
        else:
            sources = AR_SOURCES if lang == "ar" else ES_SOURCES
            haystack = ref if lang == "ar" else ref.lower()
            if not any(source in haystack for source in sources):
                errors.append(f"{where}: fuente de hadiz no reconocida")


def validate_part(part, where: str, errors: list[str]) -> None:
    if not isinstance(part, dict):
        errors.append(f"{where}: parte inválida")
        return
    for lang in LANGS:
        blocks = part.get(lang)
        if not isinstance(blocks, list) or not blocks:
            errors.append(f"{where}/{lang}: parte vacía")
            continue
        for index, block in enumerate(blocks, start=1):
            validate_block(block, f"{where}/{lang}/bloque {index}", lang, errors)


def validate_lesson(
    lesson,
    window_id: str,
    where: str,
    errors: list[str],
) -> str | None:
    if not isinstance(lesson, dict):
        errors.append(f"{where}: lección inválida")
        return None
    if lesson.get("schemaVersion") != SCHEMA_VERSION:
        errors.append(f"{where}: schemaVersion no soportada (falta o incorrecta)")
    lesson_id = lesson.get("id")
    if not isinstance(lesson_id, str) or not LESSON_ID.match(lesson_id):
        errors.append(f"{where}: id de lección inválido {lesson_id!r}")
        return None
    if not lesson_id.startswith(f"{window_id}-"):
        errors.append(f"{where}: el id debe empezar por «{window_id}-»")
    if lesson.get("windowId") != window_id:
        errors.append(f"{where}: windowId no coincide con la ventana")
    number = lesson.get("number")
    if not isinstance(number, int) or not 1 <= number <= MAX_PER_WINDOW:
        errors.append(f"{where}: número fuera de rango {number!r}")
    status = lesson.get("status")
    if status not in STATUSES:
        errors.append(f"{where}: estado inválido {status!r}")
    validate_titles(lesson.get("titles"), where, errors)
    parts = lesson.get("parts")
    if not isinstance(parts, dict):
        errors.append(f"{where}: faltan las tres partes")
    else:
        for name in PART_NAMES:
            if name not in parts:
                errors.append(f"{where}: falta la parte «{name}»")
            else:
                validate_part(parts[name], f"{where}/{name}", errors)
    return lesson_id


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(
        "app/src/main/assets/content"
    )
    errors: list[str] = []
    warnings: list[str] = []

    catalog = load_json(root / "windows.json", errors)
    if catalog is None:
        return report(errors, warnings, 0, 0)

    if catalog.get("schemaVersion") != SCHEMA_VERSION:
        errors.append("windows.json: schemaVersion no soportada")
    limits = catalog.get("limits") or {}
    if limits.get("maxWindows") != MAX_WINDOWS:
        errors.append("windows.json: maxWindows debe ser 15")
    if limits.get("maxLessonsPerWindow") != MAX_PER_WINDOW:
        errors.append("windows.json: maxLessonsPerWindow debe ser 120")
    if limits.get("maxLessons") != MAX_TOTAL:
        errors.append("windows.json: maxLessons debe ser 1800")

    windows = catalog.get("windows")
    if not isinstance(windows, list):
        errors.append("windows.json: falta el arreglo windows")
        return report(errors, warnings, 0, 0)
    if len(windows) > MAX_WINDOWS:
        errors.append(f"windows.json: {len(windows)} ventanas (máximo {MAX_WINDOWS})")

    window_ids: set[str] = set()
    orders: set[int] = set()
    sections: set[int] = set()
    for index, window in enumerate(windows):
        where = f"windows[{index}]"
        if not isinstance(window, dict):
            errors.append(f"{where}: ventana inválida")
            continue
        window_id = window.get("id")
        if not isinstance(window_id, str) or not WINDOW_ID.match(window_id):
            errors.append(f"{where}: id de ventana inválido {window_id!r}")
            continue
        if window_id in window_ids:
            errors.append(f"{where}: ventana duplicada {window_id}")
        window_ids.add(window_id)
        order = window.get("order")
        if order in orders:
            errors.append(f"{where}: orden duplicado {order}")
        orders.add(order)
        section = window.get("sectionIndex")
        if section is not None:
            if section in sections:
                errors.append(f"{where}: sectionIndex duplicado {section}")
            sections.add(section)
        validate_titles(window.get("titles"), where, errors)

    total = 0
    for window_id in sorted(window_ids):
        index_path = root / window_id / "index.json"
        index = load_json(index_path, errors)
        if index is None:
            continue
        if index.get("schemaVersion") != SCHEMA_VERSION:
            errors.append(f"{index_path}: schemaVersion no soportada")
        if index.get("windowId") != window_id:
            errors.append(f"{index_path}: windowId no coincide")
        entries = index.get("lessons")
        if not isinstance(entries, list):
            errors.append(f"{index_path}: falta el arreglo lessons")
            continue
        declared = index.get("count")
        if declared != len(entries):
            errors.append(
                f"{index_path}: count={declared} pero hay {len(entries)} entradas"
            )
        ids: set[str] = set()
        numbers: set[int] = set()
        for entry_index, entry in enumerate(entries):
            where = f"{index_path}/lessons[{entry_index}]"
            if not isinstance(entry, dict):
                errors.append(f"{where}: entrada inválida")
                continue
            lesson_id = entry.get("id")
            if not isinstance(lesson_id, str) or not LESSON_ID.match(lesson_id):
                errors.append(f"{where}: id inválido {lesson_id!r}")
                continue
            if lesson_id in ids:
                errors.append(f"{where}: lección duplicada {lesson_id}")
            ids.add(lesson_id)
            number = entry.get("number")
            if number in numbers:
                errors.append(f"{where}: número duplicado {number}")
            numbers.add(number)
            if entry.get("status") not in STATUSES:
                errors.append(f"{where}: estado inválido {entry.get('status')!r}")
            validate_titles(entry.get("titles"), where, errors)
            total += 1

            lesson_path = root / window_id / f"{lesson_id}.json"
            lesson = load_json(lesson_path, errors)
            if lesson is None:
                continue
            validated = validate_lesson(
                lesson, window_id, str(lesson_path), errors
            )
            if validated and validated != lesson_id:
                errors.append(
                    f"{lesson_path}: id {validated} no coincide con {lesson_id}"
                )
            if lesson.get("number") != number:
                errors.append(f"{lesson_path}: number no coincide con el índice")

        if len(ids) > MAX_PER_WINDOW:
            errors.append(
                f"{window_id}: {len(ids)} lecciones (máximo {MAX_PER_WINDOW})"
            )
        if not entries:
            warnings.append(f"{window_id}: ventana vacía (pendiente de contenido)")

    if total > MAX_TOTAL:
        errors.append(f"total: {total} lecciones (máximo {MAX_TOTAL})")
    if len(window_ids) != MAX_WINDOWS:
        warnings.append(f"hay {len(window_ids)} ventanas, se esperaban {MAX_WINDOWS}")

    return report(errors, warnings, total, len(window_ids))


def report(
    errors: list[str],
    warnings: list[str],
    total: int,
    windows: int,
) -> int:
    for warning in warnings:
        print(f"AVISO: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(
        f"\nResumen: {windows} ventanas, {total} lecciones, "
        f"{len(errors)} errores, {len(warnings)} avisos."
    )
    if errors:
        print("RESULTADO: INVÁLIDO")
        return 1
    print("RESULTADO: VÁLIDO")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
