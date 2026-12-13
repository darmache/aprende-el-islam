#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera una página HTML para ver y copiar las lecciones de una sección.

Uso:
    python3 scripts/build_preview.py            # todas las secciones
    python3 scripts/build_preview.py pillars    # solo una sección

Salida (en la raíz del proyecto, servida por http.server):
    preview-<seccion>.html   visor de lecciones (AR / ES / PT)
    preview.html             índice de secciones
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "app", "src", "main", "assets", "lessons")

SECTIONS = [
    ("islam", "¿Qué es el Islam?", "أركان الإسلام والإسلام", "O que é o Islã?"),
    ("aqeedah", "La creencia", "أركان الإيمان", "A crença"),
    ("tawhid", "El Tawhid", "التوحيد", "O Tawhid"),
    ("pillars", "Los cinco pilares", "أركان الإسلام", "Os cinco pilares"),
    ("quran", "El Corán", "القرآن الكريم", "O Corão"),
    ("women", "La mujer en el Islam", "المرأة في الإسلام", "A mulher no Islã"),
]

LABELS = {
    "ar": {
        "intro": "مقدمة",
        "example": "مثال عملي",
        "qa": "أسئلة وأجوبة",
        "summary": "الخلاصة",
        "copy": "نسخ الدرس",
        "copied": "تم النسخ",
        "lesson": "الدرس",
        "question": "سؤال",
        "answer": "جواب",
        "empty": "قريبًا، سيتم إضافة دروس جديدة",
        "back": "كل الأقسام",
    },
    "es": {
        "intro": "Introducción",
        "example": "Ejemplo práctico",
        "qa": "Preguntas y respuestas",
        "summary": "Resumen",
        "copy": "Copiar lección",
        "copied": "Copiado",
        "lesson": "Lección",
        "question": "Pregunta",
        "answer": "Respuesta",
        "empty": "Pronto se añadirán nuevas lecciones",
        "back": "Todas las secciones",
    },
    "pt": {
        "intro": "Introdução",
        "example": "Exemplo prático",
        "qa": "Perguntas e respostas",
        "summary": "Resumo",
        "copy": "Copiar lição",
        "copied": "Copiado",
        "lesson": "Lição",
        "question": "Pergunta",
        "answer": "Resposta",
        "empty": "Em breve serão adicionadas novas lições",
        "back": "Todas as seções",
    },
}


def load_section(slug):
    directory = os.path.join(ASSETS, slug)
    if not os.path.isdir(directory):
        return []
    lessons = []
    for name in sorted(os.listdir(directory)):
        if not name.endswith(".json") or name == "index.json":
            continue
        path = os.path.join(directory, name)
        try:
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
        except Exception:
            continue
        number = data.get("n")
        if not isinstance(number, int):
            continue
        item = {"n": number}
        for lang in ("ar", "es", "pt"):
            body = data.get(lang)
            if not isinstance(body, dict):
                continue
            item[lang] = {
                "title": body.get("title", ""),
                "intro": body.get("intro", ""),
                "sections": body.get("sections", []),
                "example": body.get("example", ""),
                "qa": body.get("qa", []),
                "summary": body.get("summary", ""),
            }
        if all(lang in item for lang in ("ar", "es", "pt")):
            lessons.append(item)
    lessons.sort(key=lambda lesson: lesson["n"])
    return lessons


def safe_json(value):
    return json.dumps(value, ensure_ascii=False).replace("</", "<\\/")


def viewer(slug, title_es, title_ar, title_pt, lessons):
    data = safe_json(lessons)
    labels = safe_json(LABELS)
    empty = LABELS["ar"]["empty"]
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_ar} · vista previa</title>
<style>
:root {{
  --bg:#0f1c24; --card:#162b35; --card2:#1d3743; --line:#29505d;
  --txt:#eaf6f7; --dim:#9db9c0; --rose:#e8628a; --gold:#e8c86a; --green:#7fd6b0;
}}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--txt);
  font-family:"Segoe UI",Roboto,"Noto Naskh Arabic",Arial,sans-serif; }}
a {{ color:var(--gold); }}
header {{ padding:18px 16px 10px; border-bottom:1px solid var(--line); }}
header h1 {{ margin:0 0 4px; font-size:20px; }}
header .sub {{ color:var(--dim); font-size:13px; }}
.wrap {{ max-width:1180px; margin:0 auto; padding:14px 16px 60px; }}
.toolbar {{ display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin:10px 0 16px; }}
.chip {{ border:1px solid var(--line); background:var(--card); color:var(--txt);
  padding:7px 14px; border-radius:20px; cursor:pointer; font-size:14px; }}
.chip.on {{ background:var(--rose); border-color:var(--rose); color:#fff; font-weight:700; }}
.count {{ margin-inline-start:auto; color:var(--dim); font-size:13px; }}
.layout {{ display:grid; grid-template-columns:290px 1fr; gap:16px; }}
@media (max-width:820px) {{ .layout {{ grid-template-columns:1fr; }} }}
.list {{ background:var(--card); border-radius:16px; padding:8px; max-height:76vh; overflow:auto; }}
@media (max-width:820px) {{ .list {{ max-height:240px; }} }}
.item {{ display:flex; gap:10px; padding:10px; border-radius:10px; cursor:pointer; font-size:14px; }}
.item:hover {{ background:var(--card2); }}
.item.on {{ background:var(--rose); color:#fff; }}
.num {{ color:var(--gold); font-weight:700; min-width:34px; }}
.item.on .num {{ color:#fff; }}
.doc {{ background:var(--card); border-radius:16px; padding:20px; }}
.doc[dir="rtl"] {{ text-align:right; }}
.doc h2 {{ font-size:22px; margin:2px 0 10px; }}
.doc h3 {{ font-size:18px; margin:26px 0 10px; color:var(--gold); }}
.doc p {{ line-height:1.95; margin:0 0 12px; font-size:16px; }}
.doc .label {{ display:inline-block; background:var(--card2); border:1px solid var(--line);
  color:var(--green); font-size:12px; padding:3px 10px; border-radius:14px; margin:18px 0 8px; }}
.doc blockquote {{ margin:14px 0; padding:12px 16px; border-inline-start:4px solid var(--green);
  background:var(--card2); border-radius:10px; line-height:1.9; font-size:16px; }}
.doc .ref {{ display:block; margin-top:6px; color:var(--gold); font-size:13px; }}
.doc .hadith {{ border-inline-start-color:var(--gold); }}
.doc ul {{ line-height:1.9; padding-inline-start:22px; }}
.actions {{ display:flex; gap:10px; flex-wrap:wrap; margin-top:22px; padding-top:16px; border-top:1px solid var(--line); }}
.btn {{ background:var(--rose); color:#fff; border:0; padding:10px 18px; border-radius:10px;
  font-size:14px; cursor:pointer; text-decoration:none; display:inline-block; }}
.btn.g {{ background:transparent; border:1px solid var(--line); color:var(--txt); }}
.empty {{ padding:60px 10px; text-align:center; color:var(--dim); font-size:17px; }}
.qa {{ background:var(--card2); border-radius:12px; padding:12px 16px; margin:8px 0; }}
.qa b {{ color:var(--gold); }}
</style>
</head>
<body>
<header>
  <h1>{title_ar} · vista previa / previsualização</h1>
  <div class="sub">{title_es} · {title_pt} — <a href="preview.html">índice</a></div>
</header>
<div class="wrap">
  <div class="toolbar">
    <button class="chip" data-lang="ar">العربية</button>
    <button class="chip" data-lang="es">Español</button>
    <button class="chip" data-lang="pt">Português</button>
    <span class="count" id="count"></span>
  </div>
  <div class="layout">
    <div class="list" id="list"></div>
    <div class="doc" id="doc"><div class="empty">{empty}</div></div>
  </div>
</div>
<script>
const DATA = {data};
const L = {labels};
let lang = "ar";
let current = DATA.length ? DATA[0].n : null;

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s == null ? "" : s);
const pad = (n) => String(n).padStart(3, "0");

function titles() {{
  return DATA.map((lesson) => ({{
    n: lesson.n,
    title: (lesson[lang] && lesson[lang].title) || ("Lección " + pad(lesson.n)),
  }}));
}}

function renderList() {{
  const box = $("list");
  box.innerHTML = "";
  if (!DATA.length) return;
  titles().forEach((item) => {{
    const row = document.createElement("div");
    row.className = "item" + (item.n === current ? " on" : "");
    row.innerHTML = '<span class="num">' + pad(item.n) + '</span><span>' + esc(item.title) + '</span>';
    row.onclick = () => {{ current = item.n; renderList(); renderDoc(); }};
    box.appendChild(row);
  }});
}}

function renderDoc() {{
  const lesson = DATA.find((x) => x.n === current);
  const doc = $("doc");
  doc.setAttribute("dir", lang === "ar" ? "rtl" : "ltr");
  doc.setAttribute("lang", lang);
  if (!lesson) {{
    doc.innerHTML = '<div class="empty">' + L[lang].empty + '</div>';
    return;
  }}
  const body = lesson[lang];
  if (!body) {{
    doc.innerHTML = '<div class="empty">' + L[lang].empty + '</div>';
    return;
  }}
  const t = L[lang];
  let html = '<h2>' + pad(lesson.n) + " — " + esc(body.title) + '</h2>';
  html += '<div class="label">' + t.intro + '</div><p>' + esc(body.intro) + '</p>';
  (body.sections || []).forEach((section) => {{
    if (!section) return;
    if (section.heading && section.heading !== t.example) {{
      html += '<h2 style="font-size:19px;margin-top:26px">' + esc(section.heading) + '</h2>';
    }}
    (section.blocks || []).forEach((b) => {{
      const x = esc(b.x);
      if (b.t === "h2") {{ html += '<h3>' + x + '</h3>'; }}
      else if (b.t === "q") {{
        html += '<blockquote>﴿' + x + '﴾' + (b.ref ? '<span class="ref">[' + esc(b.ref) + ']</span>' : '') + '</blockquote>';
      }}
      else if (b.t === "h") {{
        html += '<blockquote class="hadith">«' + x + '»' + (b.ref ? '<span class="ref">' + esc(b.ref) + '</span>' : '') + '</blockquote>';
      }}
      else if (b.t === "list") {{
        html += '<ul>' + (b.items || []).map((it) => '<li>' + esc(it) + '</li>').join("") + '</ul>';
      }}
      else if (x) {{ html += '<p>' + x + '</p>'; }}
    }});
  }});
  if (body.example) {{
    html += '<div class="label">' + t.example + '</div><p>' + esc(body.example) + '</p>';
  }}
  if ((body.qa || []).length) {{
    html += '<div class="label">' + t.qa + '</div>';
    body.qa.forEach((qa, i) => {{
      html += '<div class="qa"><b>' + (i + 1) + '. ' + esc(qa.q) + '</b><br>' + esc(qa.a) + '</div>';
    }});
  }}
  if (body.summary) {{
    html += '<div class="label">' + t.summary + '</div><p>' + esc(body.summary) + '</p>';
  }}
  html += '<div class="actions">'
    + '<button class="btn" id="copy">' + t.copy + '</button>'
    + '<a class="btn g" href="preview.html">' + t.back + '</a>'
    + '</div>';
  doc.innerHTML = html;
  const btn = $("copy");
  if (btn) btn.onclick = () => copyLesson(lesson, body, t, btn);
}}

function plain(lesson, body, t) {{
  const lines = [];
  lines.push(t.lesson + " " + pad(lesson.n) + " — " + body.title);
  lines.push("");
  lines.push(t.intro + ":");
  lines.push(body.intro);
  lines.push("");
  (body.sections || []).forEach((section) => {{
    if (!section) return;
    if (section.heading) {{ lines.push(section.heading); lines.push(""); }}
    (section.blocks || []).forEach((b) => {{
      if (b.t === "h2") {{ lines.push("— " + b.x); }}
      else if (b.t === "q") {{ lines.push("﴿" + b.x + "﴾" + (b.ref ? " [" + b.ref + "]" : "")); }}
      else if (b.t === "h") {{ lines.push("«" + b.x + "»" + (b.ref ? " " + b.ref : "")); }}
      else if (b.t === "list") {{ (b.items || []).forEach((it) => lines.push("- " + it)); }}
      else if (b.x) {{ lines.push(b.x); }}
    }});
    lines.push("");
  }});
  if (body.example) {{ lines.push(t.example + ":"); lines.push(body.example); lines.push(""); }}
  if ((body.qa || []).length) {{
    lines.push(t.qa + ":");
    body.qa.forEach((qa, i) => {{
      lines.push((i + 1) + ". " + qa.q);
      lines.push("   " + qa.a);
    }});
    lines.push("");
  }}
  if (body.summary) {{ lines.push(t.summary + ":"); lines.push(body.summary); }}
  return lines.join("\\n").trim();
}}

function copyLesson(lesson, body, t, btn) {{
  const text = plain(lesson, body, t);
  const done = () => {{
    const old = btn.textContent;
    btn.textContent = "✓ " + t.copied;
    setTimeout(() => {{ btn.textContent = old; }}, 1600);
  }};
  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(text).then(done).catch(() => fallback(text, done));
  }} else {{ fallback(text, done); }}
}}

function fallback(text, done) {{
  const area = document.createElement("textarea");
  area.value = text;
  area.style.position = "fixed";
  area.style.opacity = "0";
  document.body.appendChild(area);
  area.select();
  try {{ document.execCommand("copy"); done(); }} catch (e) {{}}
  document.body.removeChild(area);
}}

document.querySelectorAll("[data-lang]").forEach((chip) => {{
  chip.onclick = () => {{
    lang = chip.dataset.lang;
    document.querySelectorAll("[data-lang]").forEach((c) => c.classList.toggle("on", c === chip));
    renderList();
    renderDoc();
  }};
}});

const initial = document.querySelector('[data-lang="ar"]');
if (initial) initial.classList.add("on");
$("count").textContent = DATA.length + " · " + L.ar.lesson;
renderList();
renderDoc();
</script>
</body>
</html>
"""


def index_page(counts):
    rows = []
    for slug, es, ar, pt in SECTIONS:
        count = counts.get(slug, 0)
        state = f"{count} lecciones" if count else "vacío · فارغ"
        rows.append(
            f'<a class="row" href="preview-{slug}.html">'
            f'<span class="t">{ar}</span>'
            f'<span class="d">{es} · {pt}</span>'
            f'<span class="c">{state}</span></a>'
        )
    return """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Islam Para Todos · vista previa</title>
<style>
body { margin:0; background:#0f1c24; color:#eaf6f7;
  font-family:"Segoe UI",Roboto,"Noto Naskh Arabic",Arial,sans-serif; }
.wrap { max-width:820px; margin:0 auto; padding:26px 16px 60px; }
h1 { font-size:22px; margin:0 0 4px; }
p.sub { color:#9db9c0; font-size:13px; margin:0 0 22px; }
.row { display:flex; flex-wrap:wrap; gap:6px 14px; align-items:baseline;
  background:#162b35; border:1px solid #29505d; border-radius:14px;
  padding:15px 18px; margin-bottom:10px; text-decoration:none; color:#eaf6f7; }
.row:hover { background:#1d3743; }
.t { font-size:17px; font-weight:700; color:#e8c86a; min-width:210px; }
.d { color:#9db9c0; font-size:13px; }
.c { margin-inline-start:auto; color:#7fd6b0; font-size:13px; }
</style>
</head>
<body>
<div class="wrap">
  <h1>Islam Para Todos · vista previa del contenido</h1>
  <p class="sub">Ver y copiar las lecciones en árabe, español y portugués · عرض ونسخ الدروس</p>
  """ + "\n  ".join(rows) + """
</div>
</body>
</html>
"""


def main():
    wanted = sys.argv[1:] or [slug for slug, *_ in SECTIONS]
    counts = {}
    for slug, es, ar, pt in SECTIONS:
        lessons = load_section(slug)
        counts[slug] = len(lessons)
        if slug not in wanted and len(wanted) != len(SECTIONS):
            continue
        output = os.path.join(ROOT, f"preview-{slug}.html")
        with open(output, "w", encoding="utf-8") as handle:
            handle.write(viewer(slug, es, ar, pt, lessons))
        print(f"{slug}: {len(lessons)} lecciones -> {os.path.basename(output)}")
    with open(os.path.join(ROOT, "preview.html"), "w", encoding="utf-8") as handle:
        handle.write(index_page(counts))


if __name__ == "__main__":
    main()
