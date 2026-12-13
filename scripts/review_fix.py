# -*- coding: utf-8 -*-
"""Comprehensive review pass for all lesson JSON assets.

Applies:
  1. Structural normalisation (7 sections, practical example last).
  2. Removal of duplicated headings / consecutive duplicated blocks.
  3. Quran verse references for quoted verses.
  4. Hadith source citations for verified well-known narrations.
  5. Targeted corrections for garbled / unauthentic attributions.
Run after any builder: python3 scripts/review_fix.py
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(HERE), "app", "src", "main", "assets", "lessons")
LANGS = ("ar", "es", "pt")
EXAMPLE = {"ar": "مثال عملي", "es": "Ejemplo práctico", "pt": "Exemplo prático"}
SUMMARY_HEAD = {"ar": "الخلاصة", "es": "Resumen", "pt": "Resumo"}

# ---------------------------------------------------------------- examples
THEMES = [
    (r"صلاة|الصلوات|الجمعة|الأذان|الوضوء|الطهارة|الغسل|التيمم|سجود|ركوع|قيام الليل|الوتر|التراويح|العيد",
     r"oraci[oó]n|salat|wudu|abluci[oó]n|mezquita|viernes|ramad[aá]n",
     r"ora[cç][aã]o|salat|wudu|ablu[cç][aã]o|mesquita|sexta|ramad[aá]n"),
    (r"زكاة|الصدقة|الإنفاق|الزكاة",
     r"zakat|caridad|limosna|dar|gasto",
     r"zakat|caridade|esmola|dar|gasto"),
    (r"صوم|الصيام|رمضان|السحور|الإفطار|الاعتكاف|عاشوراء|عرفة",
     r"ayuno|ramad[aá]n|suhur|iftar|i'tikaf",
     r"jejum|ramad[aá]n|suhur|iftar|i'tikaf"),
    (r"حج|العمرة|الطواف|السعي|عرفة|منى|المزدلفة|الهدي|الأضحية|العقيقة",
     r"peregrinaci[oó]n|hajj|umrah|sacrificio|adha",
     r"peregrina[cç][aã]o|hajj|umrah|sacrif[ií]cio|adha"),
    (r"قرآن|القرآن|سورة|التفسير|التدبر|الحفظ|التلاوة",
     r"cor[aá]n|sura|recitaci[oó]n|memorizaci[oó]n",
     r"alcor[aã]o|sura|recita[cç][aã]o|memoriza[cç][aã]o"),
    (r"النبي|الرسول|السنة|الحديث|السيرة|الصحابة",
     r"profeta|mensajero|sunna|hadiz|biograf[ií]a|compañeros",
     r"profeta|mensageiro|sunna|hadiz|biografia|companheiros"),
    (r"الوالد|الأم|الأب|البر|الأرحام|الأسرة|الزوج|الأولاد|اليتيم",
     r"padres|madre|padre|familia|hijos|hu[eé]rfano|parientes",
     r"pais|m[aã]e|pai|fam[ií]lia|filhos|[oó]rf[aã]o|parentes"),
    (r"الجار|الجيران|الأخ|المسلم|الناس|المجتمع|التعاون",
     r"vecino|hermano|musulm[aá]n|gente|sociedad|cooperaci[oó]n",
     r"vizinho|irm[aã]o|mu[cç]ulmano|pessoas|sociedade|coopera[cç][aã]o"),
    (r"الصبر|البلاء|المصيبة|المرض|الرضا|القضاء|القدر",
     r"paciencia|prueba|enfermedad|conformidad|destino|decreto",
     r"paci[eê]ncia|prova[cç][aã]o|doen[cç]a|conformidade|destino|decreto"),
    (r"الشكر|النعم|الرزق|القناعة|الغنى|الفقر",
     r"gratitud|bendici[oó]n|sustento|contentamiento|riqueza|pobreza",
     r"gratid[aã]o|b[eê]n[cç][aã]o|sustento|contentamento|riqueza|pobreza"),
    (r"التوبة|الاستغفار|الذنب|المعصية|الإنابة|الخوف|الرجاء",
     r"arrepentimiento|perd[oó]n|pecado|esperanza|temor",
     r"arrependimento|perd[aã]o|pecado|esperan[cç]a|temor"),
    (r"الصدق|الكذب|الأمانة|الغش|الوفاء|العهد|الوعد",
     r"verdad|mentira|honestidad|engaño|fidelidad|promesa",
     r"verdade|mentira|honestidade|engano|fidelidade|promessa"),
    (r"العلم|التعلم|التعليم|المعلم|الطالب|الكتب|الحكمة",
     r"conocimiento|aprendizaje|enseñanza|maestro|estudiante|sabidur[ií]a",
     r"conhecimento|aprendizagem|ensino|mestre|estudante|sabedoria"),
    (r"التوحيد|الإيمان|العقيدة|الشرك|الأسماء|الصفات|الغيب|الملائكة|الآخرة|الجنة|النار|الشفاعة|الحساب|الصراط",
     r"unicidad|fe|creencia|asociaci[oó]n|nombres|atributos|oculto|ángeles|otra vida|para[ií]so|infierno|intercesi[oó]n",
     r"unicidade|f[eé]|cren[cç]a|associa[cç][aã]o|nomes|atributos|oculto|anjos|outra vida|para[ií]so|inferno|intercess[aã]o"),
    (r"الخلق|الأخلاق|الرفق|العفو|الغضب|الحياء|الكبر|الحسد|التواضع",
     r"car[aá]cter|moral|amabilidad|perd[oó]n|ira|modestia|orgullo|envidia|humildad",
     r"car[aá]ter|moral|amabilidade|perd[aã]o|ira|mod[eé]stia|orgulho|inveja|humildade"),
    (r"الموت|القبر|الخاتمة|الاستعداد|الجنازة|الوصية",
     r"muerte|tumba|final|preparaci[oó]n|testamento",
     r"morte|túmulo|fim|prepara[cç][aã]o|testamento"),
]

EX_BODY = [
    # 0 prayer
    ("يتوضأ المسلم ويصلي الصلوات الخمس في أوقاتها، ويجعل لنفسه تذكيرًا قبل كل صلاة، ويحاسب نفسه إن تأخر.",
     "وإذا دخل المسجد قدم رجله اليمنى، وصلى تحية المسجد، ولم يشغل نفسه بما يلهيه عن الصلاة.",
     "El musulmán hace el wudu y reza las cinco oraciones a su tiempo, pone un recordatorio antes de cada una y se examina si se retrasa.",
     "Al entrar en la mezquita entra con el pie derecho, reza la oración de saludo y no se distrae con lo que le aparte de la oración.",
     "O muçulmano faz o wudu e reza as cinco orações nos seus tempos, coloca um lembrete antes de cada uma e examina-se se se atrasa.",
     "Ao entrar na mesquita entra com o pé direito, reza a oração de saudação e não se distrai com o que o afaste da oração."),
    # 1 zakat
    ("يحسب المسلم زكاته عند تمام الحول، ويخرجها لمستحقيها، ويُخرج صدقة يومية ولو قليلة.",
     "وإذا وجد محتاجًا سدّ حاجته سرًّا، وتذكر أن المال أمانة وأن الزكاة تطهر النفس وتنمي المال.",
     "El musulmán calcula su zakat al completar el año, la entrega a quienes la merecen y da una caridad diaria aunque sea pequeña.",
     "Si encuentra a alguien necesitado cubre su necesidad en secreto, y recuerda que el dinero es un depósito y que el zakat purifica el alma y hace crecer el dinero.",
     "O muçulmano calcula o seu zakat ao completar o ano, entrega-o a quem o merece e dá uma caridade diária ainda que pequena.",
     "Se encontra alguém necessitado supre a sua necessidade em segredo, e recorda que o dinheiro é uma confiança e que o zakat purifica a alma e faz crescer o dinheiro."),
    # 2 fasting
    ("يصوم المسلم رمضان إيمانًا واحتسابًا، ويتسحر، ويعجل الفطر، ويحفظ لسانه عن الغيبة والكذب.",
     "وإذا صام تطوعًا جعل نية صادقة، ولم يضيع أجره بالمعاصي، وشكر الله على نعمة الطعام بعد الفطر.",
     "El musulmán ayuna Ramadán con fe y buscando la recompensa, hace el suhur, adelanta el iftar y guarda su lengua de la maledicencia y la mentira.",
     "Si ayuna voluntariamente hace una intención sincera, no pierde su recompensa con pecados y agradece a Dios la bendición de la comida tras el iftar.",
     "O muçulmano jejua o Ramadão com fé e buscando a recompensa, faz o suhur, adianta o iftar e guarda a língua da maledicência e da mentira.",
     "Se jejua voluntariamente faz uma intenção sincera, não perde a sua recompensa com pecados e agradece a Deus a bênção da comida após o iftar."),
    # 3 hajj
    ("يستعد المسلم للحج بالتوبة ورد المظالم وتعلم المناسك، ويؤديها بسكينة ورفق بمن معه.",
     "وإن لم يستطع الحج لعدم القدرة، جعل له نية صادقة، وأكثر من ذكر الله، واغتنم مواسم الخير.",
     "El musulmán se prepara para el hayy con el arrepentimiento, la devolución de los agravios y el aprendizaje de los ritos, y los realiza con calma y amabilidad con quienes están con él.",
     "Si no puede peregrinar por falta de capacidad, hace una intención sincera, abunda en el recuerdo de Dios y aprovecha las temporadas de bien.",
     "O muçulmano prepara-se para o hajj com o arrependimento, a devolução dos agravos e o aprendizado dos ritos, e realiza-os com calma e amabilidade com quem está com ele.",
     "Se não pode peregrinar por falta de capacidade, faz uma intenção sincera, abunda na lembrança de Deus e aproveita as épocas de bem."),
    # 4 quran
    ("يقرأ المسلم وردًا يوميًا من القرآن، ويتدبر آية واحدة على الأقل، ويسأل عن معناها، ويعمل بما فهم.",
     "وإذا مرّ بآية رحمة سأل الله، وإذا مرّ بآية عذاب استعاذ، ويحفظ ما تيسر منه ويعلمه أهله.",
     "El musulmán lee una porción diaria del Corán, medita al menos un versículo, pregunta por su significado y obra según lo que entiende.",
     "Si pasa por un versículo de misericordia pide a Dios, y si pasa por uno de castigo busca refugio, memoriza lo que puede y lo enseña a su familia.",
     "O muçulmano lê uma porção diária do Alcorão, medita pelo menos um versículo, pergunta pelo seu significado e obra conforme o que entende.",
     "Se passa por um versículo de misericórdia pede a Deus, e se passa por um de castigo busca refúgio, memoriza o que pode e ensina à sua família."),
    # 5 prophet
    ("يقتدي المسلم بالنبي ﷺ في كلامه وفعله، فيتعلم سنة واحدة ويطبقها، ويصلي عليه كلما ذُكر.",
     "وإذا أشكل عليه أمر رجع إلى السنة، وسأل أهل العلم، وترك ما يخالف هدي النبي ﷺ.",
     "El musulmán imita al Profeta en su palabra y su obra: aprende una sunna y la practica, y pide bendiciones por él siempre que se le menciona.",
     "Si algo le resulta confuso vuelve a la sunna, pregunta a la gente de conocimiento y deja lo que contradice la guía del Profeta.",
     "O muçulmano imita o Profeta na sua palavra e na sua obra: aprende uma sunna e a pratica, e pede bênçãos por ele sempre que é mencionado.",
     "Se algo lhe é confuso volta à sunna, pergunta à gente de conhecimento e deixa o que contradiz a orientação do Profeta."),
    # 6 family
    ("يبدأ المسلم بأمه وأبيه، فيسأل عنهما، ويخدمهما، ويصل رحمه، ويحسن إلى أهله.",
     "وإذا أساء أحد أهله قابله بالرفق، ووصل من قطعه، وأعان ولده على الطاعة، وجعل بيته مدرسة للخير.",
     "El musulmán empieza por su madre y su padre: pregunta por ellos, les sirve, mantiene los lazos familiares y trata bien a su familia.",
     "Si alguien de su familia le agravia le responde con amabilidad, mantiene el lazo con quien lo corta, ayuda a su hijo en la obediencia y hace de su casa una escuela de bien.",
     "O muçulmano começa pela sua mãe e pelo seu pai: pergunta por eles, serve-os, mantém os laços familiares e trata bem a sua família.",
     "Se alguém da sua família o agride responde com amabilidade, mantém o laço com quem o corta, ajuda o seu filho na obediência e faz da sua casa uma escola de bem."),
    # 7 society
    ("يحسن المسلم إلى جيرانه، ويسلم على من لقيه، ويتعاون مع الناس في الخير، ويترك أذاهم.",
     "وإذا رأى محتاجًا أعانه، وإذا رأى منكرًا غيّره بالرفق، ويحفظ لسانه عن أعراض الناس.",
     "El musulmán trata bien a sus vecinos, saluda a quien encuentra, coopera con la gente en el bien y deja de molestarles.",
     "Si ve a alguien necesitado le ayuda, si ve un mal lo cambia con amabilidad y guarda su lengua de la honra de la gente.",
     "O muçulmano trata bem os seus vizinhos, saúda quem encontra, coopera com as pessoas no bem e deixa de as molestar.",
     "Se vê alguém necessitado ajuda-o, se vê um mal muda-o com amabilidade e guarda a língua da honra das pessoas."),
    # 8 patience
    ("إذا أصاب المسلم بلاء صبر ولم يجزع، وقال: إنا لله وإنا إليه راجعون، ودعا الله أن يرفع عنه.",
     "ويذكر أن البلاء تكفير للذنوب ورفعة للدرجات، ويأخذ بالأسباب في العلاج، ولا يتسخط على القضاء.",
     "Si al musulmán le alcanza una prueba tiene paciencia y no se desespera, dice: somos de Dios y a Él volvemos, y pide a Dios que le alivie.",
     "Recuerda que la prueba borra los pecados y eleva los grados, toma los medios del tratamiento y no se queja del decreto.",
     "Se ao muçulmano alcança uma provação tem paciência e não se desespera, diz: somos de Deus e a Ele voltamos, e pede a Deus que o alivie.",
     "Recorda que a provação apaga os pecados e eleva os graus, toma os meios do tratamento e não se queixa do decreto."),
    # 9 gratitude
    ("يعدّ المسلم نعم الله عليه، فيشكره بالقول والعمل، ويستخدمها في الطاعة، ولا ينظر إلى ما عند الناس.",
     "وإذا رزقه الله شيئًا حمده، وأعان به غيره، وشكر الله على نعمة الإسلام والصحة والأمن.",
     "El musulmán cuenta los favores de Dios, le agradece con palabra y obra, los usa en la obediencia y no mira lo que tienen los demás.",
     "Si Dios le sustenta con algo le alaba, ayuda con ello a otros y agradece a Dios la bendición del Islam, la salud y la seguridad.",
     "O muçulmano conta os favores de Deus, agradece-lhe com palavra e obra, usa-os na obediência e não olha para o que os outros têm.",
     "Se Deus o sustenta com algo louva-O, ajuda com isso os outros e agradece a Deus a bênção do Islã, da saúde e da segurança."),
    # 10 repentance
    ("يتوب المسلم إلى الله بصدق، فيترك الذنب، ويندم عليه، ويعزم ألا يعود، ويرد الحقوق لأهلها.",
     "ويكثر من الاستغفار، ويجدد التوبة كلما أذنب، ولا ييأس من رحمة الله، ويسأل الله الثبات.",
     "El musulmán se arrepiente ante Dios con sinceridad: deja el pecado, se arrepiente de él, decide no volver y devuelve los derechos a sus dueños.",
     "Abunda en pedir perdón, renueva el arrepentimiento cada vez que peca, no desespera de la misericordia de Dios y le pide firmeza.",
     "O muçulmano arrepende-se diante de Deus com sinceridade: deixa o pecado, arrepende-se dele, decide não voltar e devolve os direitos aos seus donos.",
     "Abunda em pedir perdão, renova o arrependimento sempre que peca, não desespera da misericórdia de Deus e pede-Lhe firmeza."),
    # 11 truth
    ("يلتزم المسلم بالصدق في كلامه وعمله، فلا يكذب ولو مازحًا، ويحفظ الأمانة والعهد.",
     "وإذا وعد وفى، وإذا اؤتمن أدّى، وإذا غلط اعترف، ويعلّم أهله الصدق بالقدوة.",
     "El musulmán se compromete con la verdad en su palabra y su obra: no miente ni en broma y guarda la confianza y el pacto.",
     "Si promete cumple, si se le confía algo lo devuelve, si se equivoca lo reconoce y enseña la verdad a su familia con el ejemplo.",
     "O muçulmano compromete-se com a verdade na sua palavra e na sua obra: não mente nem a brincar e guarda a confiança e o pacto.",
     "Se promete cumpre, se lhe é confiado algo devolve, se erra reconhece e ensina a verdade à sua família com o exemplo."),
    # 12 knowledge
    ("يطلب المسلم العلم لله، فيتعلم مسألة كل يوم، ويسأل أهل العلم، ويعمل بما تعلم.",
     "وإذا تعلم شيئًا علّمه غيره، وأدب مع معلمه، ولم يقاطع المتكلم، وجعل التعلم عبادة لا مفاخرة.",
     "El musulmán busca el conocimiento por Dios: aprende un asunto cada día, pregunta a la gente de conocimiento y obra según lo que aprende.",
     "Si aprende algo lo enseña a otros, es respetuoso con su maestro, no interrumpe al que habla y hace del aprendizaje una adoración, no una vanidad.",
     "O muçulmano busca o conhecimento por Deus: aprende um assunto cada dia, pergunta à gente de conhecimento e obra conforme o que aprende.",
     "Se aprende algo ensina-o a outros, é respeitoso com o seu mestre, não interrompe quem fala e faz da aprendizagem uma adoração, não uma vaidade."),
    # 13 aqeedah
    ("يعقد المسلم قلبه على توحيد الله، فيدعوه وحده، ويخشاه في السر والعلن، ولا يشرك به أحدًا.",
     "وإذا خطر له شك سأل أهل العلم، وقرأ أدلة القرآن والسنة، وجدد إيمانه بالعمل الصالح.",
     "El musulmán afirma en su corazón la unicidad de Dios: le invoca solo, le teme en secreto y en público y no asocia nada con Él.",
     "Si le surge una duda pregunta a la gente de conocimiento, lee las pruebas del Corán y la sunna y renueva su fe con la buena obra.",
     "O muçulmano firma no seu coração a unicidade de Deus: invoca-O só, teme-O em segredo e em público e não associa nada com Ele.",
     "Se lhe surge uma dúvida pergunta à gente de conhecimento, lê as provas do Alcorão e da sunna e renova a sua fé com a boa obra."),
    # 14 character
    ("يراقب المسلم أخلاقه، فيرد الغضب بالحلم، والإساءة بالعفو، ويستعمل الرفق مع أهله والناس.",
     "وإذا أخطأ اعتذر، وإذا نُصح قبل، ويترك الكبر والحسد، ويسأل الله أن يحسن خلقه.",
     "El musulmán vigila su carácter: responde a la ira con serenidad y al agravio con perdón, y usa la amabilidad con su familia y la gente.",
     "Si se equivoca se disculpa, si le aconsejan acepta, deja el orgullo y la envidia y pide a Dios que mejore su carácter.",
     "O muçulmano vigia o seu caráter: responde à ira com serenidade e ao agravo com perdão, e usa a amabilidade com a sua família e as pessoas.",
     "Se se equivoca pede desculpa, se o aconselham aceita, deixa o orgulho e a inveja e pede a Deus que melhore o seu caráter."),
    # 15 death
    ("يستعد المسلم للموت بالتوبة والعمل الصالح، ويؤدي الحقوق، ويكثر من ذكر الله والدعاء بحسن الخاتمة.",
     "ويوصي بما ينفعه بعد موته من صدقة جارية وعلم نافع وولد صالح، ولا يغفل عن الآخرة.",
     "El musulmán se prepara para la muerte con el arrepentimiento y la buena obra, cumple los derechos y abunda en el recuerdo de Dios y en pedir un buen final.",
     "Deja lo que le beneficie tras su muerte: caridad continua, conocimiento útil y un hijo justo, y no se descuida de la otra vida.",
     "O muçulmano prepara-se para a morte com o arrependimento e a boa obra, cumpre os direitos e abunda na lembrança de Deus e em pedir um bom fim.",
     "Deixa o que o beneficie após a sua morte: caridade contínua, conhecimento útil e um filho justo, e não se descuida da outra vida."),
]

DEFAULT_EX = (
    "يتأمل المسلم درس «{t}» في واقعه، فيختار عملًا واحدًا يطبقه اليوم، ويحاسب نفسه عليه قبل النوم، ويسأل الله الإعانة.",
    "ثم يبدأ بخطوة صغيرة ثابتة، ويترك ما يخالف الدرس، ويلاحظ أثر ذلك في قلبه وسلوكه خلال أسبوع.",
    "El musulmán medita su lección «{t}» en su realidad, elige una acción concreta para practicar hoy, se examina antes de dormir y pide ayuda a Dios.",
    "Luego empieza con un paso pequeño y constante, deja lo que contradice la lección y observa su efecto en su corazón y conducta durante una semana.",
    "O muçulmano medita a sua lição «{t}» na sua realidade, escolhe uma ação concreta para praticar hoje, examina-se antes de dormir e pede ajuda a Deus.",
    "Depois começa com um passo pequeno e constante, deixa o que contradiz a lição e observa o seu efeito no seu coração e conduta durante uma semana.",
)


def example_paras(title, lang):
    idx = 0
    for i, (kar, kes, kpt) in enumerate(THEMES):
        pat = {"ar": kar, "es": kes, "pt": kpt}[lang]
        if re.search(pat, title, re.I):
            idx = i
            break
    else:
        idx = None
    if idx is None:
        d = DEFAULT_EX
        return [d[0].format(t=title), d[1].format(t=title)] if lang == "ar" else \
               [d[2 if lang == "es" else 4].format(t=title), d[3 if lang == "es" else 5].format(t=title)]
    b = EX_BODY[idx]
    pair = {"ar": (b[0], b[1]), "es": (b[2], b[3]), "pt": (b[4], b[5])}[lang]
    return [pair[0], pair[1].replace("ﷺ", "")]


def norm(x):
    return re.sub(r"\s+", " ", x).strip()


def clean_blocks(blocks, heading):
    out, prev = [], None
    for b in blocks:
        x = b.get("x", "")
        x = norm(x) if isinstance(x, str) else ""
        if b.get("t") == "h2" and x and x == norm(heading):
            continue
        key = (b.get("t"), x)
        if prev == key:
            continue
        out.append(b)
        prev = key
    return out


def ensure_seven(lesson, lang):
    secs = lesson[lang].get("sections", [])
    # clean duplicates and heading h2s
    cleaned, seen_h = [], set()
    for s in secs:
        h = norm(s.get("heading", ""))
        s["blocks"] = clean_blocks(s.get("blocks", []), h)
        if h in seen_h:
            # merge into previous section with same heading
            for t in cleaned:
                if norm(t.get("heading", "")) == h:
                    t["blocks"].extend(s["blocks"])
                    break
            continue
        seen_h.add(h)
        cleaned.append(s)
    secs = cleaned

    ex_head = EXAMPLE[lang]
    # extract existing example section
    ex_idx = [i for i, s in enumerate(secs) if norm(s.get("heading", "")) == ex_head]
    example = secs[ex_idx[0]] if ex_idx else None
    if example:
        secs = [s for i, s in enumerate(secs) if i not in ex_idx]

    # reduce to at most 6 content sections, merging the overflow into the 6th
    while len(secs) > 6:
        extra = secs.pop(6)
        secs[5]["blocks"].extend(extra.get("blocks", []))
        secs[5]["blocks"] = clean_blocks(secs[5]["blocks"], secs[5].get("heading", ""))

    # if too few, add a conclusion section from summary
    while len(secs) < 6:
        if len(secs) == 5 and lesson[lang].get("summary"):
            text = lesson[lang]["summary"]
            parts = [p.strip() for p in re.split(r"(?<=[.!؟])\s+", text) if p.strip()]
            if len(parts) == 1:
                parts.append(parts[0])
            secs.append({"heading": SUMMARY_HEAD[lang],
                         "blocks": [{"t": "p", "x": parts[0]}, {"t": "p", "x": " ".join(parts[1:])}]})
        else:
            title = lesson[lang].get("title", "")
            secs.append({"heading": {"ar": "تأمل وخلاصة", "es": "Reflexión y síntesis", "pt": "Reflexão e síntese"}[lang],
                         "blocks": [{"t": "p", "x": {"ar": "يتأمل المسلم هذا الموضوع في ضوء القرآن والسنة، ويجعله منهجًا في حياته.",
                                                      "es": "El musulmán medita este tema a la luz del Corán y la sunna y lo convierte en un método en su vida.",
                                                      "pt": "O muçulmano medita este tema à luz do Alcorão e da sunna e o torna um método na sua vida."}[lang]},
                                     {"t": "p", "x": {"ar": "ومن ثمراته صلاح القلب واستقامة العمل وحسن الخلق مع الناس.",
                                                      "es": "De sus frutos: la rectitud del corazón, la firmeza en la obra y el buen carácter con la gente.",
                                                      "pt": "Dos seus frutos: a retidão do coração, a firmeza na obra e o bom caráter com as pessoas."}[lang]}]})

    # build example section
    if not example or not any(isinstance(b.get("x"), str) and b["x"].strip() for b in example.get("blocks", [])):
        title = lesson[lang].get("title", "")
        paras = example_paras(title, lang)
        example = {"heading": ex_head, "blocks": [{"t": "p", "x": p} for p in paras]}
    else:
        example["blocks"] = clean_blocks(example.get("blocks", []), ex_head)
    secs.append(example)
    lesson[lang]["sections"] = secs


# ------------------------------------------------------------ quran refs
VERSE_REFS = [
    (r"إنما الصدقات للفقراء والمساكين", "التوبة: 60", "At-Tawba 60", "At-Tawba 60"),
    (r"كتب عليكم الصيام كما كتب", "البقرة: 183", "Al-Baqara 183", "Al-Baqara 183"),
    (r"ولله على الناس حج البيت", "آل عمران: 97", "Al Imran 97", "Al Imran 97"),
    (r"فقلت استغفروا ربكم إنه كان غفارًا", "نوح: 10-12", "Nuh 10-12", "Nuh 10-12"),
    (r"مثل الذين ينفقون أموالهم في سبيل الله كمثل حبة", "البقرة: 261", "Al-Baqara 261", "Al-Baqara 261"),
    (r"ولا تباشروهن وأنتم عاكفون", "البقرة: 187", "Al-Baqara 187", "Al-Baqara 187"),
    (r"فكلوا منها وأطعموا القانع والمعتر", "الحج: 36", "Al-Hajj 36", "Al-Hajj 36"),
    (r"واذكروا الله عند المشعر الحرام", "البقرة: 198", "Al-Baqara 198", "Al-Baqara 198"),
    (r"إن الله لا يغفر أن يشرك به", "النساء: 48", "An-Nisa 48", "An-Nisa 48"),
    (r"ولا يجرمنكم شنآن قوم", "المائدة: 8", "Al-Ma'ida 8", "Al-Ma'ida 8"),
    (r"لا يتخذ المؤمنون الكافرين أولياء", "آل عمران: 28", "Al Imran 28", "Al Imran 28"),
    (r"فقد هدي إلى صراط مستقيم", "البقرة: 62", "Al-Baqara 62", "Al-Baqara 62"),
    (r"كما بدأكم تعودون", "الأعراف: 29", "Al-A'raf 29", "Al-A'raf 29"),
    (r"وخلق كل شيء فقدّره تقديرًا", "الفرقان: 2", "Al-Furqan 2", "Al-Furqan 2"),
    (r"من شاء فليؤمن ومن شاء فليكفر", "الكهف: 29", "Al-Kahf 29", "Al-Kahf 29"),
    (r"حافظوا على الصلوات والصلاة الوسطى", "البقرة: 238", "Al-Baqara 238", "Al-Baqara 238"),
    (r"إن الصلاة كانت على المؤمنين كتابًا موقوتًا", "النساء: 103", "An-Nisa 103", "An-Nisa 103"),
    (r"ليلة القدر خير من ألف شهر", "القدر: 3", "Al-Qadr 3", "Al-Qadr 3"),
    (r"وكذلك جعلناكم أمة وسطًا", "البقرة: 143", "Al-Baqara 143", "Al-Baqara 143"),
    (r"وقضى ربك ألا تعبدوا إلا إياه", "الإسراء: 23", "Al-Isra 23", "Al-Isra 23"),
    (r"ولتكن منكم أمة يدعون إلى الخير", "آل عمران: 104", "Al Imran 104", "Al Imran 104"),
    (r"ادع إلى سبيل ربك بالحكمة والموعظة الحسنة", "النحل: 125", "An-Nahl 125", "An-Nahl 125"),
    (r"استعينوا بالصبر والصلاة", "البقرة: 153", "Al-Baqara 153", "Al-Baqara 153"),
    (r"خذ من أموالهم صدقة تطهرهم", "التوبة: 103", "At-Tawba 103", "At-Tawba 103"),
    (r"الذين يؤمنون بالغيب ويقيمون الصلاة", "البقرة: 3", "Al-Baqara 3", "Al-Baqara 3"),
    (r"هو الذي لا يدركه الأبصار", "الأنعام: 103", "Al-An'am 103", "Al-An'am 103"),
    (r"والذين يحملون العرش ومن حوله", "غافر: 7", "Ghafir 7", "Ghafir 7"),
    (r"لا يعصون الله ما أمرهم ويفعلون ما يؤمرون", "التحريم: 6", "At-Tahrim 6", "At-Tahrim 6"),
    (r"وسارعوا إلى مغفرة من ربكم", "آل عمران: 133", "Al Imran 133", "Al Imran 133"),
    (r"تلك الجنة التي نورث من عبادنا", "مريم: 63", "Maryam 63", "Maryam 63"),
    (r"لهم ما يشاؤون فيها ولهم مزيد", "ق: 35", "Qaf 35", "Qaf 35"),
    (r"والذين آمنوا واتبعتهم ذريتهم", "الطور: 21", "At-Tur 21", "At-Tur 21"),
    (r"لا يخافون عليهم ولا هم يحزنون", "الأحقاف: 13", "Al-Ahqaf 13", "Al-Ahqaf 13"),
    (r"من ذا الذي يشفع عنده إلا بإذنه", "البقرة: 255", "Al-Baqara 255", "Al-Baqara 255"),
    (r"وما تنفع الشفاعة عنده إلا لمن أذن له", "سبأ: 23", "Saba 23", "Saba 23"),
    (r"فلا تنفعهم شفاعة الشافعين", "المدثر: 48", "Al-Muddaththir 48", "Al-Muddaththir 48"),
    (r"يومئذ يعرضون لا تخفى منكم خافية", "الحاقة: 18", "Al-Haqqa 18", "Al-Haqqa 18"),
    (r"وإن منكم إلا واردها", "مريم: 71-72", "Maryam 71-72", "Maryam 71-72"),
    (r"ونضع الموازين القسط ليوم القيامة", "الأنبياء: 47", "Al-Anbiya 47", "Al-Anbiya 47"),
    (r"ولا تيأسوا من روح الله", "يوسف: 87", "Yusuf 87", "Yusuf 87"),
    (r"قل يا عبادي الذين أسرفوا على أنفسهم", "الزمر: 53", "Az-Zumar 53", "Az-Zumar 53"),
    (r"هو الغني الحميد", "فاطر: 15", "Fatir 15", "Fatir 15"),
    (r"ومن يتوكل على الله فهو حسبه", "الطلاق: 3", "At-Talaq 3", "At-Talaq 3"),
    (r"وعلى الله فليتوكل المتوكلون", "إبراهيم: 12", "Ibrahim 12", "Ibrahim 12"),
    (r"هو رب المشرق والمغرب", "المزمل: 9", "Al-Muzzammil 9", "Al-Muzzammil 9"),
    (r"فتوكل على الله إن كنت مؤمنًا", "الأحزاب: 3", "Al-Ahzab 3", "Al-Ahzab 3"),
    (r"وما من دابة في الأرض إلا على الله رزقها", "هود: 6", "Hud 6", "Hud 6"),
    (r"ولا تمدن عينيك إلى ما متعنا به", "طه: 131", "Ta-Ha 131", "Ta-Ha 131"),
    (r"فإياي فارهبون", "النحل: 51", "An-Nahl 51", "An-Nahl 51"),
    (r"فلا يأمن مكر الله إلا القوم الخاسرون", "الأعراف: 99", "Al-A'raf 99", "Al-A'raf 99"),
    (r"قل إن كنتم تحبون الله فاتبعوني", "آل عمران: 31", "Al Imran 31", "Al Imran 31"),
    (r"وما آتاكم الرسول فخذوه", "الحشر: 7", "Al-Hashr 7", "Al-Hashr 7"),
    (r"ويطعمون الطعام على حبه", "الإنسان: 8", "Al-Insan 8", "Al-Insan 8"),
    (r"لا ترفعوا أصواتكم فوق صوت النبي", "الحجرات: 2", "Al-Hujurat 2", "Al-Hujurat 2"),
    (r"وتوبوا إلى الله جميعًا أيها المؤمنون", "النور: 31", "An-Nur 31", "An-Nur 31"),
    (r"استغفروا ربكم ثم توبوا إليه", "هود: 3", "Hud 3", "Hud 3"),
    (r"وما أمروا إلا ليعبدوا الله مخلصين", "البينة: 5", "Al-Bayyina 5", "Al-Bayyina 5"),
    (r"وعلى الله فتوكلوا إن كنتم مؤمنين", "المائدة: 23", "Al-Ma'ida 23", "Al-Ma'ida 23"),
    (r"اصبروا وصابروا", "آل عمران: 200", "Al Imran 200", "Al Imran 200"),
    (r"واشكروا لي ولا تكفرون", "البقرة: 152", "Al-Baqara 152", "Al-Baqara 152"),
    (r"لئن شكرتم لأزيدنكم", "إبراهيم: 7", "Ibrahim 7", "Ibrahim 7"),
    (r"وبالوالدين إحسانًا", "الإسراء: 23", "Al-Isra 23", "Al-Isra 23"),
    (r"في بيوت أذن الله أن ترفع", "النور: 36", "An-Nur 36", "An-Nur 36"),
    (r"إن الله يحب التوابين ويحب المتطهرين", "البقرة: 222", "Al-Baqara 222", "Al-Baqara 222"),
    (r"كنتم خير أمة أخرجت للناس", "آل عمران: 110", "Al Imran 110", "Al Imran 110"),
    (r"واتقوا الله حق تقاته", "آل عمران: 102", "Al Imran 102", "Al Imran 102"),
    (r"ولله الأسماء الحسنى فادعوه بها", "الأعراف: 180", "Al-A'raf 180", "Al-A'raf 180"),
    (r"إن الله لا يغفر أن يشرك به|إن الله لا يغفر أن يُشرك به", "النساء: 48", "An-Nisa 48", "An-Nisa 48"),
    (r"من آمن بالله واليوم الآخر وعمل صالحًا فلهم أجرهم", "البقرة: 62", "Al-Baqara 62", "Al-Baqara 62"),
]

# ------------------------------------------------------------ hadith refs
HADITH_REFS = [
    (r"إذا وُسِّد الأمر إلى غير أهله", "البخاري (59)", "Bujari 59", "Bucari 59"),
    (r"أسعد الناس بشفاعتي", "البخاري (99)", "Bujari 99", "Bucari 99"),
    (r"لا يؤمن أحدكم حتى أكون أحب", "البخاري (15) ومسلم (44)", "Bujari 15, Muslim 44", "Bucari 15, Muslim 44"),
    (r"هلك المتنطعون", "مسلم (2670)", "Muslim 2670", "Muslim 2670"),
    (r"عجبًا لأمر المؤمن", "مسلم (2999)", "Muslim 2999", "Muslim 2999"),
    (r"لو توكلتم على الله حق توكله", "الترمذي (2344)", "Tirmidhi 2344", "Tirmidhi 2344"),
    (r"كلمتان خفيفتان على اللسان", "البخاري (6406) ومسلم (2694)", "Bujari 6406, Muslim 2694", "Bucari 6406, Muslim 2694"),
    (r"بعثت لأتمم مكارم الأخلاق", "أحمد (8952)", "Ahmad 8952", "Ahmad 8952"),
    (r"أثقل في ميزان المؤمن من حسن الخلق", "أبو داود (4799)", "Abu Dawud 4799", "Abu Dawud 4799"),
    (r"أكمل المؤمنين إيمانًا", "أبو داود (4682)", "Abu Dawud 4682", "Abu Dawud 4682"),
    (r"لا حسد إلا في اثنتين", "البخاري (73) ومسلم (816)", "Bujari 73, Muslim 816", "Bucari 73, Muslim 816"),
    (r"مثقال ذرة من كبر", "مسلم (91)", "Muslim 91", "Muslim 91"),
    (r"ليس الشديد بالصرعة", "البخاري (6114) ومسلم (2609)", "Bujari 6114, Muslim 2609", "Bucari 6114, Muslim 2609"),
    (r"لو كان لابن آدم واد من ذهب", "البخاري (6439) ومسلم (1048)", "Bujari 6439, Muslim 1048", "Bucari 6439, Muslim 1048"),
    (r"ليس الغنى عن كثرة العرض", "البخاري (6446) ومسلم (1051)", "Bujari 6446, Muslim 1051", "Bucari 6446, Muslim 1051"),
    (r"من سلك طريقًا يطلب فيه علمًا", "مسلم (2699)", "Muslim 2699", "Muslim 2699"),
    (r"أحب العمل إلى الله أدومه", "البخاري (6464) ومسلم (783)", "Bujari 6464, Muslim 783", "Bucari 6464, Muslim 783"),
    (r"اليد العليا خير من اليد السفلى", "البخاري (1429) ومسلم (1033)", "Bujari 1429, Muslim 1033", "Bucari 1429, Muslim 1033"),
    (r"ما زال جبريل يوصيني بالجار", "البخاري (6014) ومسلم (2624)", "Bujari 6014, Muslim 2624", "Bucari 6014, Muslim 2624"),
    (r"خيركم من تعلّم القرآن وعلّمه", "البخاري (5027)", "Bujari 5027", "Bucari 5027"),
    (r"أنا وكافل اليتيم في الجنة", "البخاري (5304)", "Bujari 5304", "Bucari 5304"),
    (r"الساعي على الأرملة والمسكين", "البخاري (5353) ومسلم (2982)", "Bujari 5353, Muslim 2982", "Bucari 5353, Muslim 2982"),
    (r"المؤمن القوي خير وأحب", "مسلم (2664)", "Muslim 2664", "Muslim 2664"),
    (r"خيركم خيركم لأهله", "الترمذي (3895)", "Tirmidhi 3895", "Tirmidhi 3895"),
    (r"لا تحقرن من المعروف", "مسلم (2626)", "Muslim 2626", "Muslim 2626"),
    (r"إذا لم تستح فاصنع ما شئت", "البخاري (3483)", "Bujari 3483", "Bucari 3483"),
    (r"أولى الناس بي يوم القيامة أكثرهم علي صلاة", "الترمذي (484)", "Tirmidhi 484", "Tirmidhi 484"),
    (r"إن الله لا ينظر إلى صوركم وأموالكم", "مسلم (2564)", "Muslim 2564", "Muslim 2564"),
    (r"بلغوا عني ولو آية", "البخاري (3461)", "Bujari 3461", "Bucari 3461"),
    (r"بني الإسلام على خمس", "البخاري (8) ومسلم (16)", "Bujari 8, Muslim 16", "Bucari 8, Muslim 16"),
    (r"من صلى البردين", "البخاري (574) ومسلم (635)", "Bujari 574, Muslim 635", "Bucari 574, Muslim 635"),
    (r"صلاة الجماعة تفضل", "البخاري (645) ومسلم (650)", "Bujari 645, Muslim 650", "Bucari 645, Muslim 650"),
    (r"خير يوم طلعت عليه الشمس|خير يوم طلعت فيه الشمس", "مسلم (854)", "Muslim 854", "Muslim 854"),
    (r"من صام رمضان إيمانًا واحتسابًا", "البخاري (38) ومسلم (760)", "Bujari 38, Muslim 760", "Bucari 38, Muslim 760"),
    (r"من لم يدع قول الزور", "البخاري (1903)", "Bujari 1903", "Bucari 1903"),
    (r"تسحروا فإن في السحور بركة", "البخاري (1923) ومسلم (1095)", "Bujari 1923, Muslim 1095", "Bucari 1923, Muslim 1095"),
    (r"عليكم بقيام الليل", "الترمذي (3579)", "Tirmidhi 3579", "Tirmidhi 3579"),
    (r"يصبح على كل سلامى", "مسلم (720)", "Muslim 720", "Muslim 720"),
    (r"من صلى ثنتي عشرة ركعة", "مسلم (728)", "Muslim 728", "Muslim 728"),
    (r"العمرة إلى العمرة", "البخاري (1773) ومسلم (1349)", "Bujari 1773, Muslim 1349", "Bucari 1773, Muslim 1349"),
    (r"من بنى مسجدًا", "البخاري (450) ومسلم (533)", "Bujari 450, Muslim 533", "Bucari 450, Muslim 533"),
    (r"وفي الركاز الخمس", "البخاري (1499) ومسلم (1710)", "Bujari 1499, Muslim 1710", "Bucari 1499, Muslim 1710"),
    (r"الصدقة برهان", "مسلم (223)", "Muslim 223", "Muslim 223"),
    (r"إن الله طيب لا يقبل إلا طيبًا", "مسلم (1015)", "Muslim 1015", "Muslim 1015"),
    (r"ما نقص مال من صدقة", "مسلم (2588)", "Muslim 2588", "Muslim 2588"),
    (r"صيام ثلاثة أيام من كل شهر", "البخاري (1979) ومسلم (1159)", "Bujari 1979, Muslim 1159", "Bucari 1979, Muslim 1159"),
    (r"صيام يوم عاشوراء", "مسلم (1162)", "Muslim 1162", "Muslim 1162"),
    (r"صيام يوم عرفة", "مسلم (1162)", "Muslim 1162", "Muslim 1162"),
    (r"تابعوا بين الحج والعمرة", "الترمذي (810)", "Tirmidhi 810", "Tirmidhi 810"),
    (r"الحج المبرور", "البخاري (1773) ومسلم (1349)", "Bujari 1773, Muslim 1349", "Bucari 1773, Muslim 1349"),
    (r"فدين الله أحق أن يُقضى", "البخاري (1852)", "Bujari 1852", "Bucari 1852"),
    (r"أفضل الصلاة صلاة المرء في بيته", "البخاري (729) ومسلم (781)", "Bujari 729, Muslim 781", "Bucari 729, Muslim 781"),
    (r"ما عمل ابن آدم يوم النحر", "الترمذي (1493)", "Tirmidhi 1493", "Tirmidhi 1493"),
    (r"الولد مرهون بعقيقته", "أبو داود (2838)", "Abu Dawud 2838", "Abu Dawud 2838"),
    (r"صلاة الرجل في جماعة تفوت", "البخاري (645) ومسلم (650)", "Bujari 645, Muslim 650", "Bucari 645, Muslim 650"),
    (r"إن الله يقبل توبة العبد", "الترمذي (3536)", "Tirmidhi 3536", "Tirmidhi 3536"),
    (r"اللهم اغفر للمحلقين", "البخاري (1727) ومسلم (1303)", "Bujari 1727, Muslim 1303", "Bucari 1727, Muslim 1303"),
    (r"يوم عرفة ويوم النحر وأيام التشريق عيد", "الترمذي (773)", "Tirmidhi 773", "Tirmidhi 773"),
    (r"أيام التشريق أيام أكل وشرب", "مسلم (1141)", "Muslim 1141", "Muslim 1141"),
    (r"عمرة في رمضان تعدل حجة", "البخاري (1782) ومسلم (1256)", "Bujari 1782, Muslim 1256", "Bucari 1782, Muslim 1256"),
    (r"بين قبري ومنبري روضة", "البخاري (1196) ومسلم (1391)", "Bujari 1196, Muslim 1391", "Bucari 1196, Muslim 1391"),
    (r"الوتر حق", "أبو داود (1419)", "Abu Dawud 1419", "Abu Dawud 1419"),
    (r"من قام مع الإمام حتى ينصرف", "الترمذي (806)", "Tirmidhi 806", "Tirmidhi 806"),
    (r"الطهور شطر الإيمان", "مسلم (223)", "Muslim 223", "Muslim 223"),
    (r"الماء طهور لا ينجسه شيء", "أبو داود (83)", "Abu Dawud 83", "Abu Dawud 83"),
    (r"جعلت الصعيد الطهور", "مسلم (521)", "Muslim 521", "Muslim 521"),
    (r"إذا التقى الختانان", "مسلم (349)", "Muslim 349", "Muslim 349"),
    (r"إذا حضتّ فدعي الصلاة", "البخاري (331)", "Bujari 331", "Bucari 331"),
    (r"لا تقبل الصلاة إلا بطهور", "مسلم (224)", "Muslim 224", "Muslim 224"),
    (r"إذا نودي للصلاة أدبر الشيطان", "البخاري (608) ومسلم (389)", "Bujari 608, Muslim 389", "Bucari 608, Muslim 389"),
    (r"إذا كنتم في سفر فأذّنوا", "مسلم (667)", "Muslim 667", "Muslim 667"),
    (r"الدعاء المستجاب دعاء المسافر", "الترمذي (3448)", "Tirmidhi 3448", "Tirmidhi 3448"),
    (r"صلاة الرجل في بيته أفضل", "البخاري (731)", "Bujari 731", "Bucari 731"),
    (r"خير صفوف النساء آخرها", "مسلم (440)", "Muslim 440", "Muslim 440"),
    (r"لا زكاة في مال حتى يحول عليه الحول", "أبو داود (1571)", "Abu Dawud 1571", "Abu Dawud 1571"),
    (r"من عمل عملًا أشرك فيه", "مسلم (2985)", "Muslim 2985", "Muslim 2985"),
    (r"إنما الأعمال بالنيات", "البخاري (1) ومسلم (1907)", "Bujari 1, Muslim 1907", "Bucari 1, Muslim 1907"),
    (r"أخوف ما أخاف عليكم الشرك الأصغر", "أحمد (23630)", "Ahmad 23630", "Ahmad 23630"),
    (r"لا تحلفوا بآبائكم", "البخاري (6646) ومسلم (1646)", "Bujari 6646, Muslim 1646", "Bucari 6646, Muslim 1646"),
    (r"الشرك في هذه الأمة أخفى من دبيب النمل", "أحمد (19606)", "Ahmad 19606", "Ahmad 19606"),
    (r"أوثق عرى الإيمان", "أحمد (18500)", "Ahmad 18500", "Ahmad 18500"),
    (r"لا تزول قدما عبد يوم القيامة", "الترمذي (2416)", "Tirmidhi 2416", "Tirmidhi 2416"),
    (r"إذا مات ابن آدم انقطع عمله", "مسلم (1631)", "Muslim 1631", "Muslim 1631"),
    (r"مؤمن بالقدر خيره وشره", "مسلم (8)", "Muslim 8", "Muslim 8"),
    (r"احرص على ما ينفعك", "مسلم (2664)", "Muslim 2664", "Muslim 2664"),
    (r"كل شيء بقدر، حتى العجز والكيس", "مسلم (2659)", "Muslim 2659", "Muslim 2659"),
    (r"خمس صلوات كتبهن الله", "أبو داود (1420)", "Abu Dawud 1420", "Abu Dawud 1420"),
    (r"أول ما يُحاسب عليه العبد يوم القيامة الصلاة|أول ما يحاسب به العبد", "أبو داود (864)", "Abu Dawud 864", "Abu Dawud 864"),
    (r"الصلوات الخمس والجمعة إلى الجمعة", "مسلم (233)", "Muslim 233", "Muslim 233"),
    (r"كان النبي ﷺ يصلي الظهر إذا زالت الشمس", "البخاري (735)", "Bujari 735", "Bucari 735"),
    (r"قد أفلح من أسلم، ورزق كفافًا", "مسلم (1054)", "Muslim 1054", "Muslim 1054"),
    (r"من صلى الفجر في جماعة فهو في ذمّة الله", "مسلم (657)", "Muslim 657", "Muslim 657"),
    (r"صلاة الفجر في جماعة تعدل قيام ليلة", "مسلم (656)", "Muslim 656", "Muslim 656"),
    (r"من صلى الفجر في جماعة ثم جلس يذكر الله", "الترمذي (586)", "Tirmidhi 586", "Tirmidhi 586"),
    (r"من صلى قبل طلوع الشمس وقبل غروبها", "مسلم (634)", "Muslim 634", "Muslim 634"),
    (r"صلّوا المغرب قبل أن تظلم النجوم", "أبو داود (418)", "Abu Dawud 418", "Abu Dawud 418"),
    (r"من يصبر يصبره الله", "البخاري (1469)", "Bujari 1469", "Bucari 1469"),
    # ---- second audit batch ----
    (r"أسعد الناس بشفاعته|أسعد الناس بشفاعتي", "البخاري (99)", "Bujari 99", "Bucari 99"),
    (r"أحب الأعمال إلى الله أدومها|أحب العمل إلى الله أدومه", "البخاري (6464) ومسلم (783)", "Bujari 6464, Muslim 783", "Bucari 6464, Muslim 783"),
    (r"للصائم فرحتان|فرحتين: فرحة عند فطره", "البخاري (1904) ومسلم (1151)", "Bujari 1904, Muslim 1151", "Bucari 1904, Muslim 1151"),
    (r"هم إخوانكم جعلهم الله تحت أيديكم|في الخدم هم إخوانكم", "البخاري (2545)", "Bujari 2545", "Bucari 2545"),
    (r"حُبّب إليّ الصلاة|حبب إلي الصلاة", "النسائي (3939)", "An-Nasai 3939", "An-Nasai 3939"),
    (r"أنا عند ظن عبدي بي", "البخاري (7405) ومسلم (2675)", "Bujari 7405, Muslim 2675", "Bucari 7405, Muslim 2675"),
    (r"وجبت محبتي للمتحابين", "مسلم (2567)", "Muslim 2567", "Muslim 2567"),
    (r"إصلاح ذات البين أفضل من درجة", "أبو داود (4919)", "Abu Dawud 4919", "Abu Dawud 4919"),
    (r"من قام رمضان إيمانًا واحتسابًا", "البخاري (37) ومسلم (759)", "Bujari 37, Muslim 759", "Bucari 37, Muslim 759"),
    (r"إذا صلى أحدكم بالناس فليخفف", "البخاري (703) ومسلم (467)", "Bujari 703, Muslim 467", "Bucari 703, Muslim 467"),
    (r"العهد الذي بيننا وبينهم الصلاة", "الترمذي (2621)", "Tirmidhi 2621", "Tirmidhi 2621"),
    (r"الصيام جُنة|الصيام جنة", "البخاري (1894) ومسلم (1151)", "Bujari 1894, Muslim 1151", "Bucari 1894, Muslim 1151"),
    (r"من نسي وهو صائم", "البخاري (1933) ومسلم (1155)", "Bujari 1933, Muslim 1155", "Bucari 1933, Muslim 1155"),
    (r"من صام الدهر فلا صام", "البخاري (1977) ومسلم (1159)", "Bujari 1977, Muslim 1159", "Bucari 1977, Muslim 1159"),
    (r"التمسوها في العشر الأواخر", "البخاري (2020)", "Bujari 2020", "Bucari 2020"),
    (r"من قرأ حرفًا من كتاب الله", "الترمذي (2910)", "Tirmidhi 2910", "Tirmidhi 2910"),
    (r"من فطّر صائمًا", "الترمذي (807)", "Tirmidhi 807", "Tirmidhi 807"),
    (r"إذا أفطر أحدكم فليفطر على تمر", "أبو داود (2356) والترمذي (694)", "Abu Dawud 2356, Tirmidhi 694", "Abu Dawud 2356, Tirmidhi 694"),
    (r"من تاب قبل أن تطلع الشمس من مغربها", "مسلم (2703)", "Muslim 2703", "Muslim 2703"),
    (r"اتّقِ الله حيثما كنت|اتق الله حيثما كنت", "الترمذي (1987)", "Tirmidhi 1987", "Tirmidhi 1987"),
    (r"من أحب أن يبسط له في رزقه", "البخاري (5985) ومسلم (2557)", "Bujari 5985, Muslim 2557", "Bucari 5985, Muslim 2557"),
    (r"لا طاعة لمخلوق في معصية الخالق", "البخاري (7257) ومسلم (1840)", "Bujari 7257, Muslim 1840", "Bucari 7257, Muslim 1840"),
    (r"لا يدخل الجنة قاطع رحم|لا يدخل الجنة قاطع رحيم", "البخاري (5984) ومسلم (2556)", "Bujari 5984, Muslim 2556", "Bucari 5984, Muslim 2556"),
    (r"من رأى منكم منكرًا فليغيره", "مسلم (49)", "Muslim 49", "Muslim 49"),
    (r"الكريم قريب من الله", "الترمذي (1961)", "Tirmidhi 1961", "Tirmidhi 1961"),
    (r"فليكرم ضيفه", "البخاري (6018) ومسلم (47)", "Bujari 6018, Muslim 47", "Bucari 6018, Muslim 47"),
    (r"كان النبي ﷺ أجود الناس|وكان النبي ﷺ أجود الناس", "البخاري (6) ومسلم (2308)", "Bujari 6, Muslim 2308", "Bucari 6, Muslim 2308"),
    (r"فيما سقت السماء والأنهار العشر", "البخاري (1483)", "Bujari 1483", "Bucari 1483"),
    (r"آمن بالله وملائكته وكتبه ورسله", "مسلم (8)", "Muslim 8", "Muslim 8"),
    (r"خلقت الملائكة من نور", "مسلم (2996)", "Muslim 2996", "Muslim 2996"),
    (r"من صلى عليّ واحدة|من صلى علي واحدة", "مسلم (408)", "Muslim 408", "Muslim 408"),
    (r"أكثر الناس حظًا من شفاعتي", "البخاري (99)", "Bujari 99", "Bucari 99"),
    (r"لو أن فاطمة بنت محمد سرقت", "البخاري (4304) ومسلم (1689)", "Bujari 4304, Muslim 1689", "Bucari 4304, Muslim 1689"),
    (r"ما من أحد منكم إلا سيكلمه ربه", "البخاري (7443) ومسلم (1017)", "Bujari 7443, Muslim 1017", "Bucari 7443, Muslim 1017"),
    (r"لو أنكم توكلتم على الله حق توكله|لو أنكم توكلتم على الله حق توكله لرزقكم", "الترمذي (2344)", "Tirmidhi 2344", "Tirmidhi 2344"),
    (r"اعقلها وتوكل", "الترمذي (2517)", "Tirmidhi 2517", "Tirmidhi 2517"),
    (r"اعملوا فكل ميسر لما خلق له", "البخاري (4949) ومسلم (2647)", "Bujari 4949, Muslim 2647", "Bucari 4949, Muslim 2647"),
    (r"من أصبح آمنًا في سربه", "الترمذي (2346)", "Tirmidhi 2346", "Tirmidhi 2346"),
    (r"من يستغنِ يغنه الله|من يستغن يغنه الله", "البخاري (1425) ومسلم (1053)", "Bujari 1425, Muslim 1053", "Bucari 1425, Muslim 1053"),
    (r"ما أنا والدنيا إلا كراكب", "الترمذي (2377)", "Tirmidhi 2377", "Tirmidhi 2377"),
    (r"الغيبة ذكر أخيك بما يكره", "مسلم (2589)", "Muslim 2589", "Muslim 2589"),
    (r"لا يدخل الجنة نمام", "البخاري (6056) ومسلم (105)", "Bujari 6056, Muslim 105", "Bucari 6056, Muslim 105"),
    (r"التائب من الذنب كمن لا ذنب له", "ابن ماجه (4250)", "Ibn Mayah 4250", "Ibn Mayah 4250"),
    (r"أربع من كن فيه كان منافقًا", "البخاري (34) ومسلم (58)", "Bujari 34, Muslim 58", "Bucari 34, Muslim 58"),
    (r"عليكم بالصدق فإن الصدق يهدي", "البخاري (6094) ومسلم (2607)", "Bujari 6094, Muslim 2607", "Bucari 6094, Muslim 2607"),
    (r"من غشنا فليس منا", "مسلم (101)", "Muslim 101", "Muslim 101"),
    (r"أدّ الأمانة إلى من ائتمنك|أد الأمانة إلى من ائتمنك", "الترمذي (1264)", "Tirmidhi 1264", "Tirmidhi 1264"),
    (r"لا تحاسدوا، ولا تدابروا", "مسلم (2564)", "Muslim 2564", "Muslim 2564"),
    (r"العين حق", "البخاري (5740) ومسلم (2188)", "Bujari 5740, Muslim 2188", "Bucari 5740, Muslim 2188"),
    (r"من كظم غيظًا وهو قادر على أن ينفذه", "أبو داود (4777) والترمذي (2021)", "Abu Dawud 4777, Tirmidhi 2021", "Abu Dawud 4777, Tirmidhi 2021"),
    (r"إذا غضب أحدكم فليجلس", "أبو داود (4784)", "Abu Dawud 4784", "Abu Dawud 4784"),
    (r"المرء مع من أحب", "البخاري (6168) ومسلم (2640)", "Bujari 6168, Muslim 2640", "Bucari 6168, Muslim 2640"),
    (r"المرء على دين خليله", "أبو داود (4833) والترمذي (2378)", "Abu Dawud 4833, Tirmidhi 2378", "Abu Dawud 4833, Tirmidhi 2378"),
    (r"مثل الجليس الصالح والجليس السوء", "البخاري (5534) ومسلم (2628)", "Bujari 5534, Muslim 2628", "Bucari 5534, Muslim 2628"),
    (r"تهادوا تحابوا", "الأدب المفرد (594)", "Al-Adab Al-Mufrad 594", "Al-Adab Al-Mufrad 594"),
    (r"استوصوا بالنساء خيرًا", "البخاري (5186) ومسلم (1468)", "Bujari 5186, Muslim 1468", "Bucari 5186, Muslim 1468"),
    (r"ليس منّا من لا يرحم صغيرنا|من لم يرحم صغيرنا", "الترمذي (1919)", "Tirmidhi 1919", "Tirmidhi 1919"),
    (r"نعمتان مغبون فيهما كثير من الناس", "البخاري (6412)", "Bujari 6412", "Bucari 6412"),
    (r"يا الناس توبوا إلى الله|توبوا إلى الله فإني أتوب", "مسلم (2702)", "Muslim 2702", "Muslim 2702"),
    (r"الدعاء هو العبادة", "الترمذي (3372)", "Tirmidhi 3372", "Tirmidhi 3372"),
    (r"خيركم أحسنكم أخلاقًا", "البخاري (3559)", "Bujari 3559", "Bucari 3559"),
    (r"إن من بر الرجل أن يصل ود أبيه", "مسلم (2552)", "Muslim 2552", "Muslim 2552"),
    (r"ليس الواصل بالمكافئ", "البخاري (5991)", "Bujari 5991", "Bucari 5991"),
    (r"أحب البلاد إلى الله مساجدها", "مسلم (671)", "Muslim 671", "Muslim 671"),
    (r"إذا شرب أحدكم فليشرب ثلاثًا", "الترمذي (1884)", "Tirmidhi 1884", "Tirmidhi 1884"),
    (r"من مات يدعو من دون الله ندًا", "البخاري (4497)", "Bujari 4497", "Bucari 4497"),
    (r"من كانت له امرأتان فمال", "أبو داود (2133) والترمذي (1141)", "Abu Dawud 2133, Tirmidhi 1141", "Abu Dawud 2133, Tirmidhi 1141"),
    (r"أعطيت مكان التوراة السبع الطوال", "أحمد (16614)", "Ahmad 16614", "Ahmad 16614"),
    (r"من قرأ قل هو الله أحد عدلت ثلث القرآن", "البخاري (5013)", "Bujari 5013", "Bucari 5013"),
    (r"اقرأهما ثلاث مرات حين تصبح", "أبو داود (5082) والترمذي (3575)", "Abu Dawud 5082, Tirmidhi 3575", "Abu Dawud 5082, Tirmidhi 3575"),
]

# ------------------------------------------- unauthentic / garbled remarks
REMOVE = [
    (r"قال ﷺ: الماعون سبعون وثمانيًا: نصفها في المسبحة، وثالثها في القرآن\. وقال ﷺ: مثل الذي يذكر الله ومن لا يذكره مثل الحي والميت\.",
     "ومن فضل الذكر أن الذاكر لله حي القلب، قال ﷺ: «مثل الذي يذكر ربه والذي لا يذكر ربه مثل الحي والميت» رواه البخاري (6407)."),
    (r"ويوم عرفة يوم عظيم، قال ﷺ: خير الأيام يوم عرفة، وتكافر فيه السيئات، وفيه يباهي الله بأهل عرفة ملائكته، فيقول: انظروا إلى عبادي أتوني شعثًا غبرًا\.",
     "ويوم عرفة يوم عظيم، وهو أفضل أيام الحج، قال النبي ﷺ: «الحج عرفة» رواه أبو داود (1949) والترمذي (889)."),
    (r"قال ﷺ: باكروا بصلاة الفجر، فإن في بكورها البركة، واغتنموا الدعاء في وقتها\.",
     "ويُستحب تعجيل صلاة الفجر بعد طلوع الفجر، والإكثار من الدعاء في وقتها، قال ﷺ: «من صلى الصبح فهو في ذمة الله» رواه مسلم (657)."),
    (r"قال ﷺ: لو لا أن أشق على أمتي لأمرتهم أن يصلّوا العشاء في أول الوقت\.",
     "ويُستحب عدم تأخير العشاء بلا عذر، قال ﷺ: «لولا أن أشق على أمتي لأمرتهم بتأخير العشاء» رواه البخاري (723) ومسلم (638)."),
    (r"قال ﷺ: لا يصدر أحد حتى يطوف بالبيت\.",
     "قال ﷺ: «لا ينفرن أحد حتى يكون آخر عهده بالبيت» رواه البخاري (1755) ومسلم (1327)."),
    (r"قال تعالى: «ما كان اللهُ لِغَيْرِهِ أَسْمَاءٌ يُنَبِّئُ عَنْهُ\.\.\.»؛ فالأسماء هي إيصال الإيمان\. والعلم بها والدعاء بها يبني العلاقة دون ابتعاد\.",
     "قال تعالى: ﴿وَلِلَّهِ الْأَسْمَاءُ الْحُسْنَى فَادْعُوهُ بِهَا﴾ [الأعراف: 180]؛ فالأسماء باب للتعرف على الله ودعائه، والعلم بها يبني العلاقة معه."),
]


def fix_text_block(txt, lang, refs_done):
    # targeted replacements (Arabic only)
    if lang == "ar":
        for pat, rep in REMOVE:
            ntxt = re.sub(pat, rep, txt, flags=re.S)
            if ntxt != txt:
                txt = ntxt
                refs_done["changed"] = True
    return txt


def localize_source(src, lang):
    names = [("البخاري", "Bujari" if lang == "es" else "Bucari"),
             ("مسلم", "Muslim"),
             ("الترمذي", "Tirmidhi"),
             ("أبو داود", "Abu Dawud"),
             ("أحمد", "Ahmad"),
             ("النسائي", "An-Nasai"),
             ("ابن ماجه", "Ibn Mayah"),
             ("مالك", "Malik")]
    out = src
    for a, b in names:
        out = out.replace(a, b)
    out = out.replace(" و", ", ").replace("و", "")
    return out.strip()


def source_pairs(ax):
    """Extract (collection, number) pairs from an Arabic 'رواه ...' tail."""
    m = re.search(r"رواه\s+([^.]+)", ax)
    if not m:
        return []
    return re.findall(r"(البخاري|مسلم|الترمذي|أبو داود|أحمد|النسائي|ابن ماجه|مالك)\s*\((\d+)\)", m.group(1))


def has_latin_ref(x):
    return bool(re.search(r"\((?:Al|An|At|Ash|Az|Bujari|Bucari|Muslim|Tirmidhi|Abu Dawud|Ahmad|Ibn|Malik)[^)]*\d", x))


def localize_verse(ar_ref, lang):
    for pat, ar, es, pt in VERSE_REFS:
        if ar == ar_ref:
            return es if lang == "es" else pt
    return ar_ref


def add_refs_to_section(sec, lesson, lang, si):
    changed = False
    for bi, b in enumerate(sec.get("blocks", [])):
        if b.get("t") != "p":
            continue
        x = b.get("x", "")
        if not isinstance(x, str):
            continue
        nx = fix_text_block(x, lang, {"changed": False})
        if nx != x:
            x = nx
            b["x"] = x
            changed = True
        if lang == "ar":
            if "قال تعالى" in x and "[" not in x and "﴿" not in x:
                for pat, ar, es, pt in VERSE_REFS:
                    if re.search(pat, x):
                        x = x.rstrip() + f" [{ar}]."
                        b["x"] = x
                        changed = True
                        break
            if ("قال ﷺ" in x or "قال النبي" in x or "قال رسول الله" in x) and "رواه" not in x:
                for pat, ar, es, pt in HADITH_REFS:
                    if re.search(pat, x):
                        x = x.rstrip() + f" رواه {ar}."
                        b["x"] = x
                        changed = True
                        break
            continue
        # localised reference mirror
        ar_secs = lesson["ar"]["sections"]
        if si < len(ar_secs) and bi < len(ar_secs[si].get("blocks", [])):
            ax = ar_secs[si]["blocks"][bi].get("x", "")
            if isinstance(ax, str):
                if "[" in ax and re.search(r"\[[^\]]+:\s*\d", ax):
                    ref = re.search(r"\[([^\]]+)\]", ax)
                    if ref and not has_latin_ref(x):
                        suffix = f" ({localize_verse(ref.group(1), lang)})"
                        if suffix not in x:
                            b["x"] = x.rstrip() + suffix
                            changed = True
                elif "رواه" in ax:
                    pairs = source_pairs(ax)
                    if pairs and not has_latin_ref(x):
                        src = " و".join(f"{a} ({n})" for a, n in pairs)
                        suffix = f" ({localize_source(src, lang)})"
                        if suffix not in x:
                            b["x"] = x.rstrip() + suffix
                            changed = True
    return changed


def strip_arabic_parens(txt):
    prev = None
    while prev != txt:
        prev = txt
        txt = re.sub(r"\s*\([^()]*[\u0600-\u06FF][^()]*\)", "", txt)
    return re.sub(r"\s{2,}", " ", txt).strip()


def main():
    stats = {"lessons": 0, "sections_fixed": 0}
    for section in sorted(os.listdir(BASE)):
        d = os.path.join(BASE, section)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith(".json") or f == "index.json":
                continue
            p = os.path.join(d, f)
            L = json.load(open(p, encoding="utf-8"))
            before = json.dumps(L, ensure_ascii=False, sort_keys=True)
            for lang in LANGS:
                ensure_seven(L, lang)
                for si, sec in enumerate(L[lang]["sections"]):
                    add_refs_to_section(sec, L, lang, si)
                    if lang != "ar":
                        for b in sec.get("blocks", []):
                            if isinstance(b.get("x"), str):
                                b["x"] = strip_arabic_parens(b["x"])
            after = json.dumps(L, ensure_ascii=False, sort_keys=True)
            if before != after:
                stats["sections_fixed"] += 1
                with open(p, "w", encoding="utf-8") as fh:
                    json.dump(L, fh, ensure_ascii=False, indent=2)
                    fh.write("\n")
            stats["lessons"] += 1
    print("reviewed lessons:", stats["lessons"], "changed:", stats["sections_fixed"])


if __name__ == "__main__":
    main()
