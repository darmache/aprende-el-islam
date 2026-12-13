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
 "n": 101,
 "ar": {
  "title": "خديجة بنت خويلد: القدوة في العمل والوفاء",
  "intro": "خديجة بنت خويلد من أعظم نساء الأمة، كانت تاجرة ذكية أمينة، ودعمت النبي ﷺ بمالها ونفسها، فكانت أول من آمن به وثبتته.",
  "secs": [
   ("نشأتها وعملها", ["كانت خديجة امرأة ذات مال وتجارة، تعمل في السوق وتوكل من يتاجر لها، وعرفت بالعقل والأمانة حتى لقبت بالطاهرة."]),
   ("زواجها بالنبي", ["عمل النبي ﷺ في تجارتها، فأعجبت بأمانته وصدقه، وتزوجها، وكانت له زوجة وفية صادقة تعينه على الخير."]),
   ("نصرة الدعوة", ["لما نزل الوحي خافت عليه، فثبتته وطمأنته، وكانت أول من آمن به، وواسته بمالها وجاهها في بدء الدعوة."], ("البخاري", "أول من آمن بي خديجة.")),
   ("الوفاء", ["ظل النبي ﷺ يذكر خديجة بعد موتها، ويحسن إلى صديقاتها، ويقول إنها كانت له وزيرًا في الدنيا."]),
   ("الأمومة", ["أنجبت للنبي ﷺ أولاده، وربتهم على الخير، وكان بيتها بيتًا للدعوة والثبات والصبر."]),
   ("الدروس", ["من سيرتها: الأمانة في العمل، والعقل في التجارة، والوفاء للزوج، ونصرة الحق بالمال والنفس، والثبات عند الشدائد."]),
  ],
  "qa": [
   ("بماذا عرفت خديجة قبل الإسلام؟", "بالعقل والأمانة في التجارة، حتى لقبت بالطاهرة."),
   ("كيف نصرة خديجة الدعوة؟", "كانت أول من آمن، وثبتت النبي ﷺ وواسته بمالها وجاهها."),
   ("ما دروس سيرة خديجة؟", "الأمانة في العمل، والوفاء، ونصرة الحق، والثبات عند الشدائد."),
  ],
  "summary": "خديجة تاجرة أمينة عاقلة، أول من آمن بالنبي ﷺ، دعمت الدعوة بمالها ونفسها، وضربت المثل في الوفاء والثبات."
 },
 "es": {
  "title": "Jadiya bint Juwaylid: ejemplo de trabajo y fidelidad",
  "intro": "Jadiya es de las mayores mujeres de la comunidad; fue comerciante inteligente y honesta, apoyó al Profeta con dinero y alma, y fue la primera en creer y afirmarlo.",
  "secs": [
   ("Origen y trabajo", ["Fue mujer de dinero y comercio, trabajaba en el mercado y encargaba sus negocios; se la conocía por razón y honestidad, llamada la pura."]),
   ("Matrimonio", ["El Profeta trabajó en su comercio; ella admiró su honestidad y verdad, se casó con él y fue esposa fiel que le ayudó en el bien."]),
   ("Apoyo", ["Al llegar la revelación temió por él, lo afirmó y tranquilizó; fue la primera en creer y lo consoló con dinero y posición."], ("Bujari", "La primera que creyó en mí fue Jadiya.")),
   ("Fidelidad", ["El Profeta la recordaba tras su muerte, trataba bien a sus amigas y decía que fue su apoyo en la vida."]),
   ("Maternidad", ["Tuvo sus hijos y los educó en el bien; su casa fue de llamada, firmeza y paciencia."]),
   ("Lecciones", ["Honestidad en el trabajo, razón en el comercio, fidelidad al esposo, apoyo al derecho con dinero y alma, y firmeza."]),
  ],
  "qa": [
   ("¿Por qué se la conocía antes del Islam?", "Por razón y honestidad en el comercio, llamada la pura."),
   ("¿Cómo apoyó la llamada?", "Fue la primera en creer, afirmó al Profeta y lo consoló con dinero y posición."),
   ("¿Qué lecciones deja?", "Honestidad, fidelidad, apoyo al derecho y firmeza en dificultades."),
  ],
  "summary": "Jadiya fue comerciante honesta y sensata, primera creyente, apoyó la llamada con dinero y alma, y dio ejemplo de fidelidad y firmeza."
 },
 "pt": {
  "title": "Khadija bint Khuwaylid: exemplo de trabalho e fidelidade",
  "intro": "Khadija é das maiores mulheres da comunidade; foi comerciante inteligente e honesta, apoiou o Profeta com dinheiro e alma, e foi a primeira a crer e afirmá-lo.",
  "secs": [
   ("Origem e trabalho", ["Foi mulher de dinheiro e comércio, trabalhava no mercado e encarregava seus negócios; era conhecida por razão e honestidade, chamada a pura."]),
   ("Casamento", ["O Profeta trabalhou em seu comércio; ela admirou sua honestidade e verdade, casou-se com ele e foi esposa fiel que o ajudou no bem."]),
   ("Apoio", ["Ao chegar a revelação temeu por ele, afirmou-o e tranquilizou; foi a primeira a crer e o consolou com dinheiro e posição."], ("Bujari", "A primeira que creu em mim foi Khadija.")),
   ("Fidelidade", ["O Profeta a lembrava após sua morte, tratava bem suas amigas e dizia que foi seu apoio na vida."]),
   ("Maternidade", ["Teve seus filhos e os educou no bem; sua casa foi de chamado, firmeza e paciência."]),
   ("Lições", ["Honestidade no trabalho, razão no comércio, fidelidade ao esposo, apoio ao direito com dinheiro e alma, e firmeza."]),
  ],
  "qa": [
   ("Por que era conhecida antes do Islã?", "Por razão e honestidade no comércio, chamada a pura."),
   ("Como apoiou o chamado?", "Foi a primeira a crer, afirmou o Profeta e o consolou com dinheiro e posição."),
   ("Que lições deixa?", "Honestidade, fidelidade, apoio ao direito e firmeza nas dificuldades."),
  ],
  "summary": "Khadija foi comerciante honesta e sensata, primeira crente, apoiou o chamado com dinheiro e alma, e deu exemplo de fidelidade e firmeza."
 }
},
{
 "n": 102,
 "ar": {
  "title": "عائشة بنت أبي بكر: العلم والفقه",
  "intro": "عائشة من أعلم نساء الأمة، روت عن النبي ﷺ أحاديث كثيرة، وعلمت الصحابة الفقه، وكانت مرجعًا في العلم والفتوى.",
  "secs": [
   ("نشأتها", ["نشأت عائشة في بيت علم وإيمان، وتزوجها النبي ﷺ، فكانت قريبة منه، تتعلم من هديه وتفقه في الدين."]),
   ("الرواية", ["روت عائشة عن النبي ﷺ أكثر من ألفي حديث، وتعد من أكثر الصحابة رواية، وحفظت تفاصيل حياته في البيت."]),
   ("التعليم", ["كانت عائشة تدرس الصحابة، ويسألها كبار العلماء، وكانت مرجعًا في الفقه والحديث والتفسير."]),
   ("الفطنة", ["عرفت بالفطنة والذكاء، وتسأل النبي ﷺ عما يشكل عليها، وتستنبط الأحكام، وتصحح الفهم."]),
   ("الصبر", ["تعرضت عائشة للافتراء، فصبرت وانتظرت حكم الله، حتى أنزل الله براءتها في القرآن، فكانت درسًا في الثقة بالله."], ("النور 11", "إن الذين جاءوا بالإفك عصبة منكم.")),
   ("الدروس", ["من سيرتها: طلب العلم، والفطنة، والصدق في الرواية، والصبر عند البلاء، وتعليم الناس الخير."]),
  ],
  "qa": [
   ("بماذا تميزت عائشة؟", "بالعلم والفقه والرواية، وروت أكثر من ألفي حديث."),
   ("كيف كانت تتعلم؟", "قريبة من النبي ﷺ، تسأله عما يشكل عليها وتفقه في الدين."),
   ("ما درس قصتها مع الإفك؟", "الصبر والثقة بالله، وأن الله يدفع عن عباده."),
  ],
  "summary": "عائشة عالمة فقيهة روت أحاديث كثيرة وعلمت الصحابة، وتميزت بالفطنة والصبر، وكانت مرجعًا في العلم."
 },
 "es": {
  "title": "Aisha bint Abi Bakr: saber y jurisprudencia",
  "intro": "Aisha es de las más sabias de la comunidad; narró muchos hadices del Profeta, enseñó jurisprudencia a los compañeros y fue referencia en saber y consulta.",
  "secs": [
   ("Origen", ["Creció en casa de saber y fe, se casó con el Profeta y estuvo cerca de él, aprendiendo de su guía y entendiendo la religión."]),
   ("Narración", ["Narró más de dos mil hadices, de los más narradores, y guardó detalles de su vida en casa."]),
   ("Enseñanza", ["Enseñaba a los compañeros, los grandes sabios le preguntaban, y era referencia en jurisprudencia, hadiz y exégesis."]),
   ("Inteligencia", ["Conocida por inteligencia; preguntaba al Profeta lo que le confundía, deducía normas y corregía comprensión."]),
   ("Paciencia", ["Sufrió calumnia, tuvo paciencia y esperó el juicio de Dios hasta que reveló su inocencia, lección de confianza."], ("Corán 24:11", "Los que trajeron la calumnia son un grupo de vosotros.")),
   ("Lecciones", ["Buscar saber, inteligencia, verdad al narrar, paciencia en la prueba y enseñar el bien."]),
  ],
  "qa": [
   ("¿Por qué destacó Aisha?", "Por saber, jurisprudencia y narración; narró más de dos mil hadices."),
   ("¿Cómo aprendía?", "Cerca del Profeta, preguntaba lo que le confundía y entendía la religión."),
   ("¿Qué lección deja la calumnia?", "Paciencia y confianza en Dios, que defiende a sus siervos."),
  ],
  "summary": "Aisha fue sabia jurista, narró muchos hadices y enseñó a los compañeros; destacó por inteligencia y paciencia y fue referencia de saber."
 },
 "pt": {
  "title": "Aisha bint Abi Bakr: saber e jurisprudência",
  "intro": "Aisha é das mais sábias da comunidade; narrou muitos hadices do Profeta, ensinou jurisprudência aos companheiros e foi referência em saber e consulta.",
  "secs": [
   ("Origem", ["Cresceu em casa de saber e fé, casou-se com o Profeta e esteve perto dele, aprendendo de sua guia e entendendo a religião."]),
   ("Narração", ["Narrou mais de dois mil hadices, dos mais narradores, e guardou detalhes de sua vida em casa."]),
   ("Ensino", ["Ensinava aos companheiros, os grandes sábios lhe perguntavam, e era referência em jurisprudência, hadiz e exegese."]),
   ("Inteligência", ["Conhecida por inteligência; perguntava ao Profeta o que lhe confundia, deduzia normas e corrigia compreensão."]),
   ("Paciência", ["Sofreu calúnia, teve paciência e esperou o juízo de Deus até revelar sua inocência, lição de confiança."], ("Corão 24:11", "Os que trouxeram a calúnia são um grupo de vós.")),
   ("Lições", ["Buscar saber, inteligência, verdade ao narrar, paciência na provação e ensinar o bem."]),
  ],
  "qa": [
   ("Por que Aisha se destacou?", "Por saber, jurisprudência e narração; narrou mais de dois mil hadices."),
   ("Como aprendia?", "Perto do Profeta, perguntava o que lhe confundia e entendia a religião."),
   ("Que lição deixa a calúnia?", "Paciência e confiança em Deus, que defende seus servos."),
  ],
  "summary": "Aisha foi sábia jurista, narrou muitos hadices e ensinou aos companheiros; destacou-se por inteligência e paciência e foi referência de saber."
 }
},
{
 "n": 103,
 "ar": {
  "title": "فاطمة الزهراء: القدوة في البيت والزهد",
  "intro": "فاطمة بنت النبي ﷺ قدوة في البساطة والصبر وخدمة البيت، عاشت زاهدة قنوعة، وربت أبناءها على الإيمان، وكان النبي ﷺ يحبها ويكرمها.",
  "secs": [
   ("نشأتها", ["نشأت فاطمة في بيت النبوة، وتعلمت من أبيها الصدق والزهد، وعاشت حياة بسيطة بعيدة عن الترف."]),
   ("الزواج", ["تزوجت علي بن أبي طالب، وكان بيتها بيتًا بسيطًا، تعين زوجها وتخدم بيتها بيدها، وتصبر على شدة العيش."]),
   ("الخدمة", ["كانت فاطمة تطحن وتجلب الماء وتخدم بيتها، حتى شكت التعب، فعلمها النبي ﷺ التسبيح عند النوم."], ("البخاري", "ألا أدلكما على خير مما سألتماني؟ إذا أخذتما مضجعكما تسبحان ثلاثًا وثلاثين.")),
   ("الأمومة", ["ربت فاطمة الحسن والحسين على الإيمان والشجاعة، وغرس فيهما حب النبي ﷺ وأهل بيته."]),
   ("الزهد", ["عاشت فاطمة زاهدة قنوعة، لا تسأل الناس، وتؤثر باليسير، وتحتسب تعبها عند الله."]),
   ("الدروس", ["من سيرتها: البساطة، وخدمة البيت، والصبر على الشدة، وتربية الأبناء، والرضا بالقليل."]),
  ],
  "qa": [
   ("بماذا تميزت فاطمة؟", "بالبساطة والزهد والصبر وخدمة البيت وتربية أبنائها."),
   ("ماذا علمها النبي ﷺ عند التعب؟", "التسبيح ثلاثًا وثلاثين عند النوم."),
   ("ما دروس سيرتها؟", "البساطة وخدمة البيت والصبر والرضا وتربية الأبناء على الإيمان."),
  ],
  "summary": "فاطمة قدوة في البساطة والزهد وخدمة البيت والصبر، ربت أبناءها على الإيمان، وعلمها النبي ﷺ التسبيح عند التعب."
 },
 "es": {
  "title": "Fatima al-Zahra: ejemplo en el hogar y ascetismo",
  "intro": "Fatima, hija del Profeta, es ejemplo de sencillez, paciencia y servicio en el hogar; vivió austera y contenta, educó a sus hijos en la fe, y el Profeta la amaba y honraba.",
  "secs": [
   ("Origen", ["Creció en la casa de la profecía, aprendió de su padre verdad y austeridad, y vivió sencilla lejos del lujo."]),
   ("Matrimonio", ["Se casó con Ali ibn Abi Talib; su hogar fue sencillo, ayudaba a su esposo, servía con sus manos y tenía paciencia en la estrechez."]),
   ("Servicio", ["Molía, traía agua y servía su casa hasta cansarse; el Profeta le enseñó el tasbih al dormir."], ("Bujari", "¿Os indico algo mejor que lo que pedís? Al acostaros glorificad treinta y tres veces.")),
   ("Maternidad", ["Educó a Hasan y Husayn en fe y valentía, y sembró en ellos amor al Profeta y su familia."]),
   ("Ascetismo", ["Vivió austera y contenta, no pedía a la gente, prefería lo poco y buscaba recompensa por su esfuerzo."]),
   ("Lecciones", ["Sencillez, servicio del hogar, paciencia en la estrechez, educación de los hijos y contento con poco."]),
  ],
  "qa": [
   ("¿Por qué destacó Fatima?", "Por sencillez, austeridad, paciencia, servicio del hogar y educación de sus hijos."),
   ("¿Qué le enseñó el Profeta al cansarse?", "El tasbih treinta y tres veces al dormir."),
   ("¿Qué lecciones deja?", "Sencillez, servicio, paciencia, contento y educación en la fe."),
  ],
  "summary": "Fatima es ejemplo de sencillez, austeridad, servicio del hogar y paciencia; educó a sus hijos en la fe y el Profeta le enseñó el tasbih."
 },
 "pt": {
  "title": "Fátima al-Zahra: exemplo no lar e ascetismo",
  "intro": "Fátima, filha do Profeta, é exemplo de simplicidade, paciência e serviço no lar; viveu austera e contente, educou os filhos na fé, e o Profeta a amava e honrava.",
  "secs": [
   ("Origem", ["Cresceu na casa da profecia, aprendeu do pai verdade e austeridade, e viveu simples longe do luxo."]),
   ("Casamento", ["Casou-se com Ali ibn Abi Talib; seu lar foi simples, ajudava o esposo, servia com as mãos e tinha paciência na estreiteza."]),
   ("Serviço", ["Moía, trazia água e servia sua casa até cansar; o Profeta lhe ensinou o tasbih ao dormir."], ("Bujari", "¿Indico-vos algo melhor que o que pedis? Ao deitar glorificai trinta e três vezes.")),
   ("Maternidade", ["Educou Hasan e Husayn na fé e coragem, e semeou neles amor ao Profeta e sua família."]),
   ("Ascetismo", ["Viveu austera e contente, não pedia às pessoas, preferia o pouco e buscava recompensa pelo esforço."]),
   ("Lições", ["Simplicidade, serviço do lar, paciência na estreiteza, educação dos filhos e contento com pouco."]),
  ],
  "qa": [
   ("Por que Fátima se destacou?", "Por simplicidade, austeridade, paciência, serviço do lar e educação dos filhos."),
   ("O que o Profeta lhe ensinou ao cansar?", "O tasbih trinta e três vezes ao dormir."),
   ("Que lições deixa?", "Simplicidade, serviço, paciência, contento e educação na fé."),
  ],
  "summary": "Fátima é exemplo de simplicidade, austeridade, serviço do lar e paciência; educou os filhos na fé e o Profeta lhe ensinou o tasbih."
 }
},
{
 "n": 104,
 "ar": {
  "title": "أسماء بنت أبي بكر: الصبر والخدمة",
  "intro": "أسماء بنت أبي بكر من أوائل المسلمات، عرفت بالصبر واليقين والخدمة، حملت الطعام للنبي ﷺ وأبيها في الغار، وربت أبناءها على الشجاعة.",
  "secs": [
   ("إسلامها", ["أسلمت أسماء مبكرًا في مكة، وكانت من السابقين إلى الإسلام، وثبتت مع أبيها في بدء الدعوة."]),
   ("خدمة الغار", ["حملت أسماء الطعام والماء للنبي ﷺ وأبيها في غار ثور، وكانت تشق نطاقها لتربط به الطعام، فلقبت بذات النطاقين."], ("البخاري", "كانت أسماء تحمل الطعام إلى النبي ﷺ وأبي بكر في الغار.")),
   ("الصبر", ["صبرت أسماء على أذى المشركين، وهاجرت مع أهلها، وتحملت فراق أهلها في سبيل الله."]),
   ("الأمومة", ["ربت أسماء ابنها عبد الله على الشجاعة والصدق، وكانت تشجعه على الحق وتثبته عند الشدائد."]),
   ("الخدمة", ["عرفت أسماء بخدمتها لأهلها وجيرانها، وبسخائها، وحرصها على قضاء حوائج الناس."]),
   ("الدروس", ["من سيرتها: الصبر، واليقين، والخدمة، والثبات، وتربية الأبناء على الشجاعة، وبذل الجهد في نصرة الحق."]),
  ],
  "qa": [
   ("بماذا لقبت أسماء؟", "بذات النطاقين، لأنها شقت نطاقها لتربط الطعام للنبي ﷺ وأبيها."),
   ("كيف خدمت الدعوة؟", "حملت الطعام والماء في الغار، وصبرت على أذى المشركين، وهاجرت في سبيل الله."),
   ("كيف ربت ابنها؟", "على الشجاعة والصدق، وتثبته عند الشدائد."),
  ],
  "summary": "أسماء من أوائل المسلمات، خدمت الدعوة بحمل الطعام في الغار، وصبرت وثبتت، وربت ابنها على الشجاعة والصدق."
 },
 "es": {
  "title": "Asma bint Abi Bakr: paciencia y servicio",
  "intro": "Asma fue de las primeras musulmanas; conocida por paciencia, certeza y servicio; llevó comida al Profeta y a su padre en la cueva y educó a sus hijos en valentía.",
  "secs": [
   ("Islam", ["Abrazó el Islam temprano en La Meca, fue de los primeros, y se afirmó con su padre al inicio de la llamada."]),
   ("Servicio en la cueva", ["Llevó comida y agua al Profeta y a su padre en la cueva de Zawr; partió su cinturón para atar la comida y fue llamada la de los dos cinturones."], ("Bujari", "Asma llevaba comida al Profeta y a Abu Bakr en la cueva.")),
   ("Paciencia", ["Sufrió daño de los idólatras, emigró con su familia y soportó separación por Dios."]),
   ("Maternidad", ["Educó a su hijo Abd Allah en valentía y verdad; lo animaba al derecho y lo afirmaba en dificultades."]),
   ("Servicio", ["Conocida por servir a familia y vecinos, su generosidad y atender necesidades de la gente."]),
   ("Lecciones", ["Paciencia, certeza, servicio, firmeza, educar hijos en valentía y esfuerzo por el derecho."]),
  ],
  "qa": [
   ("¿Por qué se llamó la de los dos cinturones?", "Porque partió su cinturón para atar la comida al Profeta y a su padre."),
   ("¿Cómo sirvió a la llamada?", "Llevó comida y agua a la cueva, sufrió daño y emigró por Dios."),
   ("¿Cómo educó a su hijo?", "En valentía y verdad, afirmándolo en dificultades."),
  ],
  "summary": "Asma fue de las primeras musulmanas, sirvió a la llamada llevando comida a la cueva, tuvo paciencia y firmeza y educó a su hijo en valentía."
 },
 "pt": {
  "title": "Asma bint Abi Bakr: paciência e serviço",
  "intro": "Asma foi das primeiras muçulmanas; conhecida por paciência, certeza e serviço; levou comida ao Profeta e a seu pai na caverna e educou os filhos na coragem.",
  "secs": [
   ("Islã", ["Abraçou o Islã cedo em Meca, foi das primeiras, e se firmou com o pai no início do chamado."]),
   ("Serviço na caverna", ["Levou comida e água ao Profeta e a seu pai na caverna de Zawr; partiu o cinto para atar a comida e foi chamada a dos dois cintos."], ("Bujari", "Asma levava comida ao Profeta e a Abu Bakr na caverna.")),
   ("Paciência", ["Sofreu dano dos idólatras, emigrou com a família e suportou separação por Deus."]),
   ("Maternidade", ["Educou o filho Abd Allah na coragem e verdade; o animava ao direito e o afirmava nas dificuldades."]),
   ("Serviço", ["Conhecida por servir família e vizinhos, sua generosidade e atender necessidades das pessoas."]),
   ("Lições", ["Paciência, certeza, serviço, firmeza, educar filhos na coragem e esforço pelo direito."]),
  ],
  "qa": [
   ("Por que foi chamada a dos dois cintos?", "Porque partiu o cinto para atar a comida ao Profeta e a seu pai."),
   ("Como serviu ao chamado?", "Levou comida e água à caverna, sofreu dano e emigrou por Deus."),
   ("Como educou o filho?", "Na coragem e verdade, afirmando-o nas dificuldades."),
  ],
  "summary": "Asma foi das primeiras muçulmanas, serviu ao chamado levando comida à caverna, teve paciência e firmeza e educou o filho na coragem."
 }
},
{
 "n": 105,
 "ar": {
  "title": "أم سلمة: الحكمة والرأي",
  "intro": "أم سلمة من أمهات المؤمنين، عرفت بالحكمة والرأي السديد، وأشارت على النبي ﷺ في صلح الحديبية برأي أنقذ الموقف، وكانت عالمة صابرة.",
  "secs": [
   ("نشأتها", ["نشأت أم سلمة في بيت كريم، وتزوجت أبا سلمة، وهاجرت معه، وصبرت على مشاق الهجرة."]),
   ("الصبر", ["فقدت زوجها أبا سلمة، فصبرت واحتسبت، ودعت الله أن يخلفها خيرًا، فتزوجها النبي ﷺ."]),
   ("الحكمة", ["في صلح الحديبية أمر النبي ﷺ أصحابه بالحلق والنحر، فتوانوا، فأشارت أم سلمة أن يبدأ بنفسه، ففعل فتابعوه."], ("البخاري", "أشارت أم سلمة على النبي ﷺ في الحديبية.")),
   ("العلم", ["كانت أم سلمة من الفقيهات، وروت أحاديث، وسألها الصحابة في أمور الدين والنساء."]),
   ("الأمومة", ["ربت أم سلمة أبناءها على الإيمان، وكان بيتها بيت علم وعبادة وحسن خلق."]),
   ("الدروس", ["من سيرتها: الصبر على الفقد، والحكمة في الرأي، والعلم، وحسن المشورة، وتربية الأبناء."]),
  ],
  "qa": [
   ("بماذا عرفت أم سلمة؟", "بالحكمة والرأي السديد والعلم والصبر."),
   ("ما رأيها في الحديبية؟", "أشارت على النبي ﷺ أن يبدأ بالحلق والنحر بنفسه، فتابعه الصحابة."),
   ("ماذا نتعلم من سيرتها؟", "الصبر على الفقد، والحكمة في المشورة، والعلم، وتربية الأبناء."),
  ],
  "summary": "أم سلمة عالمة حكيمة صابرة، فقدت زوجها فصبرت، وأشارت على النبي ﷺ برأي سديد في الحديبية، وكانت مرجعًا في العلم."
 },
 "es": {
  "title": "Umm Salama: sabiduría y opinión",
  "intro": "Umm Salama, madre de los creyentes, conocida por sabiduría y opinión acertada; aconsejó al Profeta en Hudaybiyya con una opinión que salvó la situación, y fue sabia y paciente.",
  "secs": [
   ("Origen", ["Creció en casa noble, se casó con Abu Salama, emigró con él y tuvo paciencia en las dificultades de la emigración."]),
   ("Paciencia", ["Perdió a su esposo Abu Salama, tuvo paciencia y buscó recompensa, y pidió a Dios que le diera algo mejor; se casó con el Profeta."]),
   ("Sabiduría", ["En Hudaybiyya el Profeta ordenó afeitarse y sacrificar, y dudaron; ella le aconsejó empezar por sí mismo, lo hizo y lo siguieron."], ("Bujari", "Umm Salama aconsejó al Profeta en Hudaybiyya.")),
   ("Saber", ["Fue de las juristas, narró hadices y los compañeros le preguntaban sobre religión y mujeres."]),
   ("Maternidad", ["Educó a sus hijos en la fe, y su casa fue de saber, adoración y buen carácter."]),
   ("Lecciones", ["Paciencia en la pérdida, sabiduría en la opinión, saber, buen consejo y educación de los hijos."]),
  ],
  "qa": [
   ("¿Por qué destacó Umm Salama?", "Por sabiduría, opinión acertada, saber y paciencia."),
   ("¿Cuál fue su opinión en Hudaybiyya?", "Que el Profeta empezara por sí mismo la afeitada y el sacrificio, y lo siguieron."),
   ("¿Qué aprendemos de ella?", "Paciencia en la pérdida, sabiduría en el consejo, saber y educación."),
  ],
  "summary": "Umm Salama fue sabia, paciente y de opinión acertada; perdió a su esposo y tuvo paciencia, aconsejó en Hudaybiyya y fue referencia de saber."
 },
 "pt": {
  "title": "Umm Salama: sabedoria e opinião",
  "intro": "Umm Salama, mãe dos crentes, conhecida por sabedoria e opinião acertada; aconselhou o Profeta em Hudaybiyya com uma opinião que salvou a situação, e foi sábia e paciente.",
  "secs": [
   ("Origem", ["Cresceu em casa nobre, casou-se com Abu Salama, emigrou com ele e teve paciência nas dificuldades da emigração."]),
   ("Paciência", ["Perdeu o esposo Abu Salama, teve paciência e buscou recompensa, e pediu a Deus que lhe desse algo melhor; casou-se com o Profeta."]),
   ("Sabedoria", ["Em Hudaybiyya o Profeta ordenou raspar e sacrificar, e duvidaram; ela lhe aconselhou começar por si, ele o fez e o seguiram."], ("Bujari", "Umm Salama aconselhou o Profeta em Hudaybiyya.")),
   ("Saber", ["Foi das juristas, narrou hadices e os companheiros lhe perguntavam sobre religião e mulheres."]),
   ("Maternidade", ["Educou os filhos na fé, e sua casa foi de saber, adoração e bom caráter."]),
   ("Lições", ["Paciência na perda, sabedoria na opinião, saber, bom conselho e educação dos filhos."]),
  ],
  "qa": [
   ("Por que Umm Salama se destacou?", "Por sabedoria, opinião acertada, saber e paciência."),
   ("Qual foi sua opinião em Hudaybiyya?", "Que o Profeta começasse por si a raspagem e o sacrifício, e o seguiram."),
   ("O que aprendemos com ela?", "Paciência na perda, sabedoria no conselho, saber e educação."),
  ],
  "summary": "Umm Salama foi sábia, paciente e de opinião acertada; perdeu o esposo e teve paciência, aconselhou em Hudaybiyya e foi referência de saber."
 }
},
{
 "n": 106,
 "ar": {
  "title": "نساء بدر: الجهاد والتمريض",
  "intro": "شاركت نساء في غزوة بدر بخدمة المجاهدين وسقاية الماء وتمريض الجرحى، ومنهن أم عمارة نسيبة بنت كعب التي دافعت عن النبي ﷺ.",
  "secs": [
   ("مشاركة النساء", ["خرجت نساء مع المسلمين في بدر لسقاية الماء وتمريض الجرحى وحمل الطعام، ولم يكن خروجهن للقتال بل للخدمة."]),
   ("أم عمارة", ["أم عمارة نسيبة بنت كعب خرجت تسقي الماء، فلما اشتد القتال دافعت عن النبي ﷺ، وأصيبت في سبيل الله."], ("مسلم", "ما التفت يمينًا ولا شمالًا إلا وأراها تقاتل عني.")),
   ("التمريض", ["كانت النساء يداوين الجرحى ويحملن الماء، ويشجعن المجاهدين، فكان لهن أثر عظيم في المعركة."]),
   ("الصبر", ["صبرت نساء بدر على فقد الأزواج والأبناء، وثبتت قلوبهن، ولم يجزعن أمام الشدائد."]),
   ("التربية", ["ربت هؤلاء النساء أبناءهن على الجهاد والصدق، فخرج من بيوتهن أبطال حملوا راية الإسلام."]),
   ("الدروس", ["من سيرتهن: الشجاعة، والخدمة، والصبر، والثبات، وتربية الأبناء على الحق."]),
  ],
  "qa": [
   ("ماذا فعلت نساء بدر؟", "سقين الماء، ومرضن الجرحى، وحملن الطعام، وشجعن المجاهدين."),
   ("من هي أم عمارة؟", "نسيبة بنت كعب، دافعت عن النبي ﷺ في بدر وأصيبت في سبيل الله."),
   ("ما دروس سيرتهن؟", "الشجاعة والخدمة والصبر والثبات وتربية الأبناء على الحق."),
  ],
  "summary": "نساء بدر خدمن المجاهدين وسقين الماء ومرضن الجرحى، ومنهن أم عمارة التي دافعت عن النبي ﷺ، فضربن المثل في الشجاعة والصبر."
 },
 "es": {
  "title": "Las mujeres de Badr: esfuerzo y enfermería",
  "intro": "Mujeres participaron en Badr sirviendo a los combatientes, dando agua y cuidando heridos; entre ellas Umm Umara Nusayba, que defendió al Profeta.",
  "secs": [
   ("Participación", ["Salieron con los musulmanes en Badr para dar agua, cuidar heridos y llevar comida; no salieron a combatir sino a servir."]),
   ("Umm Umara", ["Nusayba bint Kab salió a dar agua; al intensificarse el combate defendió al Profeta y fue herida por Dios."], ("Muslim", "No miraba a derecha ni izquierda sin verla combatir por mí.")),
   ("Enfermería", ["Las mujeres curaban heridos, llevaban agua y animaban a los combatientes; su efecto en la batalla fue grande."]),
   ("Paciencia", ["Tuvieron paciencia por la pérdida de esposos e hijos, se afirmaron y no se desesperaron ante dificultades."]),
   ("Educación", ["Educaron a sus hijos en esfuerzo y verdad, y de sus casas salieron héroes que llevaron la bandera del Islam."]),
   ("Lecciones", ["Valentía, servicio, paciencia, firmeza y educar a los hijos en el derecho."]),
  ],
  "qa": [
   ("¿Qué hicieron las mujeres de Badr?", "Dieron agua, cuidaron heridos, llevaron comida y animaron a los combatientes."),
   ("¿Quién fue Umm Umara?", "Nusayba bint Kab, defendió al Profeta en Badr y fue herida por Dios."),
   ("¿Qué lecciones dejan?", "Valentía, servicio, paciencia, firmeza y educación en el derecho."),
  ],
  "summary": "Las mujeres de Badr sirvieron a los combatientes, dieron agua y cuidaron heridos; Umm Umara defendió al Profeta, y dieron ejemplo de valentía y paciencia."
 },
 "pt": {
  "title": "As mulheres de Badr: esforço e enfermagem",
  "intro": "Mulheres participaram em Badr servindo aos combatentes, dando água e cuidando feridos; entre elas Umm Umara Nusayba, que defendeu o Profeta.",
  "secs": [
   ("Participação", ["Saíram com os muçulmanos em Badr para dar água, cuidar feridos e levar comida; não saíram para combater mas para servir."]),
   ("Umm Umara", ["Nusayba bint Kab saiu para dar água; ao intensificar o combate defendeu o Profeta e foi ferida por Deus."], ("Muslim", "Não olhava à direita nem à esquerda sem vê-la combater por mim.")),
   ("Enfermagem", ["As mulheres curavam feridos, levavam água e animavam os combatentes; seu efeito na batalha foi grande."]),
   ("Paciência", ["Tiveram paciência pela perda de esposos e filhos, se afirmaram e não se desesperaram diante das dificuldades."]),
   ("Educação", ["Educaram os filhos no esforço e verdade, e de suas casas saíram heróis que levaram a bandeira do Islã."]),
   ("Lições", ["Coragem, serviço, paciência, firmeza e educar os filhos no direito."]),
  ],
  "qa": [
   ("O que fizeram as mulheres de Badr?", "Deram água, cuidaram feridos, levaram comida e animaram os combatentes."),
   ("Quem foi Umm Umara?", "Nusayba bint Kab, defendeu o Profeta em Badr e foi ferida por Deus."),
   ("Que lições deixam?", "Coragem, serviço, paciência, firmeza e educação no direito."),
  ],
  "summary": "As mulheres de Badr serviram aos combatentes, deram água e cuidaram feridos; Umm Umara defendeu o Profeta, e deram exemplo de coragem e paciência."
 }
},
{
 "n": 107,
 "ar": {
  "title": "زينب بنت جحش: العفة والعمل والصدقة",
  "intro": "زينب بنت جحش من أمهات المؤمنين، عرفت بالعفة والاجتهاد في العمل والصدقة، وكانت تعمل بيدها وتتصدق، وتحرص على الصلاة والقيام.",
  "secs": [
   ("نشأتها", ["نشأت زينب في بيت كريم، وتزوجت النبي ﷺ، فكانت من أمهات المؤمنين، وعاشت عفة وقناعة."]),
   ("العمل", ["كانت زينب تعمل بيدها وتدبغ الجلود وتخيط، وتنفق من عملها، وكانت لا تكره العمل الشريف."]),
   ("الصدقة", ["عرفت زينب بكثرة الصدقة، وكانت تتصدق بمالها على الفقراء، وتؤثر بالمعروف، حتى عرفت بأم المساكين."], ("مسلم", "كانت زينب تعمل بيدها وتتصدق.")),
   ("العبادة", ["كانت زينب تحافظ على الصلاة والقيام والذكر، وتجتهد في العبادة، وتحرص على رضا الله."]),
   ("العفة", ["عرفت زينب بالعفة والحياء، وحفظ اللسان، والبعد عن مواطن الشبهة، مع حسن الخلق."]),
   ("الدروس", ["من سيرتها: العمل الشريف، والصدقة، والعفة، والاجتهاد في العبادة، والقناعة، والإحسان إلى الفقراء."]),
  ],
  "qa": [
   ("بماذا عرفت زينب بنت جحش؟", "بالعفة والعمل بيدها والصدقة والاجتهاد في العبادة."),
   ("كيف كانت تتصدق؟", "كانت تعمل وتدبغ وتخيط، وتتصدق من مالها على الفقراء حتى عرفت بأم المساكين."),
   ("ما دروس سيرتها؟", "العمل الشريف، والصدقة، والعفة، والاجتهاد في العبادة، والإحسان إلى الفقراء."),
  ],
  "summary": "زينب بنت جحش قدوة في العفة والعمل والصدقة، كانت تعمل بيدها وتنفق على الفقراء، وتجتهد في العبادة، فعرفت بأم المساكين."
 },
 "es": {
  "title": "Zaynab bint Jahsh: castidad, trabajo y caridad",
  "intro": "Zaynab, madre de los creyentes, conocida por castidad, esfuerzo en el trabajo y caridad; trabajaba con sus manos, daba caridad y cuidaba oración y oración nocturna.",
  "secs": [
   ("Origen", ["Creció en casa noble, se casó con el Profeta, fue madre de los creyentes y vivió casta y contenta."]),
   ("Trabajo", ["Trabajaba con sus manos, curtía cueros y cosía, gastaba de su trabajo y no desdeñaba el trabajo digno."]),
   ("Caridad", ["Conocida por mucha caridad; daba su dinero a los pobres y prefería el bien, llamada madre de los pobres."], ("Muslim", "Zaynab trabajaba con sus manos y daba caridad.")),
   ("Adoración", ["Cuidaba oración, oración nocturna y recuerdo, se esforzaba en adoración y buscaba el agrado de Dios."]),
   ("Castidad", ["Conocida por castidad y pudor, guardar la lengua y evitar focos de duda, con buen carácter."]),
   ("Lecciones", ["Trabajo digno, caridad, castidad, esfuerzo en adoración, contento y bondad con los pobres."]),
  ],
  "qa": [
   ("¿Por qué destacó Zaynab?", "Por castidad, trabajo con sus manos, caridad y esfuerzo en adoración."),
   ("¿Cómo daba caridad?", "Trabajaba, curtía y cosía, y daba de su dinero a los pobres, llamada madre de los pobres."),
   ("¿Qué lecciones deja?", "Trabajo digno, caridad, castidad, adoración y bondad con los pobres."),
  ],
  "summary": "Zaynab bint Jahsh es ejemplo de castidad, trabajo y caridad; trabajaba con sus manos y daba a los pobres, y se esforzaba en adoración."
 },
 "pt": {
  "title": "Zaynab bint Jahsh: castidade, trabalho e caridade",
  "intro": "Zaynab, mãe dos crentes, conhecida por castidade, esforço no trabalho e caridade; trabalhava com as mãos, dava caridade e cuidava da oração e da oração noturna.",
  "secs": [
   ("Origem", ["Cresceu em casa nobre, casou-se com o Profeta, foi mãe dos crentes e viveu casta e contente."]),
   ("Trabalho", ["Trabalhava com as mãos, curtia couros e costurava, gastava de seu trabalho e não desdenhava o trabalho digno."]),
   ("Caridade", ["Conhecida por muita caridade; dava seu dinheiro aos pobres e preferia o bem, chamada mãe dos pobres."], ("Muslim", "Zaynab trabalhava com as mãos e dava caridade.")),
   ("Adoração", ["Cuidava oração, oração noturna e lembrança, se esforçava na adoração e buscava o agrado de Deus."]),
   ("Castidade", ["Conhecida por castidade e pudor, guardar a língua e evitar focos de dúvida, com bom caráter."]),
   ("Lições", ["Trabalho digno, caridade, castidade, esforço na adoração, contento e bondade com os pobres."]),
  ],
  "qa": [
   ("Por que Zaynab se destacou?", "Por castidade, trabalho com as mãos, caridade e esforço na adoração."),
   ("Como dava caridade?", "Trabalhava, curtia e costurava, e dava de seu dinheiro aos pobres, chamada mãe dos pobres."),
   ("Que lições deixa?", "Trabalho digno, caridade, castidade, adoração e bondade com os pobres."),
  ],
  "summary": "Zaynab bint Jahsh é exemplo de castidade, trabalho e caridade; trabalhava com as mãos e dava aos pobres, e se esforçava na adoração."
 }
},
{
 "n": 108,
 "ar": {
  "title": "حفصة بنت عمر: حفظ القرآن",
  "intro": "حفصة بنت عمر من أمهات المؤمنين، عرفت بالعلم وحفظ القرآن، وكانت من الحافظات، وحفظت أول نسخة مكتوبة من القرآن بأمر أبي بكر.",
  "secs": [
   ("نشأتها", ["نشأت حفصة في بيت عمر بن الخطاب، بيت علم وورع، فتعلمت القرآن والفقه، وتزوجت النبي ﷺ."]),
   ("حفظ القرآن", ["كانت حفصة من حافظات القرآن، وقد حفظت الصحف التي جمع فيها القرآن في عهد أبي بكر، وكانت عندها."], ("البخاري", "كانت الصحف التي جمع فيها القرآن عند حفصة.")),
   ("العلم", ["عرفت حفصة بالعلم والفقه، وروت أحاديث، وكانت من الفقيهات العالمات، وسألها الصحابة."]),
   ("العبادة", ["كانت حفصة تحافظ على الصلاة والصيام والقيام، وتجتهد في الطاعة، وتكثر من الذكر."]),
   ("الصبر", ["صبرت حفصة على فقد زوجها الأول، وعلى مشاق الحياة، وثبتت مع النبي ﷺ في بيته."]),
   ("الدروس", ["من سيرتها: حفظ القرآن، والعلم، والعبادة، والصبر، وحفظ الأمانة، والاجتهاد في الطاعة."]),
  ],
  "qa": [
   ("بماذا عرفت حفصة؟", "بالعلم وحفظ القرآن، وكانت من الحافظات."),
   ("ماذا حفظت حفصة؟", "الصحف التي جمع فيها القرآن في عهد أبي بكر، وكانت عندها."),
   ("ما دروس سيرتها؟", "حفظ القرآن، والعلم، والعبادة، والصبر، وحفظ الأمانة."),
  ],
  "summary": "حفصة بنت عمر عالمة حافظة، حفظت الصحف التي جمع فيها القرآن، وعرفت بالعلم والعبادة والصبر وحفظ الأمانة."
 },
 "es": {
  "title": "Hafsa bint Umar: la memorización del Corán",
  "intro": "Hafsa, madre de los creyentes, conocida por saber y memorización del Corán; fue de las memorizadoras y guardó la primera copia escrita del Corán por orden de Abu Bakr.",
  "secs": [
   ("Origen", ["Creció en casa de Umar ibn al-Jattab, casa de saber y piedad; aprendió Corán y jurisprudencia y se casó con el Profeta."]),
   ("Memorización", ["Fue de las memorizadoras del Corán y guardó las hojas donde se reunió el Corán en tiempo de Abu Bakr, que estaban con ella."], ("Bujari", "Las hojas donde se reunió el Corán estaban con Hafsa.")),
   ("Saber", ["Conocida por saber y jurisprudencia, narró hadices, fue de las juristas sabias y los compañeros le preguntaban."]),
   ("Adoración", ["Cuidaba oración, ayuno y oración nocturna, se esforzaba en obediencia y multiplicaba el recuerdo."]),
   ("Paciencia", ["Tuvo paciencia por la pérdida de su primer esposo y las dificultades, y se afirmó con el Profeta en su casa."]),
   ("Lecciones", ["Memorizar el Corán, saber, adoración, paciencia, guardar el depósito y esfuerzo en obediencia."]),
  ],
  "qa": [
   ("¿Por qué destacó Hafsa?", "Por saber y memorización del Corán; fue de las memorizadoras."),
   ("¿Qué guardó Hafsa?", "Las hojas donde se reunió el Corán en tiempo de Abu Bakr."),
   ("¿Qué lecciones deja?", "Memorizar el Corán, saber, adoración, paciencia y guardar el depósito."),
  ],
  "summary": "Hafsa bint Umar fue sabia y memorizadora, guardó las hojas del Corán reunido, y destacó por saber, adoración, paciencia y fidelidad al depósito."
 },
 "pt": {
  "title": "Hafsa bint Umar: a memorização do Corão",
  "intro": "Hafsa, mãe dos crentes, conhecida por saber e memorização do Corão; foi das memorizadoras e guardou a primeira cópia escrita do Corão por ordem de Abu Bakr.",
  "secs": [
   ("Origem", ["Cresceu na casa de Umar ibn al-Khattab, casa de saber e piedade; aprendeu Corão e jurisprudência e casou-se com o Profeta."]),
   ("Memorização", ["Foi das memorizadoras do Corão e guardou as folhas onde se reuniu o Corão no tempo de Abu Bakr, que estavam com ela."], ("Bujari", "As folhas onde se reuniu o Corão estavam com Hafsa.")),
   ("Saber", ["Conhecida por saber e jurisprudência, narrou hadices, foi das juristas sábias e os companheiros lhe perguntavam."]),
   ("Adoração", ["Cuidava oração, jejum e oração noturna, se esforçava na obediência e multiplicava a lembrança."]),
   ("Paciência", ["Teve paciência pela perda do primeiro esposo e dificuldades, e se firmou com o Profeta em sua casa."]),
   ("Lições", ["Memorizar o Corão, saber, adoração, paciência, guardar o depósito e esforço na obediência."]),
  ],
  "qa": [
   ("Por que Hafsa se destacou?", "Por saber e memorização do Corão; foi das memorizadoras."),
   ("O que guardou Hafsa?", "As folhas onde se reuniu o Corão no tempo de Abu Bakr."),
   ("Que lições deixa?", "Memorizar o Corão, saber, adoração, paciência e guardar o depósito."),
  ],
  "summary": "Hafsa bint Umar foi sábia e memorizadora, guardou as folhas do Corão reunido, e destacou-se por saber, adoração, paciência e fidelidade ao depósito."
 }
},
{
 "n": 109,
 "ar": {
  "title": "أم أيمن: الرعاية والوفاء",
  "intro": "أم أيمن بركة الحبشية من أوائل المسلمات، رعت النبي ﷺ في صغره، وهاجرت وصبرت، وكان النبي ﷺ يبرها ويقول إنها أمه بعد أمه.",
  "secs": [
   ("نشأتها", ["كانت أم أيمن جارية في بيت النبي ﷺ، فرعت النبي ﷺ في صغره، وعاشت معه في بيت جده ثم عمه."]),
   ("الرعاية", ["اعتنمت أم أيمن بالنبي ﷺ في طفولته، وخدمته، وكانت له كالأم في الحنان والرعاية."], ("مسلم", "أم أيمن أمي بعد أمي.")),
   ("الإسلام", ["أسلمت أم أيمن مبكرًا، وهاجرت إلى المدينة، وثبتت مع المسلمين في بدء الدعوة."]),
   ("الصبر", ["صبرت أم أيمن على مشاق الهجرة، وفقد زوجها، وتربية ابنها أسامة، وثبتت على دينها."]),
   ("الوفاء", ["كان النبي ﷺ يزور أم أيمن ويكرمها، ويقول إنها أمه بعد أمه، فكانت قدوة في الوفاء والبر."]),
   ("الدروس", ["من سيرتها: الرعاية، والوفاء، والصبر، والهجرة، والبر بالأمهات، وحسن الخلق."]),
  ],
  "qa": [
   ("من هي أم أيمن؟", "بركة الحبشية، من أوائل المسلمات، رعت النبي ﷺ في صغره."),
   ("ماذا قال النبي ﷺ عنها؟", "إنها أمه بعد أمه، وكان يبرها ويكرمها."),
   ("ما دروس سيرتها؟", "الرعاية، والوفاء، والصبر، والهجرة، والبر، وحسن الخلق."),
  ],
  "summary": "أم أيمن رعت النبي ﷺ في صغره، وأسلمت وهاجرت وصبرت، وكان النبي ﷺ يبرها ويقول إنها أمه بعد أمه، فكانت قدوة في الوفاء."
 },
 "es": {
  "title": "Umm Ayman: cuidado y fidelidad",
  "intro": "Umm Ayman, Baraka la abisinia, de las primeras musulmanas; cuidó al Profeta de pequeño, emigró y tuvo paciencia, y el Profeta la honraba y decía que era su madre después de su madre.",
  "secs": [
   ("Origen", ["Fue sirvienta en la casa del Profeta y lo cuidó de pequeño; vivió con él en casa de su abuelo y luego de su tío."]),
   ("Cuidado", ["Atendió al Profeta en su infancia y lo sirvió, y fue como una madre en cariño y cuidado."], ("Muslim", "Umm Ayman es mi madre después de mi madre.")),
   ("Islam", ["Abrazó el Islam temprano, emigró a Medina y se afirmó con los musulmanes al inicio de la llamada."]),
   ("Paciencia", ["Sufrió las dificultades de la emigración, la pérdida de su esposo y la educación de su hijo Usama, y se afirmó."]),
   ("Fidelidad", ["El Profeta la visitaba y honraba, y decía que era su madre después de su madre; ejemplo de fidelidad y bondad."]),
   ("Lecciones", ["Cuidado, fidelidad, paciencia, emigración, bondad con las madres y buen carácter."]),
  ],
  "qa": [
   ("¿Quién fue Umm Ayman?", "Baraka la abisinia, de las primeras musulmanas, cuidó al Profeta de pequeño."),
   ("¿Qué dijo el Profeta de ella?", "Que era su madre después de su madre, y la honraba."),
   ("¿Qué lecciones deja?", "Cuidado, fidelidad, paciencia, emigración, bondad y buen carácter."),
  ],
  "summary": "Umm Ayman cuidó al Profeta de pequeño, abrazó el Islam, emigró y tuvo paciencia; el Profeta la honraba y decía que era su madre después de su madre."
 },
 "pt": {
  "title": "Umm Ayman: cuidado e fidelidade",
  "intro": "Umm Ayman, Baraka a abissínia, das primeiras muçulmanas; cuidou do Profeta pequeno, emigrou e teve paciência, e o Profeta a honrava e dizia que era sua mãe depois de sua mãe.",
  "secs": [
   ("Origem", ["Foi serva na casa do Profeta e o cuidou pequeno; viveu com ele na casa do avô e depois do tio."]),
   ("Cuidado", ["Atendeu o Profeta em sua infância e o serviu, e foi como mãe em carinho e cuidado."], ("Muslim", "Umm Ayman é minha mãe depois de minha mãe.")),
   ("Islã", ["Abraçou o Islã cedo, emigrou para Medina e se firmou com os muçulmanos no início do chamado."]),
   ("Paciência", ["Sofreu as dificuldades da emigração, a perda do esposo e a educação do filho Usama, e se firmou."]),
   ("Fidelidade", ["O Profeta a visitava e honrava, e dizia que era sua mãe depois de sua mãe; exemplo de fidelidade e bondade."]),
   ("Lições", ["Cuidado, fidelidade, paciência, emigração, bondade com as mães e bom caráter."]),
  ],
  "qa": [
   ("Quem foi Umm Ayman?", "Baraka a abissínia, das primeiras muçulmanas, cuidou do Profeta pequeno."),
   ("O que o Profeta disse dela?", "Que era sua mãe depois de sua mãe, e a honrava."),
   ("Que lições deixa?", "Cuidado, fidelidade, paciência, emigração, bondade e bom caráter."),
  ],
  "summary": "Umm Ayman cuidou do Profeta pequeno, abraçou o Islã, emigrou e teve paciência; o Profeta a honrava e dizia que era sua mãe depois de sua mãe."
 }
},
{
 "n": 110,
 "ar": {
  "title": "مراجعة المحطة التاسعة",
  "intro": "بعد مائة وعشرة دروس نراجع سير نساء الأمة: خديجة وعائشة وفاطمة وأسماء وأم سلمة ونساء بدر وزينب وحفصة وأم أيمن، ونستخلص الدروس.",
  "secs": [
   ("العلم والعمل", ["خديجة تاجرة أمينة، وعائشة عالمة فقيهة، وحفصة حافظة للقرآن، وهن قدوة في الجمع بين العلم والعمل."]),
   ("البيت والأسرة", ["فاطمة قدوة في البساطة وخدمة البيت، وأم سلمة في الحكمة، وأم أيمن في الرعاية والوفاء."]),
   ("الشجاعة والخدمة", ["أسماء حملت الطعام في الغار، ونساء بدر سقين الماء ومرضن الجرحى، وأم عمارة دافعت عن النبي ﷺ."]),
   ("الصبر والثبات", ["صبرت هؤلاء النساء على الفقد والأذى والهجرة، وثبتن على الدين، فكن قدوة للأجيال."]),
   ("الدروس المشتركة", ["الأمانة، والعلم، والصبر، والوفاء، والخدمة، والصدقة، والعبادة، وحسن الخلق، تجمع سير هؤلاء النساء."]),
   ("خطة", ["تختار المرأة قدوة من هؤلاء، وتقرأ سيرتها، وتقتدي بها في خلق واحد، وتعلمها أبناءها."]),
  ],
  "qa": [
   ("من نساء الأمة اللواتي مررن في المحطة؟", "خديجة وعائشة وفاطمة وأسماء وأم سلمة ونساء بدر وزينب وحفصة وأم أيمن."),
   ("ما الدروس المشتركة في سيرهن؟", "الأمانة والعلم والصبر والوفاء والخدمة والصدقة والعبادة وحسن الخلق."),
   ("كيف تقتدي المرأة بهن؟", "باختيار قدوة وقراءة سيرتها والاقتداء بها في خلق واحد وتعليمها أبناءها."),
  ],
  "summary": "المحطة التاسعة تجمع سير نساء الأمة في العلم والعمل والبيت والشجاعة والصبر، ودروسهن الأمانة والوفاء والخدمة وحسن الخلق."
 },
 "es": {
  "title": "Repaso de la novena etapa",
  "intro": "Tras ciento diez lecciones repasamos vidas de mujeres de la comunidad: Jadiya, Aisha, Fatima, Asma, Umm Salama, las de Badr, Zaynab, Hafsa y Umm Ayman, y sus lecciones.",
  "secs": [
   ("Saber y trabajo", ["Jadiya comerciante honesta, Aisha sabia jurista y Hafsa memorizadora; ejemplo de unir saber y trabajo."]),
   ("Hogar y familia", ["Fatima ejemplo de sencillez y servicio, Umm Salama de sabiduría, y Umm Ayman de cuidado y fidelidad."]),
   ("Valor y servicio", ["Asma llevó comida a la cueva, las de Badr dieron agua y cuidaron heridos, y Umm Umara defendió al Profeta."]),
   ("Paciencia y firmeza", ["Tuvieron paciencia en pérdida, daño y emigración, y se afirmaron en la religión, ejemplo para generaciones."]),
   ("Lecciones comunes", ["Honestidad, saber, paciencia, fidelidad, servicio, caridad, adoración y buen carácter reúnen sus vidas."]),
   ("Plan", ["Elige una de ellas como modelo, lee su vida, la imita en una virtud y se la enseña a sus hijos."]),
  ],
  "qa": [
   ("¿Qué mujeres pasaron por la etapa?", "Jadiya, Aisha, Fatima, Asma, Umm Salama, las de Badr, Zaynab, Hafsa y Umm Ayman."),
   ("¿Qué lecciones comunes hay?", "Honestidad, saber, paciencia, fidelidad, servicio, caridad, adoración y buen carácter."),
   ("¿Cómo las imita?", "Eligiendo modelo, leyendo su vida, imitando una virtud y enseñándola a sus hijos."),
  ],
  "summary": "La novena etapa reúne vidas de mujeres de la comunidad en saber, trabajo, hogar, valor y paciencia, con lecciones de honestidad, fidelidad y servicio."
 },
 "pt": {
  "title": "Revisão da nona etapa",
  "intro": "Após cento e dez lições revisamos vidas de mulheres da comunidade: Khadija, Aisha, Fátima, Asma, Umm Salama, as de Badr, Zaynab, Hafsa e Umm Ayman, e suas lições.",
  "secs": [
   ("Saber e trabalho", ["Khadija comerciante honesta, Aisha sábia jurista e Hafsa memorizadora; exemplo de unir saber e trabalho."]),
   ("Lar e família", ["Fátima exemplo de simplicidade e serviço, Umm Salama de sabedoria, e Umm Ayman de cuidado e fidelidade."]),
   ("Coragem e serviço", ["Asma levou comida à caverna, as de Badr deram água e cuidaram feridos, e Umm Umara defendeu o Profeta."]),
   ("Paciência e firmeza", ["Tiveram paciência na perda, dano e emigração, e se firmaram na religião, exemplo para gerações."]),
   ("Lições comuns", ["Honestidade, saber, paciência, fidelidade, serviço, caridade, adoração e bom caráter reúnem suas vidas."]),
   ("Plano", ["Escolhe uma delas como modelo, lê sua vida, a imita numa virtude e a ensina aos filhos."]),
  ],
  "qa": [
   ("Que mulheres passaram pela etapa?", "Khadija, Aisha, Fátima, Asma, Umm Salama, as de Badr, Zaynab, Hafsa e Umm Ayman."),
   ("Que lições comuns há?", "Honestidade, saber, paciência, fidelidade, serviço, caridade, adoração e bom caráter."),
   ("Como as imita?", "Escolhendo modelo, lendo sua vida, imitando uma virtude e ensinando aos filhos."),
  ],
  "summary": "A nona etapa reúne vidas de mulheres da comunidade em saber, trabalho, lar, coragem e paciência, com lições de honestidade, fidelidade e serviço."
 }
},
]
