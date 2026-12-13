# -*- coding: utf-8 -*-
def q(ref, txt):
    return {"t": "q", "ref": ref, "x": txt}

def sec(heading, paras, ev=None):
    blocks = [{"t": "h2", "x": heading}]
    for p in paras:
        blocks.append({"t": "p", "x": p})
    if ev:
        blocks.append(q(ev[0], ev[1]))
    return {"heading": heading, "blocks": blocks}

LESSONS = [
{
 "n": 1,
 "ar": {
  "title": "أركان الإسلام: الخريطة الكاملة",
  "intro": "أركان الإسلام خمسة، هي البنية التي يقوم عليها الدين في العمل الظاهر. من فهمها فهم طريق البداية، ومن ثبت عليها بنى حياته على أساس واضح متين.",
  "secs": [
   ("معنى الركن", [
    "الركن هو الجزء الأساسي الذي لا يقوم البناء إلا به. فإذا سقط ركن من أركان البناء اختل البناء، وكذلك أركان الإسلام هي أعمدة العمل التي يقوم عليها المسلم.",
    "هذه الأركان ليست معلومات نظرية فقط، بل عبادات وأعمال تظهر في حياة المسلم كل يوم وفي مواسم مخصوصة، وتربطه بربه وتربطه بأمته."
   ]),
   ("عدد الأركان", [
    "جاء في السنة أن الإسلام بني على خمس: شهادة أن لا إله إلا الله وأن محمدًا رسول الله، وإقام الصلاة، وإيتاء الزكاة، وصوم رمضان، وحج البيت لمن استطاع إليه سبيلًا.",
    "هذا الحديث أصل عظيم، لأنه يجمع أركان الإسلام في جملة واحدة، فيسهل على المسلم أن يحفظها ويعمل بها ويعلمها لغيره."
   ], ("البخاري ومسلم", "بني الإسلام على خمس: شهادة أن لا إله إلا الله وأن محمدًا رسول الله، وإقام الصلاة، وإيتاء الزكاة، وحج البيت، وصوم رمضان.")),
   ("لماذا سميت أركانًا", [
    "سميت أركانًا لأنها دعائم ثابتة، كما يسمى ركن البيت لأنه يحمله. فالعبد يحتاج إلى هذه الأركان كما يحتاج البناء إلى أساسه.",
    "ومن حكمة هذا التشبيه أن المسلم يعرف أن إهمال الركن خطر، وأن العناية به سبب لثبات الدين في القلب والحياة."
   ]),
   ("ترتيب الأركان", [
    "بدأت الأركان بالشهادتين لأنهما أصل الدخول في الإسلام وأساس الإيمان والعمل. ثم جاءت الصلاة لأنها أعظم العبادات العملية المتكررة.",
    "ثم الزكاة لأنها حق مال يتعلق بالنفس والمجتمع، ثم الصوم لأنه تربية عظيمة للنفس، ثم الحج لأنه عبادة جامعة لمن استطاع."
   ]),
   ("ثمرة الالتزام بالأركان", [
    "من التزم بالأركان عاش حياة منتظمة، قلبه مرتبط بالله، وبدنه عامل بالطاعة، وماله فيه حق، ونفسه متزكية بالصبر والعبادة.",
    "كما أن الأركان تجمع المسلم بأمته: يصلي معهم، ويزكي لمحتاجهم، ويصوم شهرهم، ويحج بيت ربهم، فتقوى الوحدة والأخوة."
   ]),
   ("خطة عملية", [
    "اكتب الأركان الخمسة في ورقة، ثم ضع أمام كل ركن حالك معه: هل فهمته؟ هل أدّيته؟ ما الذي تحتاج أن تتعلمه عنه؟",
    "ابدأ اليوم بخطوة واحدة: تثبيت معنى الشهادتين، أو المحافظة على صلاة، أو تعلم حكم من أحكام الزكاة أو الصوم."
   ]),
  ],
  "qa": [
   ("ما معنى أركان الإسلام؟", "هي الدعائم الأساسية التي يقوم عليها الإسلام في العمل الظاهر، ولا يكتمل بناء الإسلام العملي إلا بها."),
   ("كم عدد أركان الإسلام؟", "خمسة: الشهادتان، وإقام الصلاة، وإيتاء الزكاة، وصوم رمضان، وحج البيت لمن استطاع إليه سبيلًا."),
   ("لماذا بدأت الشهادتان أولًا؟", "لأنهما أصل الدخول في الإسلام وأساس الإيمان والعمل، وبناء بقية الأركان عليهما."),
  ],
  "summary": "أركان الإسلام خمسة دعائم عظيمة تبني حياة المسلم، تبدأ بالشهادتين ثم الصلاة والزكاة والصوم والحج، ومن فهمها وثبت عليها استقام أمره."
 },
 "es": {
  "title": "Los pilares del Islam: el mapa completo",
  "intro": "Los pilares del Islam son cinco y forman la base práctica de la religión. Quien los entiende conoce el camino de inicio, y quien se afirma en ellos construye su vida sobre una base clara y firme.",
  "secs": [
   ("Significado de pilar", [
    "Un pilar es una parte esencial sin la cual la construcción no se sostiene. Si cae un pilar, la construcción se debilita; así los pilares del Islam son columnas de la práctica musulmana.",
    "No son solo información teórica, sino actos de adoración que aparecen en la vida diaria y en momentos especiales, y conectan al musulmán con su Señor y con su comunidad."
   ]),
   ("Número de pilares", [
    "La sunna enseña que el Islam se construyó sobre cinco: testificar que no hay dios sino Dios y que Muhammad es Su mensajero, establecer la oración, dar el zakat, ayunar Ramadán y peregrinar a la Casa si se puede.",
    "Este hadiz es una base enorme porque reúne los pilares en una sola frase, fácil de memorizar, practicar y enseñar."
   ], ("Bujari y Muslim", "El Islam se construyó sobre cinco: testificar que no hay dios sino Dios y que Muhammad es Su mensajero, establecer la oración, dar el zakat, peregrinar a la Casa y ayunar Ramadán.")),
   ("Por qué se llaman pilares", [
    "Se llaman pilares porque son soportes firmes, como el pilar de una casa. El siervo necesita estos pilares como la construcción necesita su base.",
    "Esta comparación enseña que descuidar un pilar es peligroso y cuidarlo da firmeza a la religión en el corazón y en la vida."
   ]),
   ("Orden de los pilares", [
    "Comienzan con la doble testificación porque es la puerta de entrada al Islam y la base de fe y obra. Luego la oración, por ser la adoración práctica más repetida y grande.",
    "Después el zakat, derecho del dinero ligado al alma y la sociedad; el ayuno, educación espiritual; y la peregrinación, adoración completa para quien puede."
   ]),
   ("Fruto del compromiso", [
    "Quien cumple los pilares vive una vida ordenada: su corazón ligado a Dios, su cuerpo en obediencia, su dinero con derecho y su alma purificada por paciencia y adoración.",
    "Los pilares también unen a la comunidad: oran juntos, ayudan a necesitados, ayunan el mismo mes y peregrinan a la misma Casa."
   ]),
   ("Plan práctico", [
    "Escribe los cinco pilares en un papel y pon frente a cada uno tu situación: ¿lo entiendes? ¿lo cumples? ¿qué necesitas aprender?",
    "Empieza hoy con un paso: afirmar el significado de la testificación, cuidar una oración o aprender una norma de zakat o ayuno."
   ]),
  ],
  "qa": [
   ("¿Qué son los pilares del Islam?", "Son los soportes básicos de la práctica islámica; sin ellos no se completa la construcción práctica del Islam."),
   ("¿Cuántos pilares son?", "Cinco: testificación, oración, zakat, ayuno de Ramadán y peregrinación a quien pueda."),
   ("¿Por qué empieza por la testificación?", "Porque es la puerta de entrada al Islam y la base de la fe y la obra."),
  ],
  "summary": "Los pilares del Islam son cinco soportes que construyen la vida musulmana: testificación, oración, zakat, ayuno y peregrinación. Entenderlos y cumplirlos endereza la vida."
 },
 "pt": {
  "title": "Os pilares do Islã: o mapa completo",
  "intro": "Os pilares do Islã são cinco e formam a base prática da religião. Quem os entende conhece o caminho do início, e quem se firma neles constrói sua vida sobre base clara e firme.",
  "secs": [
   ("Significado de pilar", [
    "Um pilar é uma parte essencial sem a qual a construção não se sustenta. Se cai um pilar, a construção enfraquece; assim os pilares do Islã são colunas da prática muçulmana.",
    "Não são só informação teórica, mas atos de adoração presentes na vida diária e em momentos especiais, que ligam o muçulmano a seu Senhor e à comunidade."
   ]),
   ("Número de pilares", [
    "A sunna ensina que o Islã se construiu sobre cinco: testemunhar que não há divindade além de Deus e que Muhammad é Seu mensageiro, estabelecer a oração, dar o zakat, jejuar Ramadã e peregrinar à Casa se puder.",
    "Este hadiz é uma base enorme porque reúne os pilares numa frase, fácil de memorizar, praticar e ensinar."
   ], ("Bukhari e Muslim", "O Islã se construiu sobre cinco: testemunhar que não há divindade além de Deus e que Muhammad é Seu mensageiro, estabelecer a oração, dar o zakat, peregrinar à Casa e jejuar Ramadã.")),
   ("Por que se chamam pilares", [
    "Chamam-se pilares porque são suportes firmes, como o pilar de uma casa. O servo precisa deles como a construção precisa de sua base.",
    "Essa comparação ensina que descuidar um pilar é perigoso e cuidar dele dá firmeza à religião no coração e na vida."
   ]),
   ("Ordem dos pilares", [
    "Começam pelo duplo testemunho porque é a porta de entrada no Islã e a base da fé e da obra. Depois a oração, por ser a adoração prática mais repetida e grande.",
    "Depois o zakat, direito do dinheiro ligado à alma e à sociedade; o jejum, educação espiritual; e a peregrinação, adoração completa para quem pode."
   ]),
   ("Fruto do compromisso", [
    "Quem cumpre os pilares vive vida ordenada: coração ligado a Deus, corpo em obediência, dinheiro com direito e alma purificada por paciência e adoração.",
    "Os pilares também unem a comunidade: oram juntos, ajudam necessitados, jejuam no mesmo mês e peregrinam à mesma Casa."
   ]),
   ("Plano prático", [
    "Escreve os cinco pilares num papel e põe diante de cada um tua situação: entendes? cumpres? o que precisas aprender?",
    "Começa hoje com um passo: firmar o significado do testemunho, cuidar de uma oração ou aprender uma norma de zakat ou jejum."
   ]),
  ],
  "qa": [
   ("O que são os pilares do Islã?", "São os suportes básicos da prática islâmica; sem eles não se completa a construção prática do Islã."),
   ("Quantos pilares são?", "Cinco: testemunho, oração, zakat, jejum de Ramadã e peregrinação para quem puder."),
   ("Por que começa pelo testemunho?", "Porque é a porta de entrada no Islã e a base da fé e da obra."),
  ],
  "summary": "Os pilares do Islã são cinco suportes que constroem a vida muçulmana: testemunho, oração, zakat, jejum e peregrinação. Entendê-los e cumpri-los endireita a vida."
 }
},
{
 "n": 2,
 "ar": {
  "title": "الشهادتان: أصل الإسلام",
  "intro": "الشهادتان أصل الإسلام، وبدخولهما يدخل الإنسان الإسلام، وبهما يبدأ المسلم طريق الطاعة والعبادة. وهما لا تكونان لفظًا بلا معنى، بل إيمان وتصديق وعمل.",
  "secs": [
   ("معناهما", [
    "معناهما: أن لا يستحق العبادة إلا الله وحده، أي لا يعبد إلا إله حق، وأن محمدًا رسول الله، أي صدقه في كل ما أبلغه عن الله.",
    "فهما جملتان قصارتان في اللفظ، عملاقتان في المعنى، تفتحان باب الإسلام، وتضعان المسلم في أفق التوحيد والطاعة."
   ]),
   ("شروطهما", [
    "من شروطهما: النطق باللسان، والتصديق بالقلب، والعمل بالأحكام، والتصديق لكل ما بلغه النبي ﷺ.",
    "وإذا انتفى معنى الألفاظ فسدت، فلو قالها وهو يستهزئ لم تصح. وشرط العمل هو تطبيق الإسلام في الحياة لا مجرد النطق."
   ]),
   ("من يدخل الإسلام بها", [
    "كل مسلم يدخل الإسلام بالشهادتين. والمرء يبدأ مسلمًا بدخوله الإسلام، ثم يزداد إيمانًا وطاعة بالعمل.",
    "كما أن أول ما يسأل عنه الله عباده يوم القيامة عن الشهادتين، فمن أجاب بصواب نجى، ومن خالف هلك."
   ], ("أبو هريرة", "أول ما يسأل الله عباده يوم القيامة: من ربك؟ وما دينك؟ ومن نبيك؟ فمن أجاب بصواب نجى.")),
   ("علاقةهما بالتوحيد", [
    "التوحيد هو أصل الشهادتين، فالوحدانية لله هي حقيقة لا إله إلا الله، ونبوة محمد ﷺ تأتي بعد توحيد الله.",
    "فمن وحد الله وصدق رسله كمل إيمانه، ومن أشرك بالله بطل عمله، وهذا هو المعنى العميق للشهادتين."
   ]),
   ("العمل بالشهادتين", [
    "العمل بالشهادتين: ترك كل عبادة لغير الله، كالطواف حول الأصنام، ودعاء الأموات، وطلب النفع والضر من غير الله.",
    "وأيضًا الطاعة للنبي ﷺ فيما أبلغ، فمتى عارض رأي شخص رأي النبي ﷺ ردّ الرأي واتبع السنة."
   ]),
   ("الدعوة بالشهادتين", [
    "الدعوة إلى الله تبدأ بالشهادتين، فيبلغها المسلم الناس بلطف وحكمة، ويجيب عن الأسئلة بما يعلم، ويتحسن في طريقة الإلقاء.",
    "ومن أسلم بشهادتين عاونه المسلمون على تعلم القرآن والأحكام وتعلم الصلاة، فتكون الأخوة أساسًا للبيت الجديد في الإسلام."
   ]),
   ("خطة عملية", [
    "راجع نفسك: هل أفهم معنى الشهادتين؟ هل أعمل بما يستلزمونه؟ هل هناك أمر في حياتي يخالف التوحيد أو السنة؟",
    "ابدأ اليوم بتعلّم معنى لا إله إلا الله معناه وشروطها، وتعلم حكمًا واحدًا من أحكام السنة العملية."
   ]),
  ],
  "qa": [
   ("ما معنى الشهادتين؟", "أن لا يستحق العبادة إلا الله وحده، وأن محمدًا رسول الله في كل ما أبلغ."),
   ("ما شروط صحة الشهادتين؟", "النطق باللسان، والتصديق بالقلب، والعمل بالأحكام، والتصديق لكل ما بلغه النبي ﷺ."),
   ("ما أول ما يسأل عنه الله عباده؟", "من ربك؟ وما دينك؟ ومن نبيك؟ فمن أجاب بصواب نجى."),
  ],
  "summary": "الشهادتان أصل الإسلام وهما إيمان وتصديق وعمل، وبهما يدخل الإنسان في التوحيد والطاعة، ومن وحد الله وصدق نبيه كمل إيمانه."
 },
 "es": {
  "title": "La doble testificación: el origen del Islam",
  "intro": "La doble testificación es el origen del Islam; con ella entra el hombre y con ella comienza la obediencia y la adoración. No son solo palabras, sino fe, aceptación y práctica.",
  "secs": [
   ("Su significado", [
    "Significa que solo Dios merece adoración y que Muhammad es mensajero de Dios, verdad en todo lo que transmitió.",
    "Son frases cortas en la letra pero enormes en el sentido; abren la puerta del Islam y sitúan al musulmán en el horizonte del monoteísmo."
   ]),
   ("Sus condiciones", [
    "Pronunciar con la lengua, creer con el corazón, obrar según las normas y aceptar todo lo que el Profeta transmitió.",
    "Si falta el sentido, se invalidan; si se dice en burla no vale. La obra es aplicar el Islam en la vida, no solo pronunciar."
   ]),
   ("Quién entra en el Islam", [
    "Todo musulmán entra en el Islam con la testificación, y empieza como creyente al entrar; después crece en fe y obediencia con la obra.",
    "También es lo primero que preguntará Dios a sus siervos el Día del Juicio."
   ], ("Abu Huraira", "Lo primero que preguntará Dios a sus siervos el Día del Juicio: ¿quién es tu Señor? ¿y tu religión? ¿y tu profeta? Quien responda bien se salva.")),
   ("Relación con el monoteísmo", [
    "El monoteísmo es el corazón de la testificación: la unicidad de Dios en “no hay dios sino Dios”, y la profecía después de Él.",
    "Quien unifica a Dios y cree en Sus mensajeros su fe es completa; quien asocia pierde sus obras."
   ]),
   ("Práctica de la testificación", [
    "Practicarlas es dejar toda adoración a otros, como circunvalar ídolos, invocar a los muertos o pedir beneficio a otros.",
    "Y obedecer al Profeta en todo lo que transmitió; si una opinión contradice la sunna, se rechaza la opinión."
   ]),
   ("Invitación con la testificación", [
    "La invitación empieza por la testificación; el musulmán la transmite con suavidad y sabiduría, responde lo que sabe y mejora su forma.",
    "Y cuando alguien acepta, los musulmanes lo ayudan a aprender el Corán, los actos de oración y la oración."
   ]),
   ("Plan práctico", [
    "Revisa: ¿entiendo el significado? ¿actúo conforme? ¿hay algo en mi vida que contradiga el monoteísmo o la sunna?",
    "Empieza hoy a estudiar el significado y condiciones de “no hay dios sino Dios” y a aprender una norma práctica."
   ]),
  ],
  "qa": [
   ("¿Qué significa la doble testificación?", "Que solo Dios merece adoración y que Muhammad es mensajero de Dios en todo lo que transmitió."),
   ("¿Cuáles son sus condiciones?", "Pronunciar, creer en el corazón, obrar y aceptar todo lo que transmitió el Profeta."),
   ("¿Qué preguntará Dios primero el Día del Juicio?", "Quién es tu Señor, tu religión y tu profeta; el que responda bien se salva."),
  ],
  "summary": "La doble testificación es el origen del Islam: fe, aceptación y práctica; con ella el hombre entra en el monoteísmo y la obediencia, y su fe se completa."
 },
 "pt": {
  "title": "O duplo testemunho: a origem do Islã",
  "intro": "O duplo testemunho é a origem do Islã; com ele o homem entra e com ele começa a obediência e a adoração. Não são só palavras, mas fé, aceitação e prática.",
  "secs": [
   ("Seu significado", [
    "Significa que só Deus merece adoração e que Muhammad é mensageiro de Deus, verdadeiro em tudo que transmitiu.",
    "São frases curtas na letra mas enormes no sentido; abrem a porta do Islã e situam o muçulmano no horizonte do monoteísmo."
   ]),
   ("Suas condições", [
    "Pronunciar com a língua, crer no coração, obrar conforme as normas e aceitar tudo que o Profeta transmitiu.",
    "Se falta o sentido, se invalidam; se se diz em burla não vale. A obra é aplicar o Islã na vida, não só pronunciar."
   ]),
   ("Quem entra no Islã", [
    "Todo muçulmano entra no Islã com o testemunho, e começa como crente ao entrar; depois cresce em fé e obediência com a obra.",
    "Também é o primeiro que perguntará Deus a Seus servos no Dia do Juízo."
   ], ("Abu Huraira", "O primeiro que perguntará Deus a Seus servos no Dia do Juízo: quem é teu Senhor? e tua religião? e teu profeta? Quem responder bem se salva.")),
   ("Relação com o monoteísmo", [
    "O monoteísmo é o coração do testemunho: a unicidade de Deus em “não há divindade além de Deus”, e a profecia depois Dele.",
    "Quem unifica Deus e crê em Seus mensageiros sua fé é completa; quem associa perde suas obras."
   ]),
   ("Prática do testemunho", [
    "Praticá-lo é deixar toda adoração a outros, como circunvalar ídolos, invocar mortos ou pedir benefício a outros.",
    "E obedecer ao Profeta em tudo que transmitiu; se uma opinião contradiz a sunna, se rejeita a opinião."
   ]),
   ("Convite com o testemunho", [
    "O convite começa pelo testemunho; o muçulmano o transmite com suavidade e sabedoria, responde o que sabe e melhora sua forma.",
    "E quando alguém aceita, os muçulmanos o ajudam a aprender o Corão, os atos da oração e a oração."
   ]),
   ("Plano prático", [
    "Revisa: entendo o significado? atuo conforme? há algo em minha vida que contradiga o monoteísmo ou a sunna?",
    "Começa hoje a estudar o significado e condições de “não há divindade além de Deus” e a aprender uma norma prática."
   ]),
  ],
  "qa": [
   ("O que significa o duplo testemunho?", "Que só Deus merece adoração e que Muhammad é mensageiro de Deus em tudo que transmitiu."),
   ("Quais são suas condições?", "Pronunciar, crer no coração, obrar e aceitar tudo que transmitiu o Profeta."),
   ("O que Deus perguntará primeiro no Dia do Juízo?", "Quem é teu Senhor, tua religião e teu profeta; o que responder bem se salva."),
  ],
  "summary": "O duplo testemunho é a origem do Islã: fé, aceitação e prática; com ele o homem entra no monoteísmo e na obediência, e sua fé se completa."
 }
},
]
