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
 "n": 111,
 "ar": {
  "title": "المرأة وتذكر الموت",
  "intro": "تذكر الموت يوقظ القلب ويصحح الطريق، والمرأة المسلمة تستحضر الآخرة في حياتها، فتعمل للدنيا بقدرها وللآخرة بقدرها، ولا تغفل عن آخرتها.",
  "secs": [
   ("حقيقة الموت", ["الموت حق على كل نفس، لا يفر منه أحد، وهو انتقال من دار العمل إلى دار الجزاء، فمن عمل صالحًا وجد خيرًا."], ("آل عمران 185", "كل نفس ذائقة الموت.")),
   ("تذكر الموت", ["تذكر الموت يزهد في الدنيا ويحبب في الآخرة، ويكسر الغفلة، ويجعل المرأة تعمل بجد ولا تؤجل التوبة."]),
   ("الاستعداد", ["تستعد المرأة للموت بأداء الفرائض، وترك المحرمات، ورد المظالم، والتوبة، والوصية، وحسن الخلق."]),
   ("زيارة القبور", ["زيارة القبور تذكر الآخرة، وتشرع للنساء عند جمهور الفقهاء بشرط الصبر وعدم النياحة، وتكون عبرة لا عادة."]),
   ("الموت المفاجئ", ["قد يأتي الموت بغتة، فتحرص المرأة على أن تكون مستعدة في كل وقت، ولا تؤخر عملًا صالحًا إلى غد."]),
   ("الأثر", ["تذكر الموت يجعل المرأة رقيقة القلب، بعيدة عن الغرور، مجتهدة في الطاعة، محسنة إلى الناس."]),
  ],
  "qa": [
   ("ما حقيقة الموت؟", "حق على كل نفس، وانتقال من دار العمل إلى دار الجزاء."),
   ("كيف تستعد المرأة للموت؟", "بأداء الفرائض، وترك المحرمات، ورد المظالم، والتوبة، والوصية."),
   ("ما أثر تذكر الموت؟", "يزهد في الدنيا، ويحبب في الآخرة، ويكسر الغفلة، ويجعل المرأة مجتهدة في الطاعة."),
  ],
  "summary": "الموت حق، وتذكره يوقظ القلب ويصحح الطريق، والمرأة تستعد له بالطاعة والتوبة ورد الحقوق، فتكون رقيقة القلب مجتهدة."
 },
 "es": {
  "title": "La mujer y el recuerdo de la muerte",
  "intro": "Recordar la muerte despierta el corazón y corrige el camino; la mujer musulmana tiene presente la otra vida, obra para cada una según su valor y no olvida su final.",
  "secs": [
   ("Realidad", ["La muerte es verdad para toda alma, nadie escapa, y es paso de la obra al juicio; quien obra bien halla bien."], ("Corán 3:185", "Toda alma probará la muerte.")),
   ("Recordarla", ["Recordar la muerte desapega del mundo, acerca la otra vida, rompe la negligencia y hace obrar sin aplazar el arrepentimiento."]),
   ("Preparación", ["Se prepara cumpliendo obligaciones, dejando lo prohibido, reparando injusticias, arrepintiéndose, testando y con buen carácter."]),
   ("Visitar tumbas", ["Visitar tumbas recuerda la otra vida; se permite a mujeres según la mayoría con paciencia y sin lamentación, como lección no costumbre."]),
   ("Muerte súbita", ["Puede llegar de repente; procura estar preparada siempre y no aplazar obra buena para mañana."]),
   ("Efecto", ["Recordar la muerte suaviza el corazón, aleja la soberbia, esfuerza en obediencia y mejora con la gente."]),
  ],
  "qa": [
   ("¿Qué es la muerte?", "Verdad para toda alma y paso de la obra al juicio."),
   ("¿Cómo se prepara la mujer?", "Cumpliendo obligaciones, dejando prohibido, reparando injusticias, arrepintiéndose y testando."),
   ("¿Qué efecto tiene recordarla?", "Desapega del mundo, acerca la otra vida, rompe negligencia y esfuerza en obediencia."),
  ],
  "summary": "La muerte es verdad; recordarla despierta el corazón y corrige el camino; la mujer se prepara con obediencia, arrepentimiento y reparación."
 },
 "pt": {
  "title": "A mulher e a lembrança da morte",
  "intro": "Lembrar a morte desperta o coração e corrige o caminho; a mulher muçulmana tem presente a outra vida, obra para cada uma conforme seu valor e não esquece seu fim.",
  "secs": [
   ("Realidade", ["A morte é verdade para toda alma, ninguém escapa, e é passagem da obra ao juízo; quem obra bem acha bem."], ("Corão 3:185", "Toda alma provará a morte.")),
   ("Lembrá-la", ["Lembrar a morte desapega do mundo, aproxima a outra vida, rompe a negligência e faz obrar sem adiar o arrependimento."]),
   ("Preparação", ["Se prepara cumprindo obrigações, deixando o proibido, reparando injustiças, arrependendo-se, testando e com bom caráter."]),
   ("Visitar túmulos", ["Visitar túmulos lembra a outra vida; permite-se a mulheres segundo a maioria com paciência e sem lamentação, como lição não costume."]),
   ("Morte súbita", ["Pode chegar de repente; procura estar preparada sempre e não adiar obra boa para amanhã."]),
   ("Efeito", ["Lembrar a morte suaviza o coração, afasta a soberba, esforça na obediência e melhora com as pessoas."]),
  ],
  "qa": [
   ("O que é a morte?", "Verdade para toda alma e passagem da obra ao juízo."),
   ("Como se prepara a mulher?", "Cumprindo obrigações, deixando o proibido, reparando injustiças, arrependendo-se e testando."),
   ("Que efeito tem lembrá-la?", "Desapega do mundo, aproxima a outra vida, rompe negligência e esforça na obediência."),
  ],
  "summary": "A morte é verdade; lembrá-la desperta o coração e corrige o caminho; a mulher se prepara com obediência, arrependimento e reparação."
 }
},
{
 "n": 112,
 "ar": {
  "title": "المرأة وحسن الخاتمة",
  "intro": "حسن الخاتمة أعظم ما يتمناه المؤمن، وهو أن يموت على الإسلام والطاعة، والمرأة المسلمة تسأل الله حسن الخاتمة، وتعمل لها بالثبات والطاعة.",
  "secs": [
   ("معنى حسن الخاتمة", ["حسن الخاتمة أن يوفق العبد قبل موته إلى طاعة، أو يموت على الإسلام، فيكون آخر كلامه الشهادة، وآخر عمله صالحًا."]),
   ("الدعاء", ["يسأل المسلم ربه حسن الخاتمة، وقد كان النبي ﷺ يتعوذ من سوء الخاتمة، والمرأة تدعو بذلك في صلاتها وخلواتها."], ("مسلم", "اللهم إني أعوذ بك من سوء الخاتمة.")),
   ("الثبات", ["الثبات على الدين حتى الموت نعمة، والمرأة تثبت بالعلم والعبادة والصحبة الصالحة، وتبتعد عن الفتن."]),
   ("الطاعة", ["تكثر المرأة من الطاعات، وتترك المعاصي، فالأعمال بالخواتيم، وقد يسبق العمل الصالح صاحبه فيختم له به."]),
   ("الوصية", ["توصي المرأة بالشهادة عند موتها، ويُلقن المحتضر الشهادة، فذلك من أسباب حسن الخاتمة."]),
   ("الأثر", ["حسن الخاتمة توفيق من الله، والمرأة تسأله وتعمل لها، ولا تغتر بعملها، بل ترجو رحمة الله."]),
  ],
  "qa": [
   ("ما معنى حسن الخاتمة؟", "أن يوفق العبد قبل موته إلى طاعة أو يموت على الإسلام، فيكون آخر عمله صالحًا."),
   ("كيف تسعى المرأة لحسن الخاتمة؟", "بالدعاء والثبات والعلم والعبادة والصحبة الصالحة والبعد عن الفتن."),
   ("ما علامة حسن الخاتمة؟", "أن يكون آخر كلامه الشهادة وآخر عمله صالحًا، والله يوفق من يشاء."),
  ],
  "summary": "حسن الخاتمة أعظم ما يتمناه المؤمن، والمرأة تسأله الله وتعمل لها بالثبات والطاعة والصحبة الصالحة، ولا تغتر بعملها."
 },
 "es": {
  "title": "La mujer y el buen final",
  "intro": "El buen final es lo más deseado por el creyente: morir en el Islam y la obediencia; la mujer pide a Dios buen final y obra para ello con firmeza y obediencia.",
  "secs": [
   ("Significado", ["Es que Dios facilite al siervo antes de morir una obediencia, o morir en el Islam, siendo su última palabra el testimonio y su última obra buena."]),
   ("Súplica", ["El musulmán pide buen final; el Profeta se refugiaba del mal final, y la mujer suplica en oración y soledad."], ("Muslim", "Oh Dios, me refugio de un mal final.")),
   ("Firmeza", ["Firmeza en la religión hasta morir es don; se afirma con saber, adoración y buena compañía, y se aleja de pruebas."]),
   ("Obediencia", ["Multiplica obediencias y deja pecados; las obras por sus finales, y una obra buena puede preceder y sellar al siervo."]),
   ("Testamento", ["Encarga el testimonio al morir, y se dicta al moribundo; es de las causas del buen final."]),
   ("Efecto", ["El buen final es éxito de Dios; la mujer lo pide y obra, no se vanagloria de su obra sino espera Su misericordia."]),
  ],
  "qa": [
   ("¿Qué es el buen final?", "Que Dios facilite una obediencia antes de morir o morir en el Islam, con última obra buena."),
   ("¿Cómo lo busca la mujer?", "Con súplica, firmeza, saber, adoración, buena compañía y lejos de pruebas."),
   ("¿Cuál es su señal?", "Última palabra el testimonio y última obra buena; Dios guía a quien quiere."),
  ],
  "summary": "El buen final es lo más deseado; la mujer lo pide a Dios y obra con firmeza y obediencia, sin vanagloriarse, esperando Su misericordia."
 },
 "pt": {
  "title": "A mulher e o bom final",
  "intro": "O bom final é o mais desejado pelo crente: morrer no Islã e na obediência; a mulher pede a Deus bom final e obra para isso com firmeza e obediência.",
  "secs": [
   ("Significado", ["É que Deus facilite ao servo antes de morrer uma obediência, ou morrer no Islã, sendo sua última palavra o testemunho e sua última obra boa."]),
   ("Súplica", ["O muçulmano pede bom final; o Profeta se refugiava do mau final, e a mulher suplica na oração e na solidão."], ("Muslim", "Ó Deus, refugio-me de um mau final.")),
   ("Firmeza", ["Firmeza na religião até morrer é dom; se afirma com saber, adoração e boa companhia, e se afasta de provações."]),
   ("Obediência", ["Multiplica obediências e deixa pecados; as obras por seus finais, e uma obra boa pode preceder e selar o servo."]),
   ("Testamento", ["Encarga o testemunho ao morrer, e se dita ao moribundo; é das causas do bom final."]),
   ("Efeito", ["O bom final é êxito de Deus; a mulher o pede e obra, não se vangloria de sua obra mas espera Sua misericórdia."]),
  ],
  "qa": [
   ("O que é o bom final?", "Que Deus facilite uma obediência antes de morrer ou morrer no Islã, com última obra boa."),
   ("Como o busca a mulher?", "Com súplica, firmeza, saber, adoração, boa companhia e longe de provações."),
   ("Qual é seu sinal?", "Última palavra o testemunho e última obra boa; Deus guia a quem quer."),
  ],
  "summary": "O bom final é o mais desejado; a mulher o pede a Deus e obra com firmeza e obediência, sem se vangloriar, esperando Sua misericórdia."
 }
},
{
 "n": 113,
 "ar": {
  "title": "المرأة والبرزخ",
  "intro": "البرزخ حياة بين الموت والبعث، فيها نعيم أو عذاب، والمرأة المسلمة تؤمن به وتستعد له، وتدعو الله أن يجعل قبرها روضة من رياض الجنة.",
  "secs": [
   ("معنى البرزخ", ["البرزخ ما بين الموت والبعث، حياة برزخية للروح، فيها سؤال الملكين، ونعيم القبر أو عذابه."]),
   ("سؤال القبر", ["يسأل الميت عن ربه ودينه ونبيه، فمن ثبته الله أجاب، ومن حاد عن الحق تاه، والثبات في الدنيا سبب الثبات هناك."]),
   ("نعيم القبر", ["قبر المؤمن روضة من رياض الجنة، يفسح له ويضيء، ويرى منزله في الجنة، فيستبشر ويرتاح."]),
   ("عذاب القبر", ["المعرض عن الحق والمعذب للناس قد يعذب في قبره، والعذاب حق، والمرأة تستعيذ منه وتعمل لنجاته."]),
   ("الدعاء", ["كان النبي ﷺ يتعوذ من عذاب القبر، والمرأة تدعو بذلك في صلاتها، وتكثر من الأعمال الصالحة."]),
   ("الأثر", ["الإيمان بالبرزخ يجعل المرأة تعمل للآخرة، وتحسن إلى الناس، وتترك الظلم، وتستعد للقاء الله."]),
  ],
  "qa": [
   ("ما معنى البرزخ؟", "الحياة بين الموت والبعث، فيها سؤال الملكين ونعيم القبر أو عذابه."),
   ("عن ماذا يسأل الميت؟", "عن ربه ودينه ونبيه، والثبات في الدنيا سبب الثبات هناك."),
   ("كيف تستعد المرأة للبرزخ؟", "بالإيمان والعمل الصالح والدعاء والاستعاذة من عذاب القبر."),
  ],
  "summary": "البرزخ حياة بين الموت والبعث، فيها سؤال ونعيم أو عذاب، والمرأة تؤمن به وتستعد له بالعمل والدعاء والاستعاذة."
 },
 "es": {
  "title": "La mujer y el barzaj",
  "intro": "El barzaj es vida entre muerte y resurrección, con gozo o castigo; la mujer cree en él, se prepara y pide a Dios que su tumba sea jardín del Paraíso.",
  "secs": [
   ("Significado", ["Es lo entre muerte y resurrección, vida intermedia del alma, con pregunta de los ángeles y gozo o castigo de la tumba."]),
   ("Pregunta", ["Se pregunta al muerto por su Señor, religión y profeta; Dios afirma a quien quiere, y la firmeza en el mundo causa la de allí."]),
   ("Gozo", ["La tumba del creyente es jardín del Paraíso, se amplía e ilumina, ve su lugar en el Paraíso y se alegra."]),
   ("Castigo", ["Quien se aparta del derecho y daña a la gente puede ser castigado en su tumba; el castigo es verdad, y ella busca salvación."]),
   ("Súplica", ["El Profeta se refugiaba del castigo de la tumba; la mujer lo pide en oración y multiplica obras buenas."]),
   ("Efecto", ["Creer en el barzaj hace obrar para la otra vida, tratar bien, dejar injusticia y prepararse para el encuentro con Dios."]),
  ],
  "qa": [
   ("¿Qué es el barzaj?", "Vida entre muerte y resurrección, con pregunta y gozo o castigo de la tumba."),
   ("¿Por qué se pregunta?", "Por Señor, religión y profeta; la firmeza en el mundo causa la de allí."),
   ("¿Cómo se prepara la mujer?", "Con fe, obra buena, súplica y refugio del castigo de la tumba."),
  ],
  "summary": "El barzaj es vida entre muerte y resurrección, con pregunta y gozo o castigo; la mujer cree, se prepara con obra y súplica y busca refugio."
 },
 "pt": {
  "title": "A mulher e o barzakh",
  "intro": "O barzakh é vida entre morte e ressurreição, com gozo ou castigo; a mulher crê nele, se prepara e pede a Deus que seu túmulo seja jardim do Paraíso.",
  "secs": [
   ("Significado", ["É o entre morte e ressurreição, vida intermediária da alma, com pergunta dos anjos e gozo ou castigo do túmulo."]),
   ("Pergunta", ["Pergunta-se ao morto por seu Senhor, religião e profeta; Deus afirma a quem quer, e a firmeza no mundo causa a de lá."]),
   ("Gozo", ["O túmulo do crente é jardim do Paraíso, se amplia e ilumina, vê seu lugar no Paraíso e se alegra."]),
   ("Castigo", ["Quem se afasta do direito e prejudica as pessoas pode ser castigado em seu túmulo; o castigo é verdade, e ela busca salvação."]),
   ("Súplica", ["O Profeta se refugiava do castigo do túmulo; a mulher o pede na oração e multiplica obras boas."]),
   ("Efeito", ["Crer no barzakh faz obrar para a outra vida, tratar bem, deixar injustiça e se preparar para o encontro com Deus."]),
  ],
  "qa": [
   ("O que é o barzakh?", "Vida entre morte e ressurreição, com pergunta e gozo ou castigo do túmulo."),
   ("Por que se pergunta?", "Por Senhor, religião e profeta; a firmeza no mundo causa a de lá."),
   ("Como se prepara a mulher?", "Com fé, obra boa, súplica e refúgio do castigo do túmulo."),
  ],
  "summary": "O barzakh é vida entre morte e ressurreição, com pergunta e gozo ou castigo; a mulher crê, se prepara com obra e súplica e busca refúgio."
 }
},
{
 "n": 114,
 "ar": {
  "title": "المرأة وأهوال القيامة",
  "intro": "القيامة يوم عظيم، فيه أهوال وشدائد، والمرأة المسلمة تؤمن به وتستعد له، وتعلم أن العمل الصالح والصدق والتقوى نجاة يوم لا ينفع مال ولا بنون.",
  "secs": [
   ("حقيقة القيامة", ["القيامة حق أخبر به القرآن والسنة، يبعث الله الخلق ويحاسبهم، ويجازي كل نفس بما عملت."], ("الزلزلة 7", "فمن يعمل مثقال ذرة خيرًا يره.")),
   ("أهوالها", ["في القيامة أهوال: النفخ في الصور، والحشر، والعرض، والحساب، والصراط، والشفاعة، والجزاء."]),
   ("النجاة", ["النجاة يوم القيامة بالإيمان والعمل الصالح والتقوى، وليس بالمال ولا النسب ولا الجاه."], ("الشعراء 88", "يوم لا ينفع مال ولا بنون إلا من أتى الله بقلب سليم.")),
   ("الخوف والرجاء", ["تخاف المرأة من أهوال القيامة فتعمل، وترجو رحمة الله فلا تقنط، فالمؤمن بين الخوف والرجاء."]),
   ("الاستعداد", ["تستعد المرأة بأداء الفرائض، وترك المحرمات، والإحسان، والتوبة، والدعاء، والصدقة، وحسن الخلق."]),
   ("الأثر", ["الإيمان بالقيامة يجعل المرأة مسؤولة في عملها وقولها، محسنة إلى الناس، مستعدة للقاء الله."]),
  ],
  "qa": [
   ("ما حقيقة القيامة؟", "حق أخبر به القرآن والسنة، يبعث الله الخلق ويحاسبهم ويجازي كل نفس."),
   ("بماذا تكون النجاة يوم القيامة؟", "بالإيمان والعمل الصالح والتقوى، لا بالمال والنسب والجاه."),
   ("كيف تستعد المرأة للقيامة؟", "بالفرائض وترك المحرمات والإحسان والتوبة والدعاء والصدقة."),
  ],
  "summary": "القيامة حق فيه أهوال، والنجاة بالإيمان والعمل والتقوى، والمرأة تخاف وترجو، وتستعد بالطاعة والإحسان."
 },
 "es": {
  "title": "La mujer y los horrores de la Resurrección",
  "intro": "La Resurrección es día inmenso con horrores; la mujer cree, se prepara y sabe que obra buena, verdad y piedad salvan el día en que no valen dinero ni hijos.",
  "secs": [
   ("Realidad", ["La Resurrección es verdad anunciada por Corán y Sunna; Dios resucita, juzga y recompensa a cada alma por lo que hizo."], ("Corán 99:7", "Quien hace bien del peso de un átomo lo verá.")),
   ("Horrores", ["Hay soplo del cuerno, reunión, presentación, juicio, puente, intercesión y recompensa."]),
   ("Salvación", ["Se salva con fe, obra buena y piedad, no con dinero, linaje ni posición."], ("Corán 26:88", "Día en que no valen dinero ni hijos, sino quien llega con corazón sano.")),
   ("Miedo y esperanza", ["Teme los horrores y obra, y espera la misericordia sin desesperar; el creyente está entre miedo y esperanza."]),
   ("Preparación", ["Cumple obligaciones, deja prohibido, hace bien, se arrepiente, suplica, da caridad y tiene buen carácter."]),
   ("Efecto", ["Creer en la Resurrección la hace responsable en obra y palabra, bondadosa y preparada para el encuentro con Dios."]),
  ],
  "qa": [
   ("¿Qué es la Resurrección?", "Verdad anunciada por Corán y Sunna; Dios resucita, juzga y recompensa."),
   ("¿Con qué se salva?", "Con fe, obra buena y piedad, no con dinero, linaje ni posición."),
   ("¿Cómo se prepara?", "Con obligaciones, dejando prohibido, bien, arrepentimiento, súplica y caridad."),
  ],
  "summary": "La Resurrección es verdad con horrores; se salva con fe, obra y piedad; la mujer teme y espera, y se prepara con obediencia y bondad."
 },
 "pt": {
  "title": "A mulher e os horrores da Ressurreição",
  "intro": "A Ressurreição é dia imenso com horrores; a mulher crê, se prepara e sabe que obra boa, verdade e piedade salvam o dia em que não valem dinheiro nem filhos.",
  "secs": [
   ("Realidade", ["A Ressurreição é verdade anunciada por Corão e Sunna; Deus ressuscita, julga e recompensa cada alma pelo que fez."], ("Corão 99:7", "Quem faz bem do peso de um átomo o verá.")),
   ("Horrores", ["Há sopro da trombeta, reunião, apresentação, juízo, ponte, intercessão e recompensa."]),
   ("Salvação", ["Se salva com fé, obra boa e piedade, não com dinheiro, linhagem nem posição."], ("Corão 26:88", "Dia em que não valem dinheiro nem filhos, senão quem chega com coração são.")),
   ("Medo e esperança", ["Teme os horrores e obra, e espera a misericórdia sem desesperar; o crente está entre medo e esperança."]),
   ("Preparação", ["Cumpre obrigações, deixa o proibido, faz bem, se arrepende, suplica, dá caridade e tem bom caráter."]),
   ("Efeito", ["Crer na Ressurreição a torna responsável em obra e palavra, bondosa e preparada para o encontro com Deus."]),
  ],
  "qa": [
   ("O que é a Ressurreição?", "Verdade anunciada por Corão e Sunna; Deus ressuscita, julga e recompensa."),
   ("Com o que se salva?", "Com fé, obra boa e piedade, não com dinheiro, linhagem nem posição."),
   ("Como se prepara?", "Com obrigações, deixando o proibido, bem, arrependimento, súplica e caridade."),
  ],
  "summary": "A Ressurreição é verdade com horrores; se salva com fé, obra e piedade; a mulher teme e espera, e se prepara com obediência e bondade."
 }
},
{
 "n": 115,
 "ar": {
  "title": "المرأة والحساب",
  "intro": "كل نفس ستُحاسب يوم القيامة، والمرأة المسلمة تعلم أن الحساب عدل، فتحاسب نفسها في الدنيا، وتعمل بما ينجيها، وتتوب من التقصير.",
  "secs": [
   ("حقيقة الحساب", ["يحاسب الله الخلق على أعمالهم، خيرها وشرها، ولا يظلم مثقال ذرة، والصحائف تنشر فيقرأ كل ما عمل."], ("الكهف 49", "ووضع الكتاب فترى المجرمين مشفقين مما فيه.")),
   ("أنواع الحساب", ["من الناس من يحاسب حسابًا يسيرًا فيدخل الجنة، ومن يناقش الحساب يعذب، والله عدل رحيم."]),
   ("محاسبة النفس", ["تحاسب المرأة نفسها كل يوم، وتسأل: ماذا قدمت؟ وتستغفر من التقصير، وتصلح ما أفسدت."]),
   ("الحساب على الصغائر", ["لا تستصغر المرأة الصغيرة، فالحسنات تجمع والسيئات تجمع، والموازين دقيقة، والله لا يضيع عملًا."]),
   ("الرحمة", ["الحساب لا ينافي الرحمة، فالله يغفر لمن تاب، ويضاعف الحسنات، ويعفو عن كثير، والرجاء في رحمته."]),
   ("الأثر", ["الإيمان بالحساب يجعل المرأة دقيقة في عملها، محسنة في قولها، سريعة في التوبة، بعيدة عن الظلم."]),
  ],
  "qa": [
   ("ما حقيقة الحساب؟", "يحاسب الله الخلق على أعمالهم، ولا يظلم مثقال ذرة، والصحائف تنشر."),
   ("كيف تحاسب المرأة نفسها؟", "بمراجعة يومية: ماذا قدمت؟ وتستغفر وتصلح ما أفسدت."),
   ("هل الحساب ينافي الرحمة؟", "لا، فالله يغفر لمن تاب ويضاعف الحسنات ويعفو عن كثير."),
  ],
  "summary": "كل نفس محاسبة، والحساب عدل، والمرأة تحاسب نفسها وتتوب وتعمل، وتعلم أن الله يغفر ويتجاوز، فتكون دقيقة محسنة."
 },
 "es": {
  "title": "La mujer y el juicio",
  "intro": "Toda alma será juzgada; la mujer sabe que el juicio es justo, se evalúa en el mundo, obra para salvarse y se arrepiente de faltas.",
  "secs": [
   ("Realidad", ["Dios juzga a la creación por sus obras, bien y mal, sin injusticia de un átomo; las hojas se extienden y cada uno lee."], ("Corán 18:49", "Se pone el libro y ves a los culpables temerosos.")),
   ("Tipos", ["Hay quien es juzgado con facilidad y entra al Paraíso, y quien es discutido es castigado; Dios es justo y misericordioso."]),
   ("Autoexamen", ["Se evalúa cada día: ¿qué presenté? Pide perdón por faltas y repara lo que dañó."]),
   ("Menudencias", ["No menosprecia lo pequeño: buenas obras se acumulan y malas también, y las balanzas son precisas."]),
   ("Misericordia", ["El juicio no contradice la misericordia: Dios perdona al que se arrepiente, multiplica buenas y perdona mucho."]),
   ("Efecto", ["Creer en el juicio la hace precisa en obra, buena en palabra, rápida en arrepentirse y lejos de injusticia."]),
  ],
  "qa": [
   ("¿Qué es el juicio?", "Dios juzga a la creación por sus obras sin injusticia, y las hojas se extienden."),
   ("¿Cómo se evalúa la mujer?", "Con revisión diaria: qué presentó; pide perdón y repara."),
   ("¿Contradice la misericordia?", "No, Dios perdona al arrepentido, multiplica buenas y perdona mucho."),
  ],
  "summary": "Toda alma es juzgada con justicia; la mujer se evalúa, se arrepiente y obra, y sabe que Dios perdona y perdona mucho."
 },
 "pt": {
  "title": "A mulher e o juízo",
  "intro": "Toda alma será julgada; a mulher sabe que o juízo é justo, se avalia no mundo, obra para se salvar e se arrepende de faltas.",
  "secs": [
   ("Realidade", ["Deus julga a criação por suas obras, bem e mal, sem injustiça de um átomo; as folhas se estendem e cada um lê."], ("Corão 18:49", "Põe-se o livro e vês os culpados temerosos.")),
   ("Tipos", ["Há quem é julgado com facilidade e entra no Paraíso, e quem é discutido é castigado; Deus é justo e misericordioso."]),
   ("Autoexame", ["Se avalia cada dia: o que apresentei? Pede perdão por faltas e repara o que danificou."]),
   ("Minúcias", ["Não menospreza o pequeno: boas obras se acumulam e más também, e as balanças são precisas."]),
   ("Misericórdia", ["O juízo não contradiz a misericórdia: Deus perdoa quem se arrepende, multiplica boas e perdoa muito."]),
   ("Efeito", ["Crer no juízo a torna precisa na obra, boa na palavra, rápida no arrependimento e longe de injustiça."]),
  ],
  "qa": [
   ("O que é o juízo?", "Deus julga a criação por suas obras sem injustiça, e as folhas se estendem."),
   ("Como se avalia a mulher?", "Com revisão diária: o que apresentou; pede perdão e repara."),
   ("Contradiz a misericórdia?", "Não, Deus perdoa o arrependido, multiplica boas e perdoa muito."),
  ],
  "summary": "Toda alma é julgada com justiça; a mulher se avalia, se arrepende e obra, e sabe que Deus perdoa e perdoa muito."
 }
},
{
 "n": 116,
 "ar": {
  "title": "المرأة والصراط",
  "intro": "الصراط جسر على جهنم يعبره الناس بحسب أعمالهم، والمرأة المسلمة تؤمن به وتسأل الله السلامة، وتعمل ما يعينها على العبور.",
  "secs": [
   ("معنى الصراط", ["الصراط جسر مضروب على متن جهنم، يعبره المؤمنون إلى الجنة، ويتفاوت الناس في سرعة العبور بحسب أعمالهم."]),
   ("العبور", ["منهم من يمر كالبرق، ومنهم كالريح، ومنهم كالطير، ومنهم من يزحف، وكل بحسب عمله وإخلاصه."], ("البخاري", "ثم يضرب الجسر على جهنم.")),
   ("النجاة", ["النجاة على الصراط بالإيمان والعمل الصالح والصدق والتقوى، ومن زل فبذنوبه، والله يغفر لمن يشاء."]),
   ("الخوف", ["يخاف المؤمن من الصراط فيعمل، ويسأل الله الثبات والسلامة، ولا يغتر بعمله، بل يرجو رحمة الله."]),
   ("الدعاء", ["يدعو المسلم: اللهم أجرني من النار، ويسأل الله أن يثبته على الصراط، ويكثر من الطاعات."]),
   ("الأثر", ["الإيمان بالصراط يجعل المرأة عاملة بجد، تترك الظلم، وتحسن إلى الناس، وتستعد للقاء الله."]),
  ],
  "qa": [
   ("ما معنى الصراط؟", "جسر على جهنم يعبره الناس إلى الجنة بحسب أعمالهم."),
   ("من ينجو على الصراط؟", "من آمن وعمل صالحًا واتقى الله، والله يغفر لمن يشاء."),
   ("كيف تستعد المرأة للصراط؟", "بالعمل الصالح والدعاء والخوف والرجاء، وترك الظلم والإحسان."),
  ],
  "summary": "الصراط جسر على جهنم، والعبور بحسب الأعمال، والنجاة بالإيمان والعمل، والمرأة تعمل وتدعو وتخاف وترجو."
 },
 "es": {
  "title": "La mujer y el puente",
  "intro": "El puente (sirat) está sobre el infierno y se cruza según las obras; la mujer cree, pide a Dios seguridad y obra para pasarlo.",
  "secs": [
   ("Significado", ["Es un puente extendido sobre el infierno; los creyentes lo cruzan al Paraíso, y la gente varía en velocidad según sus obras."]),
   ("Cruce", ["Hay quien pasa como el rayo, como el viento, como el pájaro, y quien se arrastra; cada uno según su obra y sinceridad."], ("Bujari", "Luego se tiende el puente sobre el infierno.")),
   ("Salvación", ["Se salva con fe, obra buena, verdad y piedad; quien resbala es por su pecado, y Dios perdona a quien quiere."]),
   ("Miedo", ["El creyente teme el puente y obra, pide firmeza y seguridad, no se confía de su obra sino espera misericordia."]),
   ("Súplica", ["Pide: Oh Dios, sálvame del fuego; pide firmeza en el puente y multiplica obediencias."]),
   ("Efecto", ["Creer en el puente hace obrar con esfuerzo, dejar injusticia, tratar bien y prepararse para el encuentro con Dios."]),
  ],
  "qa": [
   ("¿Qué es el puente?", "Un puente sobre el infierno que se cruza al Paraíso según las obras."),
   ("¿Quién se salva?", "Quien cree, obra bien y teme a Dios; Él perdona a quien quiere."),
   ("¿Cómo se prepara la mujer?", "Con obra buena, súplica, miedo y esperanza, dejando injusticia y haciendo bien."),
  ],
  "summary": "El puente está sobre el infierno y se cruza según obras; se salva con fe y obra; la mujer obra, suplica, teme y espera."
 },
 "pt": {
  "title": "A mulher e a ponte",
  "intro": "A ponte (sirat) está sobre o inferno e se cruza conforme as obras; a mulher crê, pede a Deus segurança e obra para passá-la.",
  "secs": [
   ("Significado", ["É uma ponte estendida sobre o inferno; os crentes a cruzam ao Paraíso, e as pessoas variam em velocidade conforme suas obras."]),
   ("Cruzamento", ["Há quem passa como o raio, como o vento, como o pássaro, e quem se arrasta; cada um conforme sua obra e sinceridade."], ("Bujari", "Depois se estende a ponte sobre o inferno.")),
   ("Salvação", ["Se salva com fé, obra boa, verdade e piedade; quem escorrega é por seu pecado, e Deus perdoa a quem quer."]),
   ("Medo", ["O crente teme a ponte e obra, pede firmeza e segurança, não se confia de sua obra mas espera misericórdia."]),
   ("Súplica", ["Pede: Ó Deus, salva-me do fogo; pede firmeza na ponte e multiplica obediências."]),
   ("Efeito", ["Crer na ponte faz obrar com esforço, deixar injustiça, tratar bem e se preparar para o encontro com Deus."]),
  ],
  "qa": [
   ("O que é a ponte?", "Uma ponte sobre o inferno que se cruza ao Paraíso conforme as obras."),
   ("Quem se salva?", "Quem crê, obra bem e teme a Deus; Ele perdoa a quem quer."),
   ("Como se prepara a mulher?", "Com obra boa, súplica, medo e esperança, deixando injustiça e fazendo bem."),
  ],
  "summary": "A ponte está sobre o inferno e se cruza conforme obras; se salva com fé e obra; a mulher obra, suplica, teme e espera."
 }
},
{
 "n": 117,
 "ar": {
  "title": "المرأة والجنة: نعيمها وأهلها",
  "intro": "الجنة دار النعيم التي وعد الله بها المؤمنين، والمرأة المسلمة تعمل لها وتشتاق إليها، وتعلم أن نعيمها لا يزول ولا ينفد.",
  "secs": [
   ("وصف الجنة", ["الجنة دار نعيم أعدها الله للمتقين، فيها ما لا عين رأت ولا أذن سمعت ولا خطر على قلب بشر."], ("السجدة 17", "فلا تعلم نفس ما أخفي لهم من قرة أعين.")),
   ("أهل الجنة", ["يدخلها المؤمنون برحمة الله، وهم فيها خالدون، لا يمرضون ولا يهرمون ولا يموتون، ويرون ربهم."]),
   ("نعيمها", ["في الجنة أنهار وقصور وثمار وحور، وأعظم نعيمها رضوان الله ورؤيته، والسلامة من النار."]),
   ("النساء في الجنة", ["المرأة المؤمنة تدخل الجنة وتنعم فيها، وتكون مع أهلها، وتنال ما تشتهي، والله يجزيهن بأعمالهن."]),
   ("العمل لها", ["الجنة لا تنال بالتمني، بل بالإيمان والعمل الصالح والتقوى، والمرأة تجتهد في الطاعة وتترك المعاصي."]),
   ("الأثر", ["الشوق إلى الجنة يجعل المرأة تصبر على الدنيا، وتعمل للآخرة، وتترك ما يغضب الله، وترجو رحمته."]),
  ],
  "qa": [
   ("ما وصف الجنة؟", "دار نعيم أعدها الله للمتقين، فيها ما لا عين رأت ولا أذن سمعت."),
   ("كيف تدخل المرأة الجنة؟", "برحمة الله والإيمان والعمل الصالح والتقوى."),
   ("ما أعظم نعيم الجنة؟", "رضوان الله ورؤيته والسلامة من النار."),
  ],
  "summary": "الجنة دار نعيم لا ينفد، وأهلها المؤمنون خالدون، والمرأة تعمل لها بالإيمان والطاعة وتشتاق إليها وتصبر على الدنيا."
 },
 "es": {
  "title": "La mujer y el Paraíso: su gozo y su gente",
  "intro": "El Paraíso es casa de gozo prometida a los creyentes; la mujer obra por él, lo anhela y sabe que su gozo no termina ni se agota.",
  "secs": [
   ("Descripción", ["Es casa de gozo preparada para los piadosos, con lo que ojo no vio, oído no oyó ni corazón imaginó."], ("Corán 32:17", "Nadie sabe lo que se ocultó para ellos de consuelo.")),
   ("Su gente", ["Entran los creyentes por misericordia de Dios, allí son inmortales, no enferman ni envejecen ni mueren, y ven a su Señor."]),
   ("Gozo", ["Ríos, palacios, frutos y huríes; el mayor gozo es el agrado de Dios, Su visión y la salvación del fuego."]),
   ("Mujeres", ["La mujer creyente entra y goza, está con su familia y alcanza lo que desea; Dios las recompensa por sus obras."]),
   ("Obrar", ["No se alcanza con deseos, sino con fe, obra buena y piedad; se esfuerza en obediencia y deja pecados."]),
   ("Efecto", ["El anhelo del Paraíso la hace paciente en el mundo, obrar para la otra vida, dejar lo que enoja a Dios y esperar misericordia."]),
  ],
  "qa": [
   ("¿Cómo es el Paraíso?", "Casa de gozo preparada para los piadosos, con lo que ojo no vio ni oído oyó."),
   ("¿Cómo entra la mujer?", "Por misericordia de Dios, fe, obra buena y piedad."),
   ("¿Cuál es el mayor gozo?", "El agrado de Dios, Su visión y la salvación del fuego."),
  ],
  "summary": "El Paraíso es casa de gozo eterno; su gente son los creyentes inmortales; la mujer obra por él con fe y obediencia y anhela su encuentro."
 },
 "pt": {
  "title": "A mulher e o Paraíso: seu gozo e sua gente",
  "intro": "O Paraíso é casa de gozo prometida aos crentes; a mulher obra por ele, o anseia e sabe que seu gozo não termina nem se esgota.",
  "secs": [
   ("Descrição", ["É casa de gozo preparada para os piedosos, com o que olho não viu, ouvido não ouviu nem coração imaginou."], ("Corão 32:17", "Ninguém sabe o que se ocultou para eles de consolo.")),
   ("Sua gente", ["Entram os crentes por misericórdia de Deus, lá são imortais, não adoecem nem envelhecem nem morrem, e veem seu Senhor."]),
   ("Gozo", ["Rios, palácios, frutos e huris; o maior gozo é o agrado de Deus, Sua visão e a salvação do fogo."]),
   ("Mulheres", ["A mulher crente entra e goza, está com sua família e alcança o que deseja; Deus as recompensa por suas obras."]),
   ("Obrar", ["Não se alcança com desejos, mas com fé, obra boa e piedade; se esforça na obediência e deixa pecados."]),
   ("Efeito", ["O anseio do Paraíso a torna paciente no mundo, obrar para a outra vida, deixar o que enoja Deus e esperar misericórdia."]),
  ],
  "qa": [
   ("Como é o Paraíso?", "Casa de gozo preparada para os piedosos, com o que olho não viu nem ouvido ouviu."),
   ("Como entra a mulher?", "Por misericórdia de Deus, fé, obra boa e piedade."),
   ("Qual é o maior gozo?", "O agrado de Deus, Sua visão e a salvação do fogo."),
  ],
  "summary": "O Paraíso é casa de gozo eterno; sua gente são os crentes imortais; a mulher obra por ele com fé e obediência e anseia seu encontro."
 }
},
{
 "n": 118,
 "ar": {
  "title": "المرأة والشفاعة",
  "intro": "الشفاعة رحمة من الله يوم القيامة، تكون بإذنه لمن يشاء، والمرأة المسلمة تؤمن بها وتعمل لها، وتعلم أن الشفاعة لا تنال بالمعصية والإصرار.",
  "secs": [
   ("معنى الشفاعة", ["الشفاعة سؤال الخير لغيرك يوم القيامة، وتكون بإذن الله لمن ارتضى، ولا تكون بغير إذنه."]),
   ("الشفاعة العظمى", ["أعظم الشفاعة شفاعة النبي ﷺ في الموقف العظيم، ليفصل الله بين الخلق، وهي المقام المحمود."], ("الإسراء 79", "عسى أن يبعثك ربك مقامًا محمودًا.")),
   ("الشفاعة لأهل الكبائر", ["يشفع النبي ﷺ لأهل الكبائر من أمته، والشفاعة لا تكون لمن أشرك بالله، بل لأهل التوحيد."]),
   ("العمل لها", ["تسعى المرأة للشفاعة بالإيمان والتوحيد وطاعة الله، وترك الشرك والكبائر، والتوبة من الذنوب."]),
   ("الشفاعة بين الناس", ["يتشفع المؤمنون بعضهم لبعض في الدنيا، وشفاعة الآخرة بإذن الله، ولا يجوز الطلب من الأموات."]),
   ("الأثر", ["الإيمان بالشفاعة يملأ القلب رجاءً، ويدفع إلى التوحيد والطاعة، ويمنع من الإصرار على المعصية."]),
  ],
  "qa": [
   ("ما معنى الشفاعة؟", "سؤال الخير لغيرك يوم القيامة بإذن الله لمن ارتضى."),
   ("ما أعظم الشفاعة؟", "شفاعة النبي ﷺ في الموقف العظيم، وهي المقام المحمود."),
   ("كيف تسعى المرأة للشفاعة؟", "بالإيمان والتوحيد والطاعة وترك الشرك والكبائر والتوبة."),
  ],
  "summary": "الشفاعة رحمة بإذن الله، وأعظمها شفاعة النبي ﷺ، والمرأة تسعى لها بالتوحيد والطاعة والتوبة، وترجو رحمة الله."
 },
 "es": {
  "title": "La mujer y la intercesión",
  "intro": "La intercesión es misericordia de Dios en la Resurrección, con Su permiso a quien quiere; la mujer cree, obra por ella y sabe que no se alcanza con pecado y obstinación.",
  "secs": [
   ("Significado", ["Es pedir bien para otro en la Resurrección, con permiso de Dios y para quien Él acepta, y no sin Su permiso."]),
   ("La mayor", ["La mayor intercesión es la del Profeta en la gran situación, para que Dios juzgue a la creación; es la estación alabada."], ("Corán 17:79", "Quizá tu Señor te envíe a una estación alabada.")),
   ("Por los pecadores", ["El Profeta intercede por los pecadores graves de su comunidad; no hay intercesión para quien asocia a Dios, sino para los monoteístas."]),
   ("Obrar", ["Busca la intercesión con fe, monoteísmo y obediencia, dejando asociación y pecados graves, y arrepintiéndose."]),
   ("Entre la gente", ["Los creyentes interceden en el mundo; la del más allá es con permiso de Dios, y no se pide a los muertos."]),
   ("Efecto", ["Creer en la intercesión llena el corazón de esperanza, impulsa al monoteísmo y obediencia y evita persistir en el pecado."]),
  ],
  "qa": [
   ("¿Qué es la intercesión?", "Pedir bien para otro en la Resurrección con permiso de Dios y para quien acepta."),
   ("¿Cuál es la mayor?", "La del Profeta en la gran situación, la estación alabada."),
   ("¿Cómo la busca la mujer?", "Con fe, monoteísmo, obediencia, dejando asociación y pecados y arrepintiéndose."),
  ],
  "summary": "La intercesión es misericordia con permiso de Dios; la mayor es la del Profeta; la mujer la busca con monoteísmo, obediencia y arrepentimiento."
 },
 "pt": {
  "title": "A mulher e a intercessão",
  "intro": "A intercessão é misericórdia de Deus na Ressurreição, com Sua permissão a quem quer; a mulher crê, obra por ela e sabe que não se alcança com pecado e obstinação.",
  "secs": [
   ("Significado", ["É pedir bem para outro na Ressurreição, com permissão de Deus e para quem Ele aceita, e não sem Sua permissão."]),
   ("A maior", ["A maior intercessão é a do Profeta na grande situação, para que Deus julgue a criação; é a estação louvada."], ("Corão 17:79", "Talvez teu Senhor te envie a uma estação louvada.")),
   ("Pelos pecadores", ["O Profeta intercede pelos pecadores graves de sua comunidade; não há intercessão para quem associa a Deus, mas para os monoteístas."]),
   ("Obrar", ["Busca a intercessão com fé, monoteísmo e obediência, deixando associação e pecados graves, e se arrependendo."]),
   ("Entre as pessoas", ["Os crentes intercedem no mundo; a do além é com permissão de Deus, e não se pede aos mortos."]),
   ("Efeito", ["Crer na intercessão enche o coração de esperança, impulsiona ao monoteísmo e obediência e evita persistir no pecado."]),
  ],
  "qa": [
   ("O que é a intercessão?", "Pedir bem para outro na Ressurreição com permissão de Deus e para quem aceita."),
   ("Qual é a maior?", "A do Profeta na grande situação, a estação louvada."),
   ("Como a busca a mulher?", "Com fé, monoteísmo, obediência, deixando associação e pecados e se arrependendo."),
  ],
  "summary": "A intercessão é misericórdia com permissão de Deus; a maior é a do Profeta; a mulher a busca com monoteísmo, obediência e arrependimento."
 }
},
{
 "n": 119,
 "ar": {
  "title": "المرأة والاستعداد للآخرة",
  "intro": "الدنيا مزرعة الآخرة، والمرأة العاقلة تستعد للقاء الله بالعمل الصالح والتوبة وحسن الخلق، وتوازن بين دنياها وآخرتها.",
  "secs": [
   ("الدنيا مزرعة", ["الدنيا دار عمل والآخرة دار جزاء، فمن زرع خيرًا حصد خيرًا، ومن زرع شرًّا ندم، والعمل بالنية الصالحة."]),
   ("الاستعداد", ["تستعد المرأة بأداء الفرائض، وترك المحرمات، والتوبة، ورد الحقوق، والوصية، والإحسان إلى الناس."]),
   ("التوازن", ["لا تهمل المرأة دنياها ولا آخرتها، بل تعمل لدنياها كأنها تعيش أبدًا، ولآخرتها كأنها تموت غدًا."]),
   ("الإخلاص", ["الأعمال بالنيات، فإذا احتسبت المرأة خدمة بيتها وتربية أبنائها وعملها صارت عبادة، وارتفعت درجاتها."]),
   ("الصحبة", ["تصحب المرأة الصالحات، وتبتعد عن رفقاء السوء، وتجعل من حولها يعينها على الطاعة."]),
   ("الدعاء", ["تدعو المرأة بالثبات وحسن الخاتمة، وتكثر من الاستغفار، وتسأل الله الجنة وتستعيذ من النار."]),
  ],
  "qa": [
   ("كيف تستعد المرأة للآخرة؟", "بالفرائض وترك المحرمات والتوبة ورد الحقوق والوصية والإحسان."),
   ("كيف توازن بين الدنيا والآخرة؟", "تعمل لدنياها بجد ولآخرتها بطاعة، ولا تهمل واحدة على حساب الأخرى."),
   ("ما أثر النية الصالحة؟", "تحول الأعمال المباحة إلى عبادة، وترفع الدرجات."),
  ],
  "summary": "الدنيا مزرعة الآخرة، والمرأة تستعد بالعمل والتوبة والإحسان، وتوازن بين الدنيا والآخرة، وتحتسب أعمالها وتدعو بالثبات."
 },
 "es": {
  "title": "La mujer y la preparación para la otra vida",
  "intro": "El mundo es siembra de la otra vida; la mujer sensata se prepara para el encuentro con Dios con obra buena, arrepentimiento y buen carácter, y equilibra ambas.",
  "secs": [
   ("Siembra", ["El mundo es casa de obra y la otra vida de recompensa; quien siembra bien cosecha bien, y la obra con buena intención."]),
   ("Preparación", ["Cumple obligaciones, deja prohibido, se arrepiente, repara derechos, testa y hace bien a la gente."]),
   ("Equilibrio", ["No descuida mundo ni otra vida; obra para su mundo como si viviera siempre, y para la otra como si muriera mañana."]),
   ("Sinceridad", ["Las obras por intenciones; si busca a Dios al servir su casa, educar y trabajar, se vuelve adoración y sube grados."]),
   ("Compañía", ["Acompaña a las rectas, deja malas compañías y hace que quienes la rodean le ayuden a obedecer."]),
   ("Súplica", ["Pide firmeza y buen final, multiplica el perdón, pide el Paraíso y se refugia del fuego."]),
  ],
  "qa": [
   ("¿Cómo se prepara la mujer?", "Con obligaciones, dejando prohibido, arrepentimiento, reparación, testamento y bondad."),
   ("¿Cómo equilibra mundo y otra vida?", "Obra con esfuerzo para su mundo y con obediencia para la otra, sin descuidar una."),
   ("¿Qué efecto tiene la buena intención?", "Convierte lo lícito en adoración y eleva grados."),
  ],
  "summary": "El mundo es siembra de la otra vida; la mujer se prepara con obra, arrepentimiento y bondad, equilibra ambas, busca a Dios y pide firmeza."
 },
 "pt": {
  "title": "A mulher e a preparação para a outra vida",
  "intro": "O mundo é semeadura da outra vida; a mulher sensata se prepara para o encontro com Deus com obra boa, arrependimento e bom caráter, e equilibra ambas.",
  "secs": [
   ("Semeadura", ["O mundo é casa de obra e a outra vida de recompensa; quem semeia bem colhe bem, e a obra com boa intenção."]),
   ("Preparação", ["Cumpre obrigações, deixa o proibido, se arrepende, repara direitos, testa e faz bem às pessoas."]),
   ("Equilíbrio", ["Não descuida mundo nem outra vida; obra para seu mundo como se vivesse sempre, e para a outra como se morresse amanhã."]),
   ("Sinceridade", ["As obras por intenções; se busca Deus ao servir sua casa, educar e trabalhar, se torna adoração e sobe graus."]),
   ("Companhia", ["Acompanha as retas, deixa más companhias e faz com que quem a rodeia a ajude a obedecer."]),
   ("Súplica", ["Pede firmeza e bom final, multiplica o perdão, pede o Paraíso e se refugia do fogo."]),
  ],
  "qa": [
   ("Como se prepara a mulher?", "Com obrigações, deixando o proibido, arrependimento, reparação, testamento e bondade."),
   ("Como equilibra mundo e outra vida?", "Obra com esforço para seu mundo e com obediência para a outra, sem descuidar uma."),
   ("Que efeito tem a boa intenção?", "Converte o lícito em adoração e eleva graus."),
  ],
  "summary": "O mundo é semeadura da outra vida; a mulher se prepara com obra, arrependimento e bondade, equilibra ambas, busca a Deus e pede firmeza."
 }
},
{
 "n": 120,
 "ar": {
  "title": "مراجعة المحطة العاشرة",
  "intro": "بعد مائة وعشرين درسًا نراجع الإيمان بالآخرة: الموت وحسن الخاتمة والبرزخ وأهوال القيامة والحساب والصراط والجنة والشفاعة والاستعداد.",
  "secs": [
   ("الموت والبرزخ", ["الموت حق، وحسن الخاتمة توفيق، والبرزخ حياة بين الموت والبعث، فيها سؤال ونعيم أو عذاب."]),
   ("القيامة", ["القيامة حق فيها أهوال، والنجاة بالإيمان والعمل والتقوى، والحساب عدل، والصراط جسر على جهنم."]),
   ("الجنة والشفاعة", ["الجنة دار نعيم لا ينفد، والشفاعة رحمة بإذن الله، وأعظمها شفاعة النبي ﷺ."]),
   ("الاستعداد", ["تستعد المرأة بالفرائض وترك المحرمات والتوبة ورد الحقوق والإحسان والوصية والدعاء."]),
   ("التوازن", ["الدنيا مزرعة الآخرة، والمرأة تعمل لدنياها وآخرتها، وتحتسب أعمالها، ولا تغفل عن آخرتها."]),
   ("خطة", ["تكتب المرأة قائمة أعمال للآخرة: ورد قرآني، صدقة، صلة رحم، توبة، ودعاء بحسن الخاتمة."]),
  ],
  "qa": [
   ("ما أهم ما يجمع المحطة العاشرة؟", "الموت وحسن الخاتمة والبرزخ والقيامة والحساب والصراط والجنة والشفاعة والاستعداد."),
   ("كيف تكون النجاة يوم القيامة؟", "بالإيمان والعمل الصالح والتقوى، لا بالمال والنسب."),
   ("كيف تستعد المرأة للآخرة؟", "بالفرائض وترك المحرمات والتوبة ورد الحقوق والإحسان والدعاء."),
  ],
  "summary": "المحطة العاشرة تجمع الإيمان بالآخرة من الموت إلى الجنة والشفاعة، وتدعو إلى الاستعداد بالعمل والتوبة والتوازن."
 },
 "es": {
  "title": "Repaso de la décima etapa",
  "intro": "Tras ciento veinte lecciones repasamos la fe en la otra vida: muerte, buen final, barzaj, horrores, juicio, puente, Paraíso, intercesión y preparación.",
  "secs": [
   ("Muerte y barzaj", ["La muerte es verdad, el buen final éxito, y el barzaj vida entre muerte y resurrección con pregunta y gozo o castigo."]),
   ("Resurrección", ["Es verdad con horrores; se salva con fe, obra y piedad; el juicio es justo y el puente está sobre el infierno."]),
   ("Paraíso e intercesión", ["El Paraíso es gozo eterno, y la intercesión misericordia con permiso de Dios; la mayor es la del Profeta."]),
   ("Preparación", ["Se prepara con obligaciones, dejando prohibido, arrepentimiento, reparación, bondad, testamento y súplica."]),
   ("Equilibrio", ["El mundo es siembra de la otra vida; obra para ambas, busca a Dios y no olvida su final."]),
   ("Plan", ["Escribe lista de obras para la otra vida: porción coránica, caridad, lazos, arrepentimiento y súplica por buen final."]),
  ],
  "qa": [
   ("¿Qué reúne la décima etapa?", "Muerte, buen final, barzaj, Resurrección, juicio, puente, Paraíso, intercesión y preparación."),
   ("¿Cómo se salva en la Resurrección?", "Con fe, obra buena y piedad, no con dinero ni linaje."),
   ("¿Cómo se prepara la mujer?", "Con obligaciones, dejando prohibido, arrepentimiento, reparación, bondad y súplica."),
  ],
  "summary": "La décima etapa reúne la fe en la otra vida desde la muerte al Paraíso e intercesión, y llama a prepararse con obra, arrepentimiento y equilibrio."
 },
 "pt": {
  "title": "Revisão da décima etapa",
  "intro": "Após cento e vinte lições revisamos a fé na outra vida: morte, bom final, barzakh, horrores, juízo, ponte, Paraíso, intercessão e preparação.",
  "secs": [
   ("Morte e barzakh", ["A morte é verdade, o bom final êxito, e o barzakh vida entre morte e ressurreição com pergunta e gozo ou castigo."]),
   ("Ressurreição", ["É verdade com horrores; se salva com fé, obra e piedade; o juízo é justo e a ponte está sobre o inferno."]),
   ("Paraíso e intercessão", ["O Paraíso é gozo eterno, e a intercessão misericórdia com permissão de Deus; a maior é a do Profeta."]),
   ("Preparação", ["Se prepara com obrigações, deixando o proibido, arrependimento, reparação, bondade, testamento e súplica."]),
   ("Equilíbrio", ["O mundo é semeadura da outra vida; obra para ambas, busca a Deus e não esquece seu fim."]),
   ("Plano", ["Escreve lista de obras para a outra vida: porção corânica, caridade, laços, arrependimento e súplica por bom final."]),
  ],
  "qa": [
   ("O que reúne a décima etapa?", "Morte, bom final, barzakh, Ressurreição, juízo, ponte, Paraíso, intercessão e preparação."),
   ("Como se salva na Ressurreição?", "Com fé, obra boa e piedade, não com dinheiro nem linhagem."),
   ("Como se prepara a mulher?", "Com obrigações, deixando o proibido, arrependimento, reparação, bondade e súplica."),
  ],
  "summary": "A décima etapa reúne a fé na outra vida desde a morte ao Paraíso e intercessão, e chama a se preparar com obra, arrependimento e equilíbrio."
 }
},
]
