# -*- coding: utf-8 -*-
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import women_a, women_b, women_c, women_d, women_e, women_f, women_g, women_h, women_i, women_j, women_k, women_l, women_m, women_n, women_o, women_p, women_q, women_r
from women_examples import EXAMPLES

ALL = (women_a.LESSONS + women_b.LESSONS + women_c.LESSONS +
       women_d.LESSONS + women_e.LESSONS + women_f.LESSONS + women_g.LESSONS + women_h.LESSONS + women_i.LESSONS + women_j.LESSONS + women_k.LESSONS + women_l.LESSONS + women_m.LESSONS + women_n.LESSONS + women_o.LESSONS + women_p.LESSONS + women_q.LESSONS + women_r.LESSONS)

# order by n
by_n = {l["n"]: l for l in ALL}

assets = os.path.join(os.path.dirname(HERE), "app", "src", "main", "assets", "lessons", "women")
os.makedirs(assets, exist_ok=True)

# How many lessons to include now (batch 1 = 10)
BATCH = 150

EXAMPLE_HEADING = {"ar": "مثال عملي", "es": "Ejemplo práctico", "pt": "Exemplo prático"}

def to_sections(secs, n, lang):
    out = []
    for item in secs:
        heading, paras = item[0], item[1]
        ev = item[2] if len(item) > 2 else None
        blocks = []
        for p in paras:
            blocks.append({"t": "p", "x": p})
        if ev:
            blocks.append({"t": "q", "ref": ev[0], "x": ev[1]})
        out.append({"heading": heading, "blocks": blocks})
    example = EXAMPLES[n][{"ar": 0, "es": 1, "pt": 2}[lang]]
    out.append({
        "heading": EXAMPLE_HEADING[lang],
        "blocks": [
            {"t": "p", "x": example},
        ],
    })
    return out

index_entries = []
for n in range(1, BATCH + 1):
    if n not in by_n:
        raise SystemExit(f"missing lesson {n}")
    l = by_n[n]
    out = {
        "n": n,
        "ar": {
            "title": l["ar"]["title"],
            "intro": l["ar"]["intro"],
            "sections": to_sections(l["ar"]["secs"], n, "ar"),
            "qa": [{"q": qa[0], "a": qa[1]} for qa in l["ar"]["qa"]],
            "summary": l["ar"]["summary"],
        },
        "es": {
            "title": l["es"]["title"],
            "intro": l["es"]["intro"],
            "sections": to_sections(l["es"]["secs"], n, "es"),
            "qa": [{"q": qa[0], "a": qa[1]} for qa in l["es"]["qa"]],
            "summary": l["es"]["summary"],
        },
        "pt": {
            "title": l["pt"]["title"],
            "intro": l["pt"]["intro"],
            "sections": to_sections(l["pt"]["secs"], n, "pt"),
            "qa": [{"q": qa[0], "a": qa[1]} for qa in l["pt"]["qa"]],
            "summary": l["pt"]["summary"],
        },
    }
    path = os.path.join(assets, f"{n:03d}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")
    index_entries.append({
        "n": n,
        "es": l["es"]["title"],
        "pt": l["pt"]["title"],
        "ar": l["ar"]["title"],
    })
    print("wrote", path)

with open(os.path.join(assets, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"lessons": index_entries}, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("index written with", len(index_entries), "lessons")
