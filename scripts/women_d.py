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
 "n": 10,
 "ar": {
  "title": "حقوق الزوجة على الزوج",
  "intro": "أوجب الإسلام على الزوج حقوقًا لزوجته: النفقة والسكنى والمعاشرة بالمعروف والرحمة والصبر، وجعل التقصير فيها ظلمًا يستحق المؤاخذة.",
  "secs": [
   ("النفقة", ["على الزوج نفقة زوجته بالمعروف: طعامها وكسوتها ومسكنها، بحسب قدرته وسعة حاله."], ("الطلاق 7", "لينفق ذو سعة من سعته.")),
   ("المعاشرة بالمعروف", ["أمر الله بالمعاشرة بالمعروف، فيحسن الزوج خُلقه ويصبر على ما يكره، ولا يضرب ولا يهجر بغير حق."], ("النساء 19", "وعاشروهن بالمعروف.")),
   ("السكنى والخصوصية", ["للزوجة مسكن مستقل تستر فيه نفسها، ولا يجوز إدخال من يؤذيها أو يشاركها بيتها بغير رضاها."]),
   ("الرحمة والرفق", ["كان النبي ﷺ يوصي بالنساء خيرًا، ويعين زوجته في البيت، ويقول خيركم خيركم لأهله."]),
   ("التعليم والرعاية", ["من حق الزوجة أن يعينها زوجها على طاعة الله، ويعلّمها ما تحتاجه من دينها، ويصبر على تقصيرها."]),
   ("العدل بين الزوجات", ["إن تزوج أكثر من واحدة وجب العدل في النفقة والمبيت، ولا يجوز الميل الظاهر الذي يظلم إحداهن."]),
  ],
  "qa": [
   ("ما أهم حقوق الزوجة على زوجها؟", "النفقة والسكنى والمعاشرة بالمعروف والرحمة والتعليم والعدل."),
   ("هل يجب على الزوج النفقة بحسب حاله؟", "نعم، ينفق بحسب سعته، ولا يكلف فوق طاقته."),
   ("هل يجوز للزوج ضرب زوجته أو هجرها بغير حق؟", "لا، أمر الله بالمعاشرة بالمعروف، والنبي ﷺ أوصى بالرفق بالنساء."),
  ],
  "summary": "الإسلام يوجب على الزوج النفقة والسكنى والمعاشرة بالمعروف والرحمة، ويحرم الظلم والقسوة، فحقوق الزوجة ليست منة بل واجب."
 },
 "es": {
  "title": "Derechos de la esposa sobre el esposo",
  "intro": "El Islam obligó al esposo a mantener, alojar y tratar bien a su esposa con misericordia y paciencia, y consideró la negligencia una injusticia condenable.",
  "secs": [
   ("El sustento", ["El esposo debe mantener a su esposa según sus posibilidades: comida, ropa y vivienda."], ("Corán 65:7", "Que gaste quien tiene holgura según su holgura.")),
   ("Trato con bondad", ["Dios ordenó la convivencia con bondad: buen carácter, paciencia y prohibición de golpear o abandonar sin derecho."], ("Corán 4:19", "Tratadlas con bondad.")),
   ("Vivienda y privacidad", ["La esposa tiene una vivienda propia y no se le impone quien la dañe o comparta su casa sin su agrado."]),
   ("Misericordia y ternura", ["El Profeta recomendó el buen trato a las mujeres y ayudaba en casa: el mejor es el mejor con su familia."]),
   ("Educación y cuidado", ["El esposo la ayuda a obedecer a Dios, le enseña lo que necesita de su religión y es paciente con sus faltas."]),
   ("Justicia entre esposas", ["Si se casa con más de una, debe ser justo en sustento y trato, sin inclinación injusta."]),
  ],
  "qa": [
   ("¿Cuáles son los principales derechos de la esposa?", "Sustento, vivienda, trato con bondad, misericordia, educación y justicia."),
   ("¿Debe el esposo mantener según sus posibilidades?", "Sí, gasta según su capacidad y no se le impone más de lo que puede."),
   ("¿Puede el esposo golpear o abandonar sin derecho?", "No, Dios ordenó la bondad y el Profeta recomendó la ternura con las mujeres."),
  ],
  "summary": "El Islam obliga al esposo al sustento, la vivienda, el buen trato y la misericordia, y prohíbe la injusticia; los derechos de la esposa son deber, no favor."
 },
 "pt": {
  "title": "Direitos da esposa sobre o esposo",
  "intro": "O Islã obrigou o esposo a sustentar, alojar e tratar bem a esposa com misericórdia e paciência, e considerou a negligência uma injustiça condenável.",
  "secs": [
   ("O sustento", ["O esposo deve sustentar a esposa conforme suas possibilidades: comida, roupa e moradia."], ("Corão 65:7", "Que gaste quem tem folga conforme sua folga.")),
   ("Trato com bondade", ["Deus ordenou a convivência com bondade: bom caráter, paciência e proibição de bater ou abandonar sem direito."], ("Corão 4:19", "Tratai-as com bondade.")),
   ("Moradia e privacidade", ["A esposa tem moradia própria e não se lhe impõe quem a prejudique ou compartilhe sua casa sem seu agrado."]),
   ("Misericórdia e ternura", ["O Profeta recomendou o bom trato às mulheres e ajudava em casa: o melhor é o melhor com sua família."]),
   ("Educação e cuidado", ["O esposo a ajuda a obedecer a Deus, ensina o que ela precisa de sua religião e é paciente com suas faltas."]),
   ("Justiça entre esposas", ["Se se casa com mais de uma, deve ser justo no sustento e no trato, sem inclinação injusta."]),
  ],
  "qa": [
   ("Quais são os principais direitos da esposa?", "Sustento, moradia, trato com bondade, misericórdia, educação e justiça."),
   ("O esposo deve sustentar conforme suas possibilidades?", "Sim, gasta conforme sua capacidade e não se lhe impõe mais do que pode."),
   ("O esposo pode bater ou abandonar sem direito?", "Não, Deus ordenou a bondade e o Profeta recomendou a ternura com as mulheres."),
  ],
  "summary": "O Islã obriga o esposo ao sustento, à moradia, ao bom trato e à misericórdia, e proíbe a injustiça; os direitos da esposa são dever, não favor."
 }
},
{
 "n": 11,
 "ar": {
  "title": "حقوق الزوج على الزوجة",
  "intro": "كما أوجب الإسلام حقوقًا للزوجة، أوجب للزوج حقوقًا: الطاعة بالمعروف، وحفظ البيت والمال، والنصيحة، والاحترام المتبادل، وهي حقوق مقيدة بالمعروف لا بالطغيان.",
  "secs": [
   ("الطاعة بالمعروف", ["تطيع الزوجة زوجها في غير معصية الله، فإذا أمرها بمعصية فلا طاعة لمخلوق في معصية الخالق."], ("البخاري", "لا طاعة في معصية الله إنما الطاعة في المعروف.")),
   ("حفظ البيت والمال", ["تحفظ الزوجة بيت زوجها وماله وأسراره، ولا تخرج بغير إذنه إلا لحاجة أو حق، ولا تأذن في بيته بغير رضاه."]),
   ("النصيحة والمشورة", ["الزواج شراكة، فتنصح الزوجة زوجها وتشير عليه بما فيه خير، وقد كانت أزواج النبي ﷺ يستشرن."]),
   ("الاحترام المتبادل", ["على الزوجة أن تحترم زوجها وتقدر جهده، كما على الزوج احترامها، فالمعاملة بالمثل."]),
   ("الرعاية", ["تشارك الزوجة في رعاية البيت والأولاد بحسب قدرتها، وليس في الإسلام إلزامها بكل خدمة البيت."]),
   ("الحدود", ["حقوق الزوج ليست إذنًا بالظلم، فإذا أساء الزوج فلها أن تطلب الإصلاح أو التحكيم أو الطلاق."]),
  ],
  "qa": [
   ("ما معنى الطاعة بالمعروف؟", "أن تطيع الزوجة زوجها في غير معصية الله، فلا طاعة لمخلوق في معصية الخالق."),
   ("هل يجب على الزوجة خدمة البيت كلها؟", "لا يجب عليها كل الخدمة، بل تشارك بحسب قدرتها، والبيت مسؤولية مشتركة."),
   ("ماذا تفعل الزوجة إذا ظلمها زوجها؟", "لها أن تطلب الإصلاح أو التحكيم أو الطلاق، فحقوقه ليست إذنًا بالظلم."),
  ],
  "summary": "الإسلام يوجب على الزوجة الطاعة بالمعروف وحفظ البيت والمال والنصيحة والاحترام، وكلها مقيدة بالمعروف لا بالطغيان."
 },
 "es": {
  "title": "Derechos del esposo sobre la esposa",
  "intro": "Así como el Islam obligó derechos a favor de la esposa, también los obligó a favor del esposo: obediencia en lo lícito, cuidado del hogar y del dinero, consejo y respeto mutuo.",
  "secs": [
   ("Obediencia en lo lícito", ["La esposa obedece al esposo en lo que no es desobediencia a Dios; no hay obediencia a la criatura en pecado."], ("Bujari", "No hay obediencia en la desobediencia a Dios; la obediencia es en lo correcto.")),
   ("Cuidado del hogar y el dinero", ["Cuida la casa, el dinero y los secretos del esposo, no sale sin su permiso salvo necesidad o derecho."]),
   ("Consejo y consulta", ["El matrimonio es sociedad: ella aconseja al esposo en el bien, y las esposas del Profeta eran consultadas."]),
   ("Respeto mutuo", ["La esposa respeta al esposo y valora su esfuerzo, como el esposo la respeta a ella."]),
   ("Colaboración", ["Participa en el cuidado del hogar y los hijos según su capacidad; no está obligada a toda la servidumbre."]),
   ("Límites", ["Los derechos del esposo no autorizan la injusticia; si la maltrata puede pedir reforma, arbitraje o divorcio."]),
  ],
  "qa": [
   ("¿Qué significa obediencia en lo lícito?", "Obedecer al esposo en lo que no es pecado; no hay obediencia a la criatura en desobediencia a Dios."),
   ("¿Debe la esposa hacer todo el trabajo de casa?", "No toda la servidumbre; colabora según su capacidad y el hogar es responsabilidad compartida."),
   ("¿Qué hace si el esposo la oprime?", "Puede pedir reforma, arbitraje o divorcio; sus derechos no autorizan la injusticia."),
  ],
  "summary": "El Islam obliga a la esposa a la obediencia en lo lícito, el cuidado del hogar y el dinero, el consejo y el respeto, todo dentro del bien, no del abuso."
 },
 "pt": {
  "title": "Direitos do esposo sobre a esposa",
  "intro": "Assim como o Islã obrigou direitos a favor da esposa, também os obrigou a favor do esposo: obediência no lícito, cuidado do lar e do dinheiro, conselho e respeito mútuo.",
  "secs": [
   ("Obediência no lícito", ["A esposa obedece ao esposo no que não é desobediência a Deus; não há obediência à criatura no pecado."], ("Bujari", "Não há obediência na desobediência a Deus; a obediência é no correto.")),
   ("Cuidado do lar e do dinheiro", ["Cuida da casa, do dinheiro e dos segredos do esposo, não sai sem sua permissão salvo necessidade ou direito."]),
   ("Conselho e consulta", ["O casamento é sociedade: ela aconselha o esposo no bem, e as esposas do Profeta eram consultadas."]),
   ("Respeito mútuo", ["A esposa respeita o esposo e valoriza seu esforço, como o esposo a respeita."]),
   ("Colaboração", ["Participa do cuidado do lar e dos filhos conforme sua capacidade; não é obrigada a toda a servidão."]),
   ("Limites", ["Os direitos do esposo não autorizam a injustiça; se ele a maltrata pode pedir reforma, arbitragem ou divórcio."]),
  ],
  "qa": [
   ("O que significa obediência no lícito?", "Obedecer ao esposo no que não é pecado; não há obediência à criatura na desobediência a Deus."),
   ("A esposa deve fazer todo o trabalho de casa?", "Não toda a servidão; colabora conforme sua capacidade e o lar é responsabilidade partilhada."),
   ("O que faz se o esposo a oprime?", "Pode pedir reforma, arbitragem ou divórcio; seus direitos não autorizam a injustiça."),
  ],
  "summary": "O Islã obriga a esposa à obediência no lícito, ao cuidado do lar e do dinheiro, ao conselho e ao respeito, tudo dentro do bem, não do abuso."
 }
},
{
 "n": 12,
 "ar": {
  "title": "الأم: برّ الوالدين",
  "intro": "رفع الإسلام من قدر الأم، فقرن الإحسان إليها بعبادته، وأوصى النبي ﷺ بها ثلاث مرات قبل الأب، وجعل برّها من أعظم أبواب الجنة.",
  "secs": [
   ("الوصية الإلهية", ["أمر الله بالإحسان إلى الوالدين، وذكر تعب الأم في الحمل والرضاعة، وقرن شكرها بشكره."], ("لقمان 14", "ووصينا الإنسان بوالديه حملته أمه وهنًا على وهن.")),
   ("تقديم الأم", ["جاء رجل يسأل النبي ﷺ من أحق الناس بحسن صحابتي، قال أمك، ثلاث مرات، ثم أبوك."], ("مسلم", "قال أمك، ثم أمك، ثم أمك، ثم أبوك.")),
   ("البر بعد الموت", ["يصل الابن أمه بعد موتها بالدعاء والصدقة وصلة أرحامها وإكرام صديقاتها."]),
   ("الرفق في الكبر", ["إذا كبرت الأم وجب الرفق بها وعدم التأفف، وخفض جناح الرحمة لها، وإحسان الرعاية."]),
   ("حق الأم في الإسلام", ["حق الأم عظيم لا يعدله تطوع، وبرها سبب لدخول الجنة، وعقوقها من كبائر الذنوب."]),
   ("نموذج عملي", ["يسأل الابن عن حال أمه، ويخدمها بنفسه، ويستشيرها، ولا يقدم عليها زوجة ولا صديقًا في البر."]),
  ],
  "qa": [
   ("من أحق الناس بحسن الصحبة؟", "الأم، ثم الأم، ثم الأم، ثم الأب، كما في حديث النبي ﷺ."),
   ("كيف يبر الابن أمه بعد موتها؟", "بالدعاء لها والصدقة عنها وصلة أرحامها وإكرام صديقاتها."),
   ("ما حكم عقوق الأم؟", "عقوقها من كبائر الذنوب، وبرها من أعظم أبواب الجنة."),
  ],
  "summary": "الإسلام يعظم حق الأم ويقدمها في البر، ويجعل برّها سببًا للجنة وعقوقها كبيرة من الكبائر."
 },
 "es": {
  "title": "La madre: la bondad con los padres",
  "intro": "El Islam elevó el rango de la madre, unió la bondad hacia ella a Su adoración y el Profeta la mencionó tres veces antes del padre.",
  "secs": [
   ("Mandato divino", ["Dios ordenó la bondad con los padres y recordó el esfuerzo de la madre en el embarazo y la lactancia."], ("Corán 31:14", "Y recomendamos al hombre bondad con sus padres; su madre lo llevó con fatiga.")),
   ("Preferencia de la madre", ["Un hombre preguntó al Profeta quién merece más mi buen trato; dijo: tu madre, tres veces, luego tu padre."], ("Muslim", "Dijo: tu madre, luego tu madre, luego tu madre, luego tu padre.")),
   ("Bondad tras la muerte", ["Se mantiene el vínculo con la madre fallecida con súplicas, caridad, mantener sus lazos y honrar a sus amigas."]),
   ("Ternura en la vejez", ["Al envejecer se la trata con ternura, sin quejarse, con ala de misericordia y buen cuidado."]),
   ("Derecho de la madre", ["Su derecho es inmenso; su bondad es causa del Paraíso y desobedecerla es pecado grave."]),
   ("Caso práctico", ["Preguntar por ella, servirla personalmente, consultarla y no anteponerle a nadie en la bondad."]),
  ],
  "qa": [
   ("¿Quién merece más el buen trato?", "La madre, luego la madre, luego la madre, luego el padre."),
   ("¿Cómo se honra a la madre tras su muerte?", "Con súplicas, caridad, mantener sus lazos y honrar a sus amigas."),
   ("¿Qué juicio tiene desobedecer a la madre?", "Es pecado grave, y su bondad es una de las puertas del Paraíso."),
  ],
  "summary": "El Islam engrandece el derecho de la madre, la antepone en la bondad y hace de honrarla causa del Paraíso."
 },
 "pt": {
  "title": "A mãe: a bondade com os pais",
  "intro": "O Islã elevou o grau da mãe, uniu a bondade para com ela à Sua adoração, e o Profeta a mencionou três vezes antes do pai.",
  "secs": [
   ("Mandato divino", ["Deus ordenou a bondade com os pais e recordou o esforço da mãe na gravidez e na amamentação."], ("Corão 31:14", "E recomendamos ao homem bondade com seus pais; sua mãe o carregou com fadiga.")),
   ("Preferência da mãe", ["Um homem perguntou ao Profeta quem merece mais meu bom trato; disse: tua mãe, três vezes, depois teu pai."], ("Muslim", "Disse: tua mãe, depois tua mãe, depois tua mãe, depois teu pai.")),
   ("Bondade após a morte", ["Mantém-se o vínculo com a mãe falecida com súplicas, caridade, manter seus laços e honrar suas amigas."]),
   ("Ternura na velhice", ["Ao envelhecer trata-se com ternura, sem queixas, com asa de misericórdia e bom cuidado."]),
   ("Direito da mãe", ["Seu direito é imenso; sua bondade é causa do Paraíso e desobedecê-la é pecado grave."]),
   ("Caso prático", ["Perguntar por ela, servi-la pessoalmente, consultá-la e não antepor ninguém a ela na bondade."]),
  ],
  "qa": [
   ("Quem merece mais o bom trato?", "A mãe, depois a mãe, depois a mãe, depois o pai."),
   ("Como se honra a mãe após sua morte?", "Com súplicas, caridade, manter seus laços e honrar suas amigas."),
   ("Qual o juízo de desobedecer à mãe?", "É pecado grave, e sua bondade é uma das portas do Paraíso."),
  ],
  "summary": "O Islã engrandece o direito da mãe, antepõe-na na bondade e faz de honrá-la causa do Paraíso."
 }
},
{
 "n": 13,
 "ar": {
  "title": "البنت: الإحسان والتربية",
  "intro": "أعلى الإسلام من قدر البنت بعد أن كانت تُحتقر وتُوأد، فجعل تربيتها بابًا للأجر، وأمر بالعدل بين الأبناء، وحرم تفضيل الذكور على الإناث.",
  "secs": [
   ("رفع المكانة", ["حرم الإسلام وأد البنات، وعدّهن نعمة ورحمة، وجعل الإحسان إليهن سببًا للنجاة من النار."], ("مسلم", "من عال جاريتين حتى تبلغا جاء يوم القيامة أنا وهو كهاتين.")),
   ("العدل بين الأبناء", ["أمر النبي ﷺ بالعدل بين الأبناء في العطاء، فتفضيل الابن على البنت ظلم يورث العداوة."]),
   ("التربية بالرحمة", ["تُربى البنت على الحياء والعفة والعلم والطاعة، بالرفق والقدوة لا بالعنف والقسوة."]),
   ("التعليم", ["تعليم البنت القرآن والعلوم النافعة حق وواجب، وقد كانت نساء الصحابة عالمات ومحدّثات."]),
   ("الزواج", ["إذا خطبت البنت لا تُجبر، وتُستشار وتُكرم، ويُختار لها صاحب الدين والخلق."]),
   ("الأثر", ["البنت الصالحة تكون أختًا رحيمة وأمًّا مربّية وزوجة صالحة، فيعم نفعها الأسرة والمجتمع."]),
  ],
  "qa": [
   ("ما مكانة البنت في الإسلام؟", "نعمة ورحمة، والإحسان إليها سبب للنجاة، وقد حرم الإسلام وأدها واحتقارها."),
   ("هل يجوز تفضيل الابن على البنت؟", "لا، أمر النبي ﷺ بالعدل بين الأبناء في العطاء."),
   ("كيف تُربى البنت؟", "بالرحمة والقدوة على الحياء والعفة والعلم والطاعة، لا بالعنف والقسوة."),
  ],
  "summary": "الإسلام يرفع قدر البنت ويأمر بتربيتها بالرحمة والعدل والتعليم، ويجعل الإحسان إليها سببًا للأجر."
 },
 "es": {
  "title": "La hija: bondad y educación",
  "intro": "El Islam elevó a la hija después de haber sido despreciada y enterrada viva, hizo de su educación una puerta de recompensa y ordenó la justicia entre los hijos.",
  "secs": [
   ("Elevación de su rango", ["El Islam prohibió enterrar a las hijas, las consideró bendición y misericordia, y la bondad con ellas causa de salvación."], ("Muslim", "Quien críe a dos niñas hasta la madurez, yo y él estaremos así el Día del Juicio.")),
   ("Justicia entre hijos", ["El Profeta ordenó la justicia en los regalos; preferir al hijo sobre la hija es injusticia que siembra enemistad."]),
   ("Educación con misericordia", ["Se educa a la hija en pudor, castidad, saber y obediencia, con ternura y ejemplo, no con violencia."]),
   ("Educación", ["Enseñarle el Corán y ciencias útiles es derecho y deber; las mujeres de los Compañeros eran sabias."]),
   ("Matrimonio", ["No se la obliga al casarse, se la consulta y honra, y se elige para ella religión y carácter."]),
   ("El impacto", ["Una hija recta es hermana misericordiosa, madre educadora y esposa buena, y su bien alcanza a la sociedad."]),
  ],
  "qa": [
   ("¿Cuál es el lugar de la hija en el Islam?", "Bendición y misericordia; la bondad con ella causa salvación, y se prohibió enterrarla o despreciarla."),
   ("¿Se puede preferir al hijo sobre la hija?", "No, el Profeta ordenó la justicia entre los hijos en los regalos."),
   ("¿Cómo se educa a la hija?", "Con misericordia y ejemplo en pudor, castidad, saber y obediencia, no con violencia."),
  ],
  "summary": "El Islam eleva a la hija, ordena educarla con misericordia, justicia y saber, y hace de la bondad con ella causa de recompensa."
 },
 "pt": {
  "title": "A filha: bondade e educação",
  "intro": "O Islã elevou a filha depois de ela ter sido desprezada e enterrada viva, fez de sua educação uma porta de recompensa e ordenou a justiça entre os filhos.",
  "secs": [
   ("Elevação do seu grau", ["O Islã proibiu enterrar as filhas, considerou-as bênção e misericórdia, e a bondade com elas causa de salvação."], ("Muslim", "Quem criar duas meninas até a maturidade, eu e ele estaremos assim no Dia do Juízo.")),
   ("Justiça entre filhos", ["O Profeta ordenou a justiça nos presentes; preferir o filho à filha é injustiça que semeia inimizade."]),
   ("Educação com misericórdia", ["Educa-se a filha no pudor, castidade, saber e obediência, com ternura e exemplo, não com violência."]),
   ("Educação", ["Ensinar-lhe o Corão e ciências úteis é direito e dever; as mulheres dos Companheiros eram sábias."]),
   ("Casamento", ["Não se a obriga a casar, consulta-se e honra-se, e escolhe-se para ela religião e caráter."]),
   ("O impacto", ["Uma filha reta é irmã misericordiosa, mãe educadora e esposa boa, e seu bem alcança a sociedade."]),
  ],
  "qa": [
   ("Qual é o lugar da filha no Islã?", "Bênção e misericórdia; a bondade com ela causa salvação, e se proibiu enterrá-la ou desprezá-la."),
   ("Pode-se preferir o filho à filha?", "Não, o Profeta ordenou a justiça entre os filhos nos presentes."),
   ("Como se educa a filha?", "Com misericórdia e exemplo no pudor, castidade, saber e obediência, não com violência."),
  ],
  "summary": "O Islã eleva a filha, ordena educá-la com misericórdia, justiça e saber, e faz da bondade com ela causa de recompensa."
 }
},
{
 "n": 14,
 "ar": {
  "title": "الحجاب: حقيقته وحكمته",
  "intro": "الحجاب في الإسلام لباس الحياء والعفة، أمر الله به النساء وبيّن شروطه وحكمته، وليس قيدًا يمنع العلم أو العمل، بل حفظ للكرامة وصيانة للمجتمع.",
  "secs": [
   ("معنى الحجاب", ["الحجاب ستر البدن والزينة عن غير المحارم، وأدبه الأساس هو الحياء والعفة في القلب قبل اللباس."], ("النور 31", "ولا يبدين زينتهن إلا ما ظهر منها وليضربن بخمرهن على جيوبهن.")),
   ("شروط اللباس", ["أن يكون ساترًا لجميع البدن عدا الوجه والكفين عند جمهور العلماء، واسعًا غير ضيق، غير شفاف، لا يشبه لباس الرجال."]),
   ("الحكمة", ["يحفظ الحجاب كرامة المرأة ويقطع الطمع فيها، ويحمي المجتمع من الفتنة، ويقوي الحياء في الجنسين."], ("الأحزاب 59", "ذلك أدنى أن يعرفن فلا يؤذين.")),
   ("ليس عادة", ["الحجاب عبادة وليس عادة اجتماعية، فمن تركته لا تُهجر، ومن لبسته تُشكر، والدعوة بالرحمة لا بالعنف."]),
   ("حجاب الرجل", ["الحياء مطلوب من الرجل أيضًا: غض البصر، وحفظ العرض، ولباس لا يشبه النساء، فهو شريك في العفة."]),
   ("العلم والعمل", ["لا يمنع الحجاب المرأة من التعليم ولا من العمل المشروع، فكثير من العالمات والعاملات محجبات."]),
  ],
  "qa": [
   ("ما معنى الحجاب في الإسلام؟", "ستر البدن والزينة عن غير المحارم، مع الحياء والعفة في القلب والسلوك."),
   ("ما شروط اللباس الشرعي؟", "ستر البدن، واسع غير ضيق، غير شفاف، لا يشبه لباس الرجال ولا زينة الجاهلية."),
   ("هل يمنع الحجاب المرأة من العلم والعمل؟", "لا، فهو لا يمنع التعليم ولا العمل المشروع، بل يحفظ الكرامة."),
  ],
  "summary": "الحجاب عبادة تحفظ كرامة المرأة وعفتها، وله شروط واضحة وحكمة اجتماعية، ولا يمنع العلم ولا العمل المشروع."
 },
 "es": {
  "title": "El hiyab: realidad y sabiduría",
  "intro": "El hiyab es la vestimenta del pudor y la castidad; Dios lo ordenó con condiciones y sabiduría, y no impide el saber ni el trabajo, sino que protege la dignidad.",
  "secs": [
   ("Significado", ["Cubre el cuerpo y el adorno ante quien no es pariente cercano; su base es el pudor y la castidad del corazón."], ("Corán 24:31", "No muestren su adorno salvo lo que aparece, y cubran sus pechos con el velo.")),
   ("Condiciones", ["Cubrir todo el cuerpo salvo rostro y manos según la mayoría, holgado, no transparente y sin imitar la ropa masculina."]),
   ("Sabiduría", ["Protege la dignidad de la mujer, corta la codicia, protege a la sociedad de la tentación y fortalece el pudor."], ("Corán 33:59", "Esto es lo más adecuado para que sean reconocidas y no molestadas.")),
   ("No es costumbre", ["Es adoración, no costumbre: quien lo deja no es marginada y quien lo lleva es agradecida, con llamada amable."]),
   ("Pudor del hombre", ["El pudor también se pide al hombre: bajar la mirada, guardar el honor y no imitar la ropa femenina."]),
   ("Saber y trabajo", ["No impide a la mujer estudiar ni trabajar lícitamente; muchas sabias y trabajadoras lo llevan."]),
  ],
  "qa": [
   ("¿Qué significa el hiyab?", "Cubrir el cuerpo y el adorno ante quien no es pariente, con pudor y castidad en el corazón."),
   ("¿Cuáles son las condiciones del vestido?", "Cubrir el cuerpo, holgado, no transparente, sin imitar la ropa masculina."),
   ("¿Impide el hiyab estudiar o trabajar?", "No, no impide la educación ni el trabajo lícito, y protege la dignidad."),
  ],
  "summary": "El hiyab es una adoración que protege la dignidad y la castidad, con condiciones y sabiduría social, y no impide el saber ni el trabajo lícito."
 },
 "pt": {
  "title": "O hijab: realidade e sabedoria",
  "intro": "O hijab é a vestimenta do pudor e da castidade; Deus o ordenou com condições e sabedoria, e não impede o saber nem o trabalho, mas protege a dignidade.",
  "secs": [
   ("Significado", ["Cobre o corpo e o adorno diante de quem não é parente próximo; sua base é o pudor e a castidade do coração."], ("Corão 24:31", "Não mostrem seu adorno salvo o que aparece, e cubram seus peitos com o véu.")),
   ("Condições", ["Cobrir todo o corpo salvo rosto e mãos segundo a maioria, folgado, não transparente e sem imitar a roupa masculina."]),
   ("Sabedoria", ["Protege a dignidade da mulher, corta a cobiça, protege a sociedade da tentação e fortalece o pudor."], ("Corão 33:59", "Isso é o mais adequado para que sejam reconhecidas e não molestadas.")),
   ("Não é costume", ["É adoração, não costume: quem o deixa não é marginalizada e quem o usa é agradecida, com chamado gentil."]),
   ("Pudor do homem", ["O pudor também se pede ao homem: baixar o olhar, guardar a honra e não imitar a roupa feminina."]),
   ("Saber e trabalho", ["Não impede a mulher de estudar nem de trabalhar licitamente; muitas sábias e trabalhadoras o usam."]),
  ],
  "qa": [
   ("O que significa o hijab?", "Cobrir o corpo e o adorno diante de quem não é parente, com pudor e castidade no coração."),
   ("Quais são as condições do vestido?", "Cobrir o corpo, folgado, não transparente, sem imitar a roupa masculina."),
   ("O hijab impede estudar ou trabalhar?", "Não, não impede a educação nem o trabalho lícito, e protege a dignidade."),
  ],
  "summary": "O hijab é uma adoração que protege a dignidade e a castidade, com condições e sabedoria social, e não impede o saber nem o trabalho lícito."
 }
},
{
 "n": 15,
 "ar": {
  "title": "الاختلاط والحدود الشرعية",
  "intro": "وضع الإسلام حدودًا للعلاقات بين الجنسين تحفظ العفة وتقطع أسباب الفساد: غض البصر، وتحريم الخلوة، والحياء في القول، والالتزام بالأخلاق في المجتمع.",
  "secs": [
   ("غض البصر", ["أمر الله الرجال والنساء بغض البصر وحفظ الفروج، فهو أصل العفة وطهارة القلب."], ("النور 30", "قل للمؤمنين يغضوا من أبصارهم ويحفظوا فروجهم.")),
   ("تحريم الخلوة", ["لا يجوز خلوة رجل بامرأة أجنبية في مكان لا يطلع عليهما فيه أحد، لقول النبي ﷺ: ما خلا رجل بامرأة إلا كان الشيطان ثالثهما."]),
   ("الاختلاط في العمل والدراسة", ["الاختلاط المشروع ما دامت فيه الحاجة، مع الحجاب وغض البصر والحديث الجاد بلا خضوع في القول."]),
   ("الحياء في القول", ["نهى الله النساء عن الخضوع بالقول أمام الأجانب، وأمر بالمعروف من القول، فالحشمة تشمل الكلام."]),
   ("المجتمع المعاصر", ["في الأسواق والمستشفيات والمدارس يلتزم المسلم والمسلمة بالأدب الشرعي، فلا خلطة محرمة ولا عزلة تعطل الحياة."]),
   ("النية والإخلاص", ["الحدود الشرعية ليست شكًا في الناس، بل وقاية للمجتمع، وتُطبق بالرفق والحكمة لا بالشدة والاتهام."]),
  ],
  "qa": [
   ("ما أول حدود العلاقة بين الجنسين؟", "غض البصر وحفظ الفرج، فهو أصل العفة وطهارة القلب."),
   ("ما حكم الخلوة بين رجل وامرأة أجنبية؟", "محرمة، لأن الشيطان ثالثهما كما جاء في الحديث."),
   ("هل الاختلاط في العمل والدراسة حرام دائمًا؟", "لا، الاختلاط المشروع بحاجة مع الحجاب وغض البصر والحديث الجاد ليس حرامًا."),
  ],
  "summary": "الإسلام يضع حدودًا للعلاقات بين الجنسين تحفظ العفة: غض البصر، وتحريم الخلوة، والحياء في القول، والأخلاق في المجتمع."
 },
 "es": {
  "title": "La relación entre sexos y sus límites",
  "intro": "El Islam puso límites a las relaciones entre hombres y mujeres para proteger la castidad: bajar la mirada, prohibir la soledad ilícita y guardar el pudor en el habla.",
  "secs": [
   ("Bajar la mirada", ["Dios ordenó a hombres y mujeres bajar la mirada y guardar la castidad, base de la pureza del corazón."], ("Corán 24:30", "Di a los creyentes que bajen la mirada y guarden su castidad.")),
   ("Prohibición de la soledad", ["No es lícito que un hombre esté a solas con una mujer no pariente donde nadie los vea; el demonio es el tercero."]),
   ("Trato en trabajo y estudio", ["El trato lícito, con necesidad, hiyab, mirada baja y conversación seria sin dulzura en la voz, es permitido."]),
   ("Pudor en el habla", ["Dios prohibió a las mujeres hablar con dulzura ante extraños y ordenó palabras correctas; el pudor incluye el habla."]),
   ("Sociedad actual", ["En mercados, hospitales y escuelas se guarda la ética islámica, sin mezcla ilícita ni aislamiento que paralice la vida."]),
   ("Intención y sabiduría", ["Los límites no son desconfianza, sino protección; se aplican con ternura y sabiduría, no con dureza ni acusaciones."]),
  ],
  "qa": [
   ("¿Cuál es el primer límite entre sexos?", "Bajar la mirada y guardar la castidad, base de la pureza del corazón."),
   ("¿Cuál es el juicio de la soledad ilícita?", "Prohibida, porque el demonio es el tercero, como dice el hadiz."),
   ("¿Todo trato entre sexos es ilícito?", "No, el trato lícito por necesidad con hiyab, mirada baja y conversación seria es permitido."),
  ],
  "summary": "El Islam pone límites a las relaciones entre sexos que protegen la castidad: mirada baja, prohibición de la soledad, pudor en el habla y ética social."
 },
 "pt": {
  "title": "A relação entre sexos e seus limites",
  "intro": "O Islã pôs limites às relações entre homens e mulheres para proteger a castidade: baixar o olhar, proibir a solidão ilícita e guardar o pudor na fala.",
  "secs": [
   ("Baixar o olhar", ["Deus ordenou a homens e mulheres baixar o olhar e guardar a castidade, base da pureza do coração."], ("Corão 24:30", "Diz aos crentes que baixem o olhar e guardem sua castidade.")),
   ("Proibição da solidão", ["Não é lícito um homem ficar a sós com uma mulher não parente onde ninguém os veja; o demônio é o terceiro."]),
   ("Trato no trabalho e estudo", ["O trato lícito, com necessidade, hijab, olhar baixo e conversa séria sem doçura na voz, é permitido."]),
   ("Pudor na fala", ["Deus proibiu as mulheres de falar com doçura diante de estranhos e ordenou palavras corretas; o pudor inclui a fala."]),
   ("Sociedade atual", ["Em mercados, hospitais e escolas guarda-se a ética islâmica, sem mistura ilícita nem isolamento que paralise a vida."]),
   ("Intenção e sabedoria", ["Os limites não são desconfiança, mas proteção; aplicam-se com ternura e sabedoria, não com dureza nem acusações."]),
  ],
  "qa": [
   ("Qual é o primeiro limite entre sexos?", "Baixar o olhar e guardar a castidade, base da pureza do coração."),
   ("Qual o juízo da solidão ilícita?", "Proibida, porque o demônio é o terceiro, como diz o hadiz."),
   ("Todo trato entre sexos é ilícito?", "Não, o trato lícito por necessidade com hijab, olhar baixo e conversa séria é permitido."),
  ],
  "summary": "O Islã põe limites às relações entre sexos que protegem a castidade: olhar baixo, proibição da solidão, pudor na fala e ética social."
 }
},
]
