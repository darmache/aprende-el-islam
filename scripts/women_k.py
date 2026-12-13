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
 "n": 71,
 "ar": {
  "title": "أحكام النفاس والرضاعة",
  "intro": "النفاس والرضاعة من أحكام الأمومة التي راعت فيها الشريعة طبيعة المرأة، فخففت عنها وأعطت الطفل حقه في الرضاعة والحنان.",
  "secs": [
   ("النفاس", ["النفاس الدم الذي يخرج بعد الولادة، وحكمه كالحيض في ترك الصلاة والصوم، وينتهي بانقطاع الدم أو بأربعين يومًا عند الجمهور."]),
   ("أحكام النفاس", ["لا تصلي النفساء ولا تصوم، وتقضي الصوم لا الصلاة، وتغتسل بعد انقطاع الدم، ولا يقربها زوجها حتى تطهر."]),
   ("الرضاعة", ["أمر الله الأمهات بإرضاع أولادهن حولين كاملين، والرضاعة حق للطفل، والأم أولى به ما لم يمنع مانع."], ("البقرة 233", "والوالدات يرضعن أولادهن حولين كاملين لمن أراد أن يتم الرضاعة.")),
   ("غذاء المرضعة", ["تحتاج المرضعة إلى غذاء صحي وراحة ونوم كاف، وتجتنب ما يضر بالطفل، وتستشير الطبيب عند الحاجة."]),
   ("حق الطفل", ["للطفل حق في الرضاعة والحنان والرعاية، ولا يجوز إهماله أو حرمانه من حليب أمه بغير عذر شرعي."]),
   ("الحكمة", ["في هذه الأحكام رحمة بالأم والطفل، وتقدير لتعب الحمل والولادة، وحفظ لصحة الجيل ونشأته."]),
  ],
  "qa": [
   ("ما حكم صلاة النفساء وصيامها؟", "لا تصلي ولا تصوم، وتقضي الصوم فقط، وتغتسل بعد انقطاع الدم."),
   ("كم مدة الرضاعة؟", "حولان كاملان لمن أراد إتمام الرضاعة."),
   ("ما حق الطفل في الرضاعة؟", "أن يرضع من أمه ويحصل على الرعاية، ولا يجوز إهماله بغير عذر."),
  ],
  "summary": "النفاس والرضاعة أحكام راعت طبيعة الأم والطفل، فالنفساء تترك الصلاة والصوم وتقضي الصوم، والرضاعة حق للطفل حولين."
 },
 "es": {
  "title": "Normas del puerperio y la lactancia",
  "intro": "Puerperio y lactancia son normas de la maternidad que consideran la naturaleza de la mujer; la ley la alivia y da al niño su derecho a leche y cariño.",
  "secs": [
   ("Puerperio", ["Es la sangre tras el parto; su norma es como la menstruación en dejar oración y ayuno, y termina al cesar o a los cuarenta días según la mayoría."]),
   ("Normas", ["No reza ni ayuna, recupera el ayuno no la oración, se baña al cesar la sangre y el esposo no se acerca hasta que se purifique."]),
   ("Lactancia", ["Dios ordenó a las madres amamantar dos años completos; es derecho del niño, y la madre es la primera mientras no haya impedimento."], ("Corán 2:233", "Las madres amamanten a sus hijos dos años completos para quien quiera completar.")),
   ("Alimentación", ["La lactante necesita comida sana, descanso y sueño, evita lo dañino al niño y consulta al médico si hace falta."]),
   ("Derecho del niño", ["Tiene derecho a leche, cariño y cuidado; no se le descuida ni se le priva de la leche materna sin excusa legal."]),
   ("Sabiduría", ["Estas normas son misericordia con madre e hijo, reconocen el esfuerzo del embarazo y parto y protegen la salud de la generación."]),
  ],
  "qa": [
   ("¿Qué pasa con oración y ayuno en el puerperio?", "No reza ni ayuna, recupera solo el ayuno y se baña al cesar la sangre."),
   ("¿Cuánto dura la lactancia?", "Dos años completos para quien quiera completarla."),
   ("¿Qué derecho tiene el niño?", "Recibir leche y cuidado, sin descuido ni privación sin excusa."),
  ],
  "summary": "Puerperio y lactancia consideran la naturaleza de madre e hijo; la puérpera deja oración y ayuno y recupera el ayuno, y la lactancia es derecho dos años."
 },
 "pt": {
  "title": "Normas do puerpério e da amamentação",
  "intro": "Puerpério e amamentação são normas da maternidade que consideram a natureza da mulher; a lei a alivia e dá à criança seu direito a leite e carinho.",
  "secs": [
   ("Puerpério", ["É o sangue após o parto; sua norma é como a menstruação em deixar oração e jejum, e termina ao cessar ou aos quarenta dias segundo a maioria."]),
   ("Normas", ["Não reza nem jejua, recupera o jejum não a oração, toma banho ao cessar o sangue e o esposo não se aproxima até se purificar."]),
   ("Amamentação", ["Deus ordenou às mães amamentar dois anos completos; é direito da criança, e a mãe é a primeira enquanto não houver impedimento."], ("Corão 2:233", "As mães amamentem seus filhos dois anos completos para quem quiser completar.")),
   ("Alimentação", ["A lactante precisa de comida saudável, descanso e sono, evita o danoso à criança e consulta o médico se necessário."]),
   ("Direito da criança", ["Tem direito a leite, carinho e cuidado; não se descuida nem se priva do leite materno sem escusa legal."]),
   ("Sabedoria", ["Estas normas são misericórdia com mãe e filho, reconhecem o esforço da gravidez e parto e protegem a saúde da geração."]),
  ],
  "qa": [
   ("O que acontece com oração e jejum no puerpério?", "Não reza nem jejua, recupera só o jejum e toma banho ao cessar o sangue."),
   ("Quanto dura a amamentação?", "Dois anos completos para quem quiser completá-la."),
   ("Que direito tem a criança?", "Receber leite e cuidado, sem descuido nem privação sem escusa."),
  ],
  "summary": "Puerpério e amamentação consideram a natureza de mãe e filho; a puérpera deixa oração e jejum e recupera o jejum, e a amamentação é direito por dois anos."
 }
},
{
 "n": 72,
 "ar": {
  "title": "الحمل والولادة: رحمة وأحكام",
  "intro": "الحمل والولادة نعمة عظيمة وتعب عظيم، وقد راعت الشريعة الأم الحامل والمرضع برخص وأحكام، وأمرت بالرفق بها ورعايتها.",
  "secs": [
   ("الحمل نعمة", ["الحمل هبة من الله وسبب لاستمرار الحياة، والأم تحمل تعبًا وتلد ألمًا، وقد وصى الله بالإحسان إليها."], ("لقمان 14", "حملته أمه وهنًا على وهن.")),
   ("رعاية الحامل", ["تحتاج الحامل إلى غذاء متوازن وراحة ومتابعة طبية، وتجتنب ما يضر بها وبالجنين، وتترك ما يشق عليها."]),
   ("الرخص الشرعية", ["رخص للمرضع والحامل في الصيام إذا خافت على نفسها أو ولدها، وتقضي ما أفطرت بعد القدرة، مع مراعاة الفتوى."]),
   ("الولادة", ["الولادة شديدة تحتاج إلى دعاء وصبر ومساعدة، ويستحب الدعاء للمولود وتهنئة الأهل وشكر الله."]),
   ("النفاس", ["بعد الولادة تأخذ الأم حكم النفساء في ترك الصلاة والصوم، وتغتسل عند انقطاع الدم، وتحتاج راحة وعناية."]),
   ("الشكر", ["تشكر الأم ربها على سلامتها وسلامة ولدها، وتعلمه الشكر منذ الصغر، فالنعم لا تدوم إلا بالشكر."]),
  ],
  "qa": [
   ("ما حكم الصيام للحامل والمرضع؟", "رخص لهما الإفطار إذا خافتا على نفسيهما أو ولدهما، وتقضيان بعد القدرة."),
   ("ماذا تحتاج الحامل؟", "غذاء متوازنًا وراحة ومتابعة طبية، واجتناب ما يضر بها وبالجنين."),
   ("ماذا تفعل الأم عند الولادة؟", "تدعو وتصبر وتستعين بالله وبالطبيبة، وتشكر الله على السلامة."),
  ],
  "summary": "الحمل والولادة نعمة وتعب، والشريعة راعت الحامل والمرضع برخص ورعاية، وعلى الأم الدعاء والصبر والشكر."
 },
 "es": {
  "title": "Embarazo y parto: misericordia y normas",
  "intro": "Embarazo y parto son gran don y gran esfuerzo; la ley considera a la embarazada y lactante con facilidades y cuidado, y ordena tratarla con ternura.",
  "secs": [
   ("Don", ["El embarazo es don de Dios y causa de continuidad de la vida; la madre carga con esfuerzo y pare con dolor, y Dios ordenó bondad con ella."], ("Corán 31:14", "Su madre lo llevó con fatiga sobre fatiga.")),
   ("Cuidado", ["Necesita alimentación equilibrada, descanso y seguimiento médico, evita lo dañino y deja lo que le resulta difícil."]),
   ("Facilidades", ["Se permite a embarazada y lactante no ayunar si temen por sí o por su hijo, y recuperan luego según la consulta."]),
   ("Parto", ["Es intenso y requiere súplica, paciencia y ayuda; se recomienda suplicar por el recién nacido, felicitar y agradecer."]),
   ("Puerperio", ["Tras el parto tiene norma de puérpera: deja oración y ayuno, se baña al cesar la sangre y necesita descanso y cuidado."]),
   ("Gratitud", ["Agradece a Dios su salud y la de su hijo, y le enseña gratitud desde pequeño, pues los dones se mantienen con gratitud."]),
  ],
  "qa": [
   ("¿Qué pasa con el ayuno de embarazada y lactante?", "Se les permite no ayunar si temen por sí o por su hijo, y recuperan luego si pueden."),
   ("¿Qué necesita la embarazada?", "Alimentación equilibrada, descanso y seguimiento médico, evitando lo dañino."),
   ("¿Qué hace la madre en el parto?", "Suplica, tiene paciencia, busca ayuda médica y agradece la salud."),
  ],
  "summary": "Embarazo y parto son don y esfuerzo; la ley cuida a embarazada y lactante con facilidades, y la madre suplica, tiene paciencia y agradece."
 },
 "pt": {
  "title": "Gravidez e parto: misericórdia e normas",
  "intro": "Gravidez e parto são grande dom e grande esforço; a lei considera a gestante e lactante com facilidades e cuidado, e ordena tratá-la com ternura.",
  "secs": [
   ("Dom", ["A gravidez é dom de Deus e causa de continuidade da vida; a mãe carrega com esforço e pare com dor, e Deus ordenou bondade com ela."], ("Corão 31:14", "Sua mãe o carregou com fadiga sobre fadiga.")),
   ("Cuidado", ["Precisa de alimentação equilibrada, descanso e acompanhamento médico, evita o danoso e deixa o que lhe é difícil."]),
   ("Facilidades", ["Permite-se à gestante e lactante não jejuar se temem por si ou pelo filho, e recuperam depois conforme a consulta."]),
   ("Parto", ["É intenso e requer súplica, paciência e ajuda; recomenda-se suplicar pelo recém-nascido, felicitar e agradecer."]),
   ("Puerpério", ["Após o parto tem norma de puérpera: deixa oração e jejum, toma banho ao cessar o sangue e precisa de descanso e cuidado."]),
   ("Gratidão", ["Agradece a Deus sua saúde e a do filho, e lhe ensina gratidão desde pequeno, pois os dons se mantêm com gratidão."]),
  ],
  "qa": [
   ("O que acontece com o jejum de gestante e lactante?", "Permite-se não jejuar se temem por si ou pelo filho, e recuperam depois se podem."),
   ("O que precisa a gestante?", "Alimentação equilibrada, descanso e acompanhamento médico, evitando o danoso."),
   ("O que faz a mãe no parto?", "Suplica, tem paciência, busca ajuda médica e agradece a saúde."),
  ],
  "summary": "Gravidez e parto são dom e esforço; a lei cuida de gestante e lactante com facilidades, e a mãe suplica, tem paciência e agradece."
 }
},
{
 "n": 73,
 "ar": {
  "title": "حقوق الطفل في الإسلام",
  "intro": "الطفل في الإسلام له حقوق كاملة قبل الولادة وبعدها: حق الحياة والنسب والتسمية والرعاية والتعليم والعدل، وهي أمانة على الوالدين.",
  "secs": [
   ("حق الحياة", ["حرم الإسلام قتل الأطفال خوفًا من الفقر أو العار، وأمر برعايتهم وحفظ حياتهم، فهم أمانة من الله."], ("الإسراء 31", "ولا تقتلوا أولادكم خشية إملاق نحن نرزقهم وإياكم.")),
   ("حق النسب", ["للطفل حق في نسبه إلى أبيه، ولا يجوز إنكاره أو التلاعب به، والنسب يحفظ الهوية والحقوق."]),
   ("حق التسمية", ["يستحب تسمية المولود بأسماء حسنة، والاسم حق للطفل يبقى معه طوال حياته، ويختار الوالدان أحسنه."]),
   ("حق الرعاية", ["للطفل حق في الغذاء واللباس والسكن والحنان والرعاية الصحية، ولا يجوز إهماله أو تعريضه للخطر."]),
   ("حق التعليم", ["التعليم حق للطفل وواجب على الوالدين، يشمل الدين والدنيا والأخلاق والمهارات، ويبدأ من الصغر."]),
   ("حق العدل", ["يجب العدل بين الأبناء في العطاء والمعاملة، والتفضيل بينهم ظلم يورث العداوة والحسد."]),
  ],
  "qa": [
   ("هل يجوز قتل الأطفال خوف الفقر؟", "لا، حرم الإسلام ذلك، قال تعالى: ولا تقتلوا أولادكم خشية إملاق."),
   ("ما حق الطفل في النسب؟", "أن ينسب إلى أبيه، ولا يجوز إنكاره أو التلاعب به."),
   ("ما حق الطفل في التعليم؟", "التعليم حق وواجب على الوالدين، ويشمل الدين والدنيا والأخلاق."),
  ],
  "summary": "للطفل حقوق: الحياة والنسب والتسمية والرعاية والتعليم والعدل، وهي أمانة على الوالدين، والتفضيل بين الأبناء ظلم."
 },
 "es": {
  "title": "Derechos del niño en el Islam",
  "intro": "El niño tiene derechos completos antes y después de nacer: vida, filiación, nombre, cuidado, educación y justicia; son depósito de los padres.",
  "secs": [
   ("Vida", ["El Islam prohibió matar niños por miedo a pobreza o vergüenza, y ordenó cuidarlos; son depósito de Dios."], ("Corán 17:31", "No matéis a vuestros hijos por miedo a la pobreza; nosotros los proveemos.")),
   ("Filiación", ["Tiene derecho a su filiación paterna; no se niega ni se manipula, pues guarda identidad y derechos."]),
   ("Nombre", ["Se recomienda poner buen nombre; es derecho que permanece toda la vida, y los padres eligen el mejor."]),
   ("Cuidado", ["Derecho a alimento, ropa, vivienda, cariño y salud; no se le descuida ni expone al peligro."]),
   ("Educación", ["Es derecho y deber de los padres: religión, mundo, ética y habilidades, desde pequeño."]),
   ("Justicia", ["Justicia entre hijos en regalos y trato; preferir a uno es injusticia que siembra enemistad y envidia."]),
  ],
  "qa": [
   ("¿Se puede matar niños por miedo a la pobreza?", "No, el Islam lo prohibió: no matéis a vuestros hijos por miedo a la pobreza."),
   ("¿Qué derecho tiene en la filiación?", "Ser atribuido a su padre, sin negación ni manipulación."),
   ("¿Qué derecho tiene a la educación?", "Es derecho y deber de los padres, incluye religión, mundo y ética."),
  ],
  "summary": "El niño tiene derechos de vida, filiación, nombre, cuidado, educación y justicia; son depósito de los padres, y preferir es injusticia."
 },
 "pt": {
  "title": "Direitos da criança no Islã",
  "intro": "A criança tem direitos completos antes e depois de nascer: vida, filiação, nome, cuidado, educação e justiça; são depósito dos pais.",
  "secs": [
   ("Vida", ["O Islã proibiu matar crianças por medo de pobreza ou vergonha, e ordenou cuidá-las; são depósito de Deus."], ("Corão 17:31", "Não mateis vossos filhos por medo da pobreza; nós os provemos.")),
   ("Filiação", ["Tem direito à filiação paterna; não se nega nem se manipula, pois guarda identidade e direitos."]),
   ("Nome", ["Recomenda-se bom nome; é direito que permanece toda a vida, e os pais escolhem o melhor."]),
   ("Cuidado", ["Direito a alimento, roupa, moradia, carinho e saúde; não se descuida nem expõe ao perigo."]),
   ("Educação", ["É direito e dever dos pais: religião, mundo, ética e habilidades, desde pequeno."]),
   ("Justiça", ["Justiça entre filhos em presentes e trato; preferir um é injustiça que semeia inimizade e inveja."]),
  ],
  "qa": [
   ("Pode-se matar crianças por medo da pobreza?", "Não, o Islã o proibiu: não mateis vossos filhos por medo da pobreza."),
   ("Que direito tem na filiação?", "Ser atribuído ao pai, sem negação nem manipulação."),
   ("Que direito tem à educação?", "É direito e dever dos pais, inclui religião, mundo e ética."),
  ],
  "summary": "A criança tem direitos de vida, filiação, nome, cuidado, educação e justiça; são depósito dos pais, e preferir é injustiça."
 }
},
{
 "n": 74,
 "ar": {
  "title": "المرأة والعلاج والكشف الطبي",
  "intro": "التداوي من الأسباب التي أمر بها الإسلام، والمرأة تحتاج إلى الكشف والعلاج مع حفظ حدودها الشرعية: اختيار الطبيبة، والحاجة، وعدم الخلوة.",
  "secs": [
   ("وجوب التداوي", ["الأمراض قدر من الله، والتداوي سبب مشروع، وقد أمر النبي ﷺ بالتداوي، فليس في الإسلام رهبانية تمنع العلاج."], ("أبو داود", "تداووا فإن الله لم يضع داء إلا وضع له دواء.")),
   ("الكشف عند الحاجة", ["يجوز الكشف على المرأة عند الحاجة الطبية، بقدر ما تحتاج، مع الستر وعدم التوسع بغير ضرورة."]),
   ("اختيار الطبيبة", ["الأصل أن تكشف المرأة على طبيبة مسلمة ثقة، فإن لم توجد فطبيبة غير مسلمة، ثم الطبيب عند الضرورة."]),
   ("الخلوة", ["لا تجوز الخلوة بالطبيب الأجنبي في مكان مغلق، بل يكون معها محرم أو امرأة، مع حفظ الحجاب والستر."]),
   ("الصبر والرضا", ["المريضة تصبر وتحتسب، وتأخذ بالأسباب وتدعو الله بالشفاء، ولا تجزع، فالصبر على المرض مأجور."]),
   ("الأثر", ["حفظ الصحة عبادة، والعلاج مع الحدود يحفظ الدين والبدن، ويجعل المرأة قادرة على أداء واجباتها."]),
  ],
  "qa": [
   ("هل التداوي مشروع؟", "نعم، أمر به النبي ﷺ، وهو من الأسباب، ولا يمنع الإسلام العلاج."),
   ("على من تكشف المرأة؟", "على طبيبة مسلمة ثقة، فإن لم توجد فطبيبة غير مسلمة، ثم الطبيب عند الضرورة."),
   ("ما حكم الخلوة بالطبيب؟", "لا تجوز في مكان مغلق، بل مع محرم أو امرأة، مع الستر والحجاب."),
  ],
  "summary": "التداوي سبب مشروع، والكشف عند الحاجة بحدود، ويُختار الطبيبة، وتجتنب الخلوة، مع الصبر والدعاء."
 },
 "es": {
  "title": "La mujer, el tratamiento y el examen médico",
  "intro": "Tratarse es medio ordenado por el Islam; la mujer necesita examen y tratamiento guardando límites: elegir médica, necesidad y evitar soledad.",
  "secs": [
   ("Tratamiento", ["Las enfermedades son decreto de Dios y tratarse es medio lícito; el Profeta ordenó tratarse, y no hay monacato que prohíba la cura."], ("Abu Dawud", "Trataos, pues Dios no puso enfermedad sin poner remedio.")),
   ("Examen por necesidad", ["Se permite el examen cuando hay necesidad médica, solo lo necesario, con cobertura y sin excederse."]),
   ("Elegir médica", ["Lo original es que la examine una médica musulmana de confianza; si no, una médica no musulmana; luego el médico por necesidad."]),
   ("Soledad", ["No es lícita la soledad con médico extraño en lugar cerrado; debe haber un pariente o una mujer, con hiyab y cobertura."]),
   ("Paciencia", ["La enferma tiene paciencia, busca recompensa, toma medios, suplica la curación y no se desespera."]),
   ("Efecto", ["Cuidar la salud es adoración; tratarse con límites protege religión y cuerpo y la capacita para sus deberes."]),
  ],
  "qa": [
   ("¿Es lícito tratarse?", "Sí, el Profeta lo ordenó; es medio, y el Islam no impide la cura."),
   ("¿Ante quién se examina?", "Ante médica musulmana de confianza; si no, no musulmana; luego médico por necesidad."),
   ("¿Cuál es el juicio de la soledad con el médico?", "No lícita en lugar cerrado; con pariente o mujer, con cobertura e hiyab."),
  ],
  "summary": "Tratarse es medio lícito; el examen es por necesidad y con límites, se elige médica, se evita la soledad y se tiene paciencia y súplica."
 },
 "pt": {
  "title": "A mulher, o tratamento e o exame médico",
  "intro": "Tratar-se é meio ordenado pelo Islã; a mulher precisa de exame e tratamento guardando limites: escolher médica, necessidade e evitar solidão.",
  "secs": [
   ("Tratamento", ["As doenças são decreto de Deus e tratar-se é meio lícito; o Profeta ordenou tratar-se, e não há monaquismo que proíba a cura."], ("Abu Dawud", "Tratai-vos, pois Deus não pôs doença sem pôr remédio.")),
   ("Exame por necessidade", ["Permite-se o exame quando há necessidade médica, só o necessário, com cobertura e sem exceder-se."]),
   ("Escolher médica", ["O original é que a examine uma médica muçulmana de confiança; se não, uma médica não muçulmana; depois o médico por necessidade."]),
   ("Solidão", ["Não é lícita a solidão com médico estranho em lugar fechado; deve haver parente ou mulher, com hijab e cobertura."]),
   ("Paciência", ["A doente tem paciência, busca recompensa, toma meios, suplica a cura e não desespera."]),
   ("Efeito", ["Cuidar da saúde é adoração; tratar-se com limites protege religião e corpo e a capacita para seus deveres."]),
  ],
  "qa": [
   ("É lícito tratar-se?", "Sim, o Profeta o ordenou; é meio, e o Islã não impede a cura."),
   ("Diante de quem se examina?", "Diante de médica muçulmana de confiança; se não, não muçulmana; depois médico por necessidade."),
   ("Qual o juízo da solidão com o médico?", "Não lícita em lugar fechado; com parente ou mulher, com cobertura e hijab."),
  ],
  "summary": "Tratar-se é meio lícito; o exame é por necessidade e com limites, escolhe-se médica, evita-se solidão e tem-se paciência e súplica."
 }
},
{
 "n": 75,
 "ar": {
  "title": "اللباس والزينة: أحكام وآداب",
  "intro": "الأصل في اللباس الإباحة، والإسلام يريد الستر والجمال بلا إسراف ولا تشبه، والمرأة المسلمة تختار لباسها وزينتها وفق الشرع والذوق.",
  "secs": [
   ("الأصل الإباحة", ["الأصل في اللباس والزينة الإباحة، إلا ما حرمه الشرع من الحرير للرجال أو التشبه أو السفور، فالأصل الحل."]),
   ("الحجاب", ["الحجاب ستر البدن والزينة عن غير المحارم، وله شروط: ساتر، واسع، غير شفاف، لا يشبه لباس الرجال ولا زينة الجاهلية."]),
   ("الزينة للزوج", ["تتجمل المرأة لزوجها وتتزين له، فذلك من حسن العشرة، ويثاب عليه إذا احتسبت، ويكون في البيت."]),
   ("عدم التشبه", ["حرم الإسلام تشبه الرجال بالنساء والنساء بالرجال في اللباس والزينة، حفاظًا على الفطرة والهوية."]),
   ("الإسراف", ["الإسراف في اللباس والزينة مذموم، والاعتدال مطلوب، فالجمال لا يعني التبذير ولا التفاخر."]),
   ("الوسطية", ["المرأة المسلمة تجمع بين الستر والجمال، وبين الأناقة والاعتدال، وتترك الغلو والتبرج، فدينها وسط."]),
  ],
  "qa": [
   ("ما الأصل في اللباس والزينة؟", "الإباحة، إلا ما حرمه الشرع كالسفور أو التشبه أو الحرير للرجال."),
   ("ما شروط الحجاب؟", "ساتر للبدن، واسع، غير شفاف، لا يشبه لباس الرجال ولا زينة الجاهلية."),
   ("هل تجمل المرأة لزوجها؟", "نعم، تتزين له في بيتها، وهو من حسن العشرة ويؤجر عليه."),
  ],
  "summary": "الأصل في اللباس الإباحة، والحجاب له شروط، والزينة للزوج مشروعة، ويحرم التشبه والإسراف، والوسطية مطلوبة."
 },
 "es": {
  "title": "Vestido y adorno: normas y modales",
  "intro": "El origen del vestido es permisibilidad; el Islam quiere cobertura y belleza sin derroche ni imitación; la mujer elige según ley y buen gusto.",
  "secs": [
   ("Permisibilidad", ["El origen en vestido y adorno es lícito, salvo lo prohibido como desnudez, imitación o seda para hombres."]),
   ("Hiyab", ["Cubre cuerpo y adorno ante no parientes; condiciones: cubre, holgado, no transparente, no imita ropa masculina ni adorno preislámico."]),
   ("Para el esposo", ["Se adorna para su esposo, parte del buen trato, con recompensa si lo busca, y en casa."]),
   ("No imitar", ["Se prohíbe que hombres imiten a mujeres y viceversa en vestido y adorno, por la naturaleza e identidad."]),
   ("Derroche", ["El exceso en vestido y adorno es reprochable; se pide equilibrio, y belleza no es despilfarro ni vanidad."]),
   ("Vía media", ["Combina cobertura y belleza, elegancia y moderación, dejando exceso y exhibición; su religión es media."]),
  ],
  "qa": [
   ("¿Cuál es el origen del vestido?", "Permisibilidad, salvo lo prohibido como desnudez, imitación o seda para hombres."),
   ("¿Qué condiciones tiene el hiyab?", "Cubrir, holgado, no transparente, no imitar ropa masculina ni adorno preislámico."),
   ("¿Se adorna para el esposo?", "Sí, en su casa, como buen trato y con recompensa."),
  ],
  "summary": "El vestido es lícito en origen, el hiyab tiene condiciones, adornarse para el esposo es lícito, se prohíbe imitar y derrochar, y se busca equilibrio."
 },
 "pt": {
  "title": "Vestido e adorno: normas e modos",
  "intro": "A origem do vestido é permissibilidade; o Islã quer cobertura e beleza sem desperdício nem imitação; a mulher escolhe segundo lei e bom gosto.",
  "secs": [
   ("Permissibilidade", ["A origem no vestido e adorno é lícita, salvo o proibido como nudez, imitação ou seda para homens."]),
   ("Hijab", ["Cobre corpo e adorno diante de não parentes; condições: cobre, folgado, não transparente, não imita roupa masculina nem adorno pré-islâmico."]),
   ("Para o esposo", ["Adorna-se para seu esposo, parte do bom trato, com recompensa se o busca, e em casa."]),
   ("Não imitar", ["Proíbe-se que homens imitem mulheres e vice-versa no vestido e adorno, pela natureza e identidade."]),
   ("Desperdício", ["O excesso no vestido e adorno é reprovável; pede-se equilíbrio, e beleza não é esbanjamento nem vaidade."]),
   ("Via média", ["Combina cobertura e beleza, elegância e moderação, deixando excesso e exibição; sua religião é média."]),
  ],
  "qa": [
   ("Qual é a origem do vestido?", "Permissibilidade, salvo o proibido como nudez, imitação ou seda para homens."),
   ("Que condições tem o hijab?", "Cobrir, folgado, não transparente, não imitar roupa masculina nem adorno pré-islâmico."),
   ("Adorna-se para o esposo?", "Sim, em sua casa, como bom trato e com recompensa."),
  ],
  "summary": "O vestido é lícito em origem, o hijab tem condições, adornar-se para o esposo é lícito, proíbe-se imitar e desperdiçar, e busca-se equilíbrio."
 }
},
{
 "n": 76,
 "ar": {
  "title": "المرأة والسفر: أحكام وآداب",
  "intro": "السفر انكشاف وتغير، والإسلام نظم سفر المرأة بالمحرم والآداب، حفظًا لها ودينها، مع جواز السفر للحاجة كالحج والعلم والعلاج.",
  "secs": [
   ("المحرم", ["تشترط الشريعة للمرأة محرمًا في السفر الطويل، وهو الزوج أو من تحرم عليه، لما فيه من الحفظ والرعاية."], ("البخاري", "لا تسافر المرأة إلا مع ذي محرم.")),
   ("آداب السفر", ["تستحب الدعاء عند السفر، واختيار الرفقة الصالحة، وحفظ الوقت، وعدم السفر بغير إذن الزوج إن كان لها زوج."]),
   ("الصلاة في السفر", ["تقصر المرأة الصلاة وتجمع كما يقصر الرجل، وتعرف أحكام التيمم إن عدم الماء، وتحفظ الحجاب في الطريق."]),
   ("الأمان", ["تختار المرأة وسيلة آمنة ورفقة موثوقة، وتخبر أهلها بمكانها ووقتها، وتلتزم بالحذر في الأماكن الغريبة."]),
   ("حفظ الدين", ["في السفر تجتنب مواطن الفتنة والاختلاط، وتحافظ على صلاتها وحجابها وذكرها، ولا تتساهل بحجة الغربة."]),
   ("التخطيط", ["تخطط المرأة للسفر مسبقًا: التذاكر، السكن، الحلال من الطعام، والأحكام الشرعية، فالتخطيط يحفظ الوقت والدين."]),
  ],
  "qa": [
   ("هل تشترط المحرم في سفر المرأة؟", "نعم، في السفر الطويل، وهو الزوج أو من تحرم عليه."),
   ("كيف تصلي المرأة في السفر؟", "تقصر وتجمع كما يقصر الرجل، وتحفظ حجابها وأحكام الطهارة."),
   ("ما آداب السفر؟", "الدعاء، والرفقة الصالحة، وإذن الزوج، وإخبار الأهل، وحفظ الدين."),
  ],
  "summary": "سفر المرأة منظم بالمحرم والآداب، ويجوز للحاجة، مع القصر والجمع وحفظ الدين والأمان والتخطيط."
 },
 "es": {
  "title": "La mujer y el viaje: normas y modales",
  "intro": "El viaje expone y cambia; el Islam organiza el viaje de la mujer con pariente cercano y normas que protegen su persona y religión, permitiendo viajar por necesidad.",
  "secs": [
   ("Pariente cercano", ["Se exige a la mujer un pariente cercano en el viaje largo: esposo o quien le está prohibido, por protección y cuidado."], ("Bujari", "No viaje la mujer sino con un pariente cercano.")),
   ("Normas", ["Se recomienda suplicar al viajar, elegir buena compañía, cuidar el tiempo y no viajar sin permiso del esposo si lo tiene."]),
   ("Oración", ["Acorta y une como el hombre, conoce el tayammum si falta agua y guarda el hiyab en el camino."]),
   ("Seguridad", ["Elige medio seguro y compañía confiable, informa a su familia lugar y hora, y es prudente en lugares extraños."]),
   ("Religión", ["Evita focos de tentación y mezcla, mantiene oración, hiyab y recuerdo, y no se relaja por la ausencia."]),
   ("Planificación", ["Planifica el viaje: billetes, alojamiento, comida lícita y normas; planificar protege tiempo y religión."]),
  ],
  "qa": [
   ("¿Se exige pariente cercano en el viaje?", "Sí, en el viaje largo: esposo o quien le está prohibido."),
   ("¿Cómo reza en el viaje?", "Acorta y une como el hombre, y guarda hiyab y normas de pureza."),
   ("¿Qué normas tiene el viaje?", "Súplica, buena compañía, permiso del esposo, informar a la familia y cuidar la religión."),
  ],
  "summary": "El viaje de la mujer se organiza con pariente cercano y normas, se permite por necesidad, con oración acortada, religión, seguridad y planificación."
 },
 "pt": {
  "title": "A mulher e a viagem: normas e modos",
  "intro": "A viagem expõe e muda; o Islã organiza a viagem da mulher com parente próximo e normas que protegem sua pessoa e religião, permitindo viajar por necessidade.",
  "secs": [
   ("Parente próximo", ["Exige-se da mulher um parente próximo na viagem longa: esposo ou quem lhe é proibido, por proteção e cuidado."], ("Bujari", "Não viaje a mulher senão com um parente próximo.")),
   ("Normas", ["Recomenda-se suplicar ao viajar, escolher boa companhia, cuidar do tempo e não viajar sem permissão do esposo se o tem."]),
   ("Oração", ["Encurta e junta como o homem, conhece o tayammum se falta água e guarda o hijab no caminho."]),
   ("Segurança", ["Escolhe meio seguro e companhia confiável, informa à família lugar e hora, e é prudente em lugares estranhos."]),
   ("Religião", ["Evita focos de tentação e mistura, mantém oração, hijab e lembrança, e não se relaxa pela ausência."]),
   ("Planejamento", ["Planeja a viagem: passagens, hospedagem, comida lícita e normas; planejar protege tempo e religião."]),
  ],
  "qa": [
   ("Exige-se parente próximo na viagem?", "Sim, na viagem longa: esposo ou quem lhe é proibido."),
   ("Como reza na viagem?", "Encurta e junta como o homem, e guarda hijab e normas de pureza."),
   ("Que normas tem a viagem?", "Súplica, boa companhia, permissão do esposo, informar a família e cuidar da religião."),
  ],
  "summary": "A viagem da mulher se organiza com parente próximo e normas, permite-se por necessidade, com oração encurtada, religião, segurança e planejamento."
 }
},
{
 "n": 77,
 "ar": {
  "title": "المرأة في الغربة والهجرة",
  "intro": "الغربة اختبار للنفس، والمرأة المسلمة تصبر وتحفظ دينها، وتبني مجتمعًا صالحًا، وتتواصل مع أهلها، وتحتسب الأجر عند الله.",
  "secs": [
   ("معنى الهجرة", ["الهجرة ترك مكان إلى آخر طلبًا لدين أو رزق أو أمن، وقد تكون واجبة إذا عجز المسلم عن إظهار دينه."]),
   ("حفظ الدين", ["في الغربة تحرص المرأة على الصلاة والحجاب والأخلاق، وتبحث عن المسجد والصحبة الصالحة، ولا تذوب في مجتمع يخالف دينها."]),
   ("الصبر على الغربة", ["الغربة تحمل وحشة واختلاف لغة وعادات، والصبر عليها يحتاج دعاءً وذكرًا وتواصلًا مع المسلمين."]),
   ("بناء المجتمع", ["تشارك المرأة في بناء المجتمع الجديد بعملها وتطوعها وتربية أبنائها، وتقدم صورة حسنة عن الإسلام."]),
   ("التواصل مع الأهل", ["تحافظ على صلة أرحامها بالاتصال والزيارة، وتعوّد أبناءها على حب الوطن والأهل، مع عدم القطع."]),
   ("الأجر", ["من هاجر لله يجد في الغربة أجرًا ورفعة، والله يعوض الصابرين خيرًا، ويجعل لهم مخرجًا."]),
  ],
  "qa": [
   ("ما معنى الهجرة؟", "الانتقال من مكان إلى آخر طلبًا لدين أو رزق أو أمن، وقد تجب عند العجز عن إظهار الدين."),
   ("كيف تحفظ المرأة دينها في الغربة؟", "بالصلاة والحجاب والأخلاق، والبحث عن المسجد والصحبة الصالحة."),
   ("كيف تتواصل مع أهلها؟", "بصلة الأرحام بالاتصال والزيارة، وتعويد الأبناء على حب الوطن والأهل."),
  ],
  "summary": "الغربة اختبار، والمرأة تحفظ دينها وتصبر وتبني المجتمع وتصل أهلها وتحتسب الأجر، والله يعوض الصابرين."
 },
 "es": {
  "title": "La mujer en la expatriación y la emigración",
  "intro": "La expatriación prueba el alma; la mujer musulmana tiene paciencia, guarda su religión, construye sociedad, mantiene lazos con su familia y busca recompensa.",
  "secs": [
   ("Emigración", ["Es dejar un lugar por otro buscando religión, sustento o seguridad; puede ser deber si no puede mostrar su religión."]),
   ("Guardar la religión", ["En el extranjero cuida oración, hiyab y ética, busca mezquita y buena compañía, y no se disuelve en sociedad contraria."]),
   ("Paciencia", ["La expatriación trae soledad y diferencia de lengua y costumbres; se sobrelleva con súplica, recuerdo y contacto con musulmanes."]),
   ("Construir sociedad", ["Participa con trabajo, voluntariado y educación de sus hijos, y ofrece buena imagen del Islam."]),
   ("Lazos familiares", ["Mantiene los lazos con llamadas y visitas, y enseña a sus hijos amor por su patria y familia, sin cortar."]),
   ("Recompensa", ["Quien emigra por Dios halla recompensa y elevación; Dios compensa a los pacientes y les da salida."]),
  ],
  "qa": [
   ("¿Qué es la emigración?", "Dejar un lugar por otro buscando religión, sustento o seguridad; puede ser deber si no puede mostrar su religión."),
   ("¿Cómo guarda su religión?", "Con oración, hiyab y ética, buscando mezquita y buena compañía."),
   ("¿Cómo mantiene los lazos?", "Con llamadas y visitas, y enseñando a sus hijos amor por patria y familia."),
  ],
  "summary": "La expatriación es prueba; la mujer guarda su religión, tiene paciencia, construye sociedad, mantiene lazos y busca recompensa."
 },
 "pt": {
  "title": "A mulher na expatriação e na emigração",
  "intro": "A expatriação prova a alma; a mulher muçulmana tem paciência, guarda sua religião, constrói sociedade, mantém laços com a família e busca recompensa.",
  "secs": [
   ("Emigração", ["É deixar um lugar por outro buscando religião, sustento ou segurança; pode ser dever se não pode mostrar sua religião."]),
   ("Guardar a religião", ["No estrangeiro cuida oração, hijab e ética, busca mesquita e boa companhia, e não se dissolve em sociedade contrária."]),
   ("Paciência", ["A expatriação traz solidão e diferença de língua e costumes; supera-se com súplica, lembrança e contato com muçulmanos."]),
   ("Construir sociedade", ["Participa com trabalho, voluntariado e educação dos filhos, e oferece boa imagem do Islã."]),
   ("Laços familiares", ["Mantém os laços com ligações e visitas, e ensina aos filhos amor pela pátria e família, sem cortar."]),
   ("Recompensa", ["Quem emigra por Deus acha recompensa e elevação; Deus compensa os pacientes e lhes dá saída."]),
  ],
  "qa": [
   ("O que é a emigração?", "Deixar um lugar por outro buscando religião, sustento ou segurança; pode ser dever se não pode mostrar sua religião."),
   ("Como guarda sua religião?", "Com oração, hijab e ética, buscando mesquita e boa companhia."),
   ("Como mantém os laços?", "Com ligações e visitas, e ensinando aos filhos amor pela pátria e família."),
  ],
  "summary": "A expatriação é prova; a mulher guarda sua religião, tem paciência, constrói sociedade, mantém laços e busca recompensa."
 }
},
{
 "n": 78,
 "ar": {
  "title": "حقوق العاملين في البيت",
  "intro": "الخدم والعاملون في البيت أمانة في عنق أهل البيت، والإسلام يأمر بإحسانهم وإعطائهم حقوقهم وعدم تكليفهم ما لا يطيقون.",
  "secs": [
   ("الإحسان إليهم", ["أمر النبي ﷺ بالإحسان إلى الخدم، فهم بشر لهم كرامة، ولا يجوز احتقارهم أو إهانتهم أو ضربهم."], ("البخاري", "إخوانكم خولكم جعلهم الله تحت أيديكم فمن كان أخوه تحت يده فليطعمه مما يأكل وليلبسه مما يلبس.")),
   ("النفقة", ["على أهل البيت نفقة العامل: طعامه ولباسه وسكنه، ولا يجوز تأخير أجره أو بخسه."]),
   ("عدم التكليف بما لا يطيق", ["لا يجوز تكليف العامل ما لا يطيقه من العمل، ولا إرهاقه، والرفق به من حسن المعاملة."]),
   ("الكرامة", ["للعامل كرامة إنسانية، فلا يهان ولا يشتم ولا يضرب، والمسلمة تحسن معاملته وتدعو له."]),
   ("الأجر", ["يجب إعطاء الأجر في وقته، والزيادة في الأجر من الإحسان، والاتفاق على الأجر قبل العمل لئلا يقع النزاع."]),
   ("الأثر", ["حسن معاملة العاملين يجلب البركة والمحبة، ويعكس أخلاق الإسلام، ويجعل البيت مطمئنًا مستقيمًا."]),
  ],
  "qa": [
   ("ما حق العامل في البيت؟", "النفقة والأجر في وقته وعدم التكليف بما لا يطيق، مع الإحسان والكرامة."),
   ("هل يجوز ضرب العامل أو إهانته؟", "لا، فهم بشر لهم كرامة، وأمر النبي ﷺ بالإحسان إليهم."),
   ("متى يُعطى الأجر؟", "في وقته المتفق عليه، ويستحب الزيادة من الإحسان."),
  ],
  "summary": "العاملون أمانة، ولهم النفقة والأجر والكرامة، ويحرم تكليفهم ما لا يطيقون أو إهانتهم، وحسن معاملتهم بركة."
 },
 "es": {
  "title": "Derechos de los trabajadores del hogar",
  "intro": "Los sirvientes y trabajadores del hogar son depósito; el Islam ordena tratarlos bien, darles sus derechos y no cargarlos con lo que no pueden.",
  "secs": [
   ("Bondad", ["El Profeta ordenó bondad con los sirvientes; son humanos con dignidad, y no se les desprecia, insulta ni golpea."], ("Bujari", "Vuestros hermanos son vuestros servidores; Dios los puso bajo vuestra mano; que les dé de comer y vestir como a vosotros.")),
   ("Sustento", ["El hogar debe sustento al trabajador: comida, ropa y vivienda, y no se retrasa ni disminuye su salario."]),
   ("No sobrecargar", ["No se le carga lo que no puede ni se le agota; la ternura es buen trato."]),
   ("Dignidad", ["Tiene dignidad humana: no se le insulta, grita ni golpea; la musulmana lo trata bien y suplica por él."]),
   ("Salario", ["Se paga a su tiempo, aumentar es bondad, y se acuerda antes para evitar disputas."]),
   ("Efecto", ["Buen trato atrae bendición y amor, refleja la ética del Islam y hace el hogar seguro y recto."]),
  ],
  "qa": [
   ("¿Qué derechos tiene el trabajador?", "Sustento, salario a tiempo, no cargarlo en exceso, bondad y dignidad."),
   ("¿Se puede golpear o insultar?", "No, son humanos con dignidad, y el Profeta ordenó bondad."),
   ("¿Cuándo se paga?", "A su tiempo acordado, y aumentar es bondad."),
  ],
  "summary": "Los trabajadores son depósito, con sustento, salario y dignidad; se prohíbe sobrecargarlos o insultarlos, y el buen trato es bendición."
 },
 "pt": {
  "title": "Direitos dos trabalhadores do lar",
  "intro": "Os servos e trabalhadores do lar são depósito; o Islã ordena tratá-los bem, dar seus direitos e não carregá-los além do que podem.",
  "secs": [
   ("Bondade", ["O Profeta ordenou bondade com os servos; são humanos com dignidade, e não se lhes despreza, insulta nem bate."], ("Bujari", "Vossos irmãos são vossos servos; Deus os pôs sob vossa mão; que lhes dê de comer e vestir como a vós.")),
   ("Sustento", ["O lar deve sustento ao trabalhador: comida, roupa e moradia, e não se atrasa nem diminui seu salário."]),
   ("Não sobrecarregar", ["Não se lhe carrega o que não pode nem se esgota; a ternura é bom trato."]),
   ("Dignidade", ["Tem dignidade humana: não se lhe insulta, grita nem bate; a muçulmana o trata bem e suplica por ele."]),
   ("Salário", ["Paga-se em seu tempo, aumentar é bondade, e acorda-se antes para evitar disputas."]),
   ("Efeito", ["Bom trato atrai bênção e amor, reflete a ética do Islã e torna o lar seguro e reto."]),
  ],
  "qa": [
   ("Que direitos tem o trabalhador?", "Sustento, salário em dia, não carregá-lo em excesso, bondade e dignidade."),
   ("Pode-se bater ou insultar?", "Não, são humanos com dignidade, e o Profeta ordenou bondade."),
   ("Quando se paga?", "Em seu tempo acordado, e aumentar é bondade."),
  ],
  "summary": "Os trabalhadores são depósito, com sustento, salário e dignidade; proíbe-se sobrecarregá-los ou insultá-los, e o bom trato é bênção."
 }
},
{
 "n": 79,
 "ar": {
  "title": "الرفق بالحيوان والبيئة",
  "intro": "الرفق بالحيوان وحفظ البيئة من تعاليم الإسلام، والمرأة المسلمة ترحم الحيوان وتنظف محيطها وتعتدل في الاستهلاك، فالإحسان يشمل كل الخلق.",
  "secs": [
   ("الرفق بالحيوان", ["أمر الإسلام بالرفق بالحيوان والإحسان إليه، ووعد بالثواب على سقاية الحيوان وإطعامه، وحذر من تعذيبه."], ("البخاري", "في كل كبد رطبة أجر.")),
   ("إطعام الحيوان", ["من الإحسان سقي الحيوان وإطعامه عند الحاجة، وعدم تحميله ما لا يطيق، وعدم حبسه بلا طعام أو شراب."]),
   ("النظافة", ["النظافة من الإسلام، فتحافظ المرأة على نظافة بيتها ومحيطها، وترمي الأذى في مكانه، ولا تؤذي الجيران."]),
   ("عدم الإسراف", ["الإسراف في الماء والطعام يضر بالبيئة، والإسلام يأمر بالاعتدال وعدم التبذير، والماء نعمة يجب حفظها."], ("الأعراف 31", "ولا تسرفوا إنه لا يحب المسرفين.")),
   ("الزراعة", ["غرس الشجر ورعايته من الصدقات الجارية، وفيه نفع للناس والحيوان، والمرأة تشارك في تعليم أبنائها ذلك."]),
   ("الأثر", ["الرحمة بالحيوان والبيئة تربي القلب على الإحسان، وتصلح المجتمع، وتحفظ النعم للأجيال."]),
  ],
  "qa": [
   ("هل الرفق بالحيوان من الإسلام؟", "نعم، أمر به الإسلام ووعد بالثواب على سقايته وإطعامه."),
   ("كيف تحفظ المرأة البيئة؟", "بالنظافة ورمي الأذى في مكانه وعدم الإسراف في الماء والطعام."),
   ("ما أثر غرس الشجر؟", "هو صدقة جارية ينفع الناس والحيوان، ويربي الإحسان."),
  ],
  "summary": "الرفق بالحيوان وحفظ البيئة من الإسلام، ويكون بالسقي والإطعام والنظافة وعدم الإسراف والزراعة، ويثمر الرحمة والإحسان."
 },
 "es": {
  "title": "La ternura con los animales y el medio ambiente",
  "intro": "La ternura con animales y el cuidado del ambiente son enseñanzas del Islam; la mujer se compadece, limpia su entorno y modera el consumo, pues la bondad abarca la creación.",
  "secs": [
   ("Animales", ["El Islam ordena ternura y bondad con los animales, promete recompensa por darles agua y comida y advierte de torturarlos."], ("Bujari", "En cada hígado húmedo hay recompensa.")),
   ("Alimentarlos", ["Es bondad darles agua y comida cuando necesitan, no cargarlos en exceso ni encerrarlos sin comer ni beber."]),
   ("Limpieza", ["La limpieza es del Islam: cuida casa y entorno, tira la basura en su lugar y no molesta a los vecinos."]),
   ("No derrochar", ["El derroche de agua y comida daña el ambiente; el Islam ordena moderación, y el agua es don que se guarda."], ("Corán 7:31", "No os excedáis; Él no ama a los que se exceden.")),
   ("Plantar", ["Plantar y cuidar árboles es caridad continua, beneficia a gente y animales, y la mujer enseña esto a sus hijos."]),
   ("Efecto", ["Misericordia con animales y ambiente educa el corazón en bondad, reforma la sociedad y guarda los dones para generaciones."]),
  ],
  "qa": [
   ("¿Es del Islam la ternura con animales?", "Sí, la ordenó y prometió recompensa por darles agua y comida."),
   ("¿Cómo cuida el ambiente?", "Con limpieza, basura en su lugar y moderación en agua y comida."),
   ("¿Qué efecto tiene plantar?", "Es caridad continua que beneficia a gente y animales y educa la bondad."),
  ],
  "summary": "Ternura con animales y cuidado del ambiente son del Islam: agua, comida, limpieza, moderación y plantar, y dan misericordia y bondad."
 },
 "pt": {
  "title": "A ternura com os animais e o meio ambiente",
  "intro": "A ternura com animais e o cuidado do ambiente são ensinamentos do Islã; a mulher se compadece, limpa seu entorno e modera o consumo, pois a bondade abrange a criação.",
  "secs": [
   ("Animais", ["O Islã ordena ternura e bondade com os animais, promete recompensa por dar água e comida e adverte contra torturá-los."], ("Bujari", "Em cada fígado úmido há recompensa.")),
   ("Alimentá-los", ["É bondade dar água e comida quando precisam, não carregá-los em excesso nem encerrá-los sem comer nem beber."]),
   ("Limpeza", ["A limpeza é do Islã: cuida da casa e do entorno, joga o lixo em seu lugar e não incomoda os vizinhos."]),
   ("Não desperdiçar", ["O desperdício de água e comida prejudica o ambiente; o Islã ordena moderação, e a água é dom que se guarda."], ("Corão 7:31", "Não vos excedais; Ele não ama os que se excedem.")),
   ("Plantar", ["Plantar e cuidar de árvores é caridade contínua, beneficia pessoas e animais, e a mulher ensina isso aos filhos."]),
   ("Efeito", ["Misericórdia com animais e ambiente educa o coração na bondade, reforma a sociedade e guarda os dons para gerações."]),
  ],
  "qa": [
   ("A ternura com animais é do Islã?", "Sim, a ordenou e prometeu recompensa por dar água e comida."),
   ("Como cuida do ambiente?", "Com limpeza, lixo em seu lugar e moderação em água e comida."),
   ("Que efeito tem plantar?", "É caridade contínua que beneficia pessoas e animais e educa a bondade."),
  ],
  "summary": "Ternura com animais e cuidado do ambiente são do Islã: água, comida, limpeza, moderação e plantar, e dão misericórdia e bondade."
 }
},
{
 "n": 80,
 "ar": {
  "title": "مراجعة المحطة السادسة",
  "intro": "بعد ثمانين درسًا نراجع أحكام الأمومة والصحة واللباس والسفر والغربة والعاملين والبيئة، ونجمعها في نظرة متوازنة لحياة المرأة المسلمة.",
  "secs": [
   ("الأمومة", ["النفاس والرضاعة والحمل والولادة أحكام راعت طبيعة الأم، وحقوق الطفل أمانة على الوالدين من الحياة إلى التعليم والعدل."]),
   ("الصحة", ["التداوي مشروع، والكشف عند الحاجة بحدود، مع اختيار الطبيبة واجتناب الخلوة، والصبر والدعاء."]),
   ("اللباس والسفر", ["اللباس والزينة مباحان بضوابط، والحجاب له شروط، وسفر المرأة منظم بالمحرم والآداب وحفظ الدين."]),
   ("الغربة والعاملون", ["الغربة تحتاج صبرًا وحفظ دين، والعاملون في البيت لهم حقوق وكرامة، والإحسان إليهم بركة."]),
   ("البيئة", ["الرفق بالحيوان وحفظ البيئة من الإسلام، ويكون بالنظافة وعدم الإسراف والزراعة والرحمة."]),
   ("الخلاصة", ["حياة المرأة المسلمة منظومة متكاملة: عبادة وأسرة وصحة وعلاقات ومسؤولية، تحتاج علمًا وتوازنًا ودعاءً."]),
  ],
  "qa": [
   ("ما أهم أحكام الأمومة؟", "النفاس والرضاعة والحمل والولادة، وحقوق الطفل من الحياة والتعليم والعدل."),
   ("كيف تجمع المرأة بين الصحة والعبادة؟", "بالتداوي مع الحدود، والصبر والدعاء، وحفظ الحجاب والستر في الكشف."),
   ("ما مسؤولية المرأة تجاه العاملين والبيئة؟", "الإحسان إلى العاملين وحفظ حقوقهم، والرفق بالحيوان والنظافة وعدم الإسراف."),
  ],
  "summary": "المحطة السادسة تجمع أحكام الأمومة والصحة واللباس والسفر والغربة والعاملين والبيئة في نظرة متوازنة لحياة المرأة المسلمة."
 },
 "es": {
  "title": "Repaso de la sexta etapa",
  "intro": "Tras ochenta lecciones repasamos normas de maternidad, salud, vestido, viaje, expatriación, trabajadores y ambiente, en una visión equilibrada de la vida de la mujer.",
  "secs": [
   ("Maternidad", ["Puerperio, lactancia, embarazo y parto consideran la naturaleza de la madre; los derechos del niño son depósito de los padres hasta educación y justicia."]),
   ("Salud", ["Tratarse es lícito, el examen por necesidad y con límites, eligiendo médica y evitando soledad, con paciencia y súplica."]),
   ("Vestido y viaje", ["Vestido y adorno lícitos con normas, el hiyab tiene condiciones, y el viaje se organiza con pariente cercano, modales y religión."]),
   ("Expatriación y trabajo", ["La expatriación requiere paciencia y religión; los trabajadores del hogar tienen derechos y dignidad, y la bondad es bendición."]),
   ("Ambiente", ["Ternura con animales y cuidado del ambiente son del Islam: limpieza, moderación, plantar y misericordia."]),
   ("Conclusión", ["La vida de la mujer musulmana es sistema integrado: adoración, familia, salud, relaciones y responsabilidad, con ciencia, equilibrio y súplica."]),
  ],
  "qa": [
   ("¿Qué normas de maternidad destacan?", "Puerperio, lactancia, embarazo y parto, y derechos del niño a vida, educación y justicia."),
   ("¿Cómo combina salud y adoración?", "Tratándose con límites, con paciencia y súplica, guardando hiyab y cobertura en el examen."),
   ("¿Qué debe a trabajadores y ambiente?", "Bondad y derechos a los trabajadores, y ternura con animales, limpieza y no derrochar."),
  ],
  "summary": "La sexta etapa reúne maternidad, salud, vestido, viaje, expatriación, trabajadores y ambiente en una visión equilibrada de la mujer musulmana."
 },
 "pt": {
  "title": "Revisão da sexta etapa",
  "intro": "Após oitenta lições revisamos normas de maternidade, saúde, vestido, viagem, expatriação, trabalhadores e ambiente, numa visão equilibrada da vida da mulher.",
  "secs": [
   ("Maternidade", ["Puerpério, amamentação, gravidez e parto consideram a natureza da mãe; os direitos da criança são depósito dos pais até educação e justiça."]),
   ("Saúde", ["Tratar-se é lícito, o exame por necessidade e com limites, escolhendo médica e evitando solidão, com paciência e súplica."]),
   ("Vestido e viagem", ["Vestido e adorno lícitos com normas, o hijab tem condições, e a viagem se organiza com parente próximo, modos e religião."]),
   ("Expatriação e trabalho", ["A expatriação requer paciência e religião; os trabalhadores do lar têm direitos e dignidade, e a bondade é bênção."]),
   ("Ambiente", ["Ternura com animais e cuidado do ambiente são do Islã: limpeza, moderação, plantar e misericórdia."]),
   ("Conclusão", ["A vida da mulher muçulmana é sistema integrado: adoração, família, saúde, relações e responsabilidade, com ciência, equilíbrio e súplica."]),
  ],
  "qa": [
   ("Que normas de maternidade destacam?", "Puerpério, amamentação, gravidez e parto, e direitos da criança à vida, educação e justiça."),
   ("Como combina saúde e adoração?", "Tratando-se com limites, com paciência e súplica, guardando hijab e cobertura no exame."),
   ("O que deve a trabalhadores e ambiente?", "Bondade e direitos aos trabalhadores, e ternura com animais, limpeza e não desperdiçar."),
  ],
  "summary": "A sexta etapa reúne maternidade, saúde, vestido, viagem, expatriação, trabalhadores e ambiente numa visão equilibrada da mulher muçulmana."
 }
},
]
