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
 "n": 121,
 "ar": {
  "title": "سورة مريم: مريم الصديقة",
  "intro": "سورة مريم تحكي قصة مريم الصديقة، التي عبدت الله وصدقت بكلماته، فاصطفاها الله وطهرها، وجعلها آية للعالمين.",
  "secs": [
   ("مريم في السورة", ["ذكر القرآن مريم ابنة عمران، واصطفاء الله لها، وعبادتها وانقطاعها لله في المحراب، وصدقها ويقينها."], ("مريم 16", "واذكر في الكتاب مريم إذ انتبذت من أهلها مكانًا شرقيًّا.")),
   ("الاصطفاء", ["اصطفى الله مريم وطهرها على نساء العالمين، وكانت صادقة مؤمنة، تحفظ نفسها وتتقرب إلى الله."], ("آل عمران 42", "إن الله اصطفاك وطهرك واصطفاك على نساء العالمين.")),
   ("المعجزة", ["جاءها جبريل فبشرها بعيسى، فتعجبت كيف يكون لها ولد ولم يمسسها بشر، فأخبرها أن ذلك على الله يسير."]),
   ("الصبر", ["تحملت مريم ألم الحمل والولادة وحدها، وقالت يا ليتني مت قبل هذا، فجاءها الفرج من الله ونطق عيسى في المهد."]),
   ("العبادة", ["كانت مريم قانتة عابدة، تصلي وتذكر الله، وتصوم، وتترك ما لا يعنيها، فكانت قدوة في العبادة والطهر."]),
   ("الدروس", ["من سورة مريم: الصدق، والعبادة، واليقين، والصبر على البلاء، وحفظ العرض، والثقة بوعد الله."]),
  ],
  "qa": [
   ("من هي مريم؟", "ابنة عمران، اصطفاها الله وطهرها، وصدقت بكلمات الله، وجعلها آية للعالمين."),
   ("ما معجزة مريم؟", "بشرها جبريل بعيسى، فحملت به بلا بشر، ونطق عيسى في المهد."),
   ("ماذا نتعلم من سورة مريم؟", "الصدق والعبادة واليقين والصبر وحفظ العرض والثقة بوعد الله."),
  ],
  "summary": "سورة مريم تحكي قصة مريم الصديقة، اصطفاها الله وطهرها، وعبدت وصبرت، فكانت آية للعالمين وقدوة في العبادة والطهر."
 },
 "es": {
  "title": "Sura Maryam: María la veraz",
  "intro": "La sura Maryam narra a María la veraz, que adoró a Dios, creyó en Sus palabras; Dios la eligió, la purificó y la hizo signo para los mundos.",
  "secs": [
   ("María en la sura", ["El Corán menciona a María hija de Imran, la elección de Dios, su adoración y retiro en el mihrab, su verdad y certeza."], ("Corán 19:16", "Recuerda en el Libro a María, cuando se retiró de su familia a un lugar oriental.")),
   ("Elección", ["Dios eligió a María y la purificó sobre las mujeres del mundo; fue veraz, creyente, guardó su honor y se acercó a Dios."], ("Corán 3:42", "Dios te eligió, te purificó y te eligió sobre las mujeres del mundo.")),
   ("Milagro", ["Gabriel le anunció a Isa; se extrañó de tener hijo sin ser tocada, y le dijo que eso es fácil para Dios."]),
   ("Paciencia", ["Soportó el embarazo y parto sola, dijo ojalá hubiera muerto antes; llegó el alivio de Dios e Isa habló en la cuna."]),
   ("Adoración", ["Fue constante, adoradora, oraba, recordaba a Dios, ayunaba y dejaba lo que no le importaba; ejemplo de adoración y pureza."]),
   ("Lecciones", ["Verdad, adoración, certeza, paciencia en la prueba, guardar el honor y confiar en la promesa de Dios."]),
  ],
  "qa": [
   ("¿Quién fue María?", "Hija de Imran; Dios la eligió y purificó, creyó en Sus palabras y la hizo signo para los mundos."),
   ("¿Cuál fue su milagro?", "Gabriel le anunció a Isa; lo concibió sin hombre, e Isa habló en la cuna."),
   ("¿Qué aprendemos?", "Verdad, adoración, certeza, paciencia, guardar el honor y confiar en Dios."),
  ],
  "summary": "La sura Maryam narra a María la veraz, elegida y purificada; adoró y tuvo paciencia, y fue signo para los mundos y ejemplo de pureza."
 },
 "pt": {
  "title": "Surata Maryam: Maria, a veraz",
  "intro": "A surata Maryam narra Maria, a veraz, que adorou a Deus e creu em Suas palavras; Deus a escolheu, purificou e fez sinal para os mundos.",
  "secs": [
   ("Maria na surata", ["O Corão menciona Maria, filha de Imran, a escolha de Deus, sua adoração e retiro no mihrab, sua verdade e certeza."], ("Corão 19:16", "Lembra no Livro Maria, quando se retirou de sua família a um lugar oriental.")),
   ("Escolha", ["Deus escolheu Maria e a purificou sobre as mulheres do mundo; foi veraz, crente, guardou sua honra e se aproximou de Deus."], ("Corão 3:42", "Deus te escolheu, te purificou e te escolheu sobre as mulheres do mundo.")),
   ("Milagre", ["Gabriel anunciou Isa; estranhou ter filho sem ser tocada, e ele disse que isso é fácil para Deus."]),
   ("Paciência", ["Suportou a gravidez e o parto sozinha, disse oxalá tivesse morrido antes; veio o alívio de Deus e Isa falou no berço."]),
   ("Adoração", ["Foi constante, adoradora, orava, lembrava Deus, jejuava e deixava o que não lhe importava; exemplo de adoração e pureza."]),
   ("Lições", ["Verdade, adoração, certeza, paciência na provação, guardar a honra e confiar na promessa de Deus."]),
  ],
  "qa": [
   ("Quem foi Maria?", "Filha de Imran; Deus a escolheu e purificou, creu em Suas palavras e a fez sinal para os mundos."),
   ("Qual foi seu milagre?", "Gabriel anunciou Isa; o concebeu sem homem, e Isa falou no berço."),
   ("O que aprendemos?", "Verdade, adoração, certeza, paciência, guardar a honra e confiar em Deus."),
  ],
  "summary": "A surata Maryam narra Maria, a veraz, escolhida e purificada; adorou e teve paciência, e foi sinal para os mundos e exemplo de pureza."
 }
},
{
 "n": 122,
 "ar": {
  "title": "سورة النساء: حقوق النساء والعدل",
  "intro": "سورة النساء تبين حقوق النساء واليتامى والأسرة، وتأمر بالعدل والإحسان، وتحذر من أكل أموال الناس بالباطل، وتحفظ حقوق الضعفاء.",
  "secs": [
   ("حقوق النساء", ["افتتحت السورة ببيان أن النساء شقائق الرجال في الإنسانية، ولهن حقوق وعليهن واجبات، وأمرت بإيتاء الصدقات وحفظ الحقوق."], ("النساء 1", "واتقوا الله الذي تساءلون به والأرحام.")),
   ("حقوق اليتامى", ["أمرت السورة بحفظ أموال اليتامى وعدم أكلها، وإعطائهم حقوقهم، والعدل بينهم، والرفق بهم."]),
   ("الميراث", ["بينت السورة أن للنساء نصيبًا في الميراث، وحفظت حقوقهن بعد أن كن محرومات، وأمرت بالعدل في القسمة."]),
   ("العشرة", ["أمرت السورة بحسن العشرة مع النساء، والرفق بهن، والإصلاح عند الخلاف، وترك الظلم والإضرار."], ("النساء 19", "وعاشروهن بالمعروف.")),
   ("العدل", ["أمرت السورة بالعدل والقسط، وعدم اتباع الهوى، والصلح بين الناس، وحفظ الأمانات، والإحسان إلى الضعفاء."]),
   ("الدروس", ["من السورة: العدل، وحفظ حقوق النساء واليتامى، وحسن العشرة، والإصلاح، وترك الظلم، والأمانة."]),
  ],
  "qa": [
   ("ماذا تبين سورة النساء؟", "حقوق النساء واليتامى والأسرة، وتأمر بالعدل والإحسان وحفظ الحقوق."),
   ("ما حق النساء في الميراث؟", "لهن نصيب شرعي في الميراث، وقد حفظت السورة حقهن."),
   ("كيف تكون العشرة؟", "بالمعروف والرفق والإصلاح عند الخلاف، وترك الظلم والإضرار."),
  ],
  "summary": "سورة النساء تبين حقوق النساء واليتامى، وتأمر بالعدل وحسن العشرة وحفظ الأمانات، وتحذر من الظلم وأكل الأموال بالباطل."
 },
 "es": {
  "title": "Sura An-Nisa: derechos de las mujeres y justicia",
  "intro": "La sura An-Nisa explica derechos de mujeres, huérfanos y familia, ordena justicia y bondad, advierte de comer bienes ajenos y guarda derechos de los débiles.",
  "secs": [
   ("Derechos", ["La sura abre mostrando que la mujer comparte humanidad con el hombre, con derechos y deberes, y ordena dar dotes y guardar derechos."], ("Corán 4:1", "Temed a Dios, por quien os pedís, y a los lazos de parentesco.")),
   ("Huérfanos", ["Ordena guardar sus bienes, no comerlos, darles sus derechos, ser justos y tiernos con ellos."]),
   ("Herencia", ["Muestra que las mujeres tienen parte en la herencia, guardó sus derechos tras haber sido privadas y ordenó justicia en el reparto."]),
   ("Trato", ["Ordena buen trato con las mujeres, ternura, reconciliación ante conflicto y dejar injusticia y daño."], ("Corán 4:19", "Tratadlas con el bien.")),
   ("Justicia", ["Ordena justicia y equidad, no seguir deseos, reconciliar a la gente, guardar depósitos y bondad con los débiles."]),
   ("Lecciones", ["Justicia, derechos de mujeres y huérfanos, buen trato, reconciliación, dejar injusticia y honestidad."]),
  ],
  "qa": [
   ("¿Qué explica la sura?", "Derechos de mujeres, huérfanos y familia, y ordena justicia, bondad y guardar derechos."),
   ("¿Qué derecho tienen en la herencia?", "Parte legal en la herencia; la sura guardó su derecho."),
   ("¿Cómo es el trato?", "Con el bien, ternura y reconciliación ante conflicto, dejando injusticia."),
  ],
  "summary": "La sura An-Nisa explica derechos de mujeres y huérfanos, ordena justicia, buen trato y honestidad, y advierte de injusticia y bienes ajenos."
 },
 "pt": {
  "title": "Surata An-Nisa: direitos das mulheres e justiça",
  "intro": "A surata An-Nisa explica direitos de mulheres, órfãos e família, ordena justiça e bondade, adverte contra comer bens alheios e guarda direitos dos fracos.",
  "secs": [
   ("Direitos", ["A surata abre mostrando que a mulher partilha humanidade com o homem, com direitos e deveres, e ordena dar dotes e guardar direitos."], ("Corão 4:1", "Temei a Deus, por quem vos pedis, e os laços de parentesco.")),
   ("Órfãos", ["Ordena guardar seus bens, não comê-los, dar-lhes seus direitos, ser justo e terno com eles."]),
   ("Herança", ["Mostra que as mulheres têm parte na herança, guardou seus direitos após terem sido privadas e ordenou justiça na partilha."]),
   ("Trato", ["Ordena bom trato com as mulheres, ternura, reconciliação diante de conflito e deixar injustiça e dano."], ("Corão 4:19", "Tratai-as com o bem.")),
   ("Justiça", ["Ordena justiça e equidade, não seguir desejos, reconciliar as pessoas, guardar depósitos e bondade com os fracos."]),
   ("Lições", ["Justiça, direitos de mulheres e órfãos, bom trato, reconciliação, deixar injustiça e honestidade."]),
  ],
  "qa": [
   ("O que explica a surata?", "Direitos de mulheres, órfãos e família, e ordena justiça, bondade e guardar direitos."),
   ("Que direito têm na herança?", "Parte legal na herança; a surata guardou seu direito."),
   ("Como é o trato?", "Com o bem, ternura e reconciliação diante de conflito, deixando injustiça."),
  ],
  "summary": "A surata An-Nisa explica direitos de mulheres e órfãos, ordena justiça, bom trato e honestidade, e adverte contra injustiça e bens alheios."
 }
},
{
 "n": 123,
 "ar": {
  "title": "سورة المجادلة: الله يسمع المرأة",
  "intro": "سورة المجادلة بدأت بقصة امرأة جادلت النبي ﷺ في شأن زوجها، فسمع الله قولها وأنزل حكمًا، وفيها درس أن الله يسمع كل صوت ولا يضيع حقًّا.",
  "secs": [
   ("قصة المجادلة", ["جاءت خولة بنت ثعلبة تشكو زوجها الذي ظاهر منها، فجادلت النبي ﷺ وأكثرت، فأنزل الله أول السورة رحمة بها."], ("المجادلة 1", "قد سمع الله قول التي تجادلك في زوجها وتشتكي إلى الله.")),
   ("سماع الله", ["سمع الله قول المرأة من فوق سبع سماوات، وأنزل حكمًا يرفع عنها الظلم، فدل على أن الله لا يضيع دعوة مظلوم."]),
   ("الظهار", ["كان الظهار طلاقًا في الجاهلية، فجعله الإسلام معصية وكفارة، وحفظ للزوجة حقها وكرامتها."]),
   ("العدل", ["السورة تبين أن الله يحب العدل، ويحذر من الظلم، ويأمر بالتقوى، ويعلم أن الله بأعمال الناس خبير."]),
   ("الأدب", ["علمت السورة آداب المجلس، والنهي عن التناجي بالإثم، والأمر بالصدقة والإحسان، وحفظ اللسان."]),
   ("الدروس", ["من السورة: أن الله يسمع المظلوم، ويحفظ حق المرأة، ويأمر بالعدل، ويجزي على التقوى، ويرفع الظلم."]),
  ],
  "qa": [
   ("من المرأة التي بدأت بها السورة؟", "خولة بنت ثعلبة، جاءت تشكو زوجها وتجادل النبي ﷺ، فسمع الله قولها."),
   ("ماذا نتعلم من سماع الله لها؟", "أن الله يسمع كل صوت، ولا يضيع حق مظلوم ولا دعوة."),
   ("ماذا بينت السورة عن الظهار؟", "جعله الإسلام معصية وكفارة، وحفظ للزوجة حقها وكرامتها."),
  ],
  "summary": "سورة المجادلة بدأت بقصة امرأة شكت زوجها فسمع الله قولها، وفيها أن الله يحفظ حق المظلوم ويأمر بالعدل والتقوى."
 },
 "es": {
  "title": "Sura Al-Muyadala: Dios escucha a la mujer",
  "intro": "La sura Al-Muyadala abre con una mujer que discutió con el Profeta sobre su esposo; Dios oyó su palabra y reveló una norma: Dios oye toda voz y no pierde derecho.",
  "secs": [
   ("La historia", ["Jawla bint Thalaba vino a quejarse de su esposo que la declaró prohibida, discutió mucho con el Profeta, y Dios reveló el inicio de la sura por misericordia."], ("Corán 58:1", "Dios ha oído la palabra de la que discute contigo sobre su esposo y se queja a Dios.")),
   ("Dios oye", ["Dios oyó la voz de la mujer desde los cielos y reveló norma que quita la injusticia; Dios no pierde súplica del oprimido."]),
   ("Zihar", ["Era divorcio en la ignorancia; el Islam lo hizo falta con expiación, guardando derecho y dignidad de la esposa."]),
   ("Justicia", ["La sura muestra que Dios ama justicia, advierte de injusticia, ordena piedad y sabe lo que hacen las personas."]),
   ("Modales", ["Enseña modales de la reunión, prohíbe conspirar en mal, ordena caridad y bondad y guardar la lengua."]),
   ("Lecciones", ["Dios oye al oprimido, guarda derecho de la mujer, ordena justicia, recompensa piedad y quita injusticia."]),
  ],
  "qa": [
   ("¿Quién abre la sura?", "Jawla bint Thalaba, que se quejó de su esposo y discutió con el Profeta; Dios oyó su palabra."),
   ("¿Qué aprendemos de que Dios la oyera?", "Que oye toda voz y no pierde derecho de oprimido ni súplica."),
   ("¿Qué dice del zihar?", "El Islam lo hizo falta con expiación, guardando derecho y dignidad de la esposa."),
  ],
  "summary": "La sura abre con una mujer que se quejó y Dios oyó su palabra; en ella Dios guarda derecho del oprimido y ordena justicia y piedad."
 },
 "pt": {
  "title": "Surata Al-Mujadila: Deus ouve a mulher",
  "intro": "A surata Al-Mujadila abre com uma mulher que discutiu com o Profeta sobre seu esposo; Deus ouviu sua palavra e revelou norma: Deus ouve toda voz e não perde direito.",
  "secs": [
   ("A história", ["Khawla bint Tha'laba veio queixar-se do esposo que a declarou proibida, discutiu muito com o Profeta, e Deus revelou o início da surata por misericórdia."], ("Corão 58:1", "Deus ouviu a palavra da que discute contigo sobre seu esposo e se queixa a Deus.")),
   ("Deus ouve", ["Deus ouviu a voz da mulher desde os céus e revelou norma que tira a injustiça; Deus não perde súplica do oprimido."]),
   ("Zihar", ["Era divórcio na ignorância; o Islã o fez falta com expiação, guardando direito e dignidade da esposa."]),
   ("Justiça", ["A surata mostra que Deus ama justiça, adverte contra injustiça, ordena piedade e sabe o que as pessoas fazem."]),
   ("Modos", ["Ensina modos da reunião, proíbe conspirar no mal, ordena caridade e bondade e guardar a língua."]),
   ("Lições", ["Deus ouve o oprimido, guarda direito da mulher, ordena justiça, recompensa piedade e tira injustiça."]),
  ],
  "qa": [
   ("Quem abre a surata?", "Khawla bint Tha'laba, que se queixou do esposo e discutiu com o Profeta; Deus ouviu sua palavra."),
   ("O que aprendemos de que Deus a ouviu?", "Que ouve toda voz e não perde direito de oprimido nem súplica."),
   ("O que diz do zihar?", "O Islã o fez falta com expiação, guardando direito e dignidade da esposa."),
  ],
  "summary": "A surata abre com uma mulher que se queixou e Deus ouviu sua palavra; nela Deus guarda direito do oprimido e ordena justiça e piedade."
 }
},
{
 "n": 124,
 "ar": {
  "title": "سورة التحريم: مسؤولية الأسرة",
  "intro": "سورة التحريم تعالج شؤون بيت النبوة، وتبين مسؤولية الأسرة في حفظ الدين، وتأمر بالتوبة والعمل الصالح، وتحذر من مخالفة أمر الله.",
  "secs": [
   ("سبب النزول", ["نزلت السورة في شأن بعض أمهات المؤمنين، فبينت أن بيت النبوة بيت مسؤولية، وأن الخطأ يعالج بالتوبة لا بالإصرار."]),
   ("مسؤولية الأسرة", ["أمر الله المؤمنين بحفظ أنفسهم وأهليهم من النار، فمسؤولية المرأة في بيتها عظيمة، تعلم وتوجه وتربي."], ("التحريم 6", "قوا أنفسكم وأهليكم نارًا وقودها الناس والحجارة.")),
   ("التوبة", ["أمر الله المؤمنين بالتوبة النصوح، ووعد بمغفرة الذنوب وإصلاح الحال، فالتوبة باب مفتوح لكل مسلم."], ("التحريم 8", "يا أيها الذين آمنوا توبوا إلى الله توبة نصوحًا.")),
   ("الطاعة", ["بينت السورة أن الطاعة لله ورسوله مقدمة على كل شيء، وأن مخالفة الأمر تستوجب التوبة والرجوع."]),
   ("القدوة", ["ذكرت السورة نساء مؤمنات كآسية امرأة فرعون ومريم، ونساء كافرات، فبينت أن النسب لا ينفع بلا إيمان."]),
   ("الدروس", ["من السورة: مسؤولية الأسرة، والتوبة، والطاعة، والقدوة، وأن الإيمان هو الأساس لا النسب."]),
  ],
  "qa": [
   ("ماذا تبين سورة التحريم؟", "مسؤولية الأسرة في حفظ الدين، والتوبة، والطاعة، وأن الإيمان أساس لا النسب."),
   ("كيف تحفظ المرأة أهلها من النار؟", "بتعليمهم وتوجيههم وتربيتهم على الطاعة."),
   ("ما التوبة النصوح؟", "التوبة الصادقة التي يندم فيها العبد ويقلع ويعزم ألا يعود."),
  ],
  "summary": "سورة التحريم تبين مسؤولية الأسرة في حفظ الدين، وتأمر بالتوبة والطاعة، وتذكر نساء مؤمنات قدوة، وأن الإيمان أساس لا النسب."
 },
 "es": {
  "title": "Sura At-Tahrim: responsabilidad de la familia",
  "intro": "La sura At-Tahrim trata asuntos del hogar profético, muestra la responsabilidad familiar de guardar la religión, ordena arrepentimiento y obra, y advierte de desobedecer.",
  "secs": [
   ("Motivo", ["Se reveló sobre algunas madres de los creyentes; mostró que el hogar profético es de responsabilidad y el error se trata con arrepentimiento, no obstinación."]),
   ("Responsabilidad", ["Dios ordena a los creyentes guardarse y guardar a su familia del fuego; la mujer tiene gran responsabilidad en su casa: enseña, orienta y educa."], ("Corán 66:6", "Guardaos y guardad a vuestras familias de un fuego cuyo combustible son hombres y piedras.")),
   ("Arrepentimiento", ["Dios ordena arrepentimiento sincero y promete perdón y reforma; es puerta abierta para todo musulmán."], ("Corán 66:8", "Oh creyentes, arrepentíos ante Dios con arrepentimiento sincero.")),
   ("Obediencia", ["Muestra que obedecer a Dios y Su mensajero precede a todo, y desobedecer exige arrepentimiento y retorno."]),
   ("Ejemplo", ["Menciona mujeres creyentes como Asiya, esposa de Faraón, y María, y mujeres incrédulas; el linaje no sirve sin fe."]),
   ("Lecciones", ["Responsabilidad familiar, arrepentimiento, obediencia, ejemplo, y que la fe es base, no el linaje."]),
  ],
  "qa": [
   ("¿Qué muestra la sura?", "Responsabilidad familiar de guardar la religión, arrepentimiento, obediencia, y que la fe es base, no el linaje."),
   ("¿Cómo guarda la mujer a su familia?", "Enseñándoles, orientándoles y educándoles en obediencia."),
   ("¿Qué es arrepentimiento sincero?", "El verdadero, con pesar, dejar el pecado y decidir no volver."),
  ],
  "summary": "La sura muestra la responsabilidad familiar de guardar la religión, ordena arrepentimiento y obediencia, y recuerda mujeres creyentes: la fe es base, no el linaje."
 },
 "pt": {
  "title": "Surata At-Tahrim: responsabilidade da família",
  "intro": "A surata At-Tahrim trata assuntos do lar profético, mostra a responsabilidade familiar de guardar a religião, ordena arrependimento e obra, e adverte contra desobedecer.",
  "secs": [
   ("Motivo", ["Revelou-se sobre algumas mães dos crentes; mostrou que o lar profético é de responsabilidade e o erro se trata com arrependimento, não obstinação."]),
   ("Responsabilidade", ["Deus ordena aos crentes guardarem-se e guardarem a família do fogo; a mulher tem grande responsabilidade em sua casa: ensina, orienta e educa."], ("Corão 66:6", "Guardai-vos e guardai vossas famílias de um fogo cujo combustível são homens e pedras.")),
   ("Arrependimento", ["Deus ordena arrependimento sincero e promete perdão e reforma; é porta aberta para todo muçulmano."], ("Corão 66:8", "Ó crentes, arrependei-vos diante de Deus com arrependimento sincero.")),
   ("Obediência", ["Mostra que obedecer a Deus e Seu mensageiro precede a tudo, e desobedecer exige arrependimento e retorno."]),
   ("Exemplo", ["Menciona mulheres crentes como Asiya, esposa do Faraó, e Maria, e mulheres incrédulas; a linhagem não serve sem fé."]),
   ("Lições", ["Responsabilidade familiar, arrependimento, obediência, exemplo, e que a fé é base, não a linhagem."]),
  ],
  "qa": [
   ("O que mostra a surata?", "Responsabilidade familiar de guardar a religião, arrependimento, obediência, e que a fé é base, não a linhagem."),
   ("Como guarda a mulher sua família?", "Ensinando, orientando e educando na obediência."),
   ("O que é arrependimento sincero?", "O verdadeiro, com pesar, deixar o pecado e decidir não voltar."),
  ],
  "summary": "A surata mostra a responsabilidade familiar de guardar a religião, ordena arrependimento e obediência, e lembra mulheres crentes: a fé é base, não a linhagem."
 }
},
{
 "n": 125,
 "ar": {
  "title": "سورة الأحزاب: آداب البيت والستر",
  "intro": "سورة الأحزاب تبين آداب البيت والستر والحجاب، وتأمر بالذكر والطاعة، وتحفظ كرامة المرأة وبيتها، وتربي المجتمع على الأدب.",
  "secs": [
   ("آداب البيت", ["أمرت السورة النساء بقرن في بيوتهن، وعدم التبرج تبرج الجاهلية، وإقامة الصلاة والزكاة، والطاعة، فهي آداب تحفظ البيت."], ("الأحزاب 33", "وقرن في بيوتكن ولا تبرجن تبرج الجاهلية الأولى.")),
   ("الحجاب", ["بينت السورة الحجاب والستر، وأمرت النساء بإدناء الجلابيب، حفظًا للعفة والكرامة، ومنعًا للأذى."], ("الأحزاب 59", "يدنين عليهن من جلابيبهن.")),
   ("الذكر", ["أمرت السورة بذكر الله كثيرًا، وذكرت أن الذاكرين والذاكرات لهم مغفرة وأجر عظيم."], ("الأحزاب 35", "إن المسلمين والمسلمات والمؤمنين والمؤمنات.")),
   ("الطاعة", ["بينت السورة أن الطاعة لله ورسوله أساس، وأن المرأة الصالحة قانتة حافظة، تعين على الخير."]),
   ("الكرامة", ["حفظت السورة كرامة المرأة وبيتها، ومنعت الإيذاء، وأمرت بالأدب في التعامل، وحفظ الأسرار."]),
   ("الدروس", ["من السورة: آداب البيت، والستر، والذكر، والطاعة، وحفظ الكرامة، والأدب في المجتمع."]),
  ],
  "qa": [
   ("ماذا تبين سورة الأحزاب؟", "آداب البيت والستر والحجاب والذكر والطاعة وحفظ الكرامة."),
   ("ما حكم التبرج؟", "منهي عنه، وقد أمرت السورة بقرن في البيت وعدم التبرج تبرج الجاهلية."),
   ("ماذا وعد الله الذاكرين؟", "مغفرة وأجرًا عظيمًا للذاكرين والذاكرات."),
  ],
  "summary": "سورة الأحزاب تبين آداب البيت والستر والحجاب، وتأمر بالذكر والطاعة، وتحفظ كرامة المرأة وبيتها، وتربي المجتمع على الأدب."
 },
 "es": {
  "title": "Sura Al-Ahzab: modales del hogar y cobertura",
  "intro": "La sura Al-Ahzab muestra modales del hogar, cobertura e hiyab, ordena recuerdo y obediencia, guarda dignidad de la mujer y su casa y educa la sociedad.",
  "secs": [
   ("Hogar", ["Ordena a las mujeres quedarse en sus casas, no exhibirse como la ignorancia, establecer oración y zakat y obedecer; modales que guardan el hogar."], ("Corán 33:33", "Quedaos en vuestras casas y no os exhibáis como la primera ignorancia.")),
   ("Hiyab", ["Muestra el hiyab y la cobertura, y ordena acercar los mantos, guardando castidad y dignidad y evitando daño."], ("Corán 33:59", "Que se cubran con sus mantos.")),
   ("Recuerdo", ["Ordena recordar mucho a Dios y menciona que recordadores y recordadoras tienen perdón y gran recompensa."], ("Corán 33:35", "Los musulmanes y musulmanas, los creyentes y creyentes.")),
   ("Obediencia", ["Muestra que obedecer a Dios y Su mensajero es base, y la mujer recta es constante y guarda, ayuda al bien."]),
   ("Dignidad", ["Guarda la dignidad de la mujer y su casa, prohíbe dañarla, ordena modales en el trato y guardar secretos."]),
   ("Lecciones", ["Modales del hogar, cobertura, recuerdo, obediencia, guardar dignidad y modales en sociedad."]),
  ],
  "qa": [
   ("¿Qué muestra la sura?", "Modales del hogar, cobertura e hiyab, recuerdo, obediencia y guardar dignidad."),
   ("¿Cuál es la norma de exhibirse?", "Prohibido; ordena quedarse en casa y no exhibirse como la ignorancia."),
   ("¿Qué promete Dios a quienes recuerdan?", "Perdón y gran recompensa a recordadores y recordadoras."),
  ],
  "summary": "La sura Al-Ahzab muestra modales del hogar, cobertura e hiyab, ordena recuerdo y obediencia, guarda dignidad de la mujer y educa la sociedad."
 },
 "pt": {
  "title": "Surata Al-Ahzab: modos do lar e cobertura",
  "intro": "A surata Al-Ahzab mostra modos do lar, cobertura e hijab, ordena lembrança e obediência, guarda dignidade da mulher e seu lar e educa a sociedade.",
  "secs": [
   ("Lar", ["Ordena às mulheres ficarem em suas casas, não se exibirem como a ignorância, estabelecerem oração e zakat e obedecerem; modos que guardam o lar."], ("Corão 33:33", "Ficai em vossas casas e não vos exibais como a primeira ignorância.")),
   ("Hijab", ["Mostra o hijab e a cobertura, e ordena aproximar os mantos, guardando castidade e dignidade e evitando dano."], ("Corão 33:59", "Que se cubram com seus mantos.")),
   ("Lembrança", ["Ordena lembrar muito Deus e menciona que lembradores e lembradoras têm perdão e grande recompensa."], ("Corão 33:35", "Os muçulmanos e muçulmanas, os crentes e crentes.")),
   ("Obediência", ["Mostra que obedecer a Deus e Seu mensageiro é base, e a mulher reta é constante e guarda, ajuda no bem."]),
   ("Dignidade", ["Guarda a dignidade da mulher e seu lar, proíbe prejudicá-la, ordena modos no trato e guardar segredos."]),
   ("Lições", ["Modos do lar, cobertura, lembrança, obediência, guardar dignidade e modos na sociedade."]),
  ],
  "qa": [
   ("O que mostra a surata?", "Modos do lar, cobertura e hijab, lembrança, obediência e guardar dignidade."),
   ("Qual é a norma de se exibir?", "Proibido; ordena ficar em casa e não se exibir como a ignorância."),
   ("O que Deus promete a quem lembra?", "Perdão e grande recompensa a lembradores e lembradoras."),
  ],
  "summary": "A surata Al-Ahzab mostra modos do lar, cobertura e hijab, ordena lembrança e obediência, guarda dignidade da mulher e educa a sociedade."
 }
},
{
 "n": 126,
 "ar": {
  "title": "سورة الكهف: الثبات في الفتن",
  "intro": "سورة الكهف تعالج فتن الدين والمال والعلم والسلطة، وتعلم المرأة الثبات على الحق، والزهد في الدنيا، والرجوع إلى الله عند الفتن.",
  "secs": [
   ("الفتن الأربع", ["جمعت السورة فتن الدين في قصة الفتية، وفتنة المال في صاحب الجنتين، وفتنة العلم في قصة موسى والخضر، وفتنة السلطة في ذي القرنين."]),
   ("فتنة الدين", ["فتية آمنوا بربهم فثبتهم الله، وتركوا مجتمع الشرك، فكانوا قدوة في الثبات على العقيدة عند الضغط."], ("الكهف 14", "ربنا رب السماوات والأرض لن ندعو من دونه إلهًا.")),
   ("فتنة المال", ["صاحب الجنتين اغتر بماله، فبينت السورة أن المال زينة الدنيا، وأن الثواب خير وأبقى، وأن الفقر لا ينقص من الإيمان."], ("الكهف 46", "المال والبنون زينة الحياة الدنيا.")),
   ("فتنة العلم والسلطة", ["علمت السورة موسى التواضع في العلم، وذي القرنين العدل في السلطة، وأن القوة أمانة ومسؤولية."]),
   ("الثبات", ["تثبت المرأة على دينها بالعلم والذكر والصحبة، وتترك مواطن الفتن، وتصبر على الأذى في سبيل الحق."]),
   ("الدروس", ["من السورة: الثبات على العقيدة، والزهد في المال، والتواضع في العلم، والعدل في السلطة، والرجوع إلى الله."]),
  ],
  "qa": [
   ("ما الفتن التي عالجتها سورة الكهف؟", "فتنة الدين والمال والعلم والسلطة."),
   ("كيف ثبت الفتية على دينهم؟", "آمنوا بربهم فثبتهم الله، وتركوا مجتمع الشرك وصبروا."),
   ("ماذا نتعلم عن المال؟", "أنه زينة الدنيا، والثواب خير وأبقى، وأن الفقر لا ينقص الإيمان."),
  ],
  "summary": "سورة الكهف تعالج فتن الدين والمال والعلم والسلطة، وتعلم الثبات على الحق والزهد والتواضع والعدل والرجوع إلى الله."
 },
 "es": {
  "title": "Sura Al-Kahf: firmeza ante las pruebas",
  "intro": "La sura Al-Kahf trata pruebas de religión, dinero, saber y poder; enseña a la mujer firmeza en la verdad, desapego del mundo y retorno a Dios.",
  "secs": [
   ("Cuatro pruebas", ["Reúne prueba de religión en los jóvenes, de dinero en el de los dos jardines, de saber en Moisés y Al-Jidr, y de poder en Dhul Qarnayn."]),
   ("Religión", ["Jóvenes creyeron en su Señor y Él los afirmó; dejaron sociedad de asociación y fueron ejemplo de firmeza bajo presión."], ("Corán 18:14", "Nuestro Señor es Señor de cielos y tierra; no invocaremos a otro.")),
   ("Dinero", ["El dueño de los jardines se engrió; la sura muestra que el dinero es adorno del mundo, la recompensa es mejor y la pobreza no quita fe."], ("Corán 18:46", "El dinero y los hijos son adorno de la vida mundana.")),
   ("Saber y poder", ["Enseña a Moisés humildad en el saber, y a Dhul Qarnayn justicia en el poder: la fuerza es depósito y responsabilidad."]),
   ("Firmeza", ["Se afirma con saber, recuerdo y compañía, deja focos de prueba y tiene paciencia ante daño por la verdad."]),
   ("Lecciones", ["Firmeza en la creencia, desapego del dinero, humildad en el saber, justicia en el poder y retorno a Dios."]),
  ],
  "qa": [
   ("¿Qué pruebas trata la sura?", "Religión, dinero, saber y poder."),
   ("¿Cómo se afirmaron los jóvenes?", "Creyeron en su Señor, Él los afirmó, dejaron la sociedad de asociación y tuvieron paciencia."),
   ("¿Qué aprendemos del dinero?", "Es adorno del mundo, la recompensa es mejor y la pobreza no quita fe."),
  ],
  "summary": "La sura Al-Kahf trata pruebas de religión, dinero, saber y poder, y enseña firmeza en la verdad, desapego, humildad, justicia y retorno a Dios."
 },
 "pt": {
  "title": "Surata Al-Kahf: firmeza diante das provações",
  "intro": "A surata Al-Kahf trata provações de religião, dinheiro, saber e poder; ensina à mulher firmeza na verdade, desapego do mundo e retorno a Deus.",
  "secs": [
   ("Quatro provações", ["Reúne provação de religião nos jovens, de dinheiro no dos dois jardins, de saber em Moisés e Al-Khidr, e de poder em Dhul Qarnayn."]),
   ("Religião", ["Jovens creram em seu Senhor e Ele os afirmou; deixaram sociedade de associação e foram exemplo de firmeza sob pressão."], ("Corão 18:14", "Nosso Senhor é Senhor dos céus e da terra; não invocaremos outro.")),
   ("Dinheiro", ["O dono dos jardins se envaideceu; a surata mostra que o dinheiro é adorno do mundo, a recompensa é melhor e a pobreza não tira fé."], ("Corão 18:46", "O dinheiro e os filhos são adorno da vida mundana.")),
   ("Saber e poder", ["Ensina a Moisés humildade no saber, e a Dhul Qarnayn justiça no poder: a força é depósito e responsabilidade."]),
   ("Firmeza", ["Se afirma com saber, lembrança e companhia, deixa focos de provação e tem paciência diante de dano pela verdade."]),
   ("Lições", ["Firmeza na crença, desapego do dinheiro, humildade no saber, justiça no poder e retorno a Deus."]),
  ],
  "qa": [
   ("Que provações trata a surata?", "Religião, dinheiro, saber e poder."),
   ("Como os jovens se afirmaram?", "Creram em seu Senhor, Ele os afirmou, deixaram a sociedade de associação e tiveram paciência."),
   ("O que aprendemos do dinheiro?", "É adorno do mundo, a recompensa é melhor e a pobreza não tira fé."),
  ],
  "summary": "A surata Al-Kahf trata provações de religião, dinheiro, saber e poder, e ensina firmeza na verdade, desapego, humildade, justiça e retorno a Deus."
 }
},
{
 "n": 127,
 "ar": {
  "title": "سورة يوسف: الصبر والعفة",
  "intro": "سورة يوسف تحكي قصة يوسف، وتعلم الصبر على البلاء، والعفة عند الفتنة، والعفو عند القدرة، والثقة بتدبير الله.",
  "secs": [
   ("قصة يوسف", ["رأى يوسف رؤيا، فألقاه إخوته في الجب، ثم بيع عبدًا، ثم ابتلي بالسجن، ثم صار عزيزًا، فكانت حياته درسًا في الصبر."]),
   ("العفة", ["تعرض يوسف للفتنة من امرأة العزيز، فاستعصم بالله وقال معاذ الله، فكانت العفة نجاة في الدنيا والآخرة."], ("يوسف 23", "قال معاذ الله إنه ربي أحسن مثواي.")),
   ("الصبر", ["صبر يوسف في الجب والسجن، ولم ييأس، وظل يذكر الله، فكان الصبر مفتاح الفرج."]),
   ("العفو", ["لما مكن الله يوسف قال لإخوته لا تثريب عليكم اليوم، فعاد بالقدرة إلى العفو والإحسان."], ("يوسف 92", "لا تثريب عليكم اليوم يغفر الله لكم.")),
   ("التدبير", ["بينت السورة أن الله يدبر الأمور بحكمة، وأن ما يظنه الناس شرًّا قد يكون خيرًا، فالثقة بالله أصل النجاة."]),
   ("الدروس", ["من السورة: الصبر، والعفة، والعفو، والثقة بتدبير الله، وحسن الخلق، والإحسان عند القدرة."]),
  ],
  "qa": [
   ("بماذا تعلمنا سورة يوسف؟", "الصبر والعفة والعفو والثقة بتدبير الله والإحسان عند القدرة."),
   ("كيف استعصم يوسف؟", "استعاذ بالله وقال معاذ الله، فنجاه الله من الفتنة."),
   ("ماذا قال يوسف لإخوته؟", "لا تثريب عليكم اليوم، فعفا عنهم مع قدرته."),
  ],
  "summary": "سورة يوسف تعلم الصبر على البلاء والعفة عند الفتنة والعفو عند القدرة والثقة بتدبير الله، فكان يوسف قدوة في الأخلاق."
 },
 "es": {
  "title": "Sura Yusuf: paciencia y castidad",
  "intro": "La sura Yusuf narra su historia y enseña paciencia en la prueba, castidad ante la tentación, perdón con poder y confianza en el plan de Dios.",
  "secs": [
   ("Historia", ["Yusuf vio un sueño, sus hermanos lo echaron al pozo, fue vendido, probado en prisión y luego gobernó; su vida es lección de paciencia."]),
   ("Castidad", ["Fue tentado por la esposa del aziz y se protegió con Dios: dijo me refugio en Dios; la castidad salva en ambos mundos."], ("Corán 12:23", "Dijo: me refugio en Dios; él es mi señor y me trató bien.")),
   ("Paciencia", ["Tuvo paciencia en el pozo y prisión, no desesperó y recordaba a Dios; la paciencia es llave del alivio."]),
   ("Perdón", ["Cuando Dios le dio poder dijo a sus hermanos: no hay reproche hoy; volvió con poder al perdón y la bondad."], ("Corán 12:92", "No hay reproche sobre vosotros hoy; Dios os perdona.")),
   ("Plan", ["La sura muestra que Dios dirige con sabiduría y lo que la gente ve mal puede ser bien; confiar en Dios es base de salvación."]),
   ("Lecciones", ["Paciencia, castidad, perdón, confianza en el plan de Dios, buen carácter y bondad con poder."]),
  ],
  "qa": [
   ("¿Qué enseña la sura?", "Paciencia, castidad, perdón, confianza en el plan de Dios y bondad con poder."),
   ("¿Cómo se protegió Yusuf?", "Se refugió en Dios y dijo: me refugio en Dios; Dios lo salvó."),
   ("¿Qué dijo a sus hermanos?", "No hay reproche hoy; los perdonó teniendo poder."),
  ],
  "summary": "La sura Yusuf enseña paciencia en la prueba, castidad ante la tentación, perdón con poder y confianza en el plan de Dios; Yusuf fue ejemplo de ética."
 },
 "pt": {
  "title": "Surata Yusuf: paciência e castidade",
  "intro": "A surata Yusuf narra sua história e ensina paciência na provação, castidade diante da tentação, perdão com poder e confiança no plano de Deus.",
  "secs": [
   ("História", ["Yusuf viu um sonho, seus irmãos o lançaram no poço, foi vendido, provado na prisão e depois governou; sua vida é lição de paciência."]),
   ("Castidade", ["Foi tentado pela esposa do aziz e se protegeu com Deus: disse refugio-me em Deus; a castidade salva nos dois mundos."], ("Corão 12:23", "Disse: refugio-me em Deus; ele é meu senhor e me tratou bem.")),
   ("Paciência", ["Teve paciência no poço e na prisão, não desesperou e lembrava Deus; a paciência é chave do alívio."]),
   ("Perdão", ["Quando Deus lhe deu poder disse aos irmãos: não há reproche hoje; voltou com poder ao perdão e à bondade."], ("Corão 12:92", "Não há reproche sobre vós hoje; Deus vos perdoa.")),
   ("Plano", ["A surata mostra que Deus dirige com sabedoria e o que as pessoas veem mal pode ser bem; confiar em Deus é base da salvação."]),
   ("Lições", ["Paciência, castidade, perdão, confiança no plano de Deus, bom caráter e bondade com poder."]),
  ],
  "qa": [
   ("O que ensina a surata?", "Paciência, castidade, perdão, confiança no plano de Deus e bondade com poder."),
   ("Como Yusuf se protegeu?", "Refugiou-se em Deus e disse: refugio-me em Deus; Deus o salvou."),
   ("O que disse aos irmãos?", "Não há reproche hoje; perdoou-os tendo poder."),
  ],
  "summary": "A surata Yusuf ensina paciência na provação, castidade diante da tentação, perdão com poder e confiança no plano de Deus; Yusuf foi exemplo de ética."
 }
},
{
 "n": 128,
 "ar": {
  "title": "سورة لقمان: وصايا وتربية",
  "intro": "سورة لقمان تجمع وصايا حكيمة في التوحيد والوالدين والأخلاق، وتعلم المرأة كيف تربى أبناءها على العقيدة والأدب والصبر.",
  "secs": [
   ("وصية التوحيد", ["بدأ لقمان وصيته لابنه بالنهي عن الشرك، فهو أعظم الذنوب، وأمره بعبادة الله وحده والإحسان."], ("لقمان 13", "يا بني لا تشرك بالله إن الشرك لظلم عظيم.")),
   ("بر الوالدين", ["أوصى الله بالإحسان إلى الوالدين، وقرن شكرهما بشكره، وأمر بمصاحبتهما بالمعروف حتى مع اختلاف الدين."], ("لقمان 14", "ووصينا الإنسان بوالديه حملته أمه وهنًا على وهن.")),
   ("الأخلاق", ["أوصى لقمان ابنه بالصلاة والأمر بالمعروف والنهي عن المنكر، والصبر على الأذى، والتواضع، وخفض الصوت."]),
   ("التربية", ["تعلم السورة الأم أن تبدأ بتربية العقيدة، ثم الأخلاق، ثم الصبر والثبات، وأن تكون قدوة قبل أن تعظ."]),
   ("الحكمة", ["وصايا لقمان قصيرة لكنها جامعة، فالحكمة ليست كثرة الكلام بل إصابة الحق، والتربية تحتاج صبرًا واستمرارًا."]),
   ("الدروس", ["من السورة: التوحيد، وبر الوالدين، والصلاة، والأخلاق، والصبر، والتواضع، وحسن التربية."]),
  ],
  "qa": [
   ("بماذا بدأ لقمان وصيته؟", "بالنهي عن الشرك، لأنه أعظم الذنوب، وأمر بعبادة الله وحده."),
   ("ما حق الوالدين؟", "الإحسان إليهما والشكر لهما ومصاحبتهما بالمعروف."),
   ("ما منهج التربية في السورة؟", "البدء بالعقيدة، ثم الأخلاق، ثم الصبر والثبات، مع القدوة."),
  ],
  "summary": "سورة لقمان تجمع وصايا التوحيد وبر الوالدين والأخلاق والصبر، وتعلم الأم أن تربي أبناءها على العقيدة والأدب والقدوة."
 },
 "es": {
  "title": "Sura Luqman: consejos y educación",
  "intro": "La sura Luqman reúne consejos sabios en monoteísmo, padres y ética, y enseña a la madre a educar a sus hijos en creencia, modales y paciencia.",
  "secs": [
   ("Monoteísmo", ["Luqman empieza aconsejando a su hijo evitar la asociación, el mayor pecado, y adorar solo a Dios y hacer bien."], ("Corán 31:13", "Hijo mío, no asocies a Dios; la asociación es injusticia inmensa.")),
   ("Padres", ["Dios ordena bondad con los padres, une Su agradecimiento al de ellos y ordena acompañarlos con el bien aunque difieran en religión."], ("Corán 31:14", "Encomendamos al hombre a sus padres; su madre lo llevó con fatiga.")),
   ("Ética", ["Aconseja oración, ordenar el bien y prohibir el mal, paciencia ante daño, humildad y bajar la voz."]),
   ("Educación", ["La madre aprende a empezar por la creencia, luego la ética, luego paciencia y firmeza, y a ser ejemplo antes de sermonear."]),
   ("Sabiduría", ["Los consejos son breves pero completos: sabiduría no es hablar mucho sino acertar, y educar requiere paciencia."]),
   ("Lecciones", ["Monoteísmo, padres, oración, ética, paciencia, humildad y buena educación."]),
  ],
  "qa": [
   ("¿Con qué empieza Luqman?", "Con prohibir la asociación, el mayor pecado, y ordenar adorar solo a Dios."),
   ("¿Qué derecho tienen los padres?", "Bondad, agradecimiento y acompañarlos con el bien."),
   ("¿Cuál es el método educativo?", "Empezar por creencia, luego ética, luego paciencia y firmeza, con ejemplo."),
  ],
  "summary": "La sura Luqman reúne consejos de monoteísmo, padres, ética y paciencia, y enseña a la madre a educar en creencia, modales y ejemplo."
 },
 "pt": {
  "title": "Surata Luqman: conselhos e educação",
  "intro": "A surata Luqman reúne conselhos sábios em monoteísmo, pais e ética, e ensina à mãe educar os filhos na crença, modos e paciência.",
  "secs": [
   ("Monoteísmo", ["Luqman começa aconselhando o filho a evitar a associação, o maior pecado, e adorar só Deus e fazer bem."], ("Corão 31:13", "Filho meu, não associes a Deus; a associação é injustiça imensa.")),
   ("Pais", ["Deus ordena bondade com os pais, une Seu agradecimento ao deles e ordena acompanhá-los com o bem ainda que difiram na religião."], ("Corão 31:14", "Encomendamos ao homem seus pais; sua mãe o carregou com fadiga.")),
   ("Ética", ["Aconselha oração, ordenar o bem e proibir o mal, paciência diante do dano, humildade e baixar a voz."]),
   ("Educação", ["A mãe aprende a começar pela crença, depois a ética, depois paciência e firmeza, e a ser exemplo antes de sermonear."]),
   ("Sabedoria", ["Os conselhos são breves mas completos: sabedoria não é falar muito mas acertar, e educar requer paciência."]),
   ("Lições", ["Monoteísmo, pais, oração, ética, paciência, humildade e boa educação."]),
  ],
  "qa": [
   ("Com o que Luqman começa?", "Com proibir a associação, o maior pecado, e ordenar adorar só Deus."),
   ("Que direito têm os pais?", "Bondade, agradecimento e acompanhá-los com o bem."),
   ("Qual é o método educativo?", "Começar pela crença, depois ética, depois paciência e firmeza, com exemplo."),
  ],
  "summary": "A surata Luqman reúne conselhos de monoteísmo, pais, ética e paciência, e ensina à mãe educar na crença, modos e exemplo."
 }
},
{
 "n": 129,
 "ar": {
  "title": "سورة الحجرات: أخلاق المجتمع",
  "intro": "سورة الحجرات تبني أخلاق المجتمع المسلم: التثبت من الأخبار، وترك السخرية والغيبة، وحفظ الأعراض، والإصلاح بين الناس، والتقوى أساس التفاضل.",
  "secs": [
   ("التثبت", ["أمرت السورة بالتثبت من الأخبار قبل نشرها، وعدم تصديق كل ما يقال، حفظًا للمجتمع من الشائعات."], ("الحجرات 6", "إن جاءكم فاسق بنبأ فتبينوا.")),
   ("الأخوة", ["بينت السورة أن المؤمنين إخوة، وأمرت بالإصلاح بينهم، وعدم الاستهزاء أو التنابز بالألقاب."], ("الحجرات 10", "إنما المؤمنون إخوة فأصلحوا بين أخويكم.")),
   ("الغيبة", ["نهت السورة عن الغيبة واللمز والتجسس وسوء الظن، وشبهت الغيبة بأكل لحم الأخ ميتًا."], ("الحجرات 12", "ولا يغتب بعضكم بعضًا.")),
   ("الاحترام", ["أمرت السورة بتوقير النبي ﷺ، وخفض الصوت عنده، وعدم التقدم بين يديه، وحفظ الأدب في الخطاب."]),
   ("التقوى", ["بينت السورة أن التفاضل بين الناس بالتقوى لا بالنسب والمال، وأن أكرم الناس عند الله أتقاهم."], ("الحجرات 13", "إن أكرمكم عند الله أتقاكم.")),
   ("الدروس", ["من السورة: التثبت، والأخوة، والإصلاح، وترك الغيبة والسخرية، والاحترام، وأن التقوى أساس التفاضل."]),
  ],
  "qa": [
   ("ما أول ما تأمر به السورة؟", "التثبت من الأخبار قبل نشرها، وعدم تصديق كل ما يقال."),
   ("ما حكم الغيبة والسخرية؟", "محرمة، وقد نهت السورة عنها وشبهت الغيبة بأكل لحم الأخ ميتًا."),
   ("ما أساس التفاضل بين الناس؟", "التقوى، لا النسب والمال، وأكرم الناس أتقاهم."),
  ],
  "summary": "سورة الحجرات تبني أخلاق المجتمع: التثبت والأخوة والإصلاح وترك الغيبة والسخرية والاحترام، والتقوى أساس التفاضل."
 },
 "es": {
  "title": "Sura Al-Huyurat: ética de la sociedad",
  "intro": "La sura Al-Huyurat construye la ética de la sociedad musulmana: verificar noticias, dejar burla y maledicencia, guardar honores, reconciliar y piedad como base.",
  "secs": [
   ("Verificar", ["Ordena verificar noticias antes de difundir y no creer todo, protegiendo la sociedad de rumores."], ("Corán 49:6", "Si un malvado os trae una noticia, verificad.")),
   ("Hermandad", ["Muestra que los creyentes son hermanos, ordena reconciliar y prohíbe burla y apodos ofensivos."], ("Corán 49:10", "Los creyentes son hermanos; reconciliad a vuestros hermanos.")),
   ("Maledicencia", ["Prohíbe maledicencia, difamación, espionaje y mala sospecha, y compara la maledicencia con comer carne del hermano muerto."], ("Corán 49:12", "No murmuréis unos de otros.")),
   ("Respeto", ["Ordena honrar al Profeta, bajar la voz ante él, no adelantarse y guardar modales en el trato."]),
   ("Piedad", ["Muestra que la diferencia entre la gente es por piedad, no linaje ni dinero; el más noble es el más piadoso."], ("Corán 49:13", "El más noble ante Dios es el más piadoso.")),
   ("Lecciones", ["Verificar, hermandad, reconciliación, dejar maledicencia y burla, respeto, y piedad como base."]),
  ],
  "qa": [
   ("¿Qué ordena primero la sura?", "Verificar noticias antes de difundir y no creer todo."),
   ("¿Cuál es la norma de maledicencia y burla?", "Prohibidas; la sura compara la maledicencia con comer carne del hermano muerto."),
   ("¿Cuál es la base de diferencia?", "La piedad, no linaje ni dinero; el más noble es el más piadoso."),
  ],
  "summary": "La sura Al-Huyurat construye ética social: verificar, hermandad, reconciliación, dejar maledicencia y burla, respeto, y piedad como base."
 },
 "pt": {
  "title": "Surata Al-Hujurat: ética da sociedade",
  "intro": "A surata Al-Hujurat constrói a ética da sociedade muçulmana: verificar notícias, deixar zombaria e maledicência, guardar honras, reconciliar e piedade como base.",
  "secs": [
   ("Verificar", ["Ordena verificar notícias antes de difundir e não crer tudo, protegendo a sociedade de rumores."], ("Corão 49:6", "Se um malvado vos traz uma notícia, verificai.")),
   ("Irmandade", ["Mostra que os crentes são irmãos, ordena reconciliar e proíbe zombaria e apelidos ofensivos."], ("Corão 49:10", "Os crentes são irmãos; reconciliai vossos irmãos.")),
   ("Maledicência", ["Proíbe maledicência, difamação, espionagem e má suspeita, e compara a maledicência com comer carne do irmão morto."], ("Corão 49:12", "Não murmureis uns dos outros.")),
   ("Respeito", ["Ordena honrar o Profeta, baixar a voz diante dele, não se adiantar e guardar modos no trato."]),
   ("Piedade", ["Mostra que a diferença entre as pessoas é por piedade, não linhagem nem dinheiro; o mais nobre é o mais piedoso."], ("Corão 49:13", "O mais nobre diante de Deus é o mais piedoso.")),
   ("Lições", ["Verificar, irmandade, reconciliação, deixar maledicência e zombaria, respeito, e piedade como base."]),
  ],
  "qa": [
   ("O que a surata ordena primeiro?", "Verificar notícias antes de difundir e não crer tudo."),
   ("Qual é a norma de maledicência e zombaria?", "Proibidas; a surata compara a maledicência com comer carne do irmão morto."),
   ("Qual é a base de diferença?", "A piedade, não linhagem nem dinheiro; o mais nobre é o mais piedoso."),
  ],
  "summary": "A surata Al-Hujurat constrói ética social: verificar, irmandade, reconciliação, deixar maledicência e zombaria, respeito, e piedade como base."
 }
},
{
 "n": 130,
 "ar": {
  "title": "مراجعة المحطة الحادية عشرة",
  "intro": "بعد مائة وثلاثين درسًا نراجع سورًا قرآنية تعلم المرأة: مريم والنساء والمجادلة والتحريم والأحزاب والكهف ويوسف ولقمان والحجرات.",
  "secs": [
   ("قصص النساء", ["سورة مريم تعلم العبادة والطهر، وسورة يوسف تعلم العفة والصبر، وسورة المجادلة تبين أن الله يسمع المرأة ويحفظ حقها."]),
   ("حقوق وأسرة", ["سورة النساء تبين حقوق النساء واليتامى والعدل، وسورة التحريم تبين مسؤولية الأسرة والتوبة، وسورة الأحزاب تبين آداب البيت والستر."]),
   ("الثبات والأخلاق", ["سورة الكهف تعلم الثبات في الفتن، وسورة لقمان تعلم التربية، وسورة الحجرات تعلم أخلاق المجتمع."]),
   ("التطبيق", ["تقرأ المرأة هذه السور بتدبر، وتعمل بما فيها، وتعلم أبناءها معانيها، وتجعلها منهج حياة."]),
   ("التدبر", ["التدبر ليس قراءة سريعة، بل فهم المعنى والعمل به، والتأمل في القصص والأحكام، وسؤال أهل العلم."]),
   ("خطة", ["تختار المرأة سورة كل أسبوع، وتقرأ تفسيرها، وتستخرج درسًا واحدًا، وتطبقه في حياتها."]),
  ],
  "qa": [
   ("ما أهم ما جمعته المحطة؟", "سور مريم والنساء والمجادلة والتحريم والأحزاب والكهف ويوسف ولقمان والحجرات."),
   ("ماذا تعلم سورة المجادلة؟", "أن الله يسمع المرأة ويحفظ حقها، ويأمر بالعدل."),
   ("كيف تتدبر المرأة القرآن؟", "بفهم المعنى والعمل به، والتأمل، وسؤال أهل العلم."),
  ],
  "summary": "المحطة الحادية عشرة تجمع سورًا تعلم العبادة والعفة والحقوق والأسرة والثبات والأخلاق، وتدعو إلى التدبر والعمل."
 },
 "es": {
  "title": "Repaso de la undécima etapa",
  "intro": "Tras ciento treinta lecciones repasamos suras que enseñan a la mujer: Maryam, An-Nisa, Al-Muyadala, At-Tahrim, Al-Ahzab, Al-Kahf, Yusuf, Luqman y Al-Huyurat.",
  "secs": [
   ("Historias", ["Maryam enseña adoración y pureza, Yusuf castidad y paciencia, y Al-Muyadala que Dios oye a la mujer y guarda su derecho."]),
   ("Derechos y familia", ["An-Nisa muestra derechos de mujeres y huérfanos y justicia, At-Tahrim responsabilidad familiar y arrepentimiento, Al-Ahzab modales y cobertura."]),
   ("Firmeza y ética", ["Al-Kahf enseña firmeza ante pruebas, Luqman educación, y Al-Huyurat ética social."]),
   ("Aplicación", ["Lee estas suras meditando, obra según ellas, enseña sus sentidos a sus hijos y las hace método de vida."]),
   ("Meditación", ["No es lectura rápida, sino entender y obrar, reflexionar en historias y normas, y preguntar a los sabios."]),
   ("Plan", ["Elige una sura cada semana, lee su exégesis, extrae una lección y la aplica en su vida."]),
  ],
  "qa": [
   ("¿Qué reúne la etapa?", "Suras Maryam, An-Nisa, Al-Muyadala, At-Tahrim, Al-Ahzab, Al-Kahf, Yusuf, Luqman y Al-Huyurat."),
   ("¿Qué enseña Al-Muyadala?", "Que Dios oye a la mujer, guarda su derecho y ordena justicia."),
   ("¿Cómo medita la mujer el Corán?", "Entendiendo y obrando, reflexionando y preguntando a los sabios."),
  ],
  "summary": "La undécima etapa reúne suras que enseñan adoración, castidad, derechos, familia, firmeza y ética, y llama a meditar y obrar."
 },
 "pt": {
  "title": "Revisão da décima primeira etapa",
  "intro": "Após cento e trinta lições revisamos suratas que ensinam à mulher: Maryam, An-Nisa, Al-Mujadila, At-Tahrim, Al-Ahzab, Al-Kahf, Yusuf, Luqman e Al-Hujurat.",
  "secs": [
   ("Histórias", ["Maryam ensina adoração e pureza, Yusuf castidade e paciência, e Al-Mujadila que Deus ouve a mulher e guarda seu direito."]),
   ("Direitos e família", ["An-Nisa mostra direitos de mulheres e órfãos e justiça, At-Tahrim responsabilidade familiar e arrependimento, Al-Ahzab modos e cobertura."]),
   ("Firmeza e ética", ["Al-Kahf ensina firmeza diante de provações, Luqman educação, e Al-Hujurat ética social."]),
   ("Aplicação", ["Lê estas suratas meditando, obra conforme elas, ensina seus sentidos aos filhos e as faz método de vida."]),
   ("Meditação", ["Não é leitura rápida, mas entender e obrar, refletir em histórias e normas, e perguntar aos sábios."]),
   ("Plano", ["Escolhe uma surata cada semana, lê sua exegese, extrai uma lição e a aplica em sua vida."]),
  ],
  "qa": [
   ("O que reúne a etapa?", "Suratas Maryam, An-Nisa, Al-Mujadila, At-Tahrim, Al-Ahzab, Al-Kahf, Yusuf, Luqman e Al-Hujurat."),
   ("O que ensina Al-Mujadila?", "Que Deus ouve a mulher, guarda seu direito e ordena justiça."),
   ("Como medita a mulher o Corão?", "Entendendo e obrando, refletindo e perguntando aos sábios."),
  ],
  "summary": "A décima primeira etapa reúne suratas que ensinam adoração, castidade, direitos, família, firmeza e ética, e chama a meditar e obrar."
 }
},
]
