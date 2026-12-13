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
 "n": 141,
 "ar": {
  "title": "المرأة والقدوة الحسنة",
  "intro": "القدوة الحسنة مسؤولية عظيمة، فالمرأة المسلمة قدوة في بيتها ومجتمعها، تُعلم بالقول والعمل، وتترك أثرًا طيبًا فيمن حولها.",
  "secs": [
   ("معنى القدوة", ["القدوة أن يقتدي بك غيرك في قولك وفعلك، والمرأة قدوة لأبنائها وأخواتها وجيرانها، فكل تصرف منها رسالة."]),
   ("القدوة في القرآن", ["أمر الله باتباع النبي ﷺ قدوة، وجعل المؤمنين قدوة لبعضهم، فالقدوة الصالحة طريق إصلاح."], ("الأحزاب 21", "لقد كان لكم في رسول الله أسوة حسنة.")),
   ("القدوة في البيت", ["الأم قدوة لأبنائها في الصلاة والصدق والأمانة، وإذا رأت الابنة أمها تصلي وتقرأ القرآن اقتدت بها."]),
   ("القدوة في العمل", ["تكون المرأة قدوة في عملها بالأمانة والإتقان والأخلاق، فيحترمها الناس ويتعلمون منها."]),
   ("شروط القدوة", ["الصدق، والثبات، والتواضع، والاعتراف بالخطأ، والإصلاح، فلا قدوة بلا صدق."]),
   ("الأثر", ["القدوة الحسنة تربي أجيالًا، وتصلح المجتمع، وتكون صدقة جارية لمن أحسن الاقتداء."]),
  ],
  "qa": [
   ("ما معنى القدوة الحسنة؟", "أن يقتدي بك غيرك في قولك وفعلك، فتكون رسالة طيبة."),
   ("كيف تكون المرأة قدوة في البيت؟", "بالصلاة والصدق والأمانة والقرآن أمام أبنائها."),
   ("ما شروط القدوة؟", "الصدق والثبات والتواضع والاعتراف بالخطأ والإصلاح."),
  ],
  "summary": "القدوة الحسنة مسؤولية، والمرأة قدوة في بيتها وعملها، تعلم بالقول والعمل، وتترك أثرًا طيبًا بصدقها وثباتها."
 },
 "es": {
  "title": "La mujer y el buen ejemplo",
  "intro": "El buen ejemplo es gran responsabilidad; la mujer es modelo en su hogar y sociedad, enseña con palabra y obra y deja buena huella.",
  "secs": [
   ("Significado", ["Ser ejemplo es que otros te imiten en palabra y obra; la mujer es modelo para hijos, hermanas y vecinas."]),
   ("En el Corán", ["Dios ordenó seguir al Profeta como ejemplo e hizo a los creyentes modelos; el buen ejemplo es camino de reforma."], ("Corán 33:21", "En el Mensajero de Dios tenéis un bello ejemplo.")),
   ("En el hogar", ["La madre es modelo en oración, verdad y honestidad; si la hija la ve orar y leer el Corán, la imita."]),
   ("En el trabajo", ["Es ejemplo con honestidad, perfección y ética; la gente la respeta y aprende de ella."]),
   ("Condiciones", ["Verdad, firmeza, humildad, reconocer errores y corregir; no hay ejemplo sin verdad."]),
   ("Efecto", ["El buen ejemplo educa generaciones, reforma la sociedad y es caridad continua."]),
  ],
  "qa": [
   ("¿Qué es el buen ejemplo?", "Que otros te imiten en palabra y obra, siendo un mensaje bueno."),
   ("¿Cómo es modelo en el hogar?", "Con oración, verdad, honestidad y Corán ante sus hijos."),
   ("¿Cuáles son sus condiciones?", "Verdad, firmeza, humildad, reconocer errores y corregir."),
  ],
  "summary": "El buen ejemplo es responsabilidad; la mujer es modelo en hogar y trabajo, enseña con palabra y obra y deja buena huella con verdad y firmeza."
 },
 "pt": {
  "title": "A mulher e o bom exemplo",
  "intro": "O bom exemplo é grande responsabilidade; a mulher é modelo em seu lar e sociedade, ensina com palavra e obra e deixa boa marca.",
  "secs": [
   ("Significado", ["Ser exemplo é que outros te imitem em palavra e obra; a mulher é modelo para filhos, irmãs e vizinhas."]),
   ("No Corão", ["Deus ordenou seguir o Profeta como exemplo e fez os crentes modelos; o bom exemplo é caminho de reforma."], ("Corão 33:21", "No Mensageiro de Deus tendes um belo exemplo.")),
   ("No lar", ["A mãe é modelo em oração, verdade e honestidade; se a filha a vê orar e ler o Corão, a imita."]),
   ("No trabalho", ["É exemplo com honestidade, perfeição e ética; as pessoas a respeitam e aprendem dela."]),
   ("Condições", ["Verdade, firmeza, humildade, reconhecer erros e corrigir; não há exemplo sem verdade."]),
   ("Efeito", ["O bom exemplo educa gerações, reforma a sociedade e é caridade contínua."]),
  ],
  "qa": [
   ("O que é o bom exemplo?", "Que outros te imitem em palavra e obra, sendo uma mensagem boa."),
   ("Como é modelo no lar?", "Com oração, verdade, honestidade e Corão diante dos filhos."),
   ("Quais são suas condições?", "Verdade, firmeza, humildade, reconhecer erros e corrigir."),
  ],
  "summary": "O bom exemplo é responsabilidade; a mulher é modelo no lar e trabalho, ensina com palavra e obra e deixa boa marca com verdade e firmeza."
 }
},
{
 "n": 142,
 "ar": {
  "title": "المرأة والإصلاح بين الناس",
  "intro": "الإصلاح بين الناس من أعظم القربات، والمرأة الحكيمة تجمع القلوب، وتطفئ الفتن، وتصلح ذات البين بالكلمة الطيبة والعدل.",
  "secs": [
   ("فضل الإصلاح", ["الإصلاح بين الناس أفضل من كثير من الصدقات، وهو سبب لمحبة الله ونزول الرحمة."], ("النساء 114", "لا خير في كثير من نجواهم إلا من أمر بصدقة أو معروف أو إصلاح بين الناس.")),
   ("وسائل الإصلاح", ["تصلح المرأة بالكلمة الطيبة، والاستماع للطرفين، والعدل، والدعاء، وإخماد الغضب."]),
   ("الإصلاح في الأسرة", ["تصلح بين زوجها وأهله، وبين أبنائها، وبين جاراتها، بحكمة وصبر وعدم تحيز."]),
   ("الحذر من الفتنة", ["تحذر أن تتحول كلماتها إلى نقل كلام يزيد الشر، فالإصلاح غير النميمة."]),
   ("النية", ["تخلص المرأة النية لله في الإصلاح، ولا تريد رياء ولا سمعة، بل جمع القلوب."]),
   ("الأثر", ["الإصلاح يبني مجتمعًا متماسكًا، ويقرب القلوب، وينال صاحبه أجرًا عظيمًا."]),
  ],
  "qa": [
   ("ما فضل الإصلاح بين الناس؟", "أفضل من كثير من الصدقات، وسبب لمحبة الله ونزول الرحمة."),
   ("كيف تصلح المرأة بين الناس؟", "بالكلمة الطيبة والاستماع والعدل والدعاء وإخماد الغضب."),
   ("ما الفرق بين الإصلاح والنميمة؟", "الإصلاح يجمع القلوب ويطفئ الشر، والنميمة تنقل الكلام وتزيد الفتنة."),
  ],
  "summary": "الإصلاح بين الناس قربة عظيمة، والمرأة تصلح بالكلمة الطيبة والعدل والحكمة، وتجمع القلوب وتحذر النميمة."
 },
 "es": {
  "title": "La mujer y la reconciliación entre la gente",
  "intro": "Reconciliar a la gente es de las mejores obras; la mujer sabia une corazones, apaga conflictos y repara relaciones con buena palabra y justicia.",
  "secs": [
   ("Mérito", ["Reconciliar es mejor que muchas caridades y causa amor de Dios y descenso de misericordia."], ("Corán 4:114", "No hay bien en muchas de sus confidencias sino en quien ordena caridad, bien o reconciliación.")),
   ("Medios", ["Repara con buena palabra, escuchar a ambos, justicia, súplica y apagar la ira."]),
   ("En la familia", ["Reconcilia entre su esposo y su familia, entre sus hijos y vecinas, con sabiduría y paciencia sin parcialidad."]),
   ("Cuidado", ["Cuida que sus palabras no se vuelvan chisme que aumente el mal; reconciliar no es chismear."]),
   ("Intención", ["Sincera la intención para Dios, sin ostentación ni fama, solo unir corazones."]),
   ("Efecto", ["Construye sociedad unida, acerca corazones y da gran recompensa."]),
  ],
  "qa": [
   ("¿Cuál es el mérito de reconciliar?", "Mejor que muchas caridades y causa amor de Dios y misericordia."),
   ("¿Cómo reconcilia la mujer?", "Con buena palabra, escucha, justicia, súplica y apagar la ira."),
   ("¿Cuál es la diferencia con el chisme?", "Reconciliar une corazones y apaga el mal; el chisme transmite palabras y aumenta conflicto."),
  ],
  "summary": "Reconciliar es gran obra; la mujer repara con buena palabra, justicia y sabiduría, une corazones y evita el chisme."
 },
 "pt": {
  "title": "A mulher e a reconciliação entre as pessoas",
  "intro": "Reconciliar as pessoas é das melhores obras; a mulher sábia une corações, apaga conflitos e repara relações com boa palavra e justiça.",
  "secs": [
   ("Mérito", ["Reconciliar é melhor que muitas caridades e causa amor de Deus e descida de misericórdia."], ("Corão 4:114", "Não há bem em muitas de suas confidências senão em quem ordena caridade, bem ou reconciliação.")),
   ("Meios", ["Repara com boa palavra, ouvir ambos, justiça, súplica e apagar a ira."]),
   ("Na família", ["Reconcilia entre o esposo e sua família, entre os filhos e vizinhas, com sabedoria e paciência sem parcialidade."]),
   ("Cuidado", ["Cuida que suas palavras não virem fofoca que aumente o mal; reconciliar não é fofocar."]),
   ("Intenção", ["Sincera a intenção para Deus, sem ostentação nem fama, só unir corações."]),
   ("Efeito", ["Constrói sociedade unida, aproxima corações e dá grande recompensa."]),
  ],
  "qa": [
   ("Qual é o mérito de reconciliar?", "Melhor que muitas caridades e causa amor de Deus e misericórdia."),
   ("Como a mulher reconcilia?", "Com boa palavra, escuta, justiça, súplica e apagar a ira."),
   ("Qual é a diferença com a fofoca?", "Reconciliar une corações e apaga o mal; a fofoca transmite palavras e aumenta conflito."),
  ],
  "summary": "Reconciliar é grande obra; a mulher repara com boa palavra, justiça e sabedoria, une corações e evita a fofoca."
 }
},
{
 "n": 143,
 "ar": {
  "title": "المرأة والدعوة بالحكمة",
  "intro": "الدعوة إلى الله بالحكمة مسؤولية مشتركة، والمرأة تدعو بلسانها وحالها، وتراعي الحكمة والموعظة الحسنة والرفق.",
  "secs": [
   ("فضل الدعوة", ["الدعوة إلى الله من أعظم الأعمال، ومن دل على خير فله مثل أجر فاعله."], ("النحل 125", "ادع إلى سبيل ربك بالحكمة والموعظة الحسنة.")),
   ("أساليب الدعوة", ["تدعو المرأة بالحكمة، والموعظة الحسنة، والقدوة، والكلمة اللينة، والهدية، والصبر."]),
   ("الدعوة في البيت", ["تدعو أبناءها وزوجها وأهلها بالرفق، وتبدأ بالأهم، ولا تكثر اللوم."]),
   ("الدعوة للأخريات", ["تدعو صديقاتها وجاراتها بلطف، وتشارك علمًا نافعًا، وتجيب عن الأسئلة بما تعلم."]),
   ("آداب الدعوة", ["العلم قبل الكلام، والرفق، والصبر، وعدم التجريح، والإنصاف، والدعاء للهداية."]),
   ("الأثر", ["الدعوة بالحكمة تفتح القلوب، وتزرع الخير، وتكون سببًا في هداية الناس."]),
  ],
  "qa": [
   ("ما فضل الدعوة إلى الله؟", "من أعظم الأعمال، ومن دل على خير فله مثل أجر فاعله."),
   ("كيف تدعو المرأة بالحكمة؟", "بالموعظة الحسنة والقدوة والكلمة اللينة والرفق والصبر."),
   ("ما آداب الدعوة؟", "العلم قبل الكلام، والرفق، والصبر، وعدم التجريح، والدعاء للهداية."),
  ],
  "summary": "الدعوة إلى الله بالحكمة عظيمة، والمرأة تدعو بقولها وحالها في بيتها ومجتمعها، بالعلم والرفق والصبر."
 },
 "es": {
  "title": "La mujer y la invitación con sabiduría",
  "intro": "Invitar a Dios con sabiduría es responsabilidad compartida; la mujer invita con lengua y conducta, con sabiduría, buena exhortación y suavidad.",
  "secs": [
   ("Mérito", ["Invitar a Dios es de las mayores obras; quien guía a un bien tiene recompensa como quien lo hace."], ("Corán 16:125", "Invita al camino de tu Señor con sabiduría y buena exhortación.")),
   ("Métodos", ["Invita con sabiduría, buena exhortación, ejemplo, palabra suave, regalo y paciencia."]),
   ("En el hogar", ["Invita a hijos, esposo y familia con suavidad, empieza por lo más importante y no reprocha mucho."]),
   ("A otras", ["Invita a amigas y vecinas con amabilidad, comparte saber útil y responde lo que sabe."]),
   ("Modales", ["Saber antes de hablar, suavidad, paciencia, no herir, justicia y pedir guía."]),
   ("Efecto", ["La invitación sabia abre corazones, siembra bien y causa guía."]),
  ],
  "qa": [
   ("¿Cuál es el mérito de invitar a Dios?", "De las mayores obras; quien guía a un bien tiene recompensa como quien lo hace."),
   ("¿Cómo invita con sabiduría?", "Con buena exhortación, ejemplo, palabra suave, suavidad y paciencia."),
   ("¿Cuáles son sus modales?", "Saber antes de hablar, suavidad, paciencia, no herir y pedir guía."),
  ],
  "summary": "Invitar a Dios con sabiduría es grande; la mujer invita con palabra y conducta en hogar y sociedad, con saber, suavidad y paciencia."
 },
 "pt": {
  "title": "A mulher e o convite com sabedoria",
  "intro": "Convidar a Deus com sabedoria é responsabilidade compartilhada; a mulher convida com língua e conduta, com sabedoria, boa exortação e suavidade.",
  "secs": [
   ("Mérito", ["Convidar a Deus é das maiores obras; quem guia a um bem tem recompensa como quem o faz."], ("Corão 16:125", "Convida ao caminho de teu Senhor com sabedoria e boa exortação.")),
   ("Métodos", ["Convida com sabedoria, boa exortação, exemplo, palavra suave, presente e paciência."]),
   ("No lar", ["Convida filhos, esposo e família com suavidade, começa pelo mais importante e não reprova muito."]),
   ("A outras", ["Convida amigas e vizinhas com amabilidade, compartilha saber útil e responde o que sabe."]),
   ("Modos", ["Saber antes de falar, suavidade, paciência, não ferir, justiça e pedir guia."]),
   ("Efeito", ["O convite sábio abre corações, semeia bem e causa guia."]),
  ],
  "qa": [
   ("Qual é o mérito de convidar a Deus?", "Das maiores obras; quem guia a um bem tem recompensa como quem o faz."),
   ("Como convida com sabedoria?", "Com boa exortação, exemplo, palavra suave, suavidade e paciência."),
   ("Quais são seus modos?", "Saber antes de falar, suavidade, paciência, não ferir e pedir guia."),
  ],
  "summary": "Convidar a Deus com sabedoria é grande; a mulher convida com palavra e conduta no lar e sociedade, com saber, suavidade e paciência."
 }
},
{
 "n": 144,
 "ar": {
  "title": "المرأة والاستمرار بعد رمضان",
  "intro": "العبادة لا تنتهي بانتهاء رمضان، والمرأة المسلمة تحافظ على ما اكتسبته من صلاة وقرآن وذكر، وتثبت على الطاعة طوال العام.",
  "secs": [
   ("الخطر", ["بعض الناس يعبدون في رمضان ثم يتركون بعده، والمؤمن يعبد ربه في كل وقت."]),
   ("علامة القبول", ["من علامات قبول العمل في رمضان الاستمرار بعده، فالثبات دليل صدق."]),
   ("خطة بعد رمضان", ["تحافظ على ورد قرآني ولو قليل، وصلاة الضحى أو الوتر، وصدقة، وصيام اثنين أو ثلاثة أيام من كل شهر."]),
   ("الذكر", ["تحافظ على أذكار الصباح والمساء، والاستغفار، والصلاة على النبي ﷺ، فهي حياة للقلب."]),
   ("الصحبة", ["تصاحب الصالحات اللاتي يعينها على الاستمرار، وتبتعد عن من يثبطها."]),
   ("الأثر", ["الاستمرار يبني شخصية ثابتة، ويقرب إلى الله، ويجعل رمضان نقطة تحول حقيقية."]),
  ],
  "qa": [
   ("ما علامة قبول العمل في رمضان؟", "الاستمرار على الطاعة بعده."),
   ("كيف تستمر المرأة بعد رمضان؟", "بورد قرآني وصلاة نافلة وصدقة وصيام يسير وذكر دائم."),
   ("لماذا الصحبة مهمة للاستمرار؟", "لأن الصاحبة الصالحة تعين على الثبات وتبعد عن التثبيط."),
  ],
  "summary": "العبادة بعد رمضان دليل القبول، والمرأة تستمر بورد يسير وذكر وصحبة صالحة، فتثبت على الطاعة طوال العام."
 },
 "es": {
  "title": "La mujer y la constancia después de Ramadán",
  "intro": "La adoración no termina con Ramadán; la mujer conserva lo ganado de oración, Corán y recuerdo, y se mantiene firme todo el año.",
  "secs": [
   ("Peligro", ["Algunos adoran en Ramadán y luego abandonan; el creyente adora a su Señor en todo momento."]),
   ("Señal de aceptación", ["Una señal de aceptación es continuar después; la firmeza prueba sinceridad."]),
   ("Plan", ["Mantiene porción de Corán aunque sea poca, oración voluntaria, caridad y ayuno de dos o tres días al mes."]),
   ("Recuerdo", ["Conserva recordatorios de mañana y tarde, perdón y oración por el Profeta; es vida del corazón."]),
   ("Compañía", ["Acompaña a las rectas que la ayudan a continuar y se aleja de quien la desanima."]),
   ("Efecto", ["La constancia construye personalidad firme, acerca a Dios y hace de Ramadán un cambio real."]),
  ],
  "qa": [
   ("¿Cuál es señal de aceptación en Ramadán?", "Continuar en obediencia después de él."),
   ("¿Cómo continúa la mujer?", "Con porción de Corán, oración voluntaria, caridad, ayuno leve y recuerdo."),
   ("¿Por qué importa la compañía?", "Porque la compañera recta ayuda a la firmeza y aleja el desánimo."),
  ],
  "summary": "La adoración tras Ramadán prueba aceptación; la mujer continúa con porción leve, recuerdo y buena compañía, firme todo el año."
 },
 "pt": {
  "title": "A mulher e a constância depois do Ramadã",
  "intro": "A adoração não termina com o Ramadã; a mulher conserva o ganho de oração, Corão e lembrança, e se mantém firme o ano todo.",
  "secs": [
   ("Perigo", ["Alguns adoram no Ramadã e depois abandonam; o crente adora seu Senhor em todo momento."]),
   ("Sinal de aceitação", ["Um sinal de aceitação é continuar depois; a firmeza prova sinceridade."]),
   ("Plano", ["Mantém porção de Corão ainda que pouca, oração voluntária, caridade e jejum de dois ou três dias por mês."]),
   ("Lembrança", ["Conserva lembranças de manhã e tarde, perdão e oração pelo Profeta; é vida do coração."]),
   ("Companhia", ["Acompanha as retas que a ajudam a continuar e se afasta de quem a desanima."]),
   ("Efeito", ["A constância constrói personalidade firme, aproxima de Deus e faz do Ramadã uma mudança real."]),
  ],
  "qa": [
   ("Qual é sinal de aceitação no Ramadã?", "Continuar na obediência depois dele."),
   ("Como a mulher continua?", "Com porção de Corão, oração voluntária, caridade, jejum leve e lembrança."),
   ("Por que a companhia importa?", "Porque a companheira reta ajuda na firmeza e afasta o desânimo."),
  ],
  "summary": "A adoração após Ramadã prova aceitação; a mulher continua com porção leve, lembrança e boa companhia, firme o ano todo."
 }
},
{
 "n": 145,
 "ar": {
  "title": "المرأة وصناعة الهدف",
  "intro": "الهدف الواضح يمنح الحياة اتجاهًا، والمرأة المسلمة تضع أهدافًا في دينها ودنياها، وتخطط وتعمل وتتوكل على الله.",
  "secs": [
   ("أهمية الهدف", ["الهدف يعطي معنى للوقت والجهد، ويمنع التشتت، ويجعل المرأة تسير بخطوات واضحة."]),
   ("أنواع الأهداف", ["أهداف دينية كحفظ القرآن وتعلم العلم، وأهداف دنيوية كالدراسة والعمل، وأهداف أسرية كتربية الأبناء."]),
   ("شروط الهدف", ["أن يكون واضحًا، وواقعيًا، ومقاسًا، ومحددًا بوقت، ومتوافقًا مع الشرع."]),
   ("التخطيط", ["تقسم المرأة الهدف إلى خطوات صغيرة، وتكتب خطة، وتتابع تقدمها كل أسبوع."]),
   ("المعوقات", ["تتعامل مع المعوقات بالصبر والمرونة، ولا تترك هدفها عند أول صعوبة."]),
   ("الأثر", ["الهدف يصنع إنجازًا وثقة، ويجعل المرأة مؤثرة نافعة في بيتها ومجتمعها."]),
  ],
  "qa": [
   ("لماذا الهدف مهم؟", "يعطي معنى للوقت والجهد ويمنع التشتت ويجعل السير واضحًا."),
   ("ما شروط الهدف الجيد؟", "واضح وواقعي ومقاس ومحدد بوقت ومتوافق مع الشرع."),
   ("كيف تحقق المرأة هدفها؟", "بتقسيمه إلى خطوات وخطة مكتوبة ومتابعة وصبر على المعوقات."),
  ],
  "summary": "الهدف الواضح يمنح الحياة اتجاهًا، والمرأة تضع أهدافًا شرعية واقعية، وتخطط وتعمل وتتبع تقدمها بثبات."
 },
 "es": {
  "title": "La mujer y fijar metas",
  "intro": "Una meta clara da dirección a la vida; la mujer fija metas en religión y mundo, planifica, obra y confía en Dios.",
  "secs": [
   ("Importancia", ["La meta da sentido al tiempo y esfuerzo, evita dispersión y hace caminar con pasos claros."]),
   ("Tipos", ["Metas religiosas como memorizar Corán y aprender, mundanas como estudio y trabajo, y familiares como educar hijos."]),
   ("Condiciones", ["Clara, realista, medible, con tiempo definido y conforme a la ley."]),
   ("Plan", ["Divide la meta en pasos pequeños, escribe un plan y revisa su progreso cada semana."]),
   ("Obstáculos", ["Enfrenta obstáculos con paciencia y flexibilidad, sin dejar la meta ante la primera dificultad."]),
   ("Efecto", ["La meta produce logro y confianza, y hace a la mujer útil e influyente."]),
  ],
  "qa": [
   ("¿Por qué importa la meta?", "Da sentido al tiempo y esfuerzo, evita dispersión y aclara el camino."),
   ("¿Cuáles son condiciones de buena meta?", "Clara, realista, medible, con tiempo y conforme a la ley."),
   ("¿Cómo logra su meta?", "Dividiéndola en pasos, plan escrito, seguimiento y paciencia ante obstáculos."),
  ],
  "summary": "La meta clara da dirección; la mujer fija metas lícitas y realistas, planifica, obra y sigue su progreso con firmeza."
 },
 "pt": {
  "title": "A mulher e definir metas",
  "intro": "Uma meta clara dá direção à vida; a mulher fixa metas na religião e no mundo, planeja, obra e confia em Deus.",
  "secs": [
   ("Importância", ["A meta dá sentido ao tempo e esforço, evita dispersão e faz caminhar com passos claros."]),
   ("Tipos", ["Metas religiosas como memorizar Corão e aprender, mundanas como estudo e trabalho, e familiares como educar filhos."]),
   ("Condições", ["Clara, realista, mensurável, com tempo definido e conforme à lei."]),
   ("Plano", ["Divide a meta em passos pequenos, escreve um plano e revisa seu progresso cada semana."]),
   ("Obstáculos", ["Enfrenta obstáculos com paciência e flexibilidade, sem deixar a meta na primeira dificuldade."]),
   ("Efeito", ["A meta produz conquista e confiança, e torna a mulher útil e influente."]),
  ],
  "qa": [
   ("Por que a meta importa?", "Dá sentido ao tempo e esforço, evita dispersão e esclarece o caminho."),
   ("Quais são condições de boa meta?", "Clara, realista, mensurável, com tempo e conforme à lei."),
   ("Como alcança sua meta?", "Dividindo em passos, plano escrito, acompanhamento e paciência ante obstáculos."),
  ],
  "summary": "A meta clara dá direção; a mulher fixa metas lícitas e realistas, planeja, obra e segue seu progresso com firmeza."
 }
},

{
 "n": 146,
 "ar": {
  "title": "المرأة والقدرة على القول لا",
  "intro": "قول لا للمنكر أو لما يضر حق مشروع، والمرأة المسلمة ترفض بلطف وحزم، وتحفظ دينها ووقتها وكرامتها بلا عدوان.",
  "secs": [
   ("متى تقول لا", ["تقول لا عندما يُطلب منها حرام، أو ما يضر دينها أو نفسها أو أهلها، أو ما يفوق طاقتها بلا حق."]),
   ("الأدب", ["تقول لا بأدب ولطف، بلا قسوة ولا اعتذار مبالغ فيه، وتوضح السبب إن لزم."]),
   ("الحزم", ["اللين لا يعني الضعف، فبعض المواقف تحتاج حزمًا واضحًا، خاصة في حدود الله."]),
   ("الضغط", ["تقاوم ضغط الناس بالثبات، وتذكر أن رضا الله أهم من رضا الخلق في المعصية."]),
   ("البدائل", ["إن أمكن تعرض بديلًا مباحًا، فتجمع بين الرفض والإحسان."]),
   ("الأثر", ["قول لا يحفظ المرأة من الندم، ويصون وقتها وكرامتها، ويعلم الآخرين حدودها."]),
  ],
  "qa": [
   ("متى تقول المرأة لا؟", "عند طلب حرام أو ما يضر دينها أو نفسها أو يفوق طاقتها بلا حق."),
   ("كيف تقول لا بأدب؟", "بلطف ووضوح بلا قسوة ولا اعتذار مبالغ فيه."),
   ("لماذا الحزم مهم؟", "لأن بعض المواقف تحتاج وضوحًا، خاصة في حدود الله."),
  ],
  "summary": "قول لا حق مشروع عند الضرر أو الحرام، والمرأة ترفض بأدب وحزم، وتحفظ دينها وكرامتها وتقاوم الضغط."
 },
 "es": {
  "title": "La mujer y la capacidad de decir no",
  "intro": "Decir no a lo prohibido o dañino es un derecho; la mujer rechaza con suavidad y firmeza, guardando su religión, tiempo y dignidad sin agresión.",
  "secs": [
   ("Cuándo", ["Dice no cuando se le pide algo ilícito, dañino para su religión o persona, o más allá de su capacidad sin derecho."]),
   ("Modales", ["Lo dice con cortesía y suavidad, sin dureza ni disculpas excesivas, y aclara si hace falta."]),
   ("Firmeza", ["La suavidad no es debilidad; algunas situaciones necesitan firmeza clara, sobre todo en límites de Dios."]),
   ("Presión", ["Resiste la presión con firmeza, recordando que el agrado de Dios es más importante que el de la gente en pecado."]),
   ("Alternativas", ["Si puede, ofrece una alternativa lícita, uniendo rechazo y bondad."]),
   ("Efecto", ["Decir no la protege del arrepentimiento, guarda su tiempo y dignidad y enseña sus límites."]),
  ],
  "qa": [
   ("¿Cuándo dice no la mujer?", "Ante lo ilícito, lo dañino o lo que excede su capacidad sin derecho."),
   ("¿Cómo decir no con modales?", "Con suavidad y claridad, sin dureza ni disculpas excesivas."),
   ("¿Por qué importa la firmeza?", "Porque algunas situaciones requieren claridad, sobre todo en límites de Dios."),
  ],
  "summary": "Decir no es derecho ante daño o lo ilícito; la mujer rechaza con modales y firmeza, guarda su religión y dignidad y resiste la presión."
 },
 "pt": {
  "title": "A mulher e a capacidade de dizer não",
  "intro": "Dizer não ao proibido ou danoso é um direito; a mulher recusa com suavidade e firmeza, guardando sua religião, tempo e dignidade sem agressão.",
  "secs": [
   ("Quando", ["Diz não quando se pede algo ilícito, danoso para sua religião ou pessoa, ou além de sua capacidade sem direito."]),
   ("Modos", ["Diz com cortesia e suavidade, sem dureza nem desculpas excessivas, e esclarece se preciso."]),
   ("Firmeza", ["A suavidade não é fraqueza; algumas situações precisam firmeza clara, sobretudo nos limites de Deus."]),
   ("Pressão", ["Resiste à pressão com firmeza, lembrando que o agrado de Deus é mais importante que o das pessoas no pecado."]),
   ("Alternativas", ["Se pode, oferece alternativa lícita, unindo recusa e bondade."]),
   ("Efeito", ["Dizer não a protege do arrependimento, guarda seu tempo e dignidade e ensina seus limites."]),
  ],
  "qa": [
   ("Quando a mulher diz não?", "Diante do ilícito, do danoso ou do que excede sua capacidade sem direito."),
   ("Como dizer não com modos?", "Com suavidade e clareza, sem dureza nem desculpas excessivas."),
   ("Por que a firmeza importa?", "Porque algumas situações exigem clareza, sobretudo nos limites de Deus."),
  ],
  "summary": "Dizer não é direito diante de dano ou ilícito; a mulher recusa com modos e firmeza, guarda sua religião e dignidade e resiste à pressão."
 }
},
{
 "n": 147,
 "ar": {
  "title": "المرأة واحترام الخصوصية",
  "intro": "الخصوصية حق شرعي وأدبي، والمرأة المسلمة تحفظ خصوصيتها وخصوصية غيرها، ولا تتجسس ولا تنشر أسرار الناس.",
  "secs": [
   ("حق الخصوصية", ["للإنسان حق في خصوصيته ما لم يظهر معصية، والدين حفظ الأسرار والستر."]),
   ("حفظ أسرار البيت", ["لا تنشر المرأة أسرار زوجها وبيتها، ولا تجعل خلافاتها مادة للحديث."]),
   ("عدم التجسس", ["نهى الإسلام عن التجسس والبحث عن عورات الناس، والمرأة المؤمنة تشتغل بنفسها."], ("الحجرات 12", "ولا تجسسوا ولا يغتب بعضكم بعضًا.")),
   ("الخصوصية الرقمية", ["تحفظ صورها وكلماتها وكلمات غيرها، ولا تنشر ما يضرها أو يضر الناس."]),
   ("الحدود", ["تضع حدودًا واضحة في التعامل، ولا تسمح لأحد بتجاوز خصوصيتها."]),
   ("الأثر", ["احترام الخصوصية يبني ثقة وأمانًا، ويحفظ البيوت من الفتن والفضائح."]),
  ],
  "qa": [
   ("ما معنى خصوصية المرأة؟", "حقها في حفظ ما يخصها من أمور ما لم تظهر معصية."),
   ("ما حكم التجسس؟", "محرم، وقد نهى الله عنه مع الغيبة وسوء الظن."),
   ("كيف تحفظ المرأة خصوصيتها؟", "بعدم نشر أسرارها، وحفظ الرقمية، ووضع حدود واضحة."),
  ],
  "summary": "الخصوصية حق، والمرأة تحفظ أسرارها وأسرار غيرها، وتترك التجسس والنشر، وتضع حدودًا تبني الثقة والأمان."
 },
 "es": {
  "title": "La mujer y el respeto a la privacidad",
  "intro": "La privacidad es derecho legal y moral; la mujer guarda su privacidad y la de otros, no espía ni difunde secretos.",
  "secs": [
   ("Derecho", ["La persona tiene derecho a su privacidad mientras no muestre pecado; la religión guarda secretos y recato."]),
   ("Secretos del hogar", ["No difunde secretos de su esposo y casa ni hace de sus conflictos tema de conversación."]),
   ("No espiar", ["El Islam prohíbe espiar y buscar defectos ajenos; la creyente se ocupa de sí misma."], ("Corán 49:12", "No espiéis ni murmuréis unos de otros.")),
   ("Privacidad digital", ["Guarda sus fotos, palabras y las de otros, y no publica lo que la daña o daña a la gente."]),
   ("Límites", ["Pone límites claros en el trato y no permite que nadie traspase su privacidad."]),
   ("Efecto", ["Respetar la privacidad construye confianza y seguridad y protege hogares de escándalos."]),
  ],
  "qa": [
   ("¿Qué es la privacidad de la mujer?", "Su derecho a guardar lo que le concierne mientras no haya pecado."),
   ("¿Cuál es la norma de espiar?", "Prohibido; Dios lo prohibió junto a la maledicencia y la mala sospecha."),
   ("¿Cómo guarda su privacidad?", "No difundiendo secretos, cuidando lo digital y poniendo límites claros."),
  ],
  "summary": "La privacidad es derecho; la mujer guarda sus secretos y los de otros, evita espiar y difundir, y pone límites que construyen confianza."
 },
 "pt": {
  "title": "A mulher e o respeito à privacidade",
  "intro": "A privacidade é direito legal e moral; a mulher guarda sua privacidade e a dos outros, não espia nem divulga segredos.",
  "secs": [
   ("Direito", ["A pessoa tem direito à sua privacidade enquanto não mostrar pecado; a religião guarda segredos e recato."]),
   ("Segredos do lar", ["Não divulga segredos do esposo e da casa nem faz de seus conflitos tema de conversa."]),
   ("Não espionar", ["O Islã proíbe espionar e buscar defeitos alheios; a crente se ocupa de si mesma."], ("Corão 49:12", "Não espieis nem murmureis uns dos outros.")),
   ("Privacidade digital", ["Guarda suas fotos, palavras e as dos outros, e não publica o que a prejudica ou prejudica as pessoas."]),
   ("Limites", ["Põe limites claros no trato e não permite que ninguém ultrapasse sua privacidade."]),
   ("Efeito", ["Respeitar a privacidade constrói confiança e segurança e protege lares de escândalos."]),
  ],
  "qa": [
   ("O que é a privacidade da mulher?", "Seu direito de guardar o que lhe concerne enquanto não houver pecado."),
   ("Qual é a norma de espionar?", "Proibido; Deus o proibiu junto à maledicência e à má suspeita."),
   ("Como guarda sua privacidade?", "Não divulgando segredos, cuidando do digital e pondo limites claros."),
  ],
  "summary": "A privacidade é direito; a mulher guarda seus segredos e os dos outros, evita espionar e divulgar, e põe limites que constroem confiança."
 }
},
{
 "n": 148,
 "ar": {
  "title": "المرأة والمسؤولية المجتمعية",
  "intro": "المرأة عضو فاعل في المجتمع، لها مسؤولية في الخير والإصلاح، وتخدم مجتمعها بما تستطيع من علم وعمل وإحسان.",
  "secs": [
   ("دورها", ["للمرأة دور في إصلاح المجتمع بالتربية والتعليم والدعوة والخدمة، كل حسب قدرتها."]),
   ("الخير العام", ["تشارك في الخير العام كالصدقة والتعليم والتطوع، دون إخلال بواجباتها."]),
   ("الأمر بالمعروف", ["تأمر بالمعروف وتنهي عن المنكر بالحكمة والرفق، وتبدأ بنفسها وأهلها."]),
   ("التوازن", ["توازن بين مسؤوليتها في البيت ومشاركتها المجتمعية، فلا تهمل واجبًا لواجب."]),
   ("الأثر", ["مشاركة المرأة الصالحة تبني مجتمعًا قويًا، وتنشر العلم والأخلاق، وتزرع الأمل."]),
   ("النية", ["تحتسب المشاركة لله، فلا تريد شهرة ولا رياء، بل نفع الناس ورضا الله."]),
  ],
  "qa": [
   ("ما دور المرأة في المجتمع؟", "الإصلاح بالتربية والتعليم والدعوة والخدمة حسب قدرتها."),
   ("كيف توازن بين البيت والمجتمع؟", "بترتيب الأولويات وعدم إهمال واجب لواجب."),
   ("ما شرط المشاركة المجتمعية؟", "النية الصالحة والحكمة والتوازن وعدم الإخلال بالواجبات."),
  ],
  "summary": "المرأة مسؤولة في مجتمعها، تخدم بالعلم والعمل والإحسان، وتوازن بين بيتها ومشاركتها، وتحتسب الأجر لله."
 },
 "es": {
  "title": "La mujer y la responsabilidad social",
  "intro": "La mujer es miembro activo de la sociedad, con responsabilidad en el bien y la reforma; sirve con saber, obra y bondad según su capacidad.",
  "secs": [
   ("Su papel", ["Tiene papel en reformar la sociedad con educación, enseñanza, invitación y servicio, según su capacidad."]),
   ("Bien común", ["Participa en el bien común como caridad, enseñanza y voluntariado, sin descuidar sus deberes."]),
   ("Ordenar el bien", ["Ordena el bien y prohíbe el mal con sabiduría y suavidad, empezando por sí misma y su familia."]),
   ("Equilibrio", ["Equilibra responsabilidad en el hogar y participación social, sin descuidar un deber por otro."]),
   ("Efecto", ["La participación de la mujer recta construye sociedad fuerte, difunde saber y ética y siembra esperanza."]),
   ("Intención", ["Busca recompensa de Dios, sin fama ni ostentación, solo beneficio y agrado de Dios."]),
  ],
  "qa": [
   ("¿Cuál es el papel de la mujer en la sociedad?", "Reformar con educación, enseñanza, invitación y servicio según su capacidad."),
   ("¿Cómo equilibra hogar y sociedad?", "Ordenando prioridades y sin descuidar un deber por otro."),
   ("¿Qué condición tiene la participación?", "Intención sincera, sabiduría, equilibrio y no descuidar deberes."),
  ],
  "summary": "La mujer es responsable en su sociedad, sirve con saber, obra y bondad, equilibra hogar y participación y busca recompensa de Dios."
 },
 "pt": {
  "title": "A mulher e a responsabilidade social",
  "intro": "A mulher é membro ativo da sociedade, com responsabilidade no bem e na reforma; serve com saber, obra e bondade conforme sua capacidade.",
  "secs": [
   ("Seu papel", ["Tem papel em reformar a sociedade com educação, ensino, convite e serviço, conforme sua capacidade."]),
   ("Bem comum", ["Participa no bem comum como caridade, ensino e voluntariado, sem descuidar seus deveres."]),
   ("Ordenar o bem", ["Ordena o bem e proíbe o mal com sabedoria e suavidade, começando por si e sua família."]),
   ("Equilíbrio", ["Equilibra responsabilidade no lar e participação social, sem descuidar um dever por outro."]),
   ("Efeito", ["A participação da mulher reta constrói sociedade forte, difunde saber e ética e semeia esperança."]),
   ("Intenção", ["Busca recompensa de Deus, sem fama nem ostentação, só benefício e agrado de Deus."]),
  ],
  "qa": [
   ("Qual é o papel da mulher na sociedade?", "Reformar com educação, ensino, convite e serviço conforme sua capacidade."),
   ("Como equilibra lar e sociedade?", "Ordenando prioridades e sem descuidar um dever por outro."),
   ("Que condição tem a participação?", "Intenção sincera, sabedoria, equilíbrio e não descuidar deveres."),
  ],
  "summary": "A mulher é responsável em sua sociedade, serve com saber, obra e bondade, equilibra lar e participação e busca recompensa de Deus."
 }
},
{
 "n": 149,
 "ar": {
  "title": "المرأة والثبات على الحق",
  "intro": "الثبات على الحق عند الفتن من أعظم المقامات، والمرأة المسلمة تثبت بعلمها ويقينها وصحبتها ودعائها، ولا تبيع دينها بعرض الدنيا.",
  "secs": [
   ("معنى الثبات", ["الثبات هو الاستمرار على الإيمان والطاعة رغم الفتن والضغوط والإغراءات."]),
   ("أسباب الثبات", ["العلم الشرعي، والذكر، والصحبة الصالحة، والدعاء بالثبات، والبعد عن مواطن الفتنة."]),
   ("الفتن", ["تتنوع الفتن: شهوات، وشبهات، وضغوط اجتماعية، وإعلام مضلل، والمرأة تحذرها."]),
   ("الدعاء", ["من دعاء النبي ﷺ: يا مقلب القلوب ثبت قلبي على دينك، وهو دعاء عظيم للثبات."], ("الترمذي", "يا مقلب القلوب ثبت قلبي على دينك.")),
   ("قدوة", ["تستحضر المرأة قدوة الثابتين من الصحابيات، فتصبر كما صبرن وتثبت كما ثبتن."]),
   ("الأثر", ["الثبات ينجي في الدنيا والآخرة، ويرفع الدرجة، ويجعل المرأة منارة لغيرها."]),
  ],
  "qa": [
   ("ما معنى الثبات على الحق؟", "الاستمرار على الإيمان والطاعة رغم الفتن والضغوط."),
   ("ما أسباب الثبات؟", "العلم والذكر والصحبة الصالحة والدعاء والبعد عن الفتن."),
   ("ما دعاء الثبات؟", "يا مقلب القلوب ثبت قلبي على دينك."),
  ],
  "summary": "الثبات على الحق عظيم، والمرأة تثبت بالعلم والذكر والصحبة والدعاء، وتحذر الفتن ولا تبيع دينها."
 },
 "es": {
  "title": "La mujer y la firmeza en la verdad",
  "intro": "La firmeza en la verdad ante las pruebas es de las mayores estaciones; la mujer se afirma con saber, certeza, compañía y súplica, y no vende su religión.",
  "secs": [
   ("Significado", ["Firmeza es continuar en fe y obediencia pese a pruebas, presiones y tentaciones."]),
   ("Causas", ["Saber religioso, recuerdo, buena compañía, pedir firmeza y alejarse de focos de prueba."]),
   ("Pruebas", ["Las pruebas varían: deseos, dudas, presión social y medios engañosos; la mujer se cuida."]),
   ("Súplica", ["El Profeta suplicaba: oh volteador de corazones, afirma mi corazón en Tu religión."], ("Tirmidhi", "Oh volteador de corazones, afirma mi corazón en Tu religión.")),
   ("Ejemplo", ["Recuerda modelos de compañeras firmes, tiene paciencia y se afirma como ellas."]),
   ("Efecto", ["La firmeza salva en mundo y otra vida, eleva grado y hace a la mujer faro para otros."]),
  ],
  "qa": [
   ("¿Qué es la firmeza en la verdad?", "Continuar en fe y obediencia pese a pruebas y presiones."),
   ("¿Cuáles son sus causas?", "Saber, recuerdo, buena compañía, súplica y alejarse de pruebas."),
   ("¿Cuál es la súplica de firmeza?", "Oh volteador de corazones, afirma mi corazón en Tu religión."),
  ],
  "summary": "La firmeza en la verdad es grande; la mujer se afirma con saber, recuerdo, compañía y súplica, cuida las pruebas y no vende su religión."
 },
 "pt": {
  "title": "A mulher e a firmeza na verdade",
  "intro": "A firmeza na verdade diante das provações é das maiores estações; a mulher se firma com saber, certeza, companhia e súplica, e não vende sua religião.",
  "secs": [
   ("Significado", ["Firmeza é continuar na fé e obediência apesar de provações, pressões e tentações."]),
   ("Causas", ["Saber religioso, lembrança, boa companhia, pedir firmeza e afastar-se de focos de provação."]),
   ("Provações", ["As provações variam: desejos, dúvidas, pressão social e mídia enganosa; a mulher se cuida."]),
   ("Súplica", ["O Profeta suplicava: ó volteador dos corações, firma meu coração em Tua religião."], ("Tirmidhi", "Ó volteador dos corações, firma meu coração em Tua religião.")),
   ("Exemplo", ["Lembra modelos de companheiras firmes, tem paciência e se firma como elas."]),
   ("Efeito", ["A firmeza salva no mundo e na outra vida, eleva grau e torna a mulher farol para outros."]),
  ],
  "qa": [
   ("O que é a firmeza na verdade?", "Continuar na fé e obediência apesar de provações e pressões."),
   ("Quais são suas causas?", "Saber, lembrança, boa companhia, súplica e afastar-se de provações."),
   ("Qual é a súplica de firmeza?", "Ó volteador dos corações, firma meu coração em Tua religião."),
  ],
  "summary": "A firmeza na verdade é grande; a mulher se firma com saber, lembrança, companhia e súplica, cuida das provações e não vende sua religião."
 }
},
{
 "n": 150,
 "ar": {
  "title": "خاتمة البرنامج: وصية جامعة",
  "intro": "بعد مائة وخمسين درسًا نختم برنامج المرأة المسلمة بوصية جامعة: إخلاص لله، وعلم نافع، وعمل صالح، وثبات، وصبر، وأثر طيب.",
  "secs": [
   ("الإخلاص", ["أساس كل عمل الإخلاص لله، فاعلمي واعبدي واعملي لوجه الله وحده."]),
   ("العلم والعمل", ["العلم بلا عمل حجة، والعمل بلا علم ضلال، فاجمعي بين العلم والعمل والتزكية."]),
   ("البيت والمجتمع", ["ابدئي بنفسك ثم بيتك ثم مجتمعك، وكوني سبب صلاح لا فساد."]),
   ("الثبات", ["اسألي الله الثبات وحسن الخاتمة، وداومي على القليل، ولا تتركي الطاعة."]),
   ("القدوة والأثر", ["كوني قدوة حسنة، واتركي أثرًا طيبًا في أبناءك ومن حولك، فالأثر الصالح صدقة جارية."]),
   ("دعاء", ["نسأل الله أن يتقبل منا ومنك، وأن يجعل هذا العلم نورًا، وأن يثبتنا على دينه حتى نلقاه."]),
  ],
  "qa": [
   ("ما أساس كل عمل؟", "الإخلاص لله وحده."),
   ("كيف تجمع المرأة بين العلم والعمل؟", "بتعلم ما تحتاج ثم العمل به وتزكية النفس."),
   ("ما وصية خاتمة البرنامج؟", "الإخلاص والعلم والعمل والثبات والقدوة والأثر الطيب."),
  ],
  "summary": "خاتمة البرنامج وصية جامعة: الإخلاص لله، والعلم والعمل، وإصلاح النفس والبيت والمجتمع، والثبات، وترك أثر طيب."
 },
 "es": {
  "title": "Cierre del programa: consejo integral",
  "intro": "Tras ciento cincuenta lecciones cerramos el programa de la mujer musulmana con un consejo integral: sinceridad, saber útil, obra buena, firmeza, paciencia y buena huella.",
  "secs": [
   ("Sinceridad", ["La base de toda obra es la sinceridad a Dios; aprende, adora y obra solo por Su rostro."]),
   ("Saber y obra", ["Saber sin obra es prueba en contra y obra sin saber es extravío; une saber, obra y purificación."]),
   ("Hogar y sociedad", ["Empieza por ti, luego tu hogar, luego tu sociedad; sé causa de reforma, no de corrupción."]),
   ("Firmeza", ["Pide a Dios firmeza y buen final, mantén lo poco constante y no dejes la obediencia."]),
   ("Ejemplo y huella", ["Sé buen ejemplo y deja buena huella en tus hijos y entorno; la huella buena es caridad continua."]),
   ("Súplica", ["Pedimos a Dios que acepte de nosotros y de ti, haga este saber luz y nos afirme en Su religión hasta encontrarlo."]),
  ],
  "qa": [
   ("¿Cuál es la base de toda obra?", "La sinceridad a Dios solamente."),
   ("¿Cómo une saber y obra?", "Aprendiendo lo que necesita, obrando y purificando el alma."),
   ("¿Cuál es el consejo final?", "Sinceridad, saber y obra, reforma, firmeza, ejemplo y buena huella."),
  ],
  "summary": "El cierre es consejo integral: sinceridad a Dios, saber y obra, reformar alma, hogar y sociedad, firmeza y dejar buena huella."
 },
 "pt": {
  "title": "Encerramento do programa: conselho integral",
  "intro": "Após cento e cinquenta lições encerramos o programa da mulher muçulmana com conselho integral: sinceridade, saber útil, obra boa, firmeza, paciência e boa marca.",
  "secs": [
   ("Sinceridade", ["A base de toda obra é a sinceridade a Deus; aprende, adora e obra só por Sua face."]),
   ("Saber e obra", ["Saber sem obra é prova contra e obra sem saber é desvio; une saber, obra e purificação."]),
   ("Lar e sociedade", ["Começa por ti, depois teu lar, depois tua sociedade; sê causa de reforma, não de corrupção."]),
   ("Firmeza", ["Pede a Deus firmeza e bom final, mantém o pouco constante e não deixes a obediência."]),
   ("Exemplo e legado", ["Sê bom exemplo e deixa boa marca em teus filhos e entorno; o legado bom é caridade contínua."]),
   ("Súplica", ["Pedimos a Deus que aceite de nós e de ti, faça este saber luz e nos firme em Sua religião até encontrá-Lo."]),
  ],
  "qa": [
   ("Qual é a base de toda obra?", "A sinceridade a Deus somente."),
   ("Como une saber e obra?", "Aprendendo o que precisa, obrando e purificando a alma."),
   ("Qual é o conselho final?", "Sinceridade, saber e obra, reforma, firmeza, exemplo e boa marca."),
  ],
  "summary": "O encerramento é conselho integral: sinceridade a Deus, saber e obra, reformar alma, lar e sociedade, firmeza e deixar boa marca."
 }
},
]
