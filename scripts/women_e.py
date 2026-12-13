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
 "n": 16,
 "ar": {
  "title": "الطلاق: أحكامه وحقوق المطلقة",
  "intro": "الطلاق في الإسلام آخر الحلول عند تعذر العشرة، وقد جعله الله مخرجًا برحمة لا انتقامًا، وحدد له أحكامًا تحفظ حق المرأة وكرامتها.",
  "secs": [
   ("الطلاق آخر الحلول", ["الزواج ميثاق غليظ، والطلاق أبغض الحلال، فلا يُلجأ إليه إلا بعد محاولة الإصلاح والتحكيم."], ("النساء 35", "وإن خفتم شقاق بينهما فابعثوا حكمًا من أهله وحكمًا من أهلها.")),
   ("الطلاق السنة", ["الطلاق المسنون أن يطلقها طاهرة من غير جماع في طهر لم يجامعها فيه، واحدة ثم يتركها حتى تنقضي عدتها."]),
   ("حقوق المطلقة", ["للمطلقة النفقة أثناء العدة والسكنى، ولها المهر كاملًا إن وقع الطلاق قبل الدخول بعد العقد، ولها حضانة أولادها."]),
   ("الطلاق البدعي", ["طلاق الحائض أو في طهر جامعها فيه، أو الطلاق الثلاث بلفظ واحد، محرم ويقع عند جمهور العلماء مع الإثم."]),
   ("الخلع", ["للمرأة أن تفتدي نفسها من زوجها بمال ترده في الخلع إذا كرهته، وهو حق مقرر في الشريعة."]),
   ("بعد الطلاق", ["يحرم التكلم في عرض المطلقة، ولها أن تتزوج بعد العدة، ولا يجوز منعها من الزواج بغير حق."], ("البقرة 231", "فلا تعضلوهن أن ينكحن أزواجهن إذا تراضوا بينهم بالمعروف.")),
  ],
  "qa": [
   ("ما حكم الطلاق في الإسلام؟", "مباح لكنه أبغض الحلال، ولا يُلجأ إليه إلا بعد محاولة الإصلاح."),
   ("ما حقوق المطلقة؟", "النفقة والسكنى أثناء العدة، والمهر إن كان مستحقًا، وحضانة الأولاد."),
   ("ما هو الخلع؟", "أن تفتدي المرأة نفسها من زوجها بمال ترده إليه إذا كرهته، وهو حق مقرر."),
  ],
  "summary": "الطلاق آخر الحلول، وله أحكام تحفظ حق المرأة: نفقة وسكنى ومهر وحضانة، ولا يجوز عضلها عن الزواج بعد العدة."
 },
 "es": {
  "title": "El divorcio: normas y derechos de la divorciada",
  "intro": "El divorcio es el último recurso cuando la convivencia se vuelve imposible; Dios lo hizo una salida con misericordia y fijó normas que protegen a la mujer.",
  "secs": [
   ("Último recurso", ["El matrimonio es un pacto firme y el divorcio es lo más aborrecible de lo lícito; se recurre a él tras intentar la reforma."], ("Corán 4:35", "Si teméis ruptura, enviad un árbitro de cada familia.")),
   ("Divorcio conforme a la Sunna", ["Se divorcia a la mujer en estado de pureza sin relación, una vez, y se la deja hasta completar su espera."]),
   ("Derechos de la divorciada", ["Tiene sustento y vivienda durante la espera, la dote si corresponde, y la custodia de los hijos."]),
   ("Divorcio innovado", ["Divorciarla durante la menstruación o en pureza tras la relación, o las tres a la vez, es prohibido aunque se considera cometido con pecado."]),
   ("El jula", ["La mujer puede liberarse del esposo devolviendo un bien si lo detesta, derecho establecido en la ley."]),
   ("Después del divorcio", ["Se prohíbe hablar mal de ella; puede casarse tras la espera y no se la impide casarse sin derecho."], ("Corán 2:231", "No las impidáis casarse con sus esposos si se ponen de acuerdo con bondad.")),
  ],
  "qa": [
   ("¿Cuál es el juicio del divorcio?", "Permitido pero lo más aborrecible de lo lícito, tras intentar la reforma."),
   ("¿Qué derechos tiene la divorciada?", "Sustento y vivienda durante la espera, la dote si corresponde, y la custodia de los hijos."),
   ("¿Qué es el jula?", "Que la mujer se libere del esposo devolviendo un bien si lo detesta, derecho establecido."),
  ],
  "summary": "El divorcio es el último recurso y tiene normas que protegen a la mujer: sustento, vivienda, dote y custodia, sin impedirle casarse tras la espera."
 },
 "pt": {
  "title": "O divórcio: normas e direitos da divorciada",
  "intro": "O divórcio é o último recurso quando a convivência se torna impossível; Deus o fez uma saída com misericórdia e fixou normas que protegem a mulher.",
  "secs": [
   ("Último recurso", ["O casamento é um pacto firme e o divórcio é o mais aborrecível do lícito; recorre-se a ele após tentar a reforma."], ("Corão 4:35", "Se temerdes ruptura, enviai um árbitro de cada família.")),
   ("Divórcio conforme a Sunna", ["Divorcia-se a mulher em estado de pureza sem relação, uma vez, e deixa-se até completar sua espera."]),
   ("Direitos da divorciada", ["Tem sustento e moradia durante a espera, o dote se corresponder, e a guarda dos filhos."]),
   ("Divórcio inovado", ["Divorciá-la durante a menstruação ou em pureza após a relação, ou as três de uma vez, é proibido embora ocorra com pecado."]),
   ("O khul'", ["A mulher pode libertar-se do esposo devolvendo um bem se o detesta, direito estabelecido na lei."]),
   ("Após o divórcio", ["Proíbe-se falar mal dela; pode casar após a espera e não se a impede de casar sem direito."], ("Corão 2:231", "Não as impedi de casar com seus esposos se concordarem com bondade.")),
  ],
  "qa": [
   ("Qual o juízo do divórcio?", "Permitido mas o mais aborrecível do lícito, após tentar a reforma."),
   ("Que direitos tem a divorciada?", "Sustento e moradia durante a espera, o dote se corresponder, e a guarda dos filhos."),
   ("O que é o khul'?", "Que a mulher se liberte do esposo devolvendo um bem se o detesta, direito estabelecido."),
  ],
  "summary": "O divórcio é o último recurso e tem normas que protegem a mulher: sustento, moradia, dote e guarda, sem impedi-la de casar após a espera."
 }
},
{
 "n": 17,
 "ar": {
  "title": "العدة والنفقة",
  "intro": "العدة مدة تنتظرها المرأة بعد الطلاق أو وفاة الزوج، شرعها الله لحفظ النسب وحق الزوج ورحمة بالمرأة، وتجب فيها النفقة والسكنى للمطلقة.",
  "secs": [
   ("معنى العدة", ["العدة مدة شرعية تمتنع فيها المرأة عن الزواج، تعرف بها براءة الرحم، وتُحفظ بها حقوق الزوجية."]),
   ("أنواع العدة", ["عدة الحامل حتى تضع، والمطلقة ثلاث حيضات أو ثلاثة أشهر، والمتوفى عنها زوجها أربعة أشهر وعشرًا."], ("البقرة 228", "والمطلقات يتربصن بأنفسهن ثلاثة قروء.")),
   ("النفقة والسكنى", ["تجب النفقة والسكنى للمطلقة الرجعية حتى تنقضي عدتها، وللحامل حتى تضع، والمتوفى عنها لا نفقة لها من التركة إلا ما أوصى."]),
   ("الحكمة", ["في العدة حفظ الأنساب، وإتاحة الفرصة للرجعة، ورعاية مشاعر المرأة بعد الفراق."]),
   ("الحداد", ["على المتوفى عنها زوجها الحداد أربعة أشهر وعشرًا، بترك الزينة والطيب والخروج لغير حاجة."]),
   ("العدة في الإسلام", ["ليست عقوبة للمرأة بل تنظيم شرعي لحقوق متعددة، وتُقضى في بيتها بالمعروف مع النفقة الواجبة."]),
  ],
  "qa": [
   ("ما معنى العدة؟", "مدة شرعية تمتنع فيها المرأة عن الزواج، لحفظ النسب وحقوق الزوجية."),
   ("ما عدة المتوفى عنها زوجها؟", "أربعة أشهر وعشرًا، وتلزمها الحداد فيها."),
   ("هل تجب النفقة للمطلقة في العدة؟", "نعم، للمطلقة الرجعية والحامل حتى تنقضي العدة أو تضع."),
  ],
  "summary": "العدة تنظيم شرعي لحفظ النسب وحقوق الزوجية، وتجب فيها النفقة والسكنى، وليست عقوبة بل رحمة وتنظيم."
 },
 "es": {
  "title": "La espera y el sustento",
  "intro": "La espera es el plazo que guarda la mujer tras el divorcio o la muerte del esposo; Dios la legisló para preservar la filiación y los derechos, con sustento y vivienda.",
  "secs": [
   ("Significado", ["Es un plazo legal en el que no se casa, para conocer la pureza del vientre y preservar los derechos matrimoniales."]),
   ("Tipos de espera", ["La embarazada hasta dar a luz, la divorciada tres menstruaciones o tres meses, y la viuda cuatro meses y diez días."], ("Corán 2:228", "Las divorciadas esperan tres menstruaciones.")),
   ("Sustento y vivienda", ["Debe sustento y vivienda a la divorciada revocable hasta cumplir la espera, y a la embarazada hasta dar a luz."]),
   ("Sabiduría", ["Preserva las filiaciones, permite la reconciliación y cuida los sentimientos de la mujer tras la separación."]),
   ("Luto", ["La viuda guarda luto cuatro meses y diez días, dejando adornos, perfume y salidas innecesarias."]),
   ("No es castigo", ["No es castigo sino organización de derechos, y se cumple en su casa con el sustento debido."]),
  ],
  "qa": [
   ("¿Qué es la espera?", "Un plazo legal en el que no se casa, para preservar la filiación y los derechos matrimoniales."),
   ("¿Cuánto dura la espera de la viuda?", "Cuatro meses y diez días, con luto."),
   ("¿Debe sustento a la divorciada en la espera?", "Sí, a la divorciada revocable y a la embarazada hasta cumplir la espera o dar a luz."),
  ],
  "summary": "La espera organiza la preservación de la filiación y los derechos, con sustento y vivienda, y es misericordia, no castigo."
 },
 "pt": {
  "title": "A espera e o sustento",
  "intro": "A espera é o prazo que a mulher guarda após o divórcio ou a morte do esposo; Deus a legislou para preservar a filiação e os direitos, com sustento e moradia.",
  "secs": [
   ("Significado", ["É um prazo legal em que não se casa, para conhecer a pureza do ventre e preservar os direitos matrimoniais."]),
   ("Tipos de espera", ["A grávida até dar à luz, a divorciada três menstruações ou três meses, e a viúva quatro meses e dez dias."], ("Corão 2:228", "As divorciadas esperam três menstruações.")),
   ("Sustento e moradia", ["Deve sustento e moradia à divorciada revogável até cumprir a espera, e à grávida até dar à luz."]),
   ("Sabedoria", ["Preserva as filiações, permite a reconciliação e cuida dos sentimentos da mulher após a separação."]),
   ("Luto", ["A viúva guarda luto quatro meses e dez dias, deixando adornos, perfume e saídas desnecessárias."]),
   ("Não é castigo", ["Não é castigo mas organização de direitos, e se cumpre em sua casa com o sustento devido."]),
  ],
  "qa": [
   ("O que é a espera?", "Um prazo legal em que não se casa, para preservar a filiação e os direitos matrimoniais."),
   ("Quanto dura a espera da viúva?", "Quatro meses e dez dias, com luto."),
   ("Deve sustento à divorciada na espera?", "Sim, à divorciada revogável e à grávida até cumprir a espera ou dar à luz."),
  ],
  "summary": "A espera organiza a preservação da filiação e dos direitos, com sustento e moradia, e é misericórdia, não castigo."
 }
},
{
 "n": 18,
 "ar": {
  "title": "المرأة في الجهاد والعمل العام",
  "intro": "شاركت المرأة في صدر الإسلام في الجهاد والعمل العام بحسب قدرتها: تمريضًا وسقاية وإعدادًا ودعوة، وأثبت القرآن والسنة مشاركتها في الخير.",
  "secs": [
   ("أصل المشاركة", ["الرجال والنساء أولياء بعض، يأمرون بالمعروف وينهون عن المنكر، فالمشاركة في الخير مسؤولية مشتركة."], ("التوبة 71", "والمؤمنون والمؤمنات بعضهم أولياء بعض يأمرون بالمعروف وينهون عن المنكر.")),
   ("التمريض في المعارك", ["كانت نساء الصحابة يسقين العطشى ويداوين الجرحى في المعارك، كرفيدة وأسماء بنت أبي بكر."]),
   ("الدعوة والتعليم", ["بلّغت النساء العلم والدعوة، وروت عائشة وأم سلمة كثيرًا من السنة، وعلّمن الأجيال."]),
   ("العمل العام", ["لها أن تعمل في التعليم والطب والتمريض والخدمات الاجتماعية، بما يحفظ دينها وكرامتها."]),
   ("الجهاد", ["أفضل الجهاد للمرأة الحج والعمرة، وجهادها في بيتها وأولادها، وقد خرجت للقتال براً وإسعافًا لا إلزامًا."]),
   ("ضوابط", ["المشاركة مقيدة بالحجاب وعدم الخلوة والأخلاق، وبإذن الزوج إن كان له حق، وبما لا يضر الأسرة."]),
  ],
  "qa": [
   ("هل شاركت المرأة في الجهاد؟", "نعم، بالتمريض والسقاية والإعداد والدعوة، ومنهن رفيدة وأسماء."),
   ("ما أفضل الجهاد للمرأة؟", "الحج والعمرة، وجهادها في بيتها وتربية أولادها."),
   ("ما ضوابط عمل المرأة العام؟", "الحجاب، وعدم الخلوة المحرمة، والأخلاق، وإذن الزوج عند الحاجة، وعدم الإضرار بالأسرة."),
  ],
  "summary": "المرأة شاركت في الجهاد والعمل العام بحسب قدرتها وفي حدود الشرع، فالسنة والقرآن يثبتان مشاركتها في الخير."
 },
 "es": {
  "title": "La mujer en el esfuerzo y el servicio público",
  "intro": "La mujer participó en la primera época en el esfuerzo y el servicio público según su capacidad: enfermería, agua, preparación y predicación.",
  "secs": [
   ("Base de la participación", ["Hombres y mujeres son aliados: ordenan el bien y prohíben el mal; participar en el bien es responsabilidad común."], ("Corán 9:71", "Los creyentes y las creyentes son aliados; ordenan el bien y prohíben el mal.")),
   ("Enfermería en la guerra", ["Las mujeres de los Compañeros daban agua y curaban heridos, como Rufayda y Asma bint Abi Bakr."]),
   ("Predicación y enseñanza", ["Las mujeres transmitieron ciencia y llamada; Aisha y Umm Salama narraron mucha Sunna y educaron generaciones."]),
   ("Servicio público", ["Puede trabajar en educación, medicina, enfermería y servicios sociales, cuidando su religión y dignidad."]),
   ("Esfuerzo", ["El mejor esfuerzo de la mujer es la peregrinación; su esfuerzo está en su hogar e hijos, y salió a auxiliar sin obligación."]),
   ("Límites", ["Participación con hiyab, sin soledad ilícita, con ética, permiso del esposo si corresponde, y sin dañar a la familia."]),
  ],
  "qa": [
   ("¿Participó la mujer en el esfuerzo bélico?", "Sí, con enfermería, agua, preparación y predicación; entre ellas Rufayda y Asma."),
   ("¿Cuál es el mejor esfuerzo de la mujer?", "La peregrinación mayor y menor, y su esfuerzo en el hogar y la educación de los hijos."),
   ("¿Qué límites tiene el servicio público?", "Hiyab, evitar la soledad ilícita, ética, permiso del esposo si corresponde y no dañar a la familia."),
  ],
  "summary": "La mujer participó en el esfuerzo y el servicio público según su capacidad y dentro de la ley; el Corán y la Sunna afirman su participación en el bien."
 },
 "pt": {
  "title": "A mulher no esforço e no serviço público",
  "intro": "A mulher participou na primeira época no esforço e no serviço público conforme sua capacidade: enfermagem, água, preparação e pregação.",
  "secs": [
   ("Base da participação", ["Homens e mulheres são aliados: ordenam o bem e proíbem o mal; participar do bem é responsabilidade comum."], ("Corão 9:71", "Os crentes e as crentes são aliados; ordenam o bem e proíbem o mal.")),
   ("Enfermagem na guerra", ["As mulheres dos Companheiros davam água e curavam feridos, como Rufayda e Asma bint Abi Bakr."]),
   ("Pregação e ensino", ["As mulheres transmitiram ciência e chamado; Aisha e Umm Salama narraram muita Sunna e educaram gerações."]),
   ("Serviço público", ["Pode trabalhar em educação, medicina, enfermagem e serviços sociais, cuidando de sua religião e dignidade."]),
   ("Esforço", ["O melhor esforço da mulher é a peregrinação; seu esforço está no lar e nos filhos, e saiu para auxiliar sem obrigação."]),
   ("Limites", ["Participação com hijab, sem solidão ilícita, com ética, permissão do esposo se corresponder, e sem prejudicar a família."]),
  ],
  "qa": [
   ("A mulher participou do esforço bélico?", "Sim, com enfermagem, água, preparação e pregação; entre elas Rufayda e Asma."),
   ("Qual é o melhor esforço da mulher?", "A peregrinação maior e menor, e seu esforço no lar e na educação dos filhos."),
   ("Que limites tem o serviço público?", "Hijab, evitar a solidão ilícita, ética, permissão do esposo se corresponder e não prejudicar a família."),
  ],
  "summary": "A mulher participou do esforço e do serviço público conforme sua capacidade e dentro da lei; o Corão e a Sunna afirmam sua participação no bem."
 }
},
{
 "n": 19,
 "ar": {
  "title": "نساء مباركات في القرآن والسنة",
  "intro": "ذكر القرآن نساءً مباركات جعلهن قدوة في الإيمان والثبات، وذكرهن النبي ﷺ في فضائلهن، ومنهن مريم وآسية وخديجة وفاطمة وهاجر وسارة.",
  "secs": [
   ("مريم عليها السلام", ["اصطفاها الله وطهرها وفضّلها على نساء العالمين، ووهبها عيسى آية للعالمين، وهي قدوة في العفة والعبادة."], ("آل عمران 42", "إن الله اصطفاك وطهرك واصطفاك على نساء العالمين.")),
   ("آسية امرأة فرعون", ["آمنت بربها وثبتت على الحق رغم جبروت فرعون، وضرب الله بها مثلًا للذين آمنوا."], ("التحريم 11", "وضرب الله مثلًا للذين آمنوا امرأة فرعون إذ قالت رب ابن لي عندك بيتًا في الجنة.")),
   ("خديجة رضي الله عنها", ["أول من آمن بالنبي ﷺ، وواسته بمالها ونفسها، وبشرها الله ببيت في الجنة، وهي قدوة الزوجة الصالحة."]),
   ("فاطمة رضي الله عنها", ["بضعة من النبي ﷺ، سيدة نساء أهل الجنة، وتربت على الزهد والعبادة والصبر."]),
   ("هاجر وسارة", ["هاجر أم إسماعيل تركت وطنها طاعة لله، وسارة أم إسحاق بشرت بالولد بعد الكبر، وفيهما درس في الصبر واليقين."]),
   ("القدوة", ["هؤلاء النساء يجمعن الإيمان والعفة والصبر والثبات، فمن اقتدى بهن سعد في الدنيا والآخرة."]),
  ],
  "qa": [
   ("من أفضل نساء العالمين في القرآن؟", "مريم عليها السلام، اصطفاها الله وطهرها وفضّلها على نساء العالمين."),
   ("ما موقف آسية من دعوة فرعون؟", "آمنت بربها وثبتت على الحق رغم جبروت فرعون، وضرب الله بها مثلًا للمؤمنين."),
   ("من أول من آمن بالنبي ﷺ؟", "خديجة رضي الله عنها، وواسته بمالها ونفسها، وبشرها الله ببيت في الجنة."),
  ],
  "summary": "القرآن والسنة يذكران نساء مباركات قدوات في الإيمان والعفة والصبر، ومنهن مريم وآسية وخديجة وفاطمة وهاجر وسارة."
 },
 "es": {
  "title": "Mujeres benditas en el Corán y la Sunna",
  "intro": "El Corán menciona mujeres benditas como modelo de fe y firmeza, y el Profeta elogió a Maryam, Asiya, Jadiya, Fátima, Hagar y Sara.",
  "secs": [
   ("Maryam", ["Dios la eligió, la purificó y la prefirió sobre las mujeres del mundo, y le dio a Isa como signo; modelo de castidad y adoración."], ("Corán 3:42", "Dios te ha elegido, te ha purificado y te ha preferido sobre las mujeres del mundo.")),
   ("Asiya, esposa del Faraón", ["Creyó en su Señor y se mantuvo firme pese a la tiranía; Dios la puso como ejemplo de los creyentes."], ("Corán 66:11", "Dios pone como ejemplo a la esposa del Faraón cuando dijo: Señor, edifícame una casa junto a Ti en el Paraíso.")),
   ("Jadiya", ["Primera en creer en el Profeta, lo consoló con su dinero y su persona, y Dios le anunció una casa en el Paraíso."]),
   ("Fátima", ["Parte del Profeta, señora de las mujeres del Paraíso, educada en la austeridad, la adoración y la paciencia."]),
   ("Hagar y Sara", ["Hagar dejó su tierra por obediencia y Sara recibió la buena nueva en la vejez; lección de paciencia y certeza."]),
   ("El modelo", ["Estas mujeres reúnen fe, castidad, paciencia y firmeza; quien las imita triunfa en esta vida y en la otra."]),
  ],
  "qa": [
   ("¿Quién es la mejor mujer del mundo en el Corán?", "Maryam, a quien Dios eligió, purificó y prefirió sobre las mujeres del mundo."),
   ("¿Cuál fue la postura de Asiya?", "Creyó en su Señor y se mantuvo firme pese a la tiranía del Faraón."),
   ("¿Quién fue la primera en creer en el Profeta?", "Jadiya, que lo consoló con su dinero y su persona."),
  ],
  "summary": "El Corán y la Sunna mencionan mujeres benditas modelo de fe, castidad y paciencia: Maryam, Asiya, Jadiya, Fátima, Hagar y Sara."
 },
 "pt": {
  "title": "Mulheres abençoadas no Corão e na Sunna",
  "intro": "O Corão menciona mulheres abençoadas como modelo de fé e firmeza, e o Profeta elogiou Maryam, Asiya, Khadija, Fátima, Hagar e Sara.",
  "secs": [
   ("Maryam", ["Deus a escolheu, purificou e preferiu sobre as mulheres do mundo, e lhe deu Isa como sinal; modelo de castidade e adoração."], ("Corão 3:42", "Deus te escolheu, te purificou e te preferiu sobre as mulheres do mundo.")),
   ("Asiya, esposa do Faraó", ["Cresu em seu Senhor e se manteve firme apesar da tirania; Deus a pôs como exemplo dos crentes."], ("Corão 66:11", "Deus põe como exemplo a esposa do Faraó quando disse: Senhor, edifica-me uma casa junto a Ti no Paraíso.")),
   ("Khadija", ["Primeira a crer no Profeta, consolou-o com seu dinheiro e sua pessoa, e Deus lhe anunciou uma casa no Paraíso."]),
   ("Fátima", ["Parte do Profeta, senhora das mulheres do Paraíso, educada na austeridade, adoração e paciência."]),
   ("Hagar e Sara", ["Hagar deixou sua terra por obediência e Sara recebeu a boa nova na velhice; lição de paciência e certeza."]),
   ("O modelo", ["Estas mulheres reúnem fé, castidade, paciência e firmeza; quem as imita triunfa nesta vida e na outra."]),
  ],
  "qa": [
   ("Quem é a melhor mulher do mundo no Corão?", "Maryam, a quem Deus escolheu, purificou e preferiu sobre as mulheres do mundo."),
   ("Qual foi a postura de Asiya?", "Cresu em seu Senhor e se manteve firme apesar da tirania do Faraó."),
   ("Quem foi a primeira a crer no Profeta?", "Khadija, que o consolou com seu dinheiro e sua pessoa."),
  ],
  "summary": "O Corão e a Sunna mencionam mulheres abençoadas modelo de fé, castidade e paciência: Maryam, Asiya, Khadija, Fátima, Hagar e Sara."
 }
},
{
 "n": 20,
 "ar": {
  "title": "خلاصة: المرأة في الإسلام",
  "intro": "بعد هذا المسار تبين أن الإسلام كرّم المرأة وحرّرها من ظلم الجاهلية، وأثبت لها حقوقًا في الأسرة والمال والعلم والعمل، ووازن بين الحقوق والواجبات.",
  "secs": [
   ("المنهج الوسط", ["الإسلام لا يظلم المرأة باسم الدين ولا يطلقها بلا مسؤولية، بل يزن الأمور بميزان الشرع والعدل والرحمة."]),
   ("الأسرة", ["الأسرة في الإسلام سكن ومودة ورحمة، وكل من الزوجين له حقوق وعليه واجبات، والقوامة رعاية لا تسلط."]),
   ("المجتمع", ["المرأة شريكة في بناء المجتمع: أمًّا ومعلمة وطبيبة وعاملة، مع حفظ الحياء والعفة والحدود."]),
   ("المال والعلم", ["لها ذمة مالية مستقلة، وحق في الميراث والتعليم والعمل، وحق في اختيار الزوج والرضا بالعقد."]),
   ("القدوات", ["مريم وآسية وخديجة وفاطمة وهاجر وسارة قدوات في الإيمان والصبر والثبات، تُقتدى بهن في الحياة."]),
   ("الوصية", ["نوصي بالنساء خيرًا، وبتقوى الله في الأسرة، وبالعدل والرفق، وبردّ الظلم والعادات المخالفة للشرع."]),
  ],
  "qa": [
   ("ما خلاصة نظرة الإسلام للمرأة؟", "تكريم وإثبات حقوق ومسؤوليات، وموازنة بين الحقوق والواجبات بلا ظلم ولا تفريط."),
   ("ما معنى القوامة في الأسرة؟", "مسؤولية رعاية ونفقة وحماية، لا تسلط على المرأة ولا إلغاء لرأيها."),
   ("كيف نطبق هذا في حياتنا؟", "بتقوى الله، والعدل بين الأبناء والزوجات، والرفق بالنساء، وردّ العادات الظالمة المخالفة للشرع."),
  ],
  "summary": "الإسلام يكرم المرأة ويحررها من الظلم، ويثبت حقوقها في الأسرة والمال والعلم والعمل، ويوازن بين الحقوق والواجبات، ويجعل القدوات الصالحات منهجًا للحياة."
 },
 "es": {
  "title": "Conclusión: la mujer en el Islam",
  "intro": "Tras este recorrido se ve que el Islam honró a la mujer, la liberó de la opresión preislámica y le afirmó derechos en la familia, el dinero, el saber y el trabajo.",
  "secs": [
   ("Vía media", ["El Islam no oprime a la mujer en nombre de la religión ni la libera sin responsabilidad; pesa todo con la ley, la justicia y la misericordia."]),
   ("La familia", ["La familia es sosiego, afecto y misericordia; cada cónyuge tiene derechos y deberes, y la autoridad es cuidado, no dominio."]),
   ("La sociedad", ["La mujer es socia en la construcción de la sociedad: madre, maestra, médica y trabajadora, guardando pudor y límites."]),
   ("Dinero y saber", ["Tiene independencia económica, derecho a herencia, educación y trabajo, y a elegir esposo y consentir el contrato."]),
   ("Modelos", ["Maryam, Asiya, Jadiya, Fátima, Hagar y Sara son modelos de fe, paciencia y firmeza para la vida."]),
   ("Recomendación", ["Recomendamos el buen trato a las mujeres, la piedad en la familia, la justicia y la ternura, y rechazar la opresión y las costumbres contrarias."]),
  ],
  "qa": [
   ("¿Cuál es la visión islámica de la mujer?", "Honor, derechos y responsabilidades, con equilibrio entre derechos y deberes, sin opresión ni exceso."),
   ("¿Qué significa la autoridad familiar?", "Responsabilidad de cuidado, sustento y protección, no dominio ni anulación de la opinión de la mujer."),
   ("¿Cómo aplicarlo en la vida?", "Con piedad, justicia entre hijos y esposas, ternura con las mujeres y rechazo de costumbres injustas."),
  ],
  "summary": "El Islam honra a la mujer, la libera de la opresión, afirma sus derechos en la familia, el dinero, el saber y el trabajo, y equilibra derechos y deberes."
 },
 "pt": {
  "title": "Conclusão: a mulher no Islã",
  "intro": "Após este percurso vê-se que o Islã honrou a mulher, libertou-a da opressão pré-islâmica e afirmou seus direitos na família, no dinheiro, no saber e no trabalho.",
  "secs": [
   ("Via média", ["O Islã não oprime a mulher em nome da religião nem a liberta sem responsabilidade; pesa tudo com a lei, a justiça e a misericórdia."]),
   ("A família", ["A família é sossego, afeto e misericórdia; cada cônjuge tem direitos e deveres, e a autoridade é cuidado, não domínio."]),
   ("A sociedade", ["A mulher é sócia na construção da sociedade: mãe, mestra, médica e trabalhadora, guardando pudor e limites."]),
   ("Dinheiro e saber", ["Tem independência econômica, direito à herança, educação e trabalho, e a escolher esposo e consentir o contrato."]),
   ("Modelos", ["Maryam, Asiya, Khadija, Fátima, Hagar e Sara são modelos de fé, paciência e firmeza para a vida."]),
   ("Recomendação", ["Recomendamos o bom trato às mulheres, a piedade na família, a justiça e a ternura, e rejeitar a opressão e os costumes contrários."]),
  ],
  "qa": [
   ("Qual é a visão islâmica da mulher?", "Honra, direitos e responsabilidades, com equilíbrio entre direitos e deveres, sem opressão nem excesso."),
   ("O que significa a autoridade familiar?", "Responsabilidade de cuidado, sustento e proteção, não domínio nem anulação da opinião da mulher."),
   ("Como aplicar na vida?", "Com piedade, justiça entre filhos e esposas, ternura com as mulheres e rejeição de costumes injustos."),
  ],
  "summary": "O Islã honra a mulher, liberta-a da opressão, afirma seus direitos na família, no dinheiro, no saber e no trabalho, e equilibra direitos e deveres."
 }
},
]
