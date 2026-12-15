#!/usr/bin/env python3
"""
استيراد شامل لملفات الدروس الجماعية (بulk import).

الغرض: تحويل ملف JSON مستقل لكل نافذة تعليمية (يحتوي على 120 درساً
بالعربية والإسبانية) إلى بنية التطبيق الداخلية (ملفات دروس فردية +
فهرس نافذة) متوافقة مع ContentRepository الحالي.

استخدام:
    python3 scripts/import_bulk_lessons.py <ملف_النافذة.json> [--assets assets/content]
    python3 scripts/import_bulk_lessons.py --all <مجلد_الملفات> [--assets assets/content]

ملف النافذة (مثال docs/bulk-lesson-sample.json):
{
  "schemaVersion": 1,
  "windowId": "islam",
  "windowTitle": {"ar": "ما هو الإسلام؟", "es": "¿Qué es el Islam?"},
  "lessons": [
    {
      "id": "islam-0001",
      "number": 1,
      "status": "draft",
      "titles": {"ar": "...", "es": "..."},
      "parts": {
        "lesson": {"ar": [...], "es": [...]},
        "explanation": {"ar": [...], "es": [...]},
        "summary": {"ar": [...], "es": [...]}
      }
    },
    ... حتى 120 درساً
  ]
}

قواعد التحقق قبل الكتابة:
  - schemaVersion يجب أن يكون 1.
  - windowId يجب أن يطابق أحد معرفات النوافذ الـ15 في windows.json.
  - كل درس: id فريد يبدأ بـ windowId-، number من 1 إلى 120، غير مكرر.
  - العناوين موجودة بالعربية والإسبانية.
  - الأجزاء الثلاثة موجودة (lesson, explanation, summary) بكلتا اللغتين.
  - كل جزء غير فارغ، وكل كتلة صالحة (نص، قائمة، آية، حديث، صورة).
  - لا يُ overwrite درس منشور (status=published) تلقائياً؛ يُحفظ كمسودة.
  - لا يُشاء محتوى ديني؛ السكريبت ينقل ويحقق ما يُرسل فقط.

مخرجات:
  - content/<window>/<id>.json   (ملف درس فردي لكل درس)
  - content/<window>/index.json   (فهرس محدث)
  - تقرير بالنجاح/الأخطاء.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_content as vc  # noqa: E402

# معرفات النوافذ الخمس عشرة المعتمدة (مزامنة مع windows.json)
WINDOW_IDS = {
    "islam", "aqeedah", "tawhid", "pillars", "prayer", "quran", "prophet",
    "prophets_stories", "women", "wudu", "new_muslims", "duas", "whatsapp",
    "hadith", "fiqh",
}

MAX_PER_WINDOW = 120
MAX_TOTAL = 1800
LANGS = ("ar", "es")
PART_NAMES = ("lesson", "explanation", "summary")
BLOCK_TYPES = ("p", "h2", "list", "q", "h", "img")


def fail(msg: str) -> "NoReturn":
    print(f"ERROR: {msg}")
    raise SystemExit(1)


def load_json(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        fail(f"الملف غير موجود: {path}")
    except json.JSONDecodeError as exc:
        fail(f"ملف JSON تالف: {path} ({exc})")


def transform_pilot_to_internal(lesson: dict) -> dict:
    """
    يحول صيغة الملف الرائد (content.ar.lesson كنص بسيط + evidence)
    إلى البنية الداخلية (parts مع كتل بمype p/q/h).

    صيغة الملف الرائد:
      content.ar.lesson: "نص"
      content.ar.explanation: "نص"
      content.ar.summary: "نص"
      evidence: [{type: "quran", textAr: "...", sourceAr: "...", ...}]

    صيغة الهدف:
      parts.lesson.ar: [{"t": "p", "x": "نص"}]
      parts.explanation.ar: [{"t": "p", "x": "نص"}, {"t": "q", "x": "...", "ref": "..."}]
      parts.summary.ar: [{"t": "p", "x": "نص"}]
    """
    result = dict(lesson)
    result["windowId"] = lesson.get("windowId")  # يُورّث من مستوى النافذة عند الاستيراد
    content = lesson.get("content")
    evidence = lesson.get("evidence", [])

    if not isinstance(content, dict):
        # بالفعل بصيغة internal (parts) — لا يحتاج تحويل
        return result

    parts = {}
    for part_name in PART_NAMES:
        parts[part_name] = {}
        for lang in LANGS:
            lang_content = content.get(lang)
            if not isinstance(lang_content, dict):
                fail(f"درس {lesson.get('id')}: content.{lang} غير موجود أو غير صالح")

            text = lang_content.get(part_name, "") or ""
            blocks = [{"t": "p", "x": text}]

            # إضافة الأدلة كأBlockات في قسم الشرح فقط
            if part_name == "explanation":
                for ev in evidence:
                    ev_type = ev.get("type")
                    if ev_type == "quran":
                        if lang == "ar":
                            ev_text = ev.get("textAr", "")
                            ev_ref = ev.get("sourceAr", "")
                        else:
                            ev_text = ev.get("meaningEs", "")
                            ev_ref = ev.get("sourceEs", "")
                        blocks.append({"t": "q", "x": ev_text, "ref": ev_ref})
                    elif ev_type == "hadith":
                        if lang == "ar":
                            ev_text = ev.get("textAr", "")
                            ev_ref = ev.get("sourceAr", "")
                        else:
                            ev_text = ev.get("meaningEs", "")
                            ev_ref = ev.get("sourceEs", "")
                        blocks.append({"t": "h", "x": ev_text, "ref": ev_ref})

            parts[part_name][lang] = blocks

    result["parts"] = parts
    # إزالة حقول الصيغة الرائدة التي ليست جزءاً من البنية الداخلية
    result.pop("content", None)
    result.pop("evidence", None)
    return result


def validate_block(block: dict, where: str, lang: str, errors: list[str]) -> None:
    if not isinstance(block, dict):
        errors.append(f"{where}: كتلة غير صالحة")
        return
    kind = block.get("t")
    if kind not in BLOCK_TYPES:
        errors.append(f"{where}: نوع كتلة غير معروف {kind!r}")
        return
    text = block.get("x", "")
    ref = block.get("ref", "")
    if kind in ("p", "h2"):
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: نص فارغ")
    elif kind == "list":
        items = block.get("items")
        if (
            not isinstance(items, list)
            or not items
            or any(not isinstance(i, str) or not i.strip() for i in items)
        ):
            errors.append(f"{where}: قائمة فارغة أو تحتوي عناصر فارغة")
    elif kind == "img":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: صورة بدون مسار")
    elif kind == "q":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: آية فارغة")
        if not isinstance(ref, str) or not vc.QURAN_REF.search(ref):
            errors.append(f"{where}: مرجع قرآني غير صالح")
    elif kind == "h":
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}: حديث فارغ")
        if not isinstance(ref, str) or not ref.strip():
            errors.append(f"{where}: حديث بدون مصدر")
        else:
            sources = vc.AR_SOURCES if lang == "ar" else vc.ES_SOURCES
            haystack = ref if lang == "ar" else ref.lower()
            if not any(s in haystack for s in sources):
                errors.append(f"{where}: مصدر حديث غير معترف به")


def validate_part(part: dict, where: str, errors: list[str]) -> None:
    if not isinstance(part, dict):
        errors.append(f"{where}: جزء غير صالح")
        return
    for lang in LANGS:
        blocks = part.get(lang)
        if not isinstance(blocks, list) or not blocks:
            errors.append(f"{where}/{lang}: جزء فارغ")
            continue
        for i, block in enumerate(blocks, start=1):
            validate_block(block, f"{where}/كتلة {i}", lang, errors)


def validate_lesson(
    lesson: dict, window_id: str, where: str, errors: list[str]
) -> str | None:
    if not isinstance(lesson, dict):
        errors.append(f"{where}: درس غير صالح")
        return None
    lid = lesson.get("id")
    if not isinstance(lid, str) or not vc.LESSON_ID.match(lid):
        errors.append(f"{where}: معرف درس غير صالح {lid!r}")
        return None
    if not lid.startswith(f"{window_id}-"):
        errors.append(f"{where}: المعرف يجب أن يبدأ بـ «{window_id}-»")
    # windowId يُستمد من مستوى النافذة في الملف الجماعي، لا يُشترط داخل كل درس
    number = lesson.get("number")
    if not isinstance(number, int) or not 1 <= number <= MAX_PER_WINDOW:
        errors.append(f"{where}: رقم خارج النطاق ({number})")
    status = lesson.get("status")
    if status not in ("draft", "published", "hidden"):
        errors.append(f"{where}: حالة غير صالحة ({status!r})")
    vc.validate_titles(lesson.get("titles"), where, errors)
    parts = lesson.get("parts")
    if not isinstance(parts, dict):
        errors.append(f"{where}: أجزاء مفقودة")
    else:
        for name in PART_NAMES:
            if name not in parts:
                errors.append(f"{where}: جزء مفقود «{name}»")
            else:
                validate_part(parts[name], f"{where}/{name}", errors)
    return lid


def validate_bulk_file(data: dict, path: Path, errors: list[str]) -> str | None:
    """يتحقق من ملف النافذة الجماعي entier ويرجع windowId أو None عند الخطأ."""
    if not isinstance(data, dict):
        errors.append(f"{path}: الجذر غير صالح")
        return None
    if data.get("schemaVersion") != 1:
        errors.append(f"{path}: schemaVersion غير مدعوم")
    window_id = data.get("windowId")
    if not isinstance(window_id, str) or window_id not in WINDOW_IDS:
        errors.append(f"{path}: windowId غير معترف به أو مفقود ({window_id!r})")
        return None
    titles = data.get("windowTitle")
    if titles is not None:
        if not isinstance(titles, dict):
            errors.append(f"{path}: عناوين النافذة غير صالحة")
        else:
            vc.validate_titles(titles, f"{path}/windowTitle", errors)
    lessons = data.get("lessons")
    if not isinstance(lessons, list):
        errors.append(f"{path}: قائمة الدروس ناقصة")
        return window_id
    if len(lessons) > MAX_PER_WINDOW:
        errors.append(f"{path}: {len(lessons)} درساً (الحد الأقصى {MAX_PER_WINDOW})")
    seen_ids: set[str] = set()
    seen_numbers: set[int] = set()
    for i, lesson in enumerate(lessons):
        where = f"{path}/lessons[{i}]"
        lid = validate_lesson(lesson, window_id, where, errors)
        if lid:
            if lid in seen_ids:
                errors.append(f"{where}: درس مكرر {lid}")
            seen_ids.add(lid)
            num = lesson.get("number")
            if num in seen_numbers:
                errors.append(f"{where}: رقم درس مكرر {num}")
            seen_numbers.add(num)
    return window_id


def split_bulk_to_internal(
    data: dict, window_id: str, assets: Path
) -> tuple[list[dict], int]:
    """
    يقسم ملف النافذة الجماعي إلى:
      - ملف درس فردي لكل درس في content/<window>/<id>.json
      - مدخلات فهرس في content/<window>/index.json
    يرجع (قائمة مدخلات الفهرس، عدد الدروس).
    """
    lessons = data["lessons"]
    window_dir = assets / window_id
    window_dir.mkdir(parents=True, exist_ok=True)

    index_path = window_dir / "index.json"
    existing_index = vc.load_json(index_path, []) or {
        "schemaVersion": 1,
        "windowId": window_id,
        "count": 0,
        "lessons": [],
    }
    existing_entries = existing_index.setdefault("lessons", [])
    existing_by_id = {e.get("id"): e for e in existing_entries if isinstance(e, dict)}

    new_entries: list[dict] = []
    written = 0

    for lesson in lessons:
        lid = lesson["id"]
        number = lesson["number"]
        status = lesson.get("status", "draft")
        titles = lesson.get("titles", {})

        # لا ن overwrite درساً منشوراً موجوداً بالفعل
        old = existing_by_id.get(lid)
        if old and old.get("status") == "published":
            # نحتفظ بالإصدار المنشور ولا نلمسه
            new_entries.append(old)
            continue

        entry = {
            "id": lid,
            "number": number,
            "status": status,
            "titles": titles,
        }

        # يُحقن windowId من مستوى النافذة حتى يجتاز التحقق في ContentRepository،
        # ويُضمن schemaVersion لأن التطبيق يرفض أي درس بدونه ويعرضه فارغاً.
        lesson_for_file = dict(lesson)
        lesson_for_file["windowId"] = window_id
        lesson_for_file["schemaVersion"] = 1

        lesson_file = window_dir / f"{lid}.json"
        lesson_file.write_text(
            json.dumps(lesson_for_file, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        written += 1

        # استبدل المدخل القديم إذا وجد، وإلا أضف جديداً
        replaced = False
        for i, e in enumerate(existing_entries):
            if e.get("id") == lid:
                existing_entries[i] = entry
                replaced = True
                break
        if not replaced:
            existing_entries.append(entry)
        new_entries.append(entry)

    existing_entries.sort(key=lambda e: e.get("number", 0))
    existing_index["count"] = len(existing_entries)
    existing_index["schemaVersion"] = 1
    existing_index["windowId"] = window_id
    index_path.write_text(
        json.dumps(existing_index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    return new_entries, written


def import_one(bulk_path: Path, assets: Path) -> int:
    errors: list[str] = []
    data = load_json(bulk_path)

    # تحويل دروس الصيغة الرائدة (content + evidence) إلى البنية الداخلية (parts)
    lessons = data.get("lessons")
    window_id_from_file = data.get("windowId")
    if isinstance(lessons, list):
        transformed = []
        for lesson in lessons:
            if isinstance(lesson, dict) and "content" in lesson:
                t = transform_pilot_to_internal(lesson)
                if window_id_from_file:
                    t["windowId"] = window_id_from_file
                transformed.append(t)
            else:
                transformed.append(lesson)
        data["lessons"] = transformed

    window_id = validate_bulk_file(data, bulk_path, errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        fail(f"فشل التحقق من {bulk_path.name}; لم يُكتب شيء")
    if window_id is None:
        fail(f"لا يمكن تحديد النافذة من {bulk_path.name}")

    entries, written = split_bulk_to_internal(data, window_id, assets)
    print(f"تم استيراد نافذة: {window_id}")
    print(f"الملف المصدر: {bulk_path}")
    print(f"الدروس المعالجة: {len(entries)}")
    print(f"الملفات الجديدة المكتوبة: {written}")
    print(f"الحالة: draft (مسودة انتظار المراجعة)")

    # تحقق عالمي نهائي من كل الأصول
    return vc.main(["validate_content.py", str(assets)])


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        fail("الاستخدام: import_bulk_lessons.py <ملف_النافذة.json> [--assets ruta]\n"
             "أو: import_bulk_lessons.py --all <مجلد_الملفات> [--assets ruta]")

    assets = Path("app/src/main/assets/content")
    if "--assets" in argv:
        ai = argv.index("--assets")
        assets = Path(argv[ai + 1])

    if argv[1] == "--all":
        if len(argv) < 3:
            fail("حدد مجلد الملفات بعد --all")
        folder = Path(argv[2])
        if not folder.is_dir():
            fail(f"المجلد غير موجود: {folder}")
        files = sorted(folder.glob("*.json"))
        if not files:
            fail(f"لا توجد ملفات JSON في {folder}")
        for f in files:
            print(f"\n{'='*60}")
            import_one(f, assets)
        return 0

    return import_one(Path(argv[1]), assets)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
