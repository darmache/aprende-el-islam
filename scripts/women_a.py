# -*- coding: utf-8 -*-
import json, os, io

def q(ref, txt):
    return {"t": "q", "ref": ref, "x": txt}

def sec(heading, paras, ev=None, items=None):
    blocks = [{"t": "h2", "x": heading}]
    for p in paras:
        blocks.append({"t": "p", "x": p})
    if items:
        blocks.append({"t": "list", "items": items})
    if ev:
        blocks.append(q(ev[0], ev[1]))
    return {"heading": heading, "blocks": blocks}

LESSONS = [
{
 "n": 1,
 "ar": {
  "title": "مكانة المرأة في الإسلام: نظرة شاملة",
  "intro": "كرّم الإسلام المرأة تكريمًا أصيلًا، فجعلها أمًّا وبنتًا وزوجةً وأختًا، وأعاد لها حقوقها التي سُلبت في الجاهلية، وربّى المجتمع على رعايتها والرفق بها. وفهم مكانتها يحتاج إلى الرجوع إلى القرآن والسنة لا إلى العادات والتقاليد.",
  "secs": [
   ("التكريم في أصل الخلق", ["خلق الله الناس من نفس واحدة، وجعل بين الرجل والمرأة مودة ورحمة، فلا وجود لتفضيل يقوم على الجنس في الإنسانية والكرامة."], ("النساء 1", "يا أيها الناس اتقوا ربكم الذي خلقكم من نفس واحدة وخلق منها زوجها.")),
   ("المرأة في الأسرة", ["هي الأم التي تُبرّ، والبنت التي تُحسن تربيتها، والزوجة التي تُعاشَر بالمعروف، والأخت التي تُوصل، ولكل حال حقها من الرعاية."]),
   ("حقوق مكفولة", ["أقرّ الإسلام للمرأة حق التعليم والعمل والتملك والميراث والتصرف في مالها، مع ضوابط تحفظ كرامتها وتصونها."]),
   ("توزيع الأدوار لا تفضيل الجنس", ["الاختلاف في الوظائف داخل الأسرة لا يعني انتقاصًا من المرأة، فالقوامة تكليف بالرعاية والنفقة، لا تسلط ولا إلغاء لرأيها."], ("النساء 34", "الرجال قوامون على النساء بما فضل الله بعضهم على بعض وبما أنفقوا من أموالهم.")),
   ("تصحيح المفاهيم", ["بعض العادات ظلمت المرأة باسم الدين، والدين منها بريء، فالعبرة بالنصوص الشرعية لا بالأعراف التي خالفتها."]),
   ("القدوة النبوية", ["كان النبي ﷺ رفيقًا بأهله، يخدم نفسه في بيته، وأوصى بالنساء خيرًا في خطبة الوداع، فصار سلوكه ميزانًا للتعامل."]),
  ],
  "qa": [
   ("ما أساس تكريم المرأة في الإسلام؟", "هو تكريم إنساني من الله يقوم على التقوى والكرامة، لا على الجنس أو اللون أو النسب."),
   ("هل القوامة تسلط للرجل على المرأة؟", "لا، هي مسؤولية رعاية ونفقة وحماية، لا استعباد ولا إلغاء لشخصية المرأة ورأيها."),
   ("كيف نميز بين الدين والعادات في شأن المرأة؟", "بالرجوع إلى القرآن والسنة الصحيحة وفهم السلف، وردّ كل عرف يخالف النص مهما شاع."),
  ],
  "summary": "الإسلام يقرر إنسانية المرأة وكرامتها وحقوقها، ويوازن بين الحقوق والواجبات، ويرفض الظلم الذي مارسته العادات باسم الدين."
 },
 "es": {
  "title": "La mujer en el Islam: una visión integral",
  "intro": "El Islam honró a la mujer como madre, hija, esposa y hermana, y le devolvió derechos que le habían sido arrebatados. Para entender su lugar hay que volver al Corán y a la Sunna, no a las costumbres.",
  "secs": [
   ("Honor en el origen de la creación", ["Dios creó a la humanidad de un solo ser y puso entre el hombre y la mujer afecto y misericordia; no hay superioridad por el sexo."], ("Corán 4:1", "¡Oh gentes! Temed a vuestro Señor, que os creó de un solo ser.")),
   ("La mujer en la familia", ["Es la madre a la que se honra, la hija que se educa, la esposa tratada con bondad y la hermana unida; cada situación tiene su derecho."]),
   ("Derechos garantizados", ["El Islam le reconoce educación, trabajo, propiedad, herencia y libertad para disponer de su dinero, con límites que protegen su dignidad."]),
   ("Reparto de roles, no superioridad", ["La diferencia de funciones no rebaja a la mujer; la autoridad familiar es responsabilidad de cuidado y sustento, no dominio."], ("Corán 4:34", "Los hombres son responsables de las mujeres por lo que Dios les ha dado y por lo que gastan.")),
   ("Corregir conceptos", ["Algunas costumbres oprimieron a la mujer en nombre de la religión, y la religión no las avala; la referencia son los textos, no las tradiciones."]),
   ("El modelo del Profeta", ["Fue amable con su familia, servía en su casa y recomendó el buen trato a las mujeres; su conducta es la medida."]),
  ],
  "qa": [
   ("¿Cuál es la base del honor de la mujer en el Islam?", "Un honor humano dado por Dios, basado en la piedad y la dignidad, no en el sexo ni el linaje."),
   ("¿La autoridad familiar es dominio del hombre?", "No, es responsabilidad de cuidado, sustento y protección, sin anular la personalidad ni la opinión de la mujer."),
   ("¿Cómo distinguir la religión de la costumbre?", "Volviendo al Corán y a la Sunna auténtica y rechazando toda costumbre que contradiga el texto."),
  ],
  "summary": "El Islam afirma la humanidad, la dignidad y los derechos de la mujer, equilibra derechos y deberes y rechaza la opresión hecha en nombre de la religión."
 },
 "pt": {
  "title": "A mulher no Islã: uma visão integral",
  "intro": "O Islã honrou a mulher como mãe, filha, esposa e irmã, e lhe devolveu direitos que lhe haviam sido tirados. Para entender seu lugar é preciso voltar ao Corão e à Sunna, não aos costumes.",
  "secs": [
   ("Honra na origem da criação", ["Deus criou a humanidade de uma só alma e pôs entre o homem e a mulher afeto e misericórdia; não há superioridade pelo sexo."], ("Corão 4:1", "Ó pessoas! Temei vosso Senhor, que vos criou de uma só alma.")),
   ("A mulher na família", ["É a mãe a quem se honra, a filha que se educa, a esposa tratada com bondade e a irmã unida; cada situação tem seu direito."]),
   ("Direitos garantidos", ["O Islã reconhece educação, trabalho, propriedade, herança e liberdade para dispor do seu dinheiro, com limites que protegem sua dignidade."]),
   ("Divisão de papéis, não superioridade", ["A diferença de funções não rebaixa a mulher; a autoridade familiar é responsabilidade de cuidado e sustento, não domínio."], ("Corão 4:34", "Os homens são responsáveis pelas mulheres pelo que Deus lhes deu e pelo que gastam.")),
   ("Corrigir conceitos", ["Alguns costumes oprimiram a mulher em nome da religião, e a religião não os apoia; a referência são os textos, não as tradições."]),
   ("O modelo do Profeta", ["Foi gentil com sua família, servia em sua casa e recomendou o bom trato às mulheres; sua conduta é a medida."]),
  ],
  "qa": [
   ("Qual é a base da honra da mulher no Islã?", "Uma honra humana dada por Deus, baseada na piedade e na dignidade, não no sexo nem na linhagem."),
   ("A autoridade familiar é domínio do homem?", "Não, é responsabilidade de cuidado, sustento e proteção, sem anular a personalidade nem a opinião da mulher."),
   ("Como distinguir religião e costume?", "Voltando ao Corão e à Sunna autêntica e rejeitando todo costume que contradiga o texto."),
  ],
  "summary": "O Islã afirma a humanidade, a dignidade e os direitos da mulher, equilibra direitos e deveres e rejeita a opressão feita em nome da religião."
 }
},
{
 "n": 2,
 "ar": {
  "title": "تكريم المرأة في القرآن الكريم",
  "intro": "خصّص القرآن سورًا كاملة لشؤون المرأة مثل سورة النساء، وذكر نساء صالحات قدوة، وبيّن حقوقهن في الميراث والنكاح والطلاق. وهذا التخصيص دليل على عناية الشريعة بها.",
  "secs": [
   ("سورة النساء", ["سُمّيت بهذا الاسم لما فيها من أحكام اليتيمات والميراث والنكاح، ودعوة صريحة إلى العدل مع النساء."], ("النساء 19", "وعاشروهن بالمعروف.")),
   ("الإحسان إلى الوالدين", ["قرن الله الإحسان إلى الوالدين بعبادته، وأكد على الأم في مواضع كثيرة لعظم تعبها ورحمتها."], ("الإسراء 24", "واخفض لهما جناح الذل من الرحمة وقل رب ارحمهما كما ربياني صغيرًا.")),
   ("نماذج نسائية في القرآن", ["ذكر الله مريم وآسية وسارة وهاجر وأم موسى، وأثنى على ثباتهن، فجعلهن قدوة للرجال والنساء."]),
   ("الميراث", ["جعل الله للمرأة نصيبًا مفروضًا من الميراث بعد أن كانت تُحرم منه في الجاهلية، وأمر بإعطاء النساء حقهن."]),
   ("الوصية بالنساء", ["أوصى النبي ﷺ بالنساء خيرًا، وأمر القرآن بالمعاشرة بالمعروف، فجمع بين الحق والرحمة."]),
   ("العدل في الخطاب", ["خاطب الله الرجال والنساء بصيغة الإيمان والعمل الصالح على حد سواء، ووعد كليهما بالمغفرة والأجر."], ("الأحزاب 35", "إن المسلمين والمسلمات والمؤمنين والمؤمنات... أعد الله لهم مغفرة وأجرًا عظيمًا.")),
  ],
  "qa": [
   ("لماذا سُميت سورة النساء بهذا الاسم؟", "لأنها جمعت أحكامًا كثيرة تتعلق بالنساء واليتيمات والميراث والنكاح."),
   ("اذكر نماذج نسائية أثنى عليها القرآن.", "منها مريم وآسية وسارة وهاجر وأم موسى، وكلّهن قدوة في الإيمان والثبات."),
   ("هل وعد الله الرجال والنساء بالأجر نفسه؟", "نعم، وعد المؤمنين والمؤمنات بالمغفرة والأجر العظيم على العمل الصالح."),
  ],
  "summary": "القرآن يعتني بالمرأة في تشريعه وقصصه وخطابه، ويثبت حقوقها ويعدّها شريكة في التكليف والجزاء."
 },
 "es": {
  "title": "El honor de la mujer en el Corán",
  "intro": "El Corán dedica suras completas a los asuntos de la mujer, como la sura de las Mujeres, menciona mujeres piadosas como modelo y expone sus derechos en la herencia, el matrimonio y el divorcio.",
  "secs": [
   ("La sura de las Mujeres", ["Lleva este nombre por reunir normas sobre las huérfanas, la herencia y el matrimonio, y una llamada clara a la justicia con las mujeres."], ("Corán 4:19", "Tratadlas con bondad.")),
   ("Bondad con los padres", ["Dios unió la bondad con los padres a Su adoración y destacó a la madre por su esfuerzo y misericordia."], ("Corán 17:24", "Y baja ante ellos el ala de la humildad y di: Señor, ten misericordia de ellos.")),
   ("Modelos femeninos en el Corán", ["Dios mencionó a Maryam, Asiya, Sara, Hagar y la madre de Musa, y elogió su firmeza, haciéndolas modelo para todos."]),
   ("La herencia", ["Dios asignó a la mujer una parte obligatoria de la herencia después de haber sido privada de ella, y ordenó darles su derecho."]),
   ("La recomendación sobre las mujeres", ["El Profeta recomendó el buen trato a las mujeres y el Corán ordenó la convivencia con bondad, uniendo derecho y misericordia."]),
   ("Justicia en el discurso", ["Dios se dirige a hombres y mujeres con la misma fórmula de fe y obra recta, y promete a ambos perdón y gran recompensa."], ("Corán 33:35", "A los musulmanes y musulmanas, a los creyentes y creyentes... Dios les ha preparado perdón y gran recompensa.")),
  ],
  "qa": [
   ("¿Por qué se llama sura de las Mujeres?", "Porque reúne muchas normas sobre las mujeres, las huérfanas, la herencia y el matrimonio."),
   ("Menciona modelos femeninos elogiados por el Corán.", "Entre ellas Maryam, Asiya, Sara, Hagar y la madre de Musa, modelos de fe y firmeza."),
   ("¿Prometió Dios a hombres y mujeres la misma recompensa?", "Sí, prometió a los creyentes y creyentes perdón y gran recompensa por la obra recta."),
  ],
  "summary": "El Corán cuida a la mujer en su legislación, sus relatos y su discurso, le afirma sus derechos y la considera socia en la responsabilidad y la recompensa."
 },
 "pt": {
  "title": "A honra da mulher no Corão",
  "intro": "O Corão dedica suras inteiras aos assuntos da mulher, como a sura das Mulheres, menciona mulheres piedosas como modelo e expõe seus direitos na herança, no casamento e no divórcio.",
  "secs": [
   ("A sura das Mulheres", ["Recebe esse nome por reunir normas sobre as órfãs, a herança e o casamento, e um chamado claro à justiça com as mulheres."], ("Corão 4:19", "Tratai-as com bondade.")),
   ("Bondade com os pais", ["Deus uniu a bondade com os pais à Sua adoração e destacou a mãe por seu esforço e misericórdia."], ("Corão 17:24", "E baixa diante deles a asa da humildade e diz: Senhor, tem misericórdia deles.")),
   ("Modelos femininos no Corão", ["Deus mencionou Maryam, Asiya, Sara, Hagar e a mãe de Musa, e elogiou sua firmeza, tornando-as modelo para todos."]),
   ("A herança", ["Deus atribuiu à mulher uma parte obrigatória da herança depois de ela ter sido privada dela, e ordenou dar-lhes seu direito."]),
   ("A recomendação sobre as mulheres", ["O Profeta recomendou o bom trato às mulheres e o Corão ordenou a convivência com bondade, unindo direito e misericórdia."]),
   ("Justiça no discurso", ["Deus se dirige a homens e mulheres com a mesma fórmula de fé e obra reta, e promete a ambos perdão e grande recompensa."], ("Corão 33:35", "Aos muçulmanos e muçulmanas, aos crentes e crentes... Deus lhes preparou perdão e grande recompensa.")),
  ],
  "qa": [
   ("Por que se chama sura das Mulheres?", "Porque reúne muitas normas sobre as mulheres, as órfãs, a herança e o casamento."),
   ("Mencione modelos femininos elogiados pelo Corão.", "Entre elas Maryam, Asiya, Sara, Hagar e a mãe de Musa, modelos de fé e firmeza."),
   ("Deus prometeu a homens e mulheres a mesma recompensa?", "Sim, prometeu aos crentes e crentes perdão e grande recompensa pela obra reta."),
  ],
  "summary": "O Corão cuida da mulher em sua legislação, seus relatos e seu discurso, afirma seus direitos e a considera sócia na responsabilidade e na recompensa."
 }
},
]
