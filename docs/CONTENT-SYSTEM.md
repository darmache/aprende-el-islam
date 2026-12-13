# نظام المحتوى التعليمي / Sistema de contenido

هذه البنية تجهّز التطبيق لاستقبال **1800 درسًا موزعة على 15 نافذة** (120 درسًا
لكل نافذة). لا يحتوي المشروع على أي دروس حقيقية بعد؛ كل الملفات فارغة أو
نماذج بحالة `draft`.

## المسارات

```
app/src/main/assets/content/
  windows.json               النوافذ الخمس عشرة وحدود المحتوى
  <window>/index.json        فهرس الدروس المنشورة في النافذة
  <window>/<lesson>.json     درس كامل ومستقل
docs/index-sample.json       نموذج فهرس
docs/lesson-sample.json      نموذج درس كامل (غير منشور)
scripts/validate_content.py  التحقق من سلامة المحتوى
```

## النوافذ (ids)

| # | id | العربية | Español |
|---|----|---------|---------|
| 1 | `islam` | ما هو الإسلام؟ | ¿Qué es el Islam? |
| 2 | `aqeedah` | العقيدة الإسلامية | La creencia islámica |
| 3 | `tawhid` | التوحيد | El Tawhid |
| 4 | `pillars` | أركان الإسلام | Los pilares del Islam |
| 5 | `prayer` | الصلاة | La oración |
| 6 | `quran` | القرآن الكريم | El Corán |
| 7 | `prophet` | النبي محمد ﷺ | El profeta Muhammad ﷺ |
| 8 | `prophets_stories` | قصص الأنبياء | Historias de los profetas |
| 9 | `women` | المرأة في الإسلام | La mujer en el Islam |
| 10 | `wudu` | الوضوء | La ablución |
| 11 | `new_muslims` | المسلمون الجدد | Nuevos musulmanes |
| 12 | `duas` | الأدعية والأذكار | Súplicas y recuerdos |
| 13 | `whatsapp` | التواصل عبر واتساب | Comunicación por WhatsApp |
| 14 | `hadith` | الحديث | El hadiz |
| 15 | `fiqh` | الفقه | La jurisprudencia |

## قاعدة المعرّفات

- معرّف النافذة: حروف لاتينية صغيرة وأرقام و`_`، من 2 إلى 32 حرفًا.
- معرّف الدرس: `<windowId>-NNNN`، مثل `islam-0001` أو `fiqh-0120`.
- المعرّف فريد على مستوى التطبيق، والرقم فريد داخل النافذة.
- إعادة ترتيب الدروس لا تغيّر المعرّفات، ولذلك يحفظ التقدم بدقة.

## بنية الدرس

كل درس يحتوي على:

- `schemaVersion`: يجب أن تكون `1`.
- `id`, `windowId`, `number`, `status` (`draft` / `published` / `hidden`).
- `titles`: عنوان بالعربية `ar` وبالإسبانية `es`.
- `parts`: ثلاثة أجزاء إلزامية:
  - `lesson` = «الدرس» / «La lección».
  - `explanation` = «الشرح المفصل» / «Explicación detallada».
  - `summary` = «الخلاصة» / «Resumen».
- كل جزء يحتوي `ar` و`es`، وكل واحدة قائمة بلوكات:

| `t` | المعنى | الحقول |
|-----|--------|--------|
| `p` | فقرة | `x` |
| `h2` | عنوان فرعي | `x` |
| `list` | قائمة | `items` |
| `q` | آية قرآنية | `x`, `ref` مثل `2:255` |
| `h` | حديث | `x`, `ref` مع المصدر |
| `img` | صورة | `x` مسار داخل assets |

## الحالة والعرض

- لا يُعرض إلا الدرس الذي `status = published` ويجتاز التحقق في وقت التشغيل
  (`ContentValidator`). أي ملف ناقص أو تالف يُخفى ولا يوقف التطبيق.
- الدروس مستقلة عن كود التطبيق؛ لإضافة درس يُضاف ملفه ثم سطر في `index.json`.
- يحفظ التطبيق تلقائيًا: الدروس المفتوحة، المكتملة، المفضلة، وآخر درس
  (`SharedPreferences`) بمفتاح المعرّف الفريد.
- البحث يعمل دون اتصال بالعربية والإسبانية، مع تطبيع الهمزات والتشكيل
  وال accents.

## التحقق

```bash
python3 scripts/validate_content.py
```

يفشل إذا وُجد: JSON تالف، معرّف مكرر أو خاطئ، نافذة مجهولة، جزء ناقص، لغة
ناقصة، بلوك فارغ، مرجع قرآني خاطئ، حديث بلا مصدر معروف، أو تجاوز الحدود
(15 نافذة / 120 درسًا لكل نافذة / 1800 إجمالًا).

## إضافة درس جديد

1. ضع الملف في `app/src/main/assets/content/<window>/<window>-NNNN.json`.
2. أضف مدخلًا في `index.json` بالحقول `id`, `number`, `status`, `titles`.
3. شغّل سكربت التحقق، ثم ابنِ التطبيق.

أو استخدم السكربت الجاهز الذي يتحقق ويحدّث الفهرس تلقائيًا:

```bash
python3 scripts/add_lesson.py docs/lesson-sample.json
```

> لا تُضاف أي نصوص دينية تلقائيًا. المحتوى يأتي من المستخدم فقط، ويُراجع قبل
> تغيير حالته إلى `published`.
