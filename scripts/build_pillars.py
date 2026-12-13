# -*- coding: utf-8 -*-
import json, os
import pillars_a, pillars_a2, pillars_a3, pillars_a4, pillars_b, pillars_c, pillars_d, pillars_e, pillars_f, pillars_g, pillars_h, pillars_i, pillars_j, pillars_k, pillars_l, pillars_m, pillars_n, pillars_o, pillars_p, pillars_q, pillars_r, pillars_s, pillars_t, pillars_u, pillars_v, pillars_w, pillars_x, pillars_y, pillars_z, pillars_aa, pillars_ab, pillars_ac, pillars_ad, pillars_ae, pillars_af, pillars_ag, pillars_ah, pillars_ai, pillars_aj, pillars_ak, pillars_al, pillars_am, pillars_an, pillars_ao, pillars_tail, pillars_final_a, pillars_final_b, pillars_final_c
from pillars_examples import EXAMPLES

ALL = (pillars_a.LESSONS + pillars_a2.LESSONS + pillars_a3.LESSONS +
       pillars_a4.LESSONS + pillars_b.LESSONS + pillars_c.LESSONS +
       pillars_d.LESSONS + pillars_e.LESSONS + pillars_f.LESSONS +
       pillars_g.LESSONS + pillars_h.LESSONS + pillars_i.LESSONS +
       pillars_j.LESSONS + pillars_k.LESSONS + pillars_l.LESSONS +
       pillars_m.LESSONS + pillars_n.LESSONS + pillars_o.LESSONS +
       pillars_p.LESSONS + pillars_q.LESSONS + pillars_r.LESSONS +
       pillars_s.LESSONS + pillars_t.LESSONS + pillars_u.LESSONS +
       pillars_v.LESSONS + pillars_w.LESSONS + pillars_x.LESSONS +
       pillars_y.LESSONS + pillars_z.LESSONS + pillars_aa.LESSONS +
       pillars_ab.LESSONS + pillars_ac.LESSONS + pillars_ad.LESSONS +
       pillars_ae.LESSONS + pillars_af.LESSONS + pillars_ag.LESSONS + pillars_ah.LESSONS + pillars_ai.LESSONS + pillars_aj.LESSONS + pillars_ak.LESSONS + pillars_al.LESSONS + pillars_am.LESSONS + pillars_an.LESSONS + pillars_ao.LESSONS + pillars_tail.LESSONS + pillars_final_a.LESSONS + pillars_final_b.LESSONS + pillars_final_c.LESSONS)
BATCH = 150
OUT = os.path.join(os.path.dirname(__file__), '..', 'app', 'src', 'main', 'assets', 'lessons', 'pillars')
os.makedirs(OUT, exist_ok=True)

def build_sections(secs, example_text, example_heading):
    out = []
    for item in secs[:6]:
        if len(item) == 3:
            heading, paras, ev = item
        else:
            heading, paras = item
            ev = None
        blocks = []
        for p in paras:
            blocks.append({"t": "p", "x": p})
        if ev:
            blocks.append({"t": "q", "ref": ev[0], "x": ev[1]})
        out.append({"heading": heading, "blocks": blocks})
    out.append({"heading": example_heading,
                "blocks": [{"t": "p", "x": example_text}]})
    return out

lessons = []
seen = set()
for L in ALL:
    n = L["n"]
    if n in seen:
        continue
    seen.add(n)
    if n > BATCH:
        continue
    ex = EXAMPLES[n]
    ar, es, pt = L["ar"], L["es"], L["pt"]
    obj = {
        "n": n,
        "ar": {"title": ar["title"], "intro": ar["intro"],
               "sections": build_sections(ar["secs"], ex[0], "مثال عملي"),
               "qa": [{"q": q, "a": a} for q, a in ar["qa"]], "summary": ar["summary"]},
        "es": {"title": es["title"], "intro": es["intro"],
               "sections": build_sections(es["secs"], ex[1], "Ejemplo práctico"),
               "qa": [{"q": q, "a": a} for q, a in es["qa"]], "summary": es["summary"]},
        "pt": {"title": pt["title"], "intro": pt["intro"],
               "sections": build_sections(pt["secs"], ex[2], "Exemplo prático"),
               "qa": [{"q": q, "a": a} for q, a in pt["qa"]], "summary": pt["summary"]},
    }
    path = os.path.join(OUT, f"{n:03d}.json")
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    lessons.append({"n": n, "ar": ar["title"], "es": es["title"], "pt": pt["title"]})
    print("wrote", path)

index = {"section": "pillars", "lang": ["ar", "es", "pt"], "count": len(lessons), "lessons": lessons}
with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8') as f:
    json.dump(index, f, ensure_ascii=False, indent=2)
print("index written with", len(lessons), "lessons")
