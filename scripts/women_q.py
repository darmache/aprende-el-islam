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
 "n": 131,
 "ar": {
  "title": "المرأة والغضب: ضبط النفس",
  "intro": "الغضب شعور طبيعي، لكن تركه يقود إلى الندم، والمرأة المسلمة تضبط غضبها بالصبر والعفو والذكر، وتحفظ لسانها عند الغيظ.",
  "secs": [
   ("حقيقة الغضب", ["الغضب حرارة تثير النفس، وقد يحمل على قول أو فعل يندم عليه الإنسان، والواجب ضبطه لا اتباعه."]),
   ("النهي عن الغضب", ["أوصى النبي ﷺ رجلا فقال: لا تغضب، وكررها، فدل على أهمية ضبط النفس عند الغيظ."], ("البخاري", "قال: لا تغضب، فردد مرارًا.")),
   ("وسائل الضبط", ["من وسائل ضبط الغضب: الاستعاذة بالله من الشيطان، والوضوء، والسكوت، وتغيير المكان، والجلوس أو الاضطجاع."]),
   ("العفو", ["الكظم والعفو من صفات المتقين، والمرأة التي تكظم غيظها وتصفح تنال محبة الله وأجره."], ("آل عمران 134", "والكاظمين الغيظ والعافين عن الناس.")),
   ("الأثر على الأسرة", ["الغضب غير المضبوط يجرح الأبناء والزوج، ويهدم الثقة، أما الهدوء فيبني بيتًا آمنًا مستقرًا."]),
   ("المراجعة", ["بعد الغضب تراجع المرأة نفسها، وتعتذر إن أخطأت، وتتعلم كيف تتصرف في المرة القادمة بحكمة."]),
  ],
  "qa": [
   ("ما وصية النبي ﷺ في الغضب؟", "قال: لا تغضب، وكررها، فدل على أهمية ضبط النفس."),
   ("ما وسائل ضبط الغضب؟", "الاستعاذة، والوضوء، والسكوت، وتغيير المكان، والجلوس أو الاضطجاع."),
   ("ما أثر كظم الغيظ؟", "ينال صاحبه محبة الله والأجر، ويحفظ الأسرة من الجرح."),
  ],
  "summary": "الغضب شعور يحتاج ضبطًا، والمرأة تضبطه بالاستعاذة والوضوء والسكوت والعفو، فتحفظ لسانها وبيتها وتنال الأجر."
 },
 "es": {
  "title": "La mujer y la ira: control del alma",
  "intro": "La ira es un sentimiento natural, pero dejarla lleva al arrepentimiento; la mujer controla su ira con paciencia, perdón y recuerdo, y guarda su lengua.",
  "secs": [
   ("Realidad", ["La ira es un calor que agita el alma y puede llevar a palabras o actos de los que uno se arrepiente; hay que controlarla."]),
   ("Consejo", ["El Profeta aconsejó a un hombre: no te enfades, y lo repitió, mostrando la importancia de controlar el alma."], ("Bujari", "Dijo: no te enfades, y lo repitió varias veces.")),
   ("Medios", ["Buscar refugio en Dios, hacer ablución, callar, cambiar de lugar y sentarse o acostarse."]),
   ("Perdón", ["Reprimir la ira y perdonar son cualidades de los piadosos; la mujer que reprime y perdona gana el amor de Dios."], ("Corán 3:134", "Los que reprimen la ira y perdonan a la gente.")),
   ("Efecto en la familia", ["La ira sin control hiere a hijos y esposo y rompe la confianza; la calma construye un hogar seguro."]),
   ("Revisión", ["Tras la ira se revisa, se disculpa si se equivocó y aprende a actuar con sabiduría la próxima vez."]),
  ],
  "qa": [
   ("¿Qué aconsejó el Profeta sobre la ira?", "Dijo: no te enfades, y lo repitió, mostrando la importancia del control."),
   ("¿Qué medios ayudan?", "Refugio en Dios, ablución, silencio, cambiar de lugar y sentarse o acostarse."),
   ("¿Qué efecto tiene reprimir la ira?", "Gana el amor y recompensa de Dios y protege a la familia."),
  ],
  "summary": "La ira necesita control; la mujer la controla con refugio, ablución, silencio y perdón, guarda su lengua y su hogar y gana recompensa."
 },
 "pt": {
  "title": "A mulher e a ira: controle da alma",
  "intro": "A ira é um sentimento natural, mas deixá-la leva ao arrependimento; a mulher controla sua ira com paciência, perdão e lembrança, e guarda sua língua.",
  "secs": [
   ("Realidade", ["A ira é um calor que agita a alma e pode levar a palavras ou atos dos quais se arrepende; é preciso controlá-la."]),
   ("Conselho", ["O Profeta aconselhou um homem: não te enfureças, e repetiu, mostrando a importância de controlar a alma."], ("Bujari", "Disse: não te enfureças, e repetiu várias vezes.")),
   ("Meios", ["Buscar refúgio em Deus, fazer ablução, calar, mudar de lugar e sentar ou deitar."]),
   ("Perdão", ["Reprimir a ira e perdoar são qualidades dos piedosos; a mulher que reprime e perdoa ganha o amor de Deus."], ("Corão 3:134", "Os que reprimem a ira e perdoam as pessoas.")),
   ("Efeito na família", ["A ira sem controle fere filhos e esposo e rompe a confiança; a calma constrói um lar seguro."]),
   ("Revisão", ["Após a ira se revisa, desculpa-se se errou e aprende a agir com sabedoria na próxima vez."]),
  ],
  "qa": [
   ("O que o Profeta aconselhou sobre a ira?", "Disse: não te enfureças, e repetiu, mostrando a importância do controle."),
   ("Que meios ajudam?", "Refúgio em Deus, ablução, silêncio, mudar de lugar e sentar ou deitar."),
   ("Que efeito tem reprimir a ira?", "Ganha o amor e recompensa de Deus e protege a família."),
  ],
  "summary": "A ira precisa de controle; a mulher a controla com refúgio, ablução, silêncio e perdão, guarda sua língua e seu lar e ganha recompensa."
 }
},
{
 "n": 132,
 "ar": {
  "title": "المرأة والغيرة المحمودة والمذمومة",
  "intro": "الغيرة شعور فطري، منها ما هو محمود يحفظ الحقوق، ومنها ما هو مذموم يهدم العلاقات، والمرأة المسلمة تميز بينهما بالحكمة والعدل.",
  "secs": [
   ("الغيرة المحمودة", ["الغيرة المحمودة هي حفظ الحقوق والستر، كغيرة المرأة على زوجها من الحرام، وغيرة الأم على أبناءها من الفساد."]),
   ("الغيرة المذمومة", ["الغيرة المذمومة هي الظن السيئ بلا دليل، والتجسس، والاتهام، والغيرة من نعمة غيرها، فهي تفسد القلب والعلاقات."]),
   ("الفرق", ["الغيرة المحمودة تقوم على دليل وحق، والمذمومة تقوم على وهم وحسد، فالأولى تحفظ والثانية تهدم."]),
   ("علاج الغيرة المذمومة", ["تعالج بالتقوى، وحسن الظن، وترك التجسس، والدعاء بالبركة للآخرين، وشكر النعم."]),
   ("العدل", ["تعدل المرأة في تعاملها مع أبنائها، ولا تفضل أحدًا بغيرة أو حب زائد، فالعدل يقطع أسباب الغيرة المذمومة."]),
   ("الأثر", ["الغيرة المحمودة تحفظ الأسرة، والمذمومة تزرع الشك والحقد، والمرأة الحكيمة تختار ما يصلح."]),
  ],
  "qa": [
   ("ما الغيرة المحمودة؟", "حفظ الحقوق والستر، كالغيرة على الأسرة من الحرام والفساد."),
   ("ما الغيرة المذمومة؟", "الظن السيئ بلا دليل، والتجسس، والاتهام، والغيرة من نعمة غيرها."),
   ("كيف تعالج الغيرة المذمومة؟", "بالتقوى وحسن الظن وترك التجسس والدعاء بالبركة وشكر النعم."),
  ],
  "summary": "الغيرة منها محمود يحفظ الحقوق ومنها مذموم يهدم، والمرأة تميز بينهما بالحكمة، وتعالج المذموم بالتقوى وحسن الظن."
 },
 "es": {
  "title": "La mujer y los celos loables y censurables",
  "intro": "Los celos son un sentimiento natural; algunos son loables y protegen derechos, otros censurables y destruyen relaciones; la mujer los distingue con sabiduría y justicia.",
  "secs": [
   ("Loables", ["Proteger derechos y recato, como celar a su esposo de lo ilícito o a sus hijos de la corrupción."]),
   ("Censurables", ["Mala sospecha sin prueba, espionaje, acusación y envidia del favor de otros; corrompen corazón y relaciones."]),
   ("Diferencia", ["Los loables se basan en prueba y derecho; los censurables en ilusión y envidia; los primeros protegen, los segundos destruyen."]),
   ("Tratamiento", ["Con piedad, buen pensar, dejar el espionaje, pedir bendición para otros y agradecer favores."]),
   ("Justicia", ["Es justa con sus hijos, sin preferir a uno por celo o amor excesivo; la justicia corta causas de celos censurables."]),
   ("Efecto", ["Los loables protegen la familia; los censurables siembran duda y rencor; la sabia elige lo que reforma."]),
  ],
  "qa": [
   ("¿Qué son celos loables?", "Proteger derechos y recato, como celar a la familia de lo ilícito y corrupción."),
   ("¿Qué son celos censurables?", "Mala sospecha sin prueba, espionaje, acusación y envidia del favor ajeno."),
   ("¿Cómo se tratan los censurables?", "Con piedad, buen pensar, dejar espionaje, pedir bendición y agradecer."),
  ],
  "summary": "Hay celos loables que protegen y censurables que destruyen; la mujer los distingue con sabiduría y trata los censurables con piedad y buen pensar."
 },
 "pt": {
  "title": "A mulher e o ciúme louvável e censurável",
  "intro": "O ciúme é um sentimento natural; alguns são louváveis e protegem direitos, outros censuráveis e destroem relações; a mulher os distingue com sabedoria e justiça.",
  "secs": [
   ("Louváveis", ["Proteger direitos e recato, como zelar o esposo do ilícito ou os filhos da corrupção."]),
   ("Censuráveis", ["Má suspeita sem prova, espionagem, acusação e inveja do favor alheio; corrompem coração e relações."]),
   ("Diferença", ["Os louváveis se baseiam em prova e direito; os censuráveis em ilusão e inveja; os primeiros protegem, os segundos destroem."]),
   ("Tratamento", ["Com piedade, bom pensar, deixar espionagem, pedir bênção para outros e agradecer favores."]),
   ("Justiça", ["É justa com os filhos, sem preferir um por ciúme ou amor excessivo; a justiça corta causas de ciúmes censuráveis."]),
   ("Efeito", ["Os louváveis protegem a família; os censuráveis semeiam dúvida e rancor; a sábia escolhe o que reforma."]),
  ],
  "qa": [
   ("O que são ciúmes louváveis?", "Proteger direitos e recato, como zelar a família do ilícito e corrupção."),
   ("O que são ciúmes censuráveis?", "Má suspeita sem prova, espionagem, acusação e inveja do favor alheio."),
   ("Como se tratam os censuráveis?", "Com piedade, bom pensar, deixar espionagem, pedir bênção e agradecer."),
  ],
  "summary": "Há ciúmes louváveis que protegem e censuráveis que destroem; a mulher os distingue com sabedoria e trata os censuráveis com piedade e bom pensar."
 }
},
{
 "n": 133,
 "ar": {
  "title": "المرأة والكسل: علاج وهمة",
  "intro": "الكسل عدو الإنجاز والعبادة، والمرأة المسلمة تقاومه بالنية الصالحة وتنظيم الوقت والبدء بالقليل، وتستعين بالله من العجز والكسل.",
  "secs": [
   ("ذم الكسل", ["الكسل يمنع من الخير، ويضيع الوقت، ويورث الندم، وقد كان النبي ﷺ يستعيذ من العجز والكسل."], ("البخاري", "اللهم إني أعوذ بك من العجز والكسل.")),
   ("أسباب الكسل", ["من أسبابه: السهر، وكثرة الأكل، وضعف النية، وضياع الهدف، وصحبة البطالين، وكثرة الملهيات."]),
   ("العلاج", ["يعالج الكسل بالنية، والنوم المبكر، وتقسيم العمل، والبدء بخطوة صغيرة، ومصاحبة الناشطات."]),
   ("الهمة", ["الهمة العالية تدفع المرأة إلى الإنجاز، وتطلب الخير، ولا تكتفي بالقليل من العبادة والعلم."]),
   ("الاستمرار", ["الاستمرار أهم من الاندفاع المؤقت، فتعمل المرأة قليلًا دائمًا، ولا تترك العمل إذا تعبت."]),
   ("الأثر", ["مقاومة الكسل تجلب البركة في الوقت، وتحقق الأهداف، وتطمئن النفس، وترفع المكانة."]),
  ],
  "qa": [
   ("لماذا ذم الكسل؟", "لأنه يمنع الخير ويضيع الوقت ويورث الندم، وكان النبي ﷺ يستعيذ منه."),
   ("ما أسباب الكسل؟", "السهر وكثرة الأكل وضعف النية وضياع الهدف وصحبة البطالين والملهيات."),
   ("كيف تعالج المرأة الكسل؟", "بالنية والنوم المبكر وتقسيم العمل والبدء بخطوة صغيرة والاستمرار."),
  ],
  "summary": "الكسل يمنع الخير، والمرأة تعالجه بالنية وتنظيم الوقت والبدء بالقليل والاستمرار، وتستعين بالله من العجز والكسل."
 },
 "es": {
  "title": "La mujer y la pereza: remedio y ánimo",
  "intro": "La pereza es enemiga del logro y la adoración; la mujer la combate con buena intención, organización del tiempo y empezar poco, pidiendo refugio de la incapacidad.",
  "secs": [
   ("Censura", ["La pereza impide el bien, pierde tiempo y trae arrepentimiento; el Profeta buscaba refugio de incapacidad y pereza."], ("Bujari", "Oh Dios, me refugio en Ti de la incapacidad y la pereza.")),
   ("Causas", ["Desvelarse, comer mucho, intención débil, falta de meta, mala compañía y muchas distracciones."]),
   ("Remedio", ["Con intención, dormir temprano, dividir el trabajo, empezar con paso pequeño y acompañar activas."]),
   ("Ánimo", ["El ánimo alto impulsa al logro y a buscar el bien, sin conformarse con poco en adoración y saber."]),
   ("Constancia", ["La constancia es más importante que el impulso temporal; obra poco pero siempre y no deja el trabajo si se cansa."]),
   ("Efecto", ["Combatir la pereza trae bendición al tiempo, logra metas, tranquiliza el alma y eleva posición."]),
  ],
  "qa": [
   ("¿Por qué se censura la pereza?", "Impide el bien, pierde tiempo y trae arrepentimiento; el Profeta se refugiaba de ella."),
   ("¿Cuáles son sus causas?", "Desvelo, comer mucho, intención débil, falta de meta, mala compañía y distracciones."),
   ("¿Cómo la trata la mujer?", "Con intención, dormir temprano, dividir trabajo, empezar pequeño y constancia."),
  ],
  "summary": "La pereza impide el bien; la mujer la trata con intención, organización, empezar poco y constancia, y busca refugio en Dios."
 },
 "pt": {
  "title": "A mulher e a preguiça: remédio e ânimo",
  "intro": "A preguiça é inimiga do logro e da adoração; a mulher a combate com boa intenção, organização do tempo e começar pouco, pedindo refúgio da incapacidade.",
  "secs": [
   ("Censura", ["A preguiça impede o bem, perde tempo e traz arrependimento; o Profeta buscava refúgio de incapacidade e preguiça."], ("Bujari", "Ó Deus, refugio-me em Ti da incapacidade e da preguiça.")),
   ("Causas", ["Dormir tarde, comer muito, intenção fraca, falta de meta, má companhia e muitas distrações."]),
   ("Remédio", ["Com intenção, dormir cedo, dividir o trabalho, começar com passo pequeno e acompanhar ativas."]),
   ("Ânimo", ["O ânimo alto impulsiona ao logro e a buscar o bem, sem se conformar com pouco em adoração e saber."]),
   ("Constância", ["A constância é mais importante que o impulso temporário; obra pouco mas sempre e não deixa o trabalho se cansa."]),
   ("Efeito", ["Combater a preguiça traz bênção ao tempo, alcança metas, tranquiliza a alma e eleva posição."]),
  ],
  "qa": [
   ("Por que se censura a preguiça?", "Impede o bem, perde tempo e traz arrependimento; o Profeta se refugiava dela."),
   ("Quais são suas causas?", "Dormir tarde, comer muito, intenção fraca, falta de meta, má companhia e distrações."),
   ("Como a mulher a trata?", "Com intenção, dormir cedo, dividir trabalho, começar pequeno e constância."),
  ],
  "summary": "A preguiça impede o bem; a mulher a trata com intenção, organização, começar pouco e constância, e busca refúgio em Deus."
 }
},
{
 "n": 134,
 "ar": {
  "title": "المرأة والخوف من المستقبل",
  "intro": "الخوف من المستقبل قد يثقل القلب، والمرأة المسلمة تواجهه بالتوكل على الله والأخذ بالأسباب والدعاء، وتطمئن بأن رزقها وأجلها بيد الله.",
  "secs": [
   ("طبيعة الخوف", ["الخوف من الغد شعور إنساني، لكنه إذا زاد صار قلقًا يمنع من العمل والراحة، فيحتاج إلى علاج إيماني."]),
   ("التوكل", ["التوكل على الله يطمئن القلب، فالمرأة تأخذ بالأسباب وتترك النتائج لله، وتثق بحكمته."], ("الطلاق 3", "ومن يتوكل على الله فهو حسبه.")),
   ("الأسباب", ["تخطط المرأة لمستقبلها بالدراسة والعمل والادخار والدعاء، ولا تترك التخطيط بحجة التوكل."]),
   ("الدعاء", ["من أعظم ما يدفع الخوف الدعاء والذكر، فذكر الله يطمئن القلوب ويزيل الهم."], ("الرعد 28", "ألا بذكر الله تطمئن القلوب.")),
   ("الرضا", ["ترضى المرأة بما قسم الله، وتعلم أن ما أصابها لم يكن ليخطئها، وما أخطأها لم يكن ليصيبها."]),
   ("الأثر", ["الثقة بالله تزيل القلق، وتمنح المرأة قوة وعملًا، وتجعلها تعيش حاضرها بلا خوف زائد."]),
  ],
  "qa": [
   ("كيف تواجه المرأة الخوف من المستقبل؟", "بالتوكل على الله والأخذ بالأسباب والدعاء والذكر."),
   ("هل التخطيط ينافي التوكل؟", "لا، بل التوكل أخذ بالأسباب مع اعتماد القلب على الله."),
   ("ما أثر ذكر الله على القلق؟", "يطمئن القلب ويزيل الهم والخوف."),
  ],
  "summary": "الخوف من المستقبل يحتاج علاجًا إيمانيًا، والمرأة تواجهه بالتوكل والأسباب والدعاء والذكر والرضا، فتطمئن وتعمل."
 },
 "es": {
  "title": "La mujer y el miedo al futuro",
  "intro": "El miedo al futuro puede pesar en el corazón; la mujer lo enfrenta con confianza en Dios, tomando medios y suplicando, tranquila porque su sustento y plazo están en Sus manos.",
  "secs": [
   ("Naturaleza", ["El miedo al mañana es humano, pero si aumenta se vuelve ansiedad que impide trabajar y descansar, y necesita remedio de fe."]),
   ("Confianza", ["Confiar en Dios tranquiliza el corazón; toma medios y deja resultados a Dios, confiando en Su sabiduría."], ("Corán 65:3", "Quien confía en Dios, Él le basta.")),
   ("Medios", ["Planifica su futuro con estudio, trabajo, ahorro y súplica, sin dejar la planificación por la confianza."]),
   ("Súplica", ["Lo que más aleja el miedo es la súplica y el recuerdo; el recuerdo de Dios tranquiliza los corazones."], ("Corán 13:28", "Ciertamente con el recuerdo de Dios se tranquilizan los corazones.")),
   ("Contento", ["Se contenta con lo que Dios decretó, sabiendo que lo que le tocó no la erraría y lo que la erró no la tocaría."]),
   ("Efecto", ["Confiar en Dios quita la ansiedad, da fuerza y obra, y hace vivir el presente sin miedo excesivo."]),
  ],
  "qa": [
   ("¿Cómo enfrenta el miedo al futuro?", "Con confianza en Dios, tomando medios, súplica y recuerdo."),
   ("¿Planificar contradice la confianza?", "No, la confianza es tomar medios con dependencia del corazón en Dios."),
   ("¿Qué efecto tiene el recuerdo?", "Tranquiliza el corazón y quita preocupación y miedo."),
  ],
  "summary": "El miedo al futuro necesita remedio de fe; la mujer lo enfrenta con confianza, medios, súplica, recuerdo y contento, y vive tranquila."
 },
 "pt": {
  "title": "A mulher e o medo do futuro",
  "intro": "O medo do futuro pode pesar no coração; a mulher o enfrenta com confiança em Deus, tomando meios e suplicando, tranquila porque seu sustento e prazo estão em Suas mãos.",
  "secs": [
   ("Natureza", ["O medo do amanhã é humano, mas se aumenta vira ansiedade que impede trabalhar e descansar, e precisa de remédio de fé."]),
   ("Confiança", ["Confiar em Deus tranquiliza o coração; toma meios e deixa resultados a Deus, confiando em Sua sabedoria."], ("Corão 65:3", "Quem confia em Deus, Ele lhe basta.")),
   ("Meios", ["Planeja seu futuro com estudo, trabalho, poupança e súplica, sem deixar o planejamento pela confiança."]),
   ("Súplica", ["O que mais afasta o medo é a súplica e a lembrança; a lembrança de Deus tranquiliza os corações."], ("Corão 13:28", "Certamente com a lembrança de Deus se tranquilizam os corações.")),
   ("Contento", ["Contenta-se com o que Deus decretou, sabendo que o que lhe tocou não a erraria e o que a errou não a tocaria."]),
   ("Efeito", ["Confiar em Deus tira a ansiedade, dá força e obra, e faz viver o presente sem medo excessivo."]),
  ],
  "qa": [
   ("Como enfrenta o medo do futuro?", "Com confiança em Deus, tomando meios, súplica e lembrança."),
   ("Planejar contradiz a confiança?", "Não, a confiança é tomar meios com dependência do coração em Deus."),
   ("Que efeito tem a lembrança?", "Tranquiliza o coração e tira preocupação e medo."),
  ],
  "summary": "O medo do futuro precisa de remédio de fé; a mulher o enfrenta com confiança, meios, súplica, lembrança e contento, e vive tranquila."
 }
},
{
 "n": 135,
 "ar": {
  "title": "المرأة والابتلاء بالمرض",
  "intro": "المرض ابتلاء ورفع درجات، والمرأة المسلمة تصبر وتحتسب، وتأخذ بالأسباب، وتدعو الله بالشفاء، ولا تيأس من رحمته.",
  "secs": [
   ("المرض ابتلاء", ["المرض قدر من الله، فيه رفع درجات وتكفير خطايا، والمؤمن يبتلى ثم يُجزى بالصبر."], ("البخاري", "ما يصيب المسلم من وصب ولا نصب حتى الشوكة يشاكها إلا كفر الله بها من خطاياه.")),
   ("الصبر", ["تصبر المرأة على الألم، ولا تتسخط، وتحتسب أجرها عند الله، فالصبر عند الصدمة الأولى."]),
   ("الأسباب", ["تتداوى المرأة وتزور الطبيبة، وتأخذ الدواء، وتعتني بغذائها، فالأخذ بالأسباب عبادة."]),
   ("الدعاء", ["تدعو المرأة ربها بالشفاء، وتكثر من الاستغفار والذكر، فالدعاء ينفع مما نزل ومما لم ينزل."]),
   ("عدم اليأس", ["لا تيأس المرأة من رحمة الله مهما طال المرض، فالشفاء بيد الله، وقد يكون التأخير خيرًا."]),
   ("الأثر", ["الابتلاء بالمرض يرقق القلب، ويقرب إلى الله، ويعلم الصبر، ويجعل المرأة أكثر رحمة بالمرضى."]),
  ],
  "qa": [
   ("ما حكمة المرض؟", "رفع درجات وتكفير خطايا، والابتلاء يجزى عليه بالصبر."),
   ("كيف تتعامل المرأة مع المرض؟", "بالصبر والاحتساب، والأخذ بالأسباب، والدعاء، وعدم اليأس."),
   ("ما أثر المرض على المؤمن؟", "يرقق القلب ويقرب إلى الله ويعلم الصبر ويزيد الرحمة."),
  ],
  "summary": "المرض ابتلاء ورفع درجات، والمرأة تصبر وتحتسب وتأخذ بالأسباب وتدعو بالشفاء ولا تيأس، فيكون المرض خيرًا لها."
 },
 "es": {
  "title": "La mujer y la prueba de la enfermedad",
  "intro": "La enfermedad es prueba y elevación de grados; la mujer tiene paciencia, busca recompensa, toma medios, pide curación y no desespera de la misericordia de Dios.",
  "secs": [
   ("Prueba", ["La enfermedad es decreto de Dios, eleva grados y borra faltas; el creyente es probado y recompensado por paciencia."], ("Bujari", "Al musulmán no le toca dolor ni cansancio ni espina sin que Dios le borre faltas.")),
   ("Paciencia", ["Tiene paciencia ante el dolor, no se queja con enojo, busca recompensa en Dios; la paciencia es al primer golpe."]),
   ("Medios", ["Se trata, visita a la médica, toma medicina y cuida su alimentación; tomar medios es adoración."]),
   ("Súplica", ["Pide curación a su Señor, multiplica perdón y recuerdo; la súplica beneficia lo que bajó y lo que no."]),
   ("No desesperar", ["No desespera de la misericordia de Dios aunque dure; la curación está en Su mano y la demora puede ser bien."]),
   ("Efecto", ["La enfermedad suaviza el corazón, acerca a Dios, enseña paciencia y hace más misericordiosa con los enfermos."]),
  ],
  "qa": [
   ("¿Qué sabiduría tiene la enfermedad?", "Eleva grados y borra faltas; la prueba se recompensa con paciencia."),
   ("¿Cómo la enfrenta la mujer?", "Con paciencia y recompensa, tomando medios, súplica y sin desesperar."),
   ("¿Qué efecto tiene en el creyente?", "Suaviza el corazón, acerca a Dios, enseña paciencia y aumenta misericordia."),
  ],
  "summary": "La enfermedad es prueba y elevación; la mujer tiene paciencia, toma medios, pide curación y no desespera, y la enfermedad se vuelve bien."
 },
 "pt": {
  "title": "A mulher e a prova da doença",
  "intro": "A doença é prova e elevação de graus; a mulher tem paciência, busca recompensa, toma meios, pede cura e não desespera da misericórdia de Deus.",
  "secs": [
   ("Prova", ["A doença é decreto de Deus, eleva graus e apaga faltas; o crente é provado e recompensado por paciência."], ("Bujari", "Ao muçulmano não toca dor nem cansaço nem espinho sem que Deus lhe apague faltas.")),
   ("Paciência", ["Tem paciência diante da dor, não se queixa com raiva, busca recompensa em Deus; a paciência é no primeiro golpe."]),
   ("Meios", ["Se trata, visita a médica, toma remédio e cuida da alimentação; tomar meios é adoração."]),
   ("Súplica", ["Pede cura a seu Senhor, multiplica perdão e lembrança; a súplica beneficia o que desceu e o que não."]),
   ("Não desesperar", ["Não desespera da misericórdia de Deus ainda que dure; a cura está em Sua mão e a demora pode ser bem."]),
   ("Efeito", ["A doença suaviza o coração, aproxima de Deus, ensina paciência e torna mais misericordiosa com os doentes."]),
  ],
  "qa": [
   ("Que sabedoria tem a doença?", "Eleva graus e apaga faltas; a prova se recompensa com paciência."),
   ("Como a mulher a enfrenta?", "Com paciência e recompensa, tomando meios, súplica e sem desesperar."),
   ("Que efeito tem no crente?", "Suaviza o coração, aproxima de Deus, ensina paciência e aumenta misericórdia."),
  ],
  "summary": "A doença é prova e elevação; a mulher tem paciência, toma meios, pede cura e não desespera, e a doença se torna bem."
 }
},
{
 "n": 136,
 "ar": {
  "title": "المرأة والفقر والغنى",
  "intro": "الفقر والغنى ابتلاءان، والمرأة المسلمة تشكر في الغنى وتصبر في الفقر، وتعلم أن الغنى غنى النفس، وأن الرزق بيد الله.",
  "secs": [
   ("الابتلاء", ["يبتلي الله عباده بالفقر والغنى، ليظهر شكر الشاكر وصبر الصابر، وكلاهما طريق إلى رضا الله."]),
   ("الغنى", ["الغنى نعمة تستوجب الشكر، فتنفق المرأة في الخير، ولا تبطر ولا تتكبر، وتحفظ مالها من الحرام."]),
   ("الفقر", ["الفقر ابتلاء يحتاج صبرًا وقناعة، وتعمل المرأة بالأسباب الحلال، ولا تمد يدها إلا إلى الله."]),
   ("غنى النفس", ["الغنى الحقيقي غنى النفس، فمن قنعت بما رزقها الله عاشت سعيدة ولو قل مالها."], ("البخاري", "ليس الغنى عن كثرة العرض، ولكن الغنى غنى النفس.")),
   ("الاعتدال", ["تعتدل المرأة فلا تفرط في طلب الدنيا ولا تهمل رزقها، وتجمع بين السعي والرضا."]),
   ("الأثر", ["فهم الابتلاء يجعل المرأة ثابتة في الحالين، شاكرة في الرخاء صابرة في الشدة، قريبة من الله."]),
  ],
  "qa": [
   ("ما حكمة الفقر والغنى؟", "ابتلاء يظهر شكر الشاكر وصبر الصابر، وكلاهما طريق إلى رضا الله."),
   ("ما الغنى الحقيقي؟", "غنى النفس والقناعة بما رزق الله، لا كثرة المال."),
   ("كيف تتعامل المرأة مع الفقر؟", "بالصبر والقناعة والأخذ بالأسباب الحلال والدعاء."),
  ],
  "summary": "الفقر والغنى ابتلاءان، والمرأة تشكر في الغنى وتصبر في الفقر، وتعلم أن الغنى غنى النفس، وتسعى بالرضا."
 },
 "es": {
  "title": "La mujer, la pobreza y la riqueza",
  "intro": "Pobreza y riqueza son pruebas; la mujer agradece en la riqueza y tiene paciencia en la pobreza, y sabe que la verdadera riqueza es la del alma y el sustento está en manos de Dios.",
  "secs": [
   ("Prueba", ["Dios prueba con pobreza y riqueza para mostrar gratitud y paciencia; ambos son camino al agrado de Dios."]),
   ("Riqueza", ["Es favor que exige gratitud: gasta en el bien, no se envanece ni se enorgullece y guarda su dinero de lo ilícito."]),
   ("Pobreza", ["Es prueba que necesita paciencia y contento; trabaja por medios lícitos y no extiende la mano sino a Dios."]),
   ("Riqueza del alma", ["La verdadera riqueza es la del alma; quien se contenta con lo que Dios le dio vive feliz aunque tenga poco."], ("Bujari", "La riqueza no es abundancia de bienes, sino riqueza del alma.")),
   ("Equilibrio", ["Es moderada: no exagera en buscar mundo ni descuida su sustento, une esfuerzo y contento."]),
   ("Efecto", ["Entender la prueba la hace firme en ambos casos, agradecida en holgura y paciente en dificultad, cercana a Dios."]),
  ],
  "qa": [
   ("¿Qué sabiduría tienen pobreza y riqueza?", "Prueba que muestra gratitud y paciencia; ambos caminos al agrado de Dios."),
   ("¿Qué es la verdadera riqueza?", "La riqueza del alma y contento con lo que Dios dio, no abundancia de bienes."),
   ("¿Cómo enfrenta la pobreza?", "Con paciencia, contento, medios lícitos y súplica."),
  ],
  "summary": "Pobreza y riqueza son pruebas; la mujer agradece en riqueza y tiene paciencia en pobreza, sabe que la riqueza es del alma y busca equilibrio."
 },
 "pt": {
  "title": "A mulher, a pobreza e a riqueza",
  "intro": "Pobreza e riqueza são provas; a mulher agradece na riqueza e tem paciência na pobreza, e sabe que a verdadeira riqueza é a da alma e o sustento está nas mãos de Deus.",
  "secs": [
   ("Prova", ["Deus prova com pobreza e riqueza para mostrar gratidão e paciência; ambos são caminho ao agrado de Deus."]),
   ("Riqueza", ["É favor que exige gratidão: gasta no bem, não se envaidece nem se orgulha e guarda seu dinheiro do ilícito."]),
   ("Pobreza", ["É prova que precisa paciência e contento; trabalha por meios lícitos e não estende a mão senão a Deus."]),
   ("Riqueza da alma", ["A verdadeira riqueza é a da alma; quem se contenta com o que Deus lhe deu vive feliz ainda que tenha pouco."], ("Bujari", "A riqueza não é abundância de bens, mas riqueza da alma.")),
   ("Equilíbrio", ["É moderada: não exagera em buscar mundo nem descuida seu sustento, une esforço e contento."]),
   ("Efeito", ["Entender a prova a torna firme em ambos casos, agradecida na folga e paciente na dificuldade, próxima de Deus."]),
  ],
  "qa": [
   ("Que sabedoria têm pobreza e riqueza?", "Prova que mostra gratidão e paciência; ambos caminhos ao agrado de Deus."),
   ("O que é a verdadeira riqueza?", "A riqueza da alma e contento com o que Deus deu, não abundância de bens."),
   ("Como enfrenta a pobreza?", "Com paciência, contento, meios lícitos e súplica."),
  ],
  "summary": "Pobreza e riqueza são provas; a mulher agradece na riqueza e tem paciência na pobreza, sabe que a riqueza é da alma e busca equilíbrio."
 }
},
{
 "n": 137,
 "ar": {
  "title": "المرأة والرضا بالقدر",
  "intro": "الإيمان بالقدر ركن من أركان الإيمان، والمرأة المسلمة ترضى بقضاء الله وقدره، وتسعى بالأسباب، وتطمئن أن كل شيء بحكمة.",
  "secs": [
   ("معنى القدر", ["القدر علم الله السابق وكتابته ومشيئته وخلقه، فكل شيء يقع بعلم الله وحكمته، ولا يقع شيء بغير مشيئته."]),
   ("الرضا", ["الرضا بالقدر ثمرة الإيمان، فلا تتسخط المرأة على قضاء الله، بل تصبر وتسلم أمرها إليه."]),
   ("الأسباب", ["الإيمان بالقدر لا ينافي الأخذ بالأسباب، فتعمل المرأة وتسعى، ثم ترضى بالنتيجة."]),
   ("عند المصيبة", ["تقول المرأة عند المصيبة: إنا لله وإنا إليه راجعون، وتحتسب عند الله، ولا تجزع جزعًا يضرها."]),
   ("الحكمة", ["قد يخفى على المرأة وجه الحكمة، لكن تؤمن أن الله حكيم رحيم، وأن وراء كل قدر خيرًا."]),
   ("الأثر", ["الرضا بالقدر يطمئن القلب، ويزيل القلق، ويجعل المرأة قوية صابرة راضية بحياة الله لها."]),
  ],
  "qa": [
   ("ما معنى الإيمان بالقدر؟", "الإيمان بعلم الله وكتابته ومشيئته وخلقه، وأن كل شيء يقع بحكمته."),
   ("هل القدر ينافي الأخذ بالأسباب؟", "لا، بل تعمل المرأة وتسعى ثم ترضى بالنتيجة."),
   ("ماذا تقول المرأة عند المصيبة؟", "إنا لله وإنا إليه راجعون، وتحتسب عند الله."),
  ],
  "summary": "الإيمان بالقدر يطمئن القلب، والمرأة ترضى بقضاء الله وتسعى بالأسباب وتحتسب عند المصيبة، وتثق بحكمة الله."
 },
 "es": {
  "title": "La mujer y el contento con el destino",
  "intro": "La fe en el destino es pilar de la fe; la mujer se contenta con el decreto de Dios, toma medios y se tranquiliza sabiendo que todo es con sabiduría.",
  "secs": [
   ("Significado", ["El destino es el saber previo de Dios, Su escritura, voluntad y creación; todo ocurre por Su saber y sabiduría."]),
   ("Contento", ["El contento es fruto de la fe; no se enoja con el decreto de Dios, sino que tiene paciencia y se somete a Él."]),
   ("Medios", ["La fe en el destino no contradice tomar medios; obra y se esfuerza, luego acepta el resultado."]),
   ("En la desgracia", ["Dice: a Dios pertenecemos y a Él volvemos, busca recompensa y no se desespera de forma dañina."]),
   ("Sabiduría", ["Puede ocultarse la sabiduría, pero cree que Dios es sabio y misericordioso y que detrás de todo hay bien."]),
   ("Efecto", ["El contento tranquiliza el corazón, quita ansiedad y hace a la mujer fuerte, paciente y satisfecha."]),
  ],
  "qa": [
   ("¿Qué es la fe en el destino?", "Creer en el saber, escritura, voluntad y creación de Dios; todo ocurre con Su sabiduría."),
   ("¿Contradice tomar medios?", "No, la mujer obra y se esfuerza y luego acepta el resultado."),
   ("¿Qué dice ante la desgracia?", "A Dios pertenecemos y a Él volvemos, y busca recompensa."),
  ],
  "summary": "La fe en el destino tranquiliza; la mujer se contenta con el decreto, toma medios, busca recompensa en la desgracia y confía en la sabiduría de Dios."
 },
 "pt": {
  "title": "A mulher e o contentamento com o destino",
  "intro": "A fé no destino é pilar da fé; a mulher se contenta com o decreto de Deus, toma meios e se tranquiliza sabendo que tudo é com sabedoria.",
  "secs": [
   ("Significado", ["O destino é o saber prévio de Deus, Sua escrita, vontade e criação; tudo ocorre por Seu saber e sabedoria."]),
   ("Contento", ["O contento é fruto da fé; não se irrita com o decreto de Deus, mas tem paciência e se entrega a Ele."]),
   ("Meios", ["A fé no destino não contradiz tomar meios; obra e se esforça, depois aceita o resultado."]),
   ("Na desgraça", ["Diz: a Deus pertencemos e a Ele voltamos, busca recompensa e não se desespera de forma danosa."]),
   ("Sabedoria", ["Pode ocultar-se a sabedoria, mas crê que Deus é sábio e misericordioso e que atrás de tudo há bem."]),
   ("Efeito", ["O contento tranquiliza o coração, tira ansiedade e torna a mulher forte, paciente e satisfeita."]),
  ],
  "qa": [
   ("O que é a fé no destino?", "Crer no saber, escrita, vontade e criação de Deus; tudo ocorre com Sua sabedoria."),
   ("Contradiz tomar meios?", "Não, a mulher obra e se esforça e depois aceita o resultado."),
   ("O que diz diante da desgraça?", "A Deus pertencemos e a Ele voltamos, e busca recompensa."),
  ],
  "summary": "A fé no destino tranquiliza; a mulher se contenta com o decreto, toma meios, busca recompensa na desgraça e confia na sabedoria de Deus."
 }
},
{
 "n": 138,
 "ar": {
  "title": "المرأة والاحتساب",
  "intro": "الاحتساب أن تطلب المرأة الأجر من الله في عملها، فيتحول المباح إلى عبادة، ويخف التعب، وتعظم المثوبة.",
  "secs": [
   ("معنى الاحتساب", ["الاحتساب هو نية طلب الأجر من الله، في عمل واجب أو مباح، فتحتسب المرأة خدمت بيتها وتربية أبنائها."]),
   ("الأعمال التي تحتسب", ["تحتسب المرأة النوم بنية التقوي على العبادة، والأكل بنية القوة، والعمل بنية الكسب الحلال، وتربية الأبناء بنية مرضاة الله."]),
   ("الشرط", ["شرط الاحتساب أن يكون العمل مباحًا أو طاعة، وأن تكون النية صالحة، فلا احتساب في معصية."]),
   ("الأثر", ["الاحتساب يجعل الحياة كلها عبادة، ويخفف المشقة، ويزيد الصبر، ويرفع الدرجات."]),
   ("تجديد النية", ["تجدد المرأة نيتها كل يوم، فتذكر نفسها أن ما تفعله لله، فتستعيد النشاط والأجر."]),
   ("قدوة", ["حين تحتسب المرأة تربي أبناءها على معنى النية، فيتعلمون أن حياتهم كلها لله."]),
  ],
  "qa": [
   ("ما معنى الاحتساب؟", "نية طلب الأجر من الله في العمل الواجب أو المباح."),
   ("ما شرط الاحتساب؟", "أن يكون العمل مباحًا أو طاعة، وأن تكون النية صالحة."),
   ("ما أثر الاحتساب؟", "يجعل الحياة عبادة، ويخفف المشقة، ويزيد الصبر، ويرفع الدرجات."),
  ],
  "summary": "الاحتساب يحول الأعمال إلى عبادة، والمرأة تحتسب بالنفسية الصالحة، وتجدد نيتها، فتربح الأجر وتخفف تعبها."
 },
 "es": {
  "title": "La mujer y la búsqueda de recompensa",
  "intro": "Buscar recompensa es pedir a Dios el premio por la obra; lo lícito se vuelve adoración, el cansancio se aligera y la recompensa se agranda.",
  "secs": [
   ("Significado", ["Es la intención de pedir recompensa de Dios en obra obligatoria o lícita; así la mujer busca recompensa al servir su casa y educar hijos."]),
   ("Obras", ["Busca recompensa al dormir para tener fuerza, comer para fortalecerse, trabajar por sustento lícito y educar por agradar a Dios."]),
   ("Condición", ["La obra debe ser lícita u obediencia, y la intención sincera; no hay recompensa en pecado."]),
   ("Efecto", ["Hace de toda la vida adoración, aligera la dificultad, aumenta paciencia y eleva grados."]),
   ("Renovar intención", ["Renueva su intención cada día, recuerda que lo hace por Dios y recupera energía y recompensa."]),
   ("Ejemplo", ["Al buscar recompensa educa a sus hijos en el sentido de la intención: toda la vida es para Dios."]),
  ],
  "qa": [
   ("¿Qué es buscar recompensa?", "Intención de pedir premio de Dios en obra obligatoria o lícita."),
   ("¿Cuál es la condición?", "Que la obra sea lícita u obediencia y la intención sincera."),
   ("¿Qué efecto tiene?", "Convierte la vida en adoración, aligera dificultad, aumenta paciencia y eleva grados."),
  ],
  "summary": "Buscar recompensa convierte las obras en adoración; la mujer la busca con intención sincera, renueva su intención y gana premio aligerando su carga."
 },
 "pt": {
  "title": "A mulher e a busca de recompensa",
  "intro": "Buscar recompensa é pedir a Deus o prêmio pela obra; o lícito se torna adoração, o cansaço se alivia e a recompensa se amplia.",
  "secs": [
   ("Significado", ["É a intenção de pedir recompensa de Deus em obra obrigatória ou lícita; assim a mulher busca recompensa ao servir seu lar e educar filhos."]),
   ("Obras", ["Busca recompensa ao dormir para ter força, comer para se fortalecer, trabalhar por sustento lícito e educar para agradar a Deus."]),
   ("Condição", ["A obra deve ser lícita ou obediência, e a intenção sincera; não há recompensa em pecado."]),
   ("Efeito", ["Faz de toda a vida adoração, alivia a dificuldade, aumenta paciência e eleva graus."]),
   ("Renovar intenção", ["Renova sua intenção cada dia, lembra que faz por Deus e recupera energia e recompensa."]),
   ("Exemplo", ["Ao buscar recompensa educa os filhos no sentido da intenção: toda a vida é para Deus."]),
  ],
  "qa": [
   ("O que é buscar recompensa?", "Intenção de pedir prêmio de Deus em obra obrigatória ou lícita."),
   ("Qual é a condição?", "Que a obra seja lícita ou obediência e a intenção sincera."),
   ("Que efeito tem?", "Converte a vida em adoração, alivia dificuldade, aumenta paciência e eleva graus."),
  ],
  "summary": "Buscar recompensa converte as obras em adoração; a mulher a busca com intenção sincera, renova sua intenção e ganha prêmio aliviando sua carga."
 }
},
{
 "n": 139,
 "ar": {
  "title": "المرأة وصناعة الأثر",
  "intro": "الأثر الصالح ما يبقى بعد الإنسان من خير، والمرأة المسلمة تصنع أثرها بعلمها وصدقتها وتربيتها ودعوتها، فتكون صدقة جارية.",
  "secs": [
   ("معنى الأثر", ["الأثر هو ما يتركه الإنسان من خير ينتفع به الناس بعده، وهو من الصدقات الجارية التي لا ينقطع أجرها."]),
   ("أثر العلم", ["تعلم المرأة وتعلم غيرها، فكل من تعلم منها أو عمل بعلمها كان لها أجره."], ("مسلم", "إذا مات ابن آدم انقطع عمله إلا من ثلاث: صدقة جارية، أو علم ينتفع به، أو ولد صالح يدعو له.")),
   ("أثر التربية", ["تربية الأبناء على الإيمان والأخلاق أثر عظيم، فالولد الصالح يدعو لوالديه ويكمل طريق الخير."]),
   ("أثر الصدقة", ["الصدقة الجارية كالوقف والمصحف والكتاب والمشروع النافع تبقى وتنفع بعد الموت."]),
   ("أثر القدوة", ["تكون المرأة قدوة في بيتها ومجتمعها، فيقتدي بها غيرها، ويستمر أثرها في القلوب."]),
   ("الأثر", ["صناعة الأثر تجعل الحياة ذات معنى، وتزرع خيرًا يبقى، وتجعل المرأة تترك أثرًا طيبًا في الدنيا والآخرة."]),
  ],
  "qa": [
   ("ما معنى الأثر الصالح؟", "ما يتركه الإنسان من خير ينتفع به الناس بعده، وهو صدقة جارية."),
   ("ما أمثلة الأثر الصالح؟", "العلم النافع، والولد الصالح، والصدقة الجارية، والقدوة الحسنة."),
   ("كيف تصنع المرأة أثرها؟", "بالعلم والتعليم والتربية والصدقة والقدوة الحسنة."),
  ],
  "summary": "الأثر الصالح خير يبقى بعد الإنسان، والمرأة تصنعه بالعلم والتربية والصدقة والقدوة، فيكون صدقة جارية لا ينقطع أجرها."
 },
 "es": {
  "title": "La mujer y dejar huella",
  "intro": "La huella buena es el bien que queda después de la persona; la mujer la deja con su saber, caridad, educación y llamada, como caridad continua.",
  "secs": [
   ("Significado", ["Es lo que una persona deja de bien que beneficia a otros después; es caridad continua cuya recompensa no se corta."]),
   ("Saber", ["Aprende y enseña a otros; quien aprende de ella u obra con su saber le da recompensa."], ("Muslim", "Cuando muere el hijo de Adán se corta su obra salvo tres: caridad continua, saber útil o hijo recto que suplica por él.")),
   ("Educación", ["Educar a los hijos en fe y ética es gran huella; el hijo recto suplica por sus padres y continúa el bien."]),
   ("Caridad", ["La caridad continua como waqf, copia del Corán, libro o proyecto útil permanece y beneficia."]),
   ("Ejemplo", ["Es modelo en hogar y sociedad; otros la imitan y su huella continúa en los corazones."]),
   ("Efecto", ["Dejar huella da sentido a la vida, siembra bien duradero y deja buen recuerdo en mundo y otra vida."]),
  ],
  "qa": [
   ("¿Qué es la huella buena?", "El bien que queda y beneficia después, como caridad continua."),
   ("¿Cuáles son ejemplos?", "Saber útil, hijo recto, caridad continua y buen ejemplo."),
   ("¿Cómo deja huella la mujer?", "Con saber, enseñanza, educación, caridad y buen ejemplo."),
  ],
  "summary": "La huella buena es bien que permanece; la mujer la deja con saber, educación, caridad y ejemplo, como caridad continua sin fin."
 },
 "pt": {
  "title": "A mulher e deixar legado",
  "intro": "O legado bom é o bem que fica depois da pessoa; a mulher o deixa com seu saber, caridade, educação e chamado, como caridade contínua.",
  "secs": [
   ("Significado", ["É o que a pessoa deixa de bem que beneficia outros depois; é caridade contínua cuja recompensa não se corta."]),
   ("Saber", ["Aprende e ensina outros; quem aprende dela ou obra com seu saber lhe dá recompensa."], ("Muslim", "Quando morre o filho de Adão se corta sua obra salvo três: caridade contínua, saber útil ou filho reto que suplica por ele.")),
   ("Educação", ["Educar os filhos na fé e ética é grande legado; o filho reto suplica pelos pais e continua o bem."]),
   ("Caridade", ["A caridade contínua como waqf, cópia do Corão, livro ou projeto útil permanece e beneficia."]),
   ("Exemplo", ["É modelo no lar e sociedade; outros a imitam e seu legado continua nos corações."]),
   ("Efeito", ["Deixar legado dá sentido à vida, semeia bem duradouro e deixa boa lembrança no mundo e na outra vida."]),
  ],
  "qa": [
   ("O que é o legado bom?", "O bem que fica e beneficia depois, como caridade contínua."),
   ("Quais são exemplos?", "Saber útil, filho reto, caridade contínua e bom exemplo."),
   ("Como deixa legado a mulher?", "Com saber, ensino, educação, caridade e bom exemplo."),
  ],
  "summary": "O legado bom é bem que permanece; a mulher o deixa com saber, educação, caridade e exemplo, como caridade contínua sem fim."
 }
},
{
 "n": 140,
 "ar": {
  "title": "مراجعة المحطة الثانية عشرة",
  "intro": "بعد مائة وأربعين درسًا نراجع أخلاق النفس والابتلاء والقدر: الغضب والغيرة والكسل والخوف والمرض والفقر والغنى والرضا والاحتساب وصناعة الأثر.",
  "secs": [
   ("أخلاق النفس", ["ضبط الغضب، وتمييز الغيرة المحمودة من المذمومة، وعلاج الكسل بالهمة، كلها أخلاق تبني شخصية المرأة."]),
   ("الابتلاء", ["الخوف من المستقبل والمرض والفقر والغنى ابتلاءات تحتاج توكلًا وصبرًا وشكرًا وقناعة."]),
   ("القدر والاحتساب", ["الرضا بالقدر يطمئن القلب، والاحتساب يحول الأعمال إلى عبادة، وكلاهما يرفع المرأة."]),
   ("صناعة الأثر", ["الأثر الصالح يبقى بعد الموت: علم نافع، وصدقة جارية، وولد صالح، وقدوة حسنة."]),
   ("التوازن", ["المرأة تجمع بين إصلاح النفس وتحمل الابتلاء والعمل للأثر، فتعيش حياة متوازنة نافعة."]),
   ("خطة", ["تكتب المرأة ثلاث خصال تريد إصلاحها، وثلاثة أعمال تريد أن تكون أثرًا لها، وتبدأ اليوم."]),
  ],
  "qa": [
   ("ما أهم أخلاق النفس في المحطة؟", "ضبط الغضب، وتمييز الغيرة، وعلاج الكسل بالهمة."),
   ("كيف تواجه المرأة الابتلاء؟", "بالتوكل والصبر والشكر والقناعة والرضا بالقدر."),
   ("كيف تصنع المرأة أثرًا؟", "بالعلم النافع والصدقة الجارية والتربية الصالحة والقدوة الحسنة."),
  ],
  "summary": "المحطة الثانية عشرة تجمع أخلاق النفس والابتلاء والقدر والاحتساب وصناعة الأثر، وتدعو إلى إصلاح النفس والعمل لما يبقى."
 },
 "es": {
  "title": "Repaso de la duodécima etapa",
  "intro": "Tras ciento cuarenta lecciones repasamos ética del alma, pruebas y destino: ira, celos, pereza, miedo, enfermedad, pobreza, riqueza, contento, recompensa y huella.",
  "secs": [
   ("Ética del alma", ["Controlar la ira, distinguir celos loables de censurables y tratar la pereza con ánimo construyen la personalidad."]),
   ("Pruebas", ["Miedo al futuro, enfermedad, pobreza y riqueza son pruebas que necesitan confianza, paciencia, gratitud y contento."]),
   ("Destino y recompensa", ["El contento con el destino tranquiliza el corazón y buscar recompensa convierte obras en adoración."]),
   ("Huella", ["La huella buena permanece: saber útil, caridad continua, hijo recto y buen ejemplo."]),
   ("Equilibrio", ["La mujer une corrección del alma, soportar pruebas y trabajar por huella, viviendo vida equilibrada y útil."]),
   ("Plan", ["Escribe tres rasgos a corregir y tres obras para dejar huella, y empieza hoy."]),
  ],
  "qa": [
   ("¿Qué ética del alma destaca?", "Controlar la ira, distinguir celos y tratar la pereza con ánimo."),
   ("¿Cómo enfrenta las pruebas?", "Con confianza, paciencia, gratitud, contento y aceptación del destino."),
   ("¿Cómo deja huella?", "Con saber útil, caridad continua, buena educación y buen ejemplo."),
  ],
  "summary": "La duodécima etapa reúne ética del alma, pruebas, destino, recompensa y huella, y llama a corregir el alma y obrar por lo que permanece."
 },
 "pt": {
  "title": "Revisão da décima segunda etapa",
  "intro": "Após cento e quarenta lições revisamos ética da alma, provas e destino: ira, ciúmes, preguiça, medo, doença, pobreza, riqueza, contento, recompensa e legado.",
  "secs": [
   ("Ética da alma", ["Controlar a ira, distinguir ciúmes louváveis de censuráveis e tratar a preguiça com ânimo constroem a personalidade."]),
   ("Provas", ["Medo do futuro, doença, pobreza e riqueza são provas que precisam confiança, paciência, gratidão e contento."]),
   ("Destino e recompensa", ["O contento com o destino tranquiliza o coração e buscar recompensa converte obras em adoração."]),
   ("Legado", ["O legado bom permanece: saber útil, caridade contínua, filho reto e bom exemplo."]),
   ("Equilíbrio", ["A mulher une correção da alma, suportar provas e trabalhar por legado, vivendo vida equilibrada e útil."]),
   ("Plano", ["Escreve três traços a corrigir e três obras para deixar legado, e começa hoje."]),
  ],
  "qa": [
   ("Que ética da alma destaca?", "Controlar a ira, distinguir ciúmes e tratar a preguiça com ânimo."),
   ("Como enfrenta as provas?", "Com confiança, paciência, gratidão, contento e aceitação do destino."),
   ("Como deixa legado?", "Com saber útil, caridade contínua, boa educação e bom exemplo."),
  ],
  "summary": "A décima segunda etapa reúne ética da alma, provas, destino, recompensa e legado, e chama a corrigir a alma e obrar pelo que permanece."
 }
},
]
