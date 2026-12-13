#!/usr/bin/env python3
"""Añade o actualiza una lección en assets/content de forma segura.

Uso:
    python3 scripts/add_lesson.py ruta/leccion.json [--assets ruta/assets/content]

El archivo debe respetar docs/lesson-sample.json. El script:
  1. valida la lección completa (tres partes, dos idiomas, referencias);
  2. rechaza ids duplicados o números ya usados en la misma ventana;
  3. escribe <ventana>/<id>.json;
  4. actualiza <ventana>/index.json ordenado por número;
  5. ejecuta la validación global al terminar.

No genera contenido religioso: solo copia y ordena lo que se le entrega.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_content as vc  # noqa: E402


def fail(message: str) -> "NoReturn":
    print(f"ERROR: {message}")
    raise SystemExit(1)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        fail("indica la ruta del archivo de la lección")
    source = Path(argv[1])
    assets = Path(argv[3]) if len(argv) > 3 and argv[2] == "--assets" else Path(
        "app/src/main/assets/content"
    )

    lesson = vc.load_json(source, [])
    if lesson is None:
        fail(f"no se pudo leer {source}")
    errors: list[str] = []
    lesson_id = vc.validate_lesson(lesson, lesson.get("windowId", ""), str(source), errors)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        fail(f"{len(errors)} errores en la lección; no se ha escrito nada")
    if lesson_id is None:
        fail("la lección no tiene un id válido")

    window_id = lesson["windowId"]
    window_dir = assets / window_id
    if not window_dir.is_dir():
        fail(f"la ventana «{window_id}» no existe en {assets}")

    index_path = window_dir / "index.json"
    index = vc.load_json(index_path, []) or {
        "schemaVersion": 1,
        "windowId": window_id,
        "count": 0,
        "lessons": [],
    }
    entries = index.setdefault("lessons", [])

    duplicates = [entry for entry in entries if entry.get("id") == lesson_id]
    same_number = [
        entry
        for entry in entries
        if entry.get("number") == lesson["number"] and entry.get("id") != lesson_id
    ]
    if same_number:
        fail(
            f"el número {lesson['number']} ya lo usa "
            f"{same_number[0].get('id')} en la ventana {window_id}"
        )

    new_entry = {
        "id": lesson_id,
        "number": lesson["number"],
        "status": lesson["status"],
        "titles": lesson["titles"],
    }
    if duplicates:
        entries[entries.index(duplicates[0])] = new_entry
        action = "actualizada"
    else:
        entries.append(new_entry)
        action = "añadida"

    entries.sort(key=lambda entry: entry.get("number", 0))
    index["count"] = len(entries)
    index["schemaVersion"] = 1
    index["windowId"] = window_id

    window_dir.mkdir(parents=True, exist_ok=True)
    with (window_dir / f"{lesson_id}.json").open("w", encoding="utf-8") as handle:
        json.dump(lesson, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    with index_path.open("w", encoding="utf-8") as handle:
        json.dump(index, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    print(f"Lección {action}: {window_id}/{lesson_id}.json")
    print(f"Índice actualizado: {len(entries)} lecciones en {window_id}")
    return vc.main(["validate_content.py", str(assets)])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
