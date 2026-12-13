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
 "n": 91,
 "ar": {
  "title": "طلب العلم للمرأة",
  "intro": "طلب العلم فريضة على كل مسلم، والمرأة كالرجل في فضل العلم، تتعلم ما يصحح عبادتها ويعينها على حياتها، وتربي أبناءها على العلم.",
  "secs": [
   ("فضل العلم", ["العلم نور يرفع صاحبه، وقد أمر الله بالتعلم، ورفع أهل العلم درجات، والمرأة كالرجل في هذا الفضل."], ("المجادلة 11", "يرفع الله الذين آمنوا منكم والذين أوتوا العلم درجات.")),
   ("أهمية العلم للمرأة", ["تحتاج المرأة إلى علم الأحكام التي تخصها من طهارة وصلاة وصيام ومعاملات، وإلى علم تربية الأبناء وإدارة البيت."]),
   ("التعلم المستمر", ["العلم لا ينتهي، والمرأة تخصص وقتًا للتعلم ولو قليلًا، وتستفيد من الدروس والكتب والبرامج النافعة."]),
   ("التربية على العلم", ["تعود الأم أبناءها على حب العلم والقراءة، وتجعل في البيت وقتًا للدرس، فتنشئ جيلًا متعلما."]),
   ("العمل بالعلم", ["العلم بلا عمل حجة، والمرأة تعمل بما تعلم، وتترك الجدال بغير علم، وتسأل أهل الذكر عند الاشكال."]),
   ("الأثر", ["العلم يصحح العبادة، ويحسن التربية، ويقوي شخصية المرأة، ويجعلها قادرة على خدمة مجتمعها."]),
  ],
  "qa": [
   ("هل طلب العلم خاص بالرجال؟", "لا، هو فريضة على كل مسلم، والمرأة كالرجل في فضل العلم."),
   ("ماذا تتعلم المرأة؟", "أحكام عبادتها ومعاملاتها، وعلم تربية الأبناء وإدارة البيت."),
   ("كيف تربى الأم أبناءها على العلم؟", "بحب القراءة، وتخصيص وقت للدرس، والقدوة في التعلم."),
  ],
  "summary": "طلب العلم فريضة، والمرأة تتعلم ما يصحح عبادتها وحياتها، وتستمر في التعلم، وتربي أبناءها عليه، وتعمل بما تعلم."
 },
 "es": {
  "title": "La búsqueda de conocimiento para la mujer",
  "intro": "Buscar conocimiento es deber de todo musulmán; la mujer igual al hombre en su virtud, aprende lo que corrige su adoración y educa a sus hijos en el saber.",
  "secs": [
   ("Virtud", ["El saber es luz que eleva; Dios ordenó aprender y elevó a los sabios, y la mujer comparte este mérito."], ("Corán 58:11", "Dios eleva a los creyentes y a los que recibieron conocimiento.")),
   ("Importancia", ["Necesita saber las normas de pureza, oración, ayuno y tratos, y el saber de educar hijos y administrar el hogar."]),
   ("Aprendizaje continuo", ["El saber no termina; dedica tiempo aunque sea poco y aprovecha lecciones, libros y programas útiles."]),
   ("Educar en el saber", ["Acostumbra a sus hijos a amar el saber y la lectura, fija tiempo de estudio en casa y forma generación instruida."]),
   ("Obrar", ["Saber sin obrar es argumento contra uno; obra según aprende, deja disputar sin ciencia y pregunta a los sabios."]),
   ("Efecto", ["El saber corrige la adoración, mejora la educación, fortalece la personalidad y sirve a la sociedad."]),
  ],
  "qa": [
   ("¿Es el saber solo para hombres?", "No, es deber de todo musulmán; la mujer comparte su mérito."),
   ("¿Qué aprende la mujer?", "Normas de adoración y tratos, y saber de educación y hogar."),
   ("¿Cómo educa a sus hijos en el saber?", "Con amor a la lectura, tiempo de estudio y ejemplo."),
  ],
  "summary": "Buscar saber es deber; la mujer aprende lo que corrige su adoración y vida, continúa aprendiendo, educa a sus hijos y obra según sabe."
 },
 "pt": {
  "title": "A busca de conhecimento para a mulher",
  "intro": "Buscar conhecimento é dever de todo muçulmano; a mulher igual ao homem em sua virtude, aprende o que corrige sua adoração e educa os filhos no saber.",
  "secs": [
   ("Virtude", ["O saber é luz que eleva; Deus ordenou aprender e elevou os sábios, e a mulher partilha deste mérito."], ("Corão 58:11", "Deus eleva os crentes e os que receberam conhecimento.")),
   ("Importância", ["Precisa saber as normas de pureza, oração, jejum e tratos, e o saber de educar filhos e administrar o lar."]),
   ("Aprendizagem contínua", ["O saber não termina; dedica tempo ainda que pouco e aproveita lições, livros e programas úteis."]),
   ("Educar no saber", ["Acostuma os filhos a amar o saber e a leitura, fixa tempo de estudo em casa e forma geração instruída."]),
   ("Obrar", ["Saber sem obrar é argumento contra si; obra conforme aprende, deixa disputar sem ciência e pergunta aos sábios."]),
   ("Efeito", ["O saber corrige a adoração, melhora a educação, fortalece a personalidade e serve à sociedade."]),
  ],
  "qa": [
   ("O saber é só para homens?", "Não, é dever de todo muçulmano; a mulher partilha seu mérito."),
   ("O que aprende a mulher?", "Normas de adoração e tratos, e saber de educação e lar."),
   ("Como educa os filhos no saber?", "Com amor à leitura, tempo de estudo e exemplo."),
  ],
  "summary": "Buscar saber é dever; a mulher aprende o que corrige sua adoração e vida, continua aprendendo, educa os filhos e obra conforme sabe."
 }
},
{
 "n": 92,
 "ar": {
  "title": "المرأة والقراءة والثقافة",
  "intro": "القراءة غذاء العقل وسبيل النهوض، والمرأة المسلمة تقرأ ما ينفعها في دينها ودنياها، وتبني ثقافة نافعة، وتترك ما يضر أو يلهي.",
  "secs": [
   ("أهمية القراءة", ["القراءة تفتح العقل وتوسع الأفق، وأول ما نزل من القرآن أمر بالقراءة، فهي أصل العلم والثقافة."], ("العلق 1", "اقرأ باسم ربك الذي خلق.")),
   ("اختيار المقروء", ["تختار المرأة ما ينفع من كتب العلم والتربية والتاريخ واللغة، وتترك ما يفسد الفكر أو يضيع الوقت."]),
   ("وقت القراءة", ["تخصص المرأة وقتًا يوميًا للقراءة ولو صفحات، وتستفيد من أوقات الانتظار، وتجعل الكتاب رفيقها."]),
   ("الثقافة النافعة", ["الثقافة النافعة تعين المرأة على فهم دينها وتربية أبنائها وإدارة حياتها، وتزيدها حكمة في التعامل."]),
   ("القراءة للأبناء", ["تقرأ الأم لأبنائها، وتحكي لهم القصص النافعة، وتغرس فيهم حب الكتاب منذ الصغر."]),
   ("الأثر", ["القراءة تبني شخصية واعية، وتحمي من التضليل، وتجعل المرأة قادرة على التمييز بين النافع والضار."]),
  ],
  "qa": [
   ("ما أهمية القراءة؟", "تفتح العقل وتوسع الأفق، وأول ما نزل من القرآن أمر بالقراءة."),
   ("كيف تختار المرأة ما تقرأ؟", "تختار النافع من العلم والتربية والتاريخ واللغة، وتترك ما يفسد الفكر أو يضيع الوقت."),
   ("كيف تغرس القراءة في أبنائها؟", "بالقراءة لهم، وحكاية القصص النافعة، وغرس حب الكتاب."),
  ],
  "summary": "القراءة غذاء العقل وأصل العلم، والمرأة تقرأ النافع وتخصص وقتًا وتغرس حب الكتاب في أبنائها، فتبني شخصية واعية."
 },
 "es": {
  "title": "La mujer, la lectura y la cultura",
  "intro": "La lectura alimenta la mente y es camino de progreso; la mujer lee lo útil para religión y vida, construye cultura provechosa y deja lo dañino o vano.",
  "secs": [
   ("Importancia", ["La lectura abre la mente y amplía el horizonte; lo primero revelado fue leer, y es origen de saber y cultura."], ("Corán 96:1", "Lee en el nombre de tu Señor que creó.")),
   ("Elegir", ["Elige libros útiles de ciencia, educación, historia y lengua, y deja lo que corrompe el pensamiento o pierde tiempo."]),
   ("Tiempo", ["Dedica tiempo diario aunque sean páginas, aprovecha esperas y hace del libro su compañero."]),
   ("Cultura útil", ["Le ayuda a entender su religión, educar a sus hijos y administrar su vida, y le da sabiduría en el trato."]),
   ("Para los hijos", ["Lee a sus hijos, cuenta historias útiles y siembra amor por el libro desde pequeños."]),
   ("Efecto", ["La lectura forma personalidad consciente, protege del engaño y ayuda a distinguir útil y dañino."]),
  ],
  "qa": [
   ("¿Qué importancia tiene leer?", "Abre la mente y amplía el horizonte; lo primero revelado fue leer."),
   ("¿Cómo elige qué leer?", "Lo útil de ciencia, educación, historia y lengua, dejando lo dañino o vano."),
   ("¿Cómo siembra la lectura en sus hijos?", "Leyéndoles, contando historias útiles y amando el libro."),
  ],
  "summary": "La lectura alimenta la mente y es origen del saber; la mujer lee lo útil, dedica tiempo y siembra el amor al libro en sus hijos."
 },
 "pt": {
  "title": "A mulher, a leitura e a cultura",
  "intro": "A leitura alimenta a mente e é caminho de progresso; a mulher lê o útil para religião e vida, constrói cultura proveitosa e deixa o danoso ou vão.",
  "secs": [
   ("Importância", ["A leitura abre a mente e amplia o horizonte; o primeiro revelado foi ler, e é origem de saber e cultura."], ("Corão 96:1", "Lê em nome de teu Senhor que criou.")),
   ("Escolher", ["Escolhe livros úteis de ciência, educação, história e língua, e deixa o que corrompe o pensamento ou perde tempo."]),
   ("Tempo", ["Dedica tempo diário ainda que sejam páginas, aproveita esperas e faz do livro seu companheiro."]),
   ("Cultura útil", ["Ajuda a entender sua religião, educar os filhos e administrar a vida, e lhe dá sabedoria no trato."]),
   ("Para os filhos", ["Lê para os filhos, conta histórias úteis e semeia amor pelo livro desde pequenos."]),
   ("Efeito", ["A leitura forma personalidade consciente, protege do engano e ajuda a distinguir útil e danoso."]),
  ],
  "qa": [
   ("Que importância tem ler?", "Abre a mente e amplia o horizonte; o primeiro revelado foi ler."),
   ("Como escolhe o que ler?", "O útil de ciência, educação, história e língua, deixando o danoso ou vão."),
   ("Como semeia a leitura nos filhos?", "Lendo para eles, contando histórias úteis e amando o livro."),
  ],
  "summary": "A leitura alimenta a mente e é origem do saber; a mulher lê o útil, dedica tempo e semeia o amor ao livro nos filhos."
 }
},
{
 "n": 93,
 "ar": {
  "title": "المرأة واللغة العربية",
  "intro": "اللغة العربية لغة القرآن، وتعلمها يعين على فهم الدين وحسن التعبير، والمرأة المسلمة تعتني بها وتعلمها أبناءها.",
  "secs": [
   ("لغة القرآن", ["أنزل الله القرآن بالعربية، وفهمها يعين على تدبر القرآن والسنة، وتعلمها من أفضل ما يعين على الدين."], ("يوسف 2", "إنا أنزلناه قرآنًا عربيًّا لعلكم تعقلون.")),
   ("أهمية اللغة", ["اللغة وسيلة فهم وتعبير، والمرأة تحتاجها في قراءة القرآن وتفسيره، وفي تربية أبنائها وتعليمهم."]),
   ("تعلم اللغة", ["تتعلم المرأة قواعد العربية ومفرداتها بالتدريج، وتقرأ القرآن بتدبر، وتستمع للعلماء، وتصحح لسانها."]),
   ("تعليم الأبناء", ["تعلم الأم أبناءها العربية منذ الصغر، وتحببهم فيها بالقصص والأناشيد، فتصحح لغتهم وفهمهم."]),
   ("حسن التعبير", ["اللغة تعين المرأة على التعبير عن رأيها بوضوح وأدب، وعلى كتابة ما ينفع، وترك الكلام الجارح."]),
   ("الأثر", ["العناية بالعربية تقوي فهم الدين، وتحسن التربية، وتحفظ الهوية، وتفتح أبواب العلم."]),
  ],
  "qa": [
   ("لماذا تعتني المرأة بالعربية؟", "لأنها لغة القرآن، وفهمها يعين على تدبر الدين وحسن التعبير."),
   ("كيف تتعلم المرأة العربية؟", "بالتدرج في القواعد والمفردات، وقراءة القرآن بتدبر، والاستماع للعلماء."),
   ("كيف تعلم أبناءها العربية؟", "من الصغر بالقصص والأناشيد، وتحبيبهم فيها."),
  ],
  "summary": "العربية لغة القرآن، والمرأة تعتني بها لفهم الدين وحسن التعبير، وتعلمها أبناءها، فتقوي فهمهم وهويّتهم."
 },
 "es": {
  "title": "La mujer y la lengua árabe",
  "intro": "El árabe es la lengua del Corán; aprenderlo ayuda a entender la religión y expresarse bien; la mujer lo cuida y lo enseña a sus hijos.",
  "secs": [
   ("Lengua del Corán", ["Dios reveló el Corán en árabe; entenderlo ayuda a meditar Corán y Sunna, y aprenderlo es de lo mejor para la religión."], ("Corán 12:2", "Lo revelamos como Corán árabe para que comprendáis.")),
   ("Importancia", ["Es medio de comprensión y expresión; la mujer la necesita para leer e interpretar el Corán y educar a sus hijos."]),
   ("Aprender", ["Aprende gramática y vocabulario gradualmente, lee el Corán meditando, escucha a los sabios y corrige su lengua."]),
   ("Enseñar a los hijos", ["Enseña árabe desde pequeños y lo hace amable con historias y cantos, corrigiendo lengua y comprensión."]),
   ("Expresión", ["Le ayuda a expresar su opinión con claridad y modales, escribir lo útil y dejar palabras hirientes."]),
   ("Efecto", ["Cuidar el árabe fortalece la comprensión religiosa, mejora la educación, guarda identidad y abre puertas del saber."]),
  ],
  "qa": [
   ("¿Por qué cuida la mujer el árabe?", "Porque es lengua del Corán y ayuda a entender la religión y expresarse."),
   ("¿Cómo aprende árabe?", "Gradualmente en gramática y vocabulario, leyendo el Corán y escuchando sabios."),
   ("¿Cómo lo enseña a sus hijos?", "Desde pequeños con historias y cantos, haciéndolo amable."),
  ],
  "summary": "El árabe es lengua del Corán; la mujer lo cuida para entender la religión y expresarse, lo enseña a sus hijos y fortalece su comprensión e identidad."
 },
 "pt": {
  "title": "A mulher e a língua árabe",
  "intro": "O árabe é a língua do Corão; aprendê-lo ajuda a entender a religião e expressar-se bem; a mulher o cuida e o ensina aos filhos.",
  "secs": [
   ("Língua do Corão", ["Deus revelou o Corão em árabe; entendê-lo ajuda a meditar Corão e Sunna, e aprendê-lo é do melhor para a religião."], ("Corão 12:2", "Revelamo-lo como Corão árabe para que compreendais.")),
   ("Importância", ["É meio de compreensão e expressão; a mulher o precisa para ler e interpretar o Corão e educar os filhos."]),
   ("Aprender", ["Aprende gramática e vocabulário gradualmente, lê o Corão meditando, escuta os sábios e corrige sua língua."]),
   ("Ensinar aos filhos", ["Ensina árabe desde pequenos e o torna amável com histórias e cânticos, corrigindo língua e compreensão."]),
   ("Expressão", ["Ajuda a expressar sua opinião com clareza e modos, escrever o útil e deixar palavras ferinas."]),
   ("Efeito", ["Cuidar do árabe fortalece a compreensão religiosa, melhora a educação, guarda identidade e abre portas do saber."]),
  ],
  "qa": [
   ("Por que a mulher cuida do árabe?", "Porque é língua do Corão e ajuda a entender a religião e expressar-se."),
   ("Como aprende árabe?", "Gradualmente em gramática e vocabulário, lendo o Corão e escutando sábios."),
   ("Como o ensina aos filhos?", "Desde pequenos com histórias e cânticos, tornando-o amável."),
  ],
  "summary": "O árabe é língua do Corão; a mulher o cuida para entender a religião e expressar-se, o ensina aos filhos e fortalece sua compreensão e identidade."
 }
},
{
 "n": 94,
 "ar": {
  "title": "المرأة والشبهات: البصيرة والثبات",
  "intro": "تتعرض المرأة لشبهات وأسئلة حول دينها، والإسلام يأمر بالعلم والتثبت، والمرأة المسلمة تواجه الشبهة بعلم وأدب، وتسأل أهل العلم، وتثبت على دينها.",
  "secs": [
   ("معنى الشبهة", ["الشبهة ما يلتبس على الناس من قول أو فكرة تشبه الحق، وعلاجها العلم والتثبت وسؤال أهل الذكر."]),
   ("أهمية العلم", ["العلم حصن من الشبهات، والمرأة المتعلمة تعرف دينها، وتميز الحق من الباطل، ولا تنخدع بكل ما تسمع."], ("الزمر 9", "هل يستوي الذين يعلمون والذين لا يعلمون.")),
   ("التثبت", ["لا تتسرع المرأة في تصديق الشبهة أو نشرها، بل تتثبت وتسأل، وترد الأمر إلى أهل العلم."]),
   ("الأدب في الحوار", ["تناقش المرأة الشبهة بالحكمة والأدب، ولا تتشنج ولا تجادل بغير علم، وتترك ما لا تعلم."]),
   ("الثبات", ["تثبت المرأة على دينها بالصلاة والذكر والدعاء، وتصحب الصالحات، وتبتعد عن مواطن الشبه والفتن."]),
   ("الأثر", ["البصيرة تحفظ المرأة من الانحراف، وتقوي إيمانها، وتجعلها قادرة على تعليم أبنائها ورد الشبهات."]),
  ],
  "qa": [
   ("ما معنى الشبهة؟", "ما يلتبس على الناس من قول أو فكرة تشبه الحق، وعلاجها العلم والتثبت."),
   ("كيف تواجه المرأة الشبهة؟", "بالعلم والتثبت وسؤال أهل الذكر، والأدب في الحوار."),
   ("كيف تثبت على دينها؟", "بالصلاة والذكر والدعاء، وصحبة الصالحات، والبعد عن مواطن الفتن."),
  ],
  "summary": "الشبهات تعرض للمرأة، وعلاجها العلم والتثبت وسؤال العلماء، مع الأدب في الحوار والثبات بالعبادة والصحبة الصالحة."
 },
 "es": {
  "title": "La mujer y las dudas: lucidez y firmeza",
  "intro": "La mujer enfrenta dudas y preguntas sobre su religión; el Islam ordena saber y verificar; responde con ciencia y modales, pregunta a los sabios y se mantiene firme.",
  "secs": [
   ("Qué es duda", ["Es lo que confunde de dichos o ideas que parecen verdad; su remedio es saber, verificar y preguntar a la gente del recuerdo."]),
   ("Saber", ["El saber es fortaleza ante dudas; la mujer instruida conoce su religión, distingue verdad y falsedad y no cree todo."], ("Corán 39:9", "¿Acaso son iguales los que saben y los que no saben?")),
   ("Verificar", ["No se apresura a creer o difundir la duda; verifica, pregunta y remite a los sabios."]),
   ("Modales", ["Discute la duda con sabiduría y modales, sin tensión ni disputa sin ciencia, y deja lo que no sabe."]),
   ("Firmeza", ["Se afirma con oración, recuerdo y súplica, buena compañía y alejamiento de focos de duda y tentación."]),
   ("Efecto", ["La lucidez la protege de desviación, fortalece su fe y la capacita para educar y responder dudas."]),
  ],
  "qa": [
   ("¿Qué es una duda?", "Lo que confunde de dichos o ideas que parecen verdad; se trata con saber y verificación."),
   ("¿Cómo enfrenta la duda?", "Con saber, verificación, preguntar a los sabios y buenos modales."),
   ("¿Cómo se mantiene firme?", "Con oración, recuerdo, súplica, buena compañía y lejos de tentaciones."),
  ],
  "summary": "Las dudas se enfrentan con saber, verificación y consulta a sabios, con modales en el diálogo y firmeza por adoración y buena compañía."
 },
 "pt": {
  "title": "A mulher e as dúvidas: lucidez e firmeza",
  "intro": "A mulher enfrenta dúvidas e perguntas sobre sua religião; o Islã ordena saber e verificar; responde com ciência e modos, pergunta aos sábios e se mantém firme.",
  "secs": [
   ("O que é dúvida", ["É o que confunde de ditos ou ideias que parecem verdade; seu remédio é saber, verificar e perguntar à gente da lembrança."]),
   ("Saber", ["O saber é fortaleza diante de dúvidas; a mulher instruída conhece sua religião, distingue verdade e falsidade e não crê tudo."], ("Corão 39:9", "Acaso são iguais os que sabem e os que não sabem?")),
   ("Verificar", ["Não se apressa a crer ou divulgar a dúvida; verifica, pergunta e remete aos sábios."]),
   ("Modos", ["Discute a dúvida com sabedoria e modos, sem tensão nem disputa sem ciência, e deixa o que não sabe."]),
   ("Firmeza", ["Se afirma com oração, lembrança e súplica, boa companhia e afastamento de focos de dúvida e tentação."]),
   ("Efeito", ["A lucidez a protege de desvio, fortalece sua fé e a capacita para educar e responder dúvidas."]),
  ],
  "qa": [
   ("O que é uma dúvida?", "O que confunde de ditos ou ideias que parecem verdade; trata-se com saber e verificação."),
   ("Como enfrenta a dúvida?", "Com saber, verificação, perguntar aos sábios e bons modos."),
   ("Como se mantém firme?", "Com oração, lembrança, súplica, boa companhia e longe de tentações."),
  ],
  "summary": "As dúvidas se enfrentam com saber, verificação e consulta aos sábios, com modos no diálogo e firmeza por adoração e boa companhia."
 }
},
{
 "n": 95,
 "ar": {
  "title": "المرأة والفتن المعاصرة: الوعي والحذر",
  "intro": "لكل زمان فتن، وفتن هذا الزمان كثيرة في الشبكة والإعلام والسوق، والمرأة المسلمة تتعامل معها بوعي وحذر، وتحفظ دينها وأسرتها.",
  "secs": [
   ("معنى الفتنة", ["الفتنة ما يضل الناس عن دينهم أو يفسد أخلاقهم، وتكون في المال والجاه والشهوات والشبهات."]),
   ("فتن الشبكة", ["الشبكة تحمل خيرًا وشرًّا، فتحذر المرأة من المحتوى الفاسد والمحادثات المشبوهة والإدمان، وتستعملها فيما ينفع."]),
   ("فتن السوق", ["الأسواق تعرض زينة وإسرافًا وتشبهًا، فتحفظ المرأة حدودها، وتترك التبرج والإسراف، وتشتري ما تحتاج."]),
   ("فتن الإعلام", ["الإعلام قد يروج للشهوات والقدوات الفاسدة، فتعرض المرأة ما تراه على كتاب الله وسنة نبيه، وتترك ما يفسد."]),
   ("الوقاية", ["الوقاية بالعلم والذكر والصحبة الصالحة، وغض البصر، وترك مواطن الفتن، والدعاء بالثبات."]),
   ("الأثر", ["الوعي يحفظ المرأة وأسرتها من الانحراف، ويقوي المجتمع، ويجعل المرأة حصنا لدينها وأبنائها."]),
  ],
  "qa": [
   ("ما معنى الفتنة؟", "ما يضل الناس عن دينهم أو يفسد أخلاقهم من مال وجاه وشهوات وشبهات."),
   ("كيف تتعامل المرأة مع فتن الشبكة؟", "بالحذر من المحتوى الفاسد والمحادثات المشبوهة والإدمان، واستعمالها فيما ينفع."),
   ("ما سبيل الوقاية من الفتن؟", "العلم والذكر والصحبة الصالحة وغض البصر وترك مواطن الفتن والدعاء."),
  ],
  "summary": "الفتن كثيرة في الشبكة والسوق والإعلام، والمرأة تتعامل معها بوعي وحذر، وتقي نفسها وأسرتها بالعلم والذكر والصحبة الصالحة."
 },
 "es": {
  "title": "La mujer y las pruebas contemporáneas: conciencia y cautela",
  "intro": "Cada tiempo tiene pruebas; las de hoy abundan en redes, medios y mercado; la mujer las enfrenta con conciencia y cautela y guarda su religión y familia.",
  "secs": [
   ("Qué es prueba", ["Es lo que desvía de la religión o corrompe la ética: dinero, posición, deseos y dudas."]),
   ("Redes", ["Traen bien y mal; se cuida del contenido corrupto, conversaciones sospechosas y adicción, y las usa en lo útil."]),
   ("Mercado", ["Ofrece adorno, derroche e imitación; guarda límites, deja exhibición y derroche, y compra lo necesario."]),
   ("Medios", ["Pueden promover deseos y modelos corruptos; presenta lo que ve al Libro y la Sunna y deja lo corrupto."]),
   ("Prevención", ["Con saber, recuerdo, buena compañía, bajar la mirada, dejar focos de prueba y súplica por firmeza."]),
   ("Efecto", ["La conciencia protege a la mujer y su familia de desviación, fortalece la sociedad y la hace fortaleza de su religión."]),
  ],
  "qa": [
   ("¿Qué es una prueba?", "Lo que desvía de la religión o corrompe la ética: dinero, posición, deseos y dudas."),
   ("¿Cómo trata las pruebas de redes?", "Con cautela del contenido corrupto, conversaciones sospechosas y adicción, usándolas en lo útil."),
   ("¿Cómo previene?", "Con saber, recuerdo, buena compañía, bajar la mirada, dejar focos y súplica."),
  ],
  "summary": "Las pruebas abundan en redes, mercado y medios; la mujer las enfrenta con conciencia y cautela y protege a su familia con saber y recuerdo."
 },
 "pt": {
  "title": "A mulher e as provações contemporâneas: consciência e cautela",
  "intro": "Cada tempo tem provações; as de hoje abundam em redes, mídia e mercado; a mulher as enfrenta com consciência e cautela e guarda sua religião e família.",
  "secs": [
   ("O que é provação", ["É o que desvia da religião ou corrompe a ética: dinheiro, posição, desejos e dúvidas."]),
   ("Redes", ["Trazem bem e mal; cuida-se do conteúdo corrupto, conversas suspeitas e vício, e as usa no útil."]),
   ("Mercado", ["Oferece adorno, desperdício e imitação; guarda limites, deixa exibição e desperdício, e compra o necessário."]),
   ("Mídia", ["Pode promover desejos e modelos corruptos; apresenta o que vê ao Livro e à Sunna e deixa o corrupto."]),
   ("Prevenção", ["Com saber, lembrança, boa companhia, baixar o olhar, deixar focos de provação e súplica por firmeza."]),
   ("Efeito", ["A consciência protege a mulher e sua família de desvio, fortalece a sociedade e a faz fortaleza de sua religião."]),
  ],
  "qa": [
   ("O que é uma provação?", "O que desvia da religião ou corrompe a ética: dinheiro, posição, desejos e dúvidas."),
   ("Como trata as provações das redes?", "Com cautela do conteúdo corrupto, conversas suspeitas e vício, usando-as no útil."),
   ("Como previne?", "Com saber, lembrança, boa companhia, baixar o olhar, deixar focos e súplica."),
  ],
  "summary": "As provações abundam em redes, mercado e mídia; a mulher as enfrenta com consciência e cautela e protege a família com saber e lembrança."
 }
},
{
 "n": 96,
 "ar": {
  "title": "المرأة والميراث: حقها وحفظه",
  "intro": "الميراث حق شرعي للمرأة، وقد أعطاها الإسلام نصيبها بعد أن كانت محرومة، والمرأة المسلمة تعرف حقها وتطالب به بلا ظلم ولا تنازل عن حق.",
  "secs": [
   ("حق الميراث", ["الميراث حق ثابت للمرأة بالكتاب والسنة، ولها نصيبها بحسب القرابة والحال، ولا يجوز حرمانها منه."], ("النساء 7", "للرجال نصيب مما ترك الوالدان والأقربون وللنساء نصيب.")),
   ("أنواع نصيبها", ["ترث المرأة كزوجة وأم وبنت وأخت، ولكل حال نصيبه المحدد، وقد يكون نصيبها أكثر من الرجل في بعض الحالات."]),
   ("حفظ الحق", ["تعرف المرأة حقها في الميراث، وتطلبه بالطرق الشرعية، ولا تتنازل عنه تحت ضغط أو عادات جاهلية."]),
   ("الوصية", ["توصي المرأة بما لا يزيد على الثلث من مالها، وتنفذ وصية الميت في حدود الشرع بعد سداد الدين."]),
   ("الظلم في الميراث", ["حرمان المرأة من ميراثها ظلم محرم، ومنعها بحجة العادات أو الإخوة كبيرة من الكبائر."]),
   ("الأثر", ["حفظ الميراث يحفظ حقوق الأسرة، ويمنع العداوة، ويعطي كل ذي حق حقه، ويقوي العدل في المجتمع."]),
  ],
  "qa": [
   ("هل للمرأة حق في الميراث؟", "نعم، حق ثابت بالكتاب والسنة، ولا يجوز حرمانها."),
   ("كيف تحفظ المرأة حقها؟", "بمعرفة نصيبها، وطلبه بالطرق الشرعية، وعدم التنازل تحت الضغط."),
   ("ما حكم حرمان المرأة من الميراث؟", "ظلم محرم، ومنعها بحجة العادات كبيرة من الكبائر."),
  ],
  "summary": "الميراث حق شرعي للمرأة، ولكل حال نصيبه، وتحفظه وتطلبه بلا ظلم، وحرمانها كبيرة، وحفظه يقوي العدل."
 },
 "es": {
  "title": "La mujer y la herencia: su derecho y su protección",
  "intro": "La herencia es derecho legal de la mujer; el Islam le dio su parte tras haber sido privada; la mujer conoce su derecho y lo reclama sin injusticia ni renuncia.",
  "secs": [
   ("Derecho", ["La herencia es derecho firme por Libro y Sunna; tiene su parte según parentesco y situación, y no se le priva."], ("Corán 4:7", "A los hombres parte de lo que dejan padres y parientes, y a las mujeres parte.")),
   ("Tipos", ["Hereda como esposa, madre, hija y hermana; cada caso tiene su parte, y a veces su parte supera al hombre."]),
   ("Proteger", ["Conoce su derecho, lo pide por vías legales y no renuncia bajo presión ni costumbres ignorantes."]),
   ("Testamento", ["Testa hasta un tercio de su dinero, y se ejecuta el testamento del difunto dentro de la ley tras pagar deudas."]),
   ("Injusticia", ["Privar a la mujer de su herencia es injusticia prohibida; impedirla por costumbre o hermanos es grave."]),
   ("Efecto", ["Proteger la herencia guarda derechos familiares, evita enemistad, da a cada uno su derecho y fortalece la justicia."]),
  ],
  "qa": [
   ("¿Tiene la mujer derecho a heredar?", "Sí, derecho firme por Libro y Sunna, y no se le priva."),
   ("¿Cómo protege su derecho?", "Conociendo su parte, pidiéndola legalmente y no renunciando bajo presión."),
   ("¿Cuál es la norma de privarla?", "Injusticia prohibida; impedirla por costumbre es grave."),
  ],
  "summary": "La herencia es derecho de la mujer; cada caso tiene su parte, lo protege y reclama sin injusticia, y privarla es grave."
 },
 "pt": {
  "title": "A mulher e a herança: seu direito e sua proteção",
  "intro": "A herança é direito legal da mulher; o Islã lhe deu sua parte após ter sido privada; a mulher conhece seu direito e o reclama sem injustiça nem renúncia.",
  "secs": [
   ("Direito", ["A herança é direito firme por Livro e Sunna; tem sua parte conforme parentesco e situação, e não se lhe priva."], ("Corão 4:7", "Aos homens parte do que deixam pais e parentes, e às mulheres parte.")),
   ("Tipos", ["Herda como esposa, mãe, filha e irmã; cada caso tem sua parte, e às vezes sua parte supera a do homem."]),
   ("Proteger", ["Conhece seu direito, o pede por vias legais e não renuncia sob pressão nem costumes ignorantes."]),
   ("Testamento", ["Testa até um terço de seu dinheiro, e se executa o testamento do falecido dentro da lei após pagar dívidas."]),
   ("Injustiça", ["Privar a mulher de sua herança é injustiça proibida; impedi-la por costume ou irmãos é grave."]),
   ("Efeito", ["Proteger a herança guarda direitos familiares, evita inimizade, dá a cada um seu direito e fortalece a justiça."]),
  ],
  "qa": [
   ("A mulher tem direito a herdar?", "Sim, direito firme por Livro e Sunna, e não se lhe priva."),
   ("Como protege seu direito?", "Conhecendo sua parte, pedindo legalmente e não renunciando sob pressão."),
   ("Qual é a norma de privá-la?", "Injustiça proibida; impedi-la por costume é grave."),
  ],
  "summary": "A herança é direito da mulher; cada caso tem sua parte, o protege e reclama sem injustiça, e privá-la é grave."
 }
},
{
 "n": 97,
 "ar": {
  "title": "المرأة والوصية والوقف",
  "intro": "الوصية والوقف من أبواب الخير التي تمتد بعد الموت، والمرأة المسلمة توصي بالمعروف، وتوقف ما ينفع، وتحرص على العدل وحق الورثة.",
  "secs": [
   ("الوصية", ["الوصية أمر ينفذ بعد الموت في حدود الثلث، وتكون في البر والخير، ولا تجوز وصية لوارث بغير إجازة الورثة."]),
   ("الوصية للمرأة", ["للمرأة أن توصي بمالها في الخير، كالصدقة وتعليم القرآن، وتكتب وصيتها بوضوح، وتشهد عليها العدول."], ("البقرة 180", "كتب عليكم إذا حضر أحدكم الموت إن ترك خيرًا الوصية.")),
   ("الوقف", ["الوقف حبس الأصل وتسبيل المنفعة، كوقف بيت أو أرض للمسجد أو الفقراء، وأجره يجري بعد الموت."]),
   ("العدل", ["تتحرى المرأة العدل في وصيتها ووقفها، فلا تفضل ولدًا على ولد، ولا تضر بالورثة، فالحقوق محفوظة."]),
   ("التوثيق", ["تكتب المرأة وصيتها وتوثقها وتشهد عليها، حتى لا تضيع الحقوق أو يقع النزاع بعد موتها."]),
   ("الأثر", ["الوصية والوقف يبقيان أثرًا صالحًا، ويجلبان الأجر، ويحفظان الحقوق، ويجعلان للمرأة صدقة جارية."]),
  ],
  "qa": [
   ("كم مقدار الوصية؟", "في حدود الثلث، ولا تجوز وصية لوارث بغير إجازة الورثة."),
   ("ما معنى الوقف؟", "حبس الأصل وتسبيل المنفعة، كوقف بيت للمسجد أو الفقراء، وأجره يجري بعد الموت."),
   ("كيف تحفظ المرأة حقوق الورثة؟", "بالعدل في الوصية والوقف، وعدم التفضيل أو الإضرار، وتوثيق الوصية."),
  ],
  "summary": "الوصية والوقف من أبواب الخير الباقي، والمرأة توصي في حدود الثلث، وتوقف ما ينفع، وتعدل وتوثق، فيبقى أثرها وأجرها."
 },
 "es": {
  "title": "La mujer, el testamento y la fundación benéfica",
  "intro": "Testamento y waqf son bienes que perduran tras la muerte; la mujer testa con bien, funda lo útil y cuida justicia y derechos de herederos.",
  "secs": [
   ("Testamento", ["Disposición que se ejecuta tras la muerte hasta un tercio; es en bien y piedad, y no se testa a un heredero sin permiso."]),
   ("De la mujer", ["Puede testar en el bien, como caridad y enseñanza de Corán; escribe claro y hace testigos justos."], ("Corán 2:180", "Se os prescribió, si deja bien, el testamento al morir.")),
   ("Waqf", ["Inmovilizar el origen y dar el beneficio, como casa o tierra para mezquita o pobres; su recompensa continúa."]),
   ("Justicia", ["Busca justicia en testamento y waqf, sin preferir un hijo ni dañar herederos; los derechos se guardan."]),
   ("Documentar", ["Escribe y registra su testamento con testigos, para que no se pierdan derechos ni haya disputa."]),
   ("Efecto", ["Testamento y waqf dejan obra buena, traen recompensa, guardan derechos y son caridad continua."]),
  ],
  "qa": [
   ("¿Cuánto es el testamento?", "Hasta un tercio, y no se testa a heredero sin permiso."),
   ("¿Qué es el waqf?", "Inmovilizar el origen y dar el beneficio, como casa para mezquita o pobres."),
   ("¿Cómo guarda derechos de herederos?", "Con justicia en testamento y waqf, sin preferir ni dañar, y documentando."),
  ],
  "summary": "Testamento y waqf son bienes que perduran; la mujer testa hasta un tercio, funda lo útil, es justa y documenta, y deja obra y recompensa."
 },
 "pt": {
  "title": "A mulher, o testamento e a fundação beneficente",
  "intro": "Testamento e waqf são bens que perduram após a morte; a mulher testa com bem, funda o útil e cuida justiça e direitos dos herdeiros.",
  "secs": [
   ("Testamento", ["Disposição que se executa após a morte até um terço; é em bem e piedade, e não se testa a herdeiro sem permissão."]),
   ("Da mulher", ["Pode testar no bem, como caridade e ensino de Corão; escreve claro e faz testemunhas justas."], ("Corão 2:180", "Prescreveu-se-vos, se deixa bem, o testamento ao morrer.")),
   ("Waqf", ["Imobilizar a origem e dar o benefício, como casa ou terra para mesquita ou pobres; sua recompensa continua."]),
   ("Justiça", ["Busca justiça no testamento e waqf, sem preferir um filho nem prejudicar herdeiros; os direitos se guardam."]),
   ("Documentar", ["Escreve e registra seu testamento com testemunhas, para que não se percam direitos nem haja disputa."]),
   ("Efeito", ["Testamento e waqf deixam obra boa, trazem recompensa, guardam direitos e são caridade contínua."]),
  ],
  "qa": [
   ("Quanto é o testamento?", "Até um terço, e não se testa a herdeiro sem permissão."),
   ("O que é o waqf?", "Imobilizar a origem e dar o benefício, como casa para mesquita ou pobres."),
   ("Como guarda direitos dos herdeiros?", "Com justiça no testamento e waqf, sem preferir nem prejudicar, e documentando."),
  ],
  "summary": "Testamento e waqf são bens que perduram; a mulher testa até um terço, funda o útil, é justa e documenta, e deixa obra e recompensa."
 }
},
{
 "n": 98,
 "ar": {
  "title": "المرأة والعقود: البيع والشراء",
  "intro": "البيع والشراء من حاجات الحياة، والإسلام يضع لهما ضوابط: الصدق والوضوح والرضا وترك الغش والربا، والمرأة المسلمة تلتزم بها في معاملاتها.",
  "secs": [
   ("مشروعية البيع", ["البيع والشراء مباحان بالكتاب والسنة، وهما سبب لتبادل المنافع، والأصل فيهما الصدق والرضا."], ("البقرة 275", "وأحل الله البيع وحرم الربا.")),
   ("الصدق والوضوح", ["تبين المرأة عيب السلعة إن باعت، وتصدق في وصفها، وتسأل عن العيب إن اشترت، فالغش حرام."]),
   ("الرضا", ["لا يصح البيع بالإكراه، والرضا شرط، والمساومة مشروعة ما لم تدخل في الغش أو الإضرار."]),
   ("الربا", ["تحذر المرأة من الربا في البيع والشراء والقروض، ومن بيع ما لا تملك، ومن الغرر الفاحش."]),
   ("التوثيق", ["توثق المرأة العقود المهمة، وتكتب الثمن والأجل، وتشهد، فالتوثيق يحفظ الحقوق ويمنع النزاع."]),
   ("الأثر", ["المعاملات الصادقة تجلب البركة والثقة، وتحفظ المال، وتجعل المرأة قدوة في الأمانة."]),
  ],
  "qa": [
   ("ما الأصل في البيع والشراء؟", "الإباحة، والأصل فيهما الصدق والرضا."),
   ("كيف تتجنب المرأة الغش؟", "ببيان العيب عند البيع، والصدق في الوصف، والسؤال عنه عند الشراء."),
   ("لماذا توثق العقود؟", "لحفظ الحقوق ومنع النزاع، بكتابة الثمن والأجل والإشهاد."),
  ],
  "summary": "البيع والشراء مباحان بضوابط الصدق والوضوح والرضا، والمرأة تترك الغش والربا وتوثق العقود، فتجلب البركة والثقة."
 },
 "es": {
  "title": "La mujer y los contratos: compra y venta",
  "intro": "Compra y venta son necesidad; el Islam pone normas: verdad, claridad, consentimiento, y evitar engaño y usura; la mujer las cumple en sus tratos.",
  "secs": [
   ("Licitud", ["Compra y venta son lícitas por Libro y Sunna, causa de intercambio de beneficios, y su base es verdad y consentimiento."], ("Corán 2:275", "Dios permitió la venta y prohibió la usura.")),
   ("Verdad", ["Declara el defecto si vende, dice la verdad en la descripción y pregunta el defecto si compra; el engaño es prohibido."]),
   ("Consentimiento", ["No vale la venta por coacción; el consentimiento es condición, y regatear es lícito sin engaño ni daño."]),
   ("Usura", ["Se cuida de usura en ventas, compras y préstamos, de vender lo que no posee y del riesgo excesivo."]),
   ("Documentar", ["Documenta contratos importantes, escribe precio y plazo y testifica; documentar guarda derechos y evita disputas."]),
   ("Efecto", ["Tratos sinceros traen bendición y confianza, guardan el dinero y hacen de la mujer modelo de honestidad."]),
  ],
  "qa": [
   ("¿Cuál es el origen de compra y venta?", "Licitud, con base de verdad y consentimiento."),
   ("¿Cómo evita el engaño?", "Declarando defecto al vender, siendo sincera y preguntando al comprar."),
   ("¿Por qué documentar contratos?", "Para guardar derechos y evitar disputas, escribiendo precio, plazo y testigos."),
  ],
  "summary": "Compra y venta son lícitas con verdad, claridad y consentimiento; la mujer evita engaño y usura y documenta, y gana bendición y confianza."
 },
 "pt": {
  "title": "A mulher e os contratos: compra e venda",
  "intro": "Compra e venda são necessidade; o Islã põe normas: verdade, clareza, consentimento, e evitar engano e usura; a mulher as cumpre em seus tratos.",
  "secs": [
   ("Licitude", ["Compra e venda são lícitas por Livro e Sunna, causa de troca de benefícios, e sua base é verdade e consentimento."], ("Corão 2:275", "Deus permitiu a venda e proibiu a usura.")),
   ("Verdade", ["Declara o defeito se vende, diz a verdade na descrição e pergunta o defeito se compra; o engano é proibido."]),
   ("Consentimento", ["Não vale a venda por coação; o consentimento é condição, e pechinchar é lícito sem engano nem dano."]),
   ("Usura", ["Cuida-se da usura em vendas, compras e empréstimos, de vender o que não possui e do risco excessivo."]),
   ("Documentar", ["Documenta contratos importantes, escreve preço e prazo e testemunha; documentar guarda direitos e evita disputas."]),
   ("Efeito", ["Tratos sinceros trazem bênção e confiança, guardam o dinheiro e fazem da mulher modelo de honestidade."]),
  ],
  "qa": [
   ("Qual é a origem de compra e venda?", "Licitude, com base de verdade e consentimento."),
   ("Como evita o engano?", "Declarando defeito ao vender, sendo sincera e perguntando ao comprar."),
   ("Por que documentar contratos?", "Para guardar direitos e evitar disputas, escrevendo preço, prazo e testemunhas."),
  ],
  "summary": "Compra e venda são lícitas com verdade, clareza e consentimento; a mulher evita engano e usura e documenta, e ganha bênção e confiança."
 }
},
{
 "n": 99,
 "ar": {
  "title": "المرأة وحقوقها في الشريعة",
  "intro": "أعطى الإسلام المرأة حقوقًا كاملة في التعليم والعمل والمال والميراث والزواج، وكرمها أمًّا وبنتًا وزوجةً، وحفظ لها كرامتها وإنسانيتها.",
  "secs": [
   ("التكريم", ["كرم الإسلام المرأة إنسانًا، وأعطاها حق الحياة والتعليم والرأي، بعد أن كانت في بعض الأمم مهانة أو محرومة."], ("الإسراء 70", "ولقد كرمنا بني آدم.")),
   ("الحقوق المالية", ["للمرأة حق في التملك والبيع والشراء والميراث والوصية، وذمتها المالية مستقلة، ولا يجوز الاعتداء على مالها."]),
   ("الحقوق الأسرية", ["لها حق المهر والنفقة وحسن العشرة، وحق الحضانة، وحق طلب الطلاق عند الضرر، مع حفظ الحقوق للطرفين."]),
   ("حق التعليم والعمل", ["لها حق التعليم والعمل المباح بضوابط، وحق المشاركة في الخير، فلا تُمنع من العلم بغير حق."]),
   ("الكرامة", ["يحرم إهانة المرأة أو ضربها أو ظلمها، وكرامتها محفوظة، وتعالج الخلافات بالحوار والعدل."]),
   ("الأثر", ["معرفة المرأة بحقوقها تحفظها من الظلم، وتقوي شخصيتها، وتجعلها تطالب بحقها بالطرق الشرعية."]),
  ],
  "qa": [
   ("ما أهم حقوق المرأة في الإسلام؟", "الحياة والتعليم والعمل والمال والميراث والزواج والكرامة."),
   ("هل ذمة المرأة المالية مستقلة؟", "نعم، لها حق التملك والتصرف، ولا يجوز الاعتداء على مالها."),
   ("كيف تحفظ المرأة حقوقها؟", "بمعرفتها، والمطالبة بها بالطرق الشرعية، وعدم التنازل تحت الظلم."),
  ],
  "summary": "أعطى الإسلام المرأة حقوقًا كاملة في التعليم والعمل والمال والأسرة، وحفظ كرامتها، ومعرفتها بحقوقها تحفظها من الظلم."
 },
 "es": {
  "title": "La mujer y sus derechos en la ley islámica",
  "intro": "El Islam dio a la mujer derechos completos en educación, trabajo, dinero, herencia y matrimonio, la honró como madre, hija y esposa, y guardó su dignidad.",
  "secs": [
   ("Honra", ["Honró a la mujer como ser humano y le dio derecho a vida, educación y opinión, tras haber sido humillada o privada en algunos pueblos."], ("Corán 17:70", "Honramos a los hijos de Adán.")),
   ("Derechos económicos", ["Derecho a poseer, vender, comprar, heredar y testar; su patrimonio es independiente y no se agrede."]),
   ("Familia", ["Derecho a dote, sustento y buen trato, custodia, y a pedir divorcio ante daño, guardando derechos de ambos."]),
   ("Educación y trabajo", ["Derecho a educación y trabajo lícito con normas, y a participar en el bien; no se le impide saber sin derecho."]),
   ("Dignidad", ["Se prohíbe humillarla, golpearla o injusticiarla; su dignidad es guardada, y conflictos se resuelven con diálogo y justicia."]),
   ("Efecto", ["Conocer sus derechos la protege de injusticia, fortalece su personalidad y la hace reclamar por vías legales."]),
  ],
  "qa": [
   ("¿Cuáles son sus derechos principales?", "Vida, educación, trabajo, dinero, herencia, matrimonio y dignidad."),
   ("¿Es independiente su patrimonio?", "Sí, puede poseer y disponer, y no se agrede su dinero."),
   ("¿Cómo protege sus derechos?", "Conociéndolos, reclamándolos legalmente y no cediendo bajo injusticia."),
  ],
  "summary": "El Islam dio a la mujer derechos completos en educación, trabajo, dinero y familia, guardó su dignidad, y conocerlos la protege de injusticia."
 },
 "pt": {
  "title": "A mulher e seus direitos na lei islâmica",
  "intro": "O Islã deu à mulher direitos completos em educação, trabalho, dinheiro, herança e casamento, honrou-a como mãe, filha e esposa, e guardou sua dignidade.",
  "secs": [
   ("Honra", ["Honrou a mulher como ser humano e lhe deu direito a vida, educação e opinião, após ter sido humilhada ou privada em alguns povos."], ("Corão 17:70", "Honramos os filhos de Adão.")),
   ("Direitos econômicos", ["Direito a possuir, vender, comprar, herdar e testar; seu patrimônio é independente e não se agride."]),
   ("Família", ["Direito a dote, sustento e bom trato, guarda, e a pedir divórcio diante de dano, guardando direitos de ambos."]),
   ("Educação e trabalho", ["Direito a educação e trabalho lícito com normas, e a participar no bem; não se lhe impede saber sem direito."]),
   ("Dignidade", ["Proíbe-se humilhá-la, batê-la ou injustiçá-la; sua dignidade é guardada, e conflitos se resolvem com diálogo e justiça."]),
   ("Efeito", ["Conhecer seus direitos a protege de injustiça, fortalece sua personalidade e a faz reclamar por vias legais."]),
  ],
  "qa": [
   ("Quais são seus direitos principais?", "Vida, educação, trabalho, dinheiro, herança, casamento e dignidade."),
   ("Seu patrimônio é independente?", "Sim, pode possuir e dispor, e não se agride seu dinheiro."),
   ("Como protege seus direitos?", "Conhecendo-os, reclamando legalmente e não cedendo sob injustiça."),
  ],
  "summary": "O Islã deu à mulher direitos completos em educação, trabalho, dinheiro e família, guardou sua dignidade, e conhecê-los a protege de injustiça."
 }
},
{
 "n": 100,
 "ar": {
  "title": "مراجعة المحطة الثامنة",
  "intro": "بعد مائة درس نراجع العلم والثقافة واللغة والشبهات والفتن والميراث والوصية والعقود والحقوق، ونضع خطة لمواصلة الطريق.",
  "secs": [
   ("العلم والثقافة", ["طلب العلم فريضة، والقراءة غذاء العقل، واللغة العربية مفتاح فهم الدين، وكلها تبني المرأة الواعية."]),
   ("الشبهات والفتن", ["تواجه المرأة الشبهات بالعلم والتثبت وسؤال العلماء، والفتن بالوعي والحذر والصحبة الصالحة."]),
   ("المال والحقوق", ["الميراث حق شرعي، والوصية والوقف من الخير الباقي، والعقود تحتاج صدقًا وتوثيقًا، وحقوق المرأة محفوظة."]),
   ("التطبيق", ["العلم بلا عمل حجة، والمرأة تعمل بما تعلم في بيتها وعملها ومعاملاتها، وتترك الجدال بغير علم."]),
   ("الاستمرار", ["الطريق طويل، فتواصل المرأة التعلم ولو قليلًا، وتستعين بالله، وتصحب الصالحات، وتراجع نفسها."]),
   ("خطة", ["تضع المرأة خطة سنوية للتعلم والقراءة، وقائمة بحقوقها، ومراجعة دورية لمعاملاتها وأخلاقها."]),
  ],
  "qa": [
   ("ما أهم ما يجمع المحطة الثامنة؟", "العلم والثقافة واللغة والشبهات والفتن والمال والحقوق."),
   ("كيف تواجه المرأة الشبهات والفتن؟", "بالعلم والتثبت وسؤال العلماء، والوعي والحذر والصحبة الصالحة."),
   ("كيف تستمر المرأة في الطريق؟", "بالتعلم المستمر والعمل والمراجعة والاستعانة بالله."),
  ],
  "summary": "المحطة الثامنة تجمع العلم والثقافة واللغة والشبهات والفتن والمال والحقوق، وتحتاج عملًا واستمرارًا ومراجعة."
 },
 "es": {
  "title": "Repaso de la octava etapa",
  "intro": "Tras cien lecciones repasamos saber, cultura, lengua, dudas, pruebas, herencia, testamento, contratos y derechos, y trazamos plan para continuar.",
  "secs": [
   ("Saber y cultura", ["Buscar saber es deber, la lectura alimenta la mente y el árabe abre la comprensión religiosa; todo forma a la mujer consciente."]),
   ("Dudas y pruebas", ["Enfrenta dudas con saber, verificación y consulta, y pruebas con conciencia, cautela y buena compañía."]),
   ("Dinero y derechos", ["La herencia es derecho, testamento y waqf son bien duradero, los contratos exigen verdad y documento, y sus derechos se guardan."]),
   ("Aplicación", ["Saber sin obrar es argumento; obra según aprende en casa, trabajo y tratos, y deja disputar sin ciencia."]),
   ("Continuidad", ["El camino es largo; continúa aprendiendo aunque sea poco, se apoya en Dios, acompaña a las rectas y se revisa."]),
   ("Plan", ["Traza plan anual de saber y lectura, lista de derechos y revisión periódica de tratos y ética."]),
  ],
  "qa": [
   ("¿Qué reúne la octava etapa?", "Saber, cultura, lengua, dudas, pruebas, dinero y derechos."),
   ("¿Cómo enfrenta dudas y pruebas?", "Con saber, verificación y consulta, y con conciencia, cautela y buena compañía."),
   ("¿Cómo continúa el camino?", "Con aprendizaje continuo, obra, revisión y apoyo en Dios."),
  ],
  "summary": "La octava etapa reúne saber, cultura, lengua, dudas, pruebas, dinero y derechos, y requiere obra, continuidad y revisión."
 },
 "pt": {
  "title": "Revisão da oitava etapa",
  "intro": "Após cem lições revisamos saber, cultura, língua, dúvidas, provações, herança, testamento, contratos e direitos, e traçamos plano para continuar.",
  "secs": [
   ("Saber e cultura", ["Buscar saber é dever, a leitura alimenta a mente e o árabe abre a compreensão religiosa; tudo forma a mulher consciente."]),
   ("Dúvidas e provações", ["Enfrenta dúvidas com saber, verificação e consulta, e provações com consciência, cautela e boa companhia."]),
   ("Dinheiro e direitos", ["A herança é direito, testamento e waqf são bem duradouro, os contratos exigem verdade e documento, e seus direitos se guardam."]),
   ("Aplicação", ["Saber sem obrar é argumento; obra conforme aprende em casa, trabalho e tratos, e deixa disputar sem ciência."]),
   ("Continuidade", ["O caminho é longo; continua aprendendo ainda que pouco, se apoia em Deus, acompanha as retas e se revisa."]),
   ("Plano", ["Traça plano anual de saber e leitura, lista de direitos e revisão periódica de tratos e ética."]),
  ],
  "qa": [
   ("O que reúne a oitava etapa?", "Saber, cultura, língua, dúvidas, provações, dinheiro e direitos."),
   ("Como enfrenta dúvidas e provações?", "Com saber, verificação e consulta, e com consciência, cautela e boa companhia."),
   ("Como continua o caminho?", "Com aprendizagem contínua, obra, revisão e apoio em Deus."),
  ],
  "summary": "A oitava etapa reúne saber, cultura, língua, dúvidas, provações, dinheiro e direitos, e requer obra, continuidade e revisão."
 }
},
]
