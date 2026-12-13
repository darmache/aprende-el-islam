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
 "n": 21,
 "ar": {
  "title": "المرأة في السنة النبوية",
  "intro": "سنة النبي ﷺ مليئة بنماذج رفيعة في التعامل مع النساء: أمه وبنتاه وزوجاته وقريباته، فكان قدوة في الرحمة والعدل وحسن العشرة.",
  "secs": [
   ("رفقه بأهله", ["كان النبي ﷺ يخدم نفسه في بيته، ويسابق عائشة، ويضحك مع أهله، فبيّن أن القوامة رحمة لا تجهم."]),
   ("وصيته بالنساء", ["في خطبة الوداع أوصى بالنساء خيرًا، وقال استوصوا بالنساء خيرًا، فجعل الوصية بهن أمانة."], ("مسلم", "استوصوا بالنساء خيرًا.")),
   ("تربيته لبناته", ["ربّى زينب وفاطمة وأم كلثوم على الحياء والعفة والثبات، وكان يقبل فاطمة ويقوم لها إجلالًا."]),
   ("رفقه بالخدم", ["كان يوصي بالخدم والضعفاء، ونهى عن القسوة، فجعل الرفق أساس التعامل مع من تحت اليد."]),
   ("استشارته للنساء", ["استشار أم سلمة في الحديبية وأخذ برأيها، فبيّن أن مشورة المرأة تُقبل إذا كان الرأي صوابًا."]),
   ("عدله بين أزواجه", ["كان يقسم بين أزواجه ويعدل، ويقول اللهم هذا قسمي فيما أملك، فجعل العدل منهجًا في البيت."]),
  ],
  "qa": [
   ("كيف كان النبي ﷺ يعامل أهله؟", "كان يخدم نفسه، ويسابق عائشة، ويضحك مع أهله، ويعدل بين أزواجه."),
   ("ما وصية النبي ﷺ في خطبة الوداع عن النساء؟", "أوصى بهن خيرًا وقال: استوصوا بالنساء خيرًا."),
   ("هل كان النبي ﷺ يستشير النساء؟", "نعم، استشار أم سلمة في الحديبية وأخذ برأيها."),
  ],
  "summary": "السنة النبوية تقدم نموذجًا رحيمًا عادلًا في التعامل مع النساء، من الرفق والوصية بهن إلى الاستشارة والعدل."
 },
 "es": {
  "title": "La mujer en la Sunna profética",
  "intro": "La Sunna del Profeta está llena de ejemplos elevados en el trato con las mujeres: su madre, sus hijas, sus esposas y parientes, modelo de misericordia y justicia.",
  "secs": [
   ("Ternura con su familia", ["El Profeta servía en su casa, competía con Aisha y bromeaba con su familia; la autoridad es misericordia, no dureza."]),
   ("Recomendación sobre las mujeres", ["En el sermón de despedida recomendó el buen trato a las mujeres y lo hizo un deber de confianza."], ("Muslim", "Tratad bien a las mujeres.")),
   ("Educación de sus hijas", ["Educó a Zaynab y Fátima en pudor, castidad y firmeza, y se levantaba ante Fátima con respeto."]),
   ("Ternura con los sirvientes", ["Recomendaba el buen trato a sirvientes y débiles y prohibía la dureza; la ternura es la base."]),
   ("Consulta a las mujeres", ["Consultó a Umm Salama en Hudaybiyya y aceptó su opinión, mostrando que el consejo femenino se acepta si es correcto."]),
   ("Justicia entre esposas", ["Repartía equitativamente entre sus esposas y decía: Oh Dios, este es mi reparto en lo que puedo."]),
  ],
  "qa": [
   ("¿Cómo trataba el Profeta a su familia?", "Servía en su casa, bromeaba con ella y era justo entre sus esposas."),
   ("¿Qué recomendó sobre las mujeres en el sermón de despedida?", "El buen trato: tratad bien a las mujeres."),
   ("¿Consultaba el Profeta a las mujeres?", "Sí, consultó a Umm Salama en Hudaybiyya y aceptó su opinión."),
  ],
  "summary": "La Sunna ofrece un modelo misericordioso y justo en el trato con las mujeres: ternura, recomendación, consulta y justicia."
 },
 "pt": {
  "title": "A mulher na Sunna profética",
  "intro": "A Sunna do Profeta está cheia de exemplos elevados no trato com as mulheres: sua mãe, filhas, esposas e parentes, modelo de misericórdia e justiça.",
  "secs": [
   ("Ternura com a família", ["O Profeta servia em sua casa, competia com Aisha e brincava com a família; a autoridade é misericórdia, não dureza."]),
   ("Recomendação sobre as mulheres", ["No sermão de despedida recomendou o bom trato às mulheres e o fez dever de confiança."], ("Muslim", "Tratai bem as mulheres.")),
   ("Educação das filhas", ["Educou Zaynab e Fátima no pudor, castidade e firmeza, e se levantava diante de Fátima com respeito."]),
   ("Ternura com os servos", ["Recomendava o bom trato a servos e fracos e proibia a dureza; a ternura é a base."]),
   ("Consulta às mulheres", ["Consultou Umm Salama em Hudaybiyya e aceitou sua opinião, mostrando que o conselho feminino se aceita se é correto."]),
   ("Justiça entre esposas", ["Repartia igualmente entre suas esposas e dizia: Ó Deus, esta é minha repartição no que posso."]),
  ],
  "qa": [
   ("Como o Profeta tratava sua família?", "Servia em sua casa, brincava com ela e era justo entre suas esposas."),
   ("O que recomendou sobre as mulheres no sermão de despedida?", "O bom trato: tratai bem as mulheres."),
   ("O Profeta consultava as mulheres?", "Sim, consultou Umm Salama em Hudaybiyya e aceitou sua opinião."),
  ],
  "summary": "A Sunna oferece um modelo misericordioso e justo no trato com as mulheres: ternura, recomendação, consulta e justiça."
 }
},
{
 "n": 22,
 "ar": {
  "title": "الخطبة وآدابها",
  "intro": "الخطبة مقدمة للزواج ووعد به، ولها آداب شرعية تحفظ الحياء والحقوق: النظر والاستشارة، وتحريم الخطبة على الخطبة، وترك الخلوة قبل العقد.",
  "secs": [
   ("معنى الخطبة", ["الخطبة وعد بالزواج وليست عقدًا، فلا تحل الخلوة ولا يترتب عليها ميراث، لكنها تُنشئ موعدًا ووعدًا."]),
   ("النظر والاستشارة", ["يُشرع للخاطب أن ينظر إلى المخطوبة، وللمرأة أن تستشير أهلها، فالدين والخلق أساس الاختيار."]),
   ("الخطبة على الخطبة", ["يحرم على المسلم أن يخطب على خطبة أخيه إذا تم الاتفاق، حفظًا لحقوق الناس ومنعًا للعداوة."], ("مسلم", "لا يخطب الرجل على خطبة أخيه.")),
   ("الخلوة قبل العقد", ["لا تجوز الخلوة بين الخاطبين قبل العقد، ولا المصافحة ولا التوسع في الكلام، فالعقد هو بدء الحقوق."]),
   ("فسخ الخطبة", ["يجوز فسخ الخطبة، وتُرَدّ الهدايا بحسب العرف والتراضي، ولا يجوز الاعتداء ولا التشهير."]),
   ("الدعاء والاستخارة", ["يُستحب الاستخارة والدعاء عند الإقدام على الزواج، فالمؤمن يستعين بالله في اختياره."]),
  ],
  "qa": [
   ("هل الخطبة عقد زواج؟", "لا، هي وعد بالزواج، فلا تحل الخلوة ولا يترتب عليها ميراث."),
   ("ما حكم الخطبة على خطبة المسلم؟", "محرمة إذا تم الاتفاق، حفظًا لحقوق الناس."),
   ("هل تجوز الخلوة بين الخاطبين؟", "لا تجوز قبل العقد، ولا المصافحة ولا التوسع في الكلام."),
  ],
  "summary": "الخطبة وعد بالزواج له آداب تحفظ الحياء والحقوق: النظر والاستشارة، وتحريم الخطبة على الخطبة، وترك الخلوة قبل العقد."
 },
 "es": {
  "title": "El compromiso matrimonial y sus normas",
  "intro": "El compromiso es una promesa de matrimonio con normas que protegen el pudor y los derechos: ver, consultar, no pretender sobre otro compromiso y evitar la soledad antes del contrato.",
  "secs": [
   ("Significado", ["Es una promesa, no un contrato; no permite la soledad ni genera herencia, pero crea una cita y un compromiso."]),
   ("Ver y consultar", ["Es lícito ver a la prometida y consultar a la familia; la religión y el carácter son la base de la elección."]),
   ("Pretender sobre otro compromiso", ["Se prohíbe pretender sobre el compromiso de un hermano si ya hay acuerdo, para proteger derechos y evitar enemistad."], ("Muslim", "Que el hombre no pretenda sobre el compromiso de su hermano.")),
   ("Soledad antes del contrato", ["No se permite la soledad entre prometidos antes del contrato, ni el apretón de manos ni excederse en el habla."]),
   ("Ruptura del compromiso", ["Se puede romper; los regalos se devuelven según la costumbre y el acuerdo, sin agresión ni difamación."]),
   ("Súplica y consulta", ["Se recomienda la oración de consulta y la súplica al decidir el matrimonio; el creyente pide ayuda a Dios."]),
  ],
  "qa": [
   ("¿El compromiso es contrato de matrimonio?", "No, es una promesa; no permite la soledad ni genera herencia."),
   ("¿Cuál es el juicio de pretender sobre otro compromiso?", "Prohibido si hay acuerdo, para proteger los derechos."),
   ("¿Se permite la soledad entre prometidos?", "No antes del contrato, ni el apretón de manos ni excederse en el habla."),
  ],
  "summary": "El compromiso es una promesa con normas que protegen el pudor y los derechos: ver, consultar, no pretender sobre otro y evitar la soledad antes del contrato."
 },
 "pt": {
  "title": "O noivado e suas normas",
  "intro": "O noivado é uma promessa de casamento com normas que protegem o pudor e os direitos: ver, consultar, não propor sobre outro noivado e evitar a solidão antes do contrato.",
  "secs": [
   ("Significado", ["É uma promessa, não um contrato; não permite a solidão nem gera herança, mas cria um encontro e um compromisso."]),
   ("Ver e consultar", ["É lícito ver a noiva e consultar a família; a religião e o caráter são a base da escolha."]),
   ("Propor sobre outro noivado", ["Proíbe-se propor sobre o noivado de um irmão se já há acordo, para proteger direitos e evitar inimizade."], ("Muslim", "Que o homem não proponha sobre o noivado de seu irmão.")),
   ("Solidão antes do contrato", ["Não se permite a solidão entre noivos antes do contrato, nem o aperto de mão nem exceder-se na fala."]),
   ("Ruptura do noivado", ["Pode-se romper; os presentes se devolvem conforme o costume e o acordo, sem agressão nem difamação."]),
   ("Súplica e consulta", ["Recomenda-se a oração de consulta e a súplica ao decidir o casamento; o crente pede ajuda a Deus."]),
  ],
  "qa": [
   ("O noivado é contrato de casamento?", "Não, é uma promessa; não permite a solidão nem gera herança."),
   ("Qual o juízo de propor sobre outro noivado?", "Proibido se há acordo, para proteger os direitos."),
   ("Permite-se a solidão entre noivos?", "Não antes do contrato, nem o aperto de mão nem exceder-se na fala."),
  ],
  "summary": "O noivado é uma promessa com normas que protegem o pudor e os direitos: ver, consultar, não propor sobre outro e evitar a solidão antes do contrato."
 }
},
{
 "n": 23,
 "ar": {
  "title": "المهر وأحكامه",
  "intro": "المهر حق مالي تجعله المرأة في العقد، وهو دليل الجدية والتكريم، ويسن تيسيره وعدم المغالاة فيه، وله أحكام عند الطلاق قبل الدخول.",
  "secs": [
   ("مشروعيته", ["المهر مشروع بالكتاب والسنة، وهو حق للمرأة تجعله شرطًا في العقد، وليس ثمنًا للبنت كما يظن بعض الناس."]),
   ("تيسيره", ["يسن عدم المغالاة في المهر، وأقل المهر ما تراضيا عليه، وكلما تيسر كان أعون على الزواج."], ("مسلم", "أعظم النكاح بركة أيسره مؤنة.")),
   ("تعجيله وتأجيله", ["يجوز تعجيل المهر كله أو تأجيله أو تقسيمه، ويُكتب ذلك في العقد حفاظًا على الحقوق."]),
   ("الطلاق قبل الدخول", ["إن طلّقها قبل الدخول فلها نصف المهر إن كان مسمى، ولها المتعة إن لم يسمَّ، مع مراعاة الأحكام."], ("البقرة 237", "وإن طلقتموهن من قبل أن تمسوهن وقد فرضتم لهن فريضة فنصف ما فرضتم.")),
   ("الطلاق بعد الدخول", ["إذا طلّقها بعد الدخول فلها المهر كاملًا، ولا يسترده الزوج، ولا يجوز له أخذ شيء منه بغير رضاها."]),
   ("النهي عن المغالاة", ["المغالاة في المهر تعيق الزواج وتظلم الأسر، والسنة تدعو إلى التيسير والرفق."]),
  ],
  "qa": [
   ("ما حكم المهر في الزواج؟", "مشروع، وهو حق للمرأة تجعله شرطًا في العقد."),
   ("هل يسن تيسير المهر؟", "نعم، يسن عدم المغالاة، وأعظم النكاح بركة أيسره مؤنة."),
   ("ما حق المرأة إذا طلقت قبل الدخول؟", "لها نصف المهر إن كان مسمى، ولها المتعة إن لم يسمَّ."),
  ],
  "summary": "المهر حق للمرأة ودليل تكريم، ويسن تيسيره، وله أحكام دقيقة عند الطلاق قبل الدخول وبعده."
 },
 "es": {
  "title": "La dote y sus normas",
  "intro": "La dote es un derecho económico que la mujer estipula en el contrato, señal de seriedad y honor; se recomienda facilitarla y tiene normas al divorcio antes del consumación.",
  "secs": [
   ("Legitimidad", ["La dote está establecida por el Corán y la Sunna; es un derecho de la mujer estipulado en el contrato, no un precio por la novia."]),
   ("Facilitarla", ["Se recomienda no exagerar en la dote; el mínimo es lo que acuerden, y cuanto más fácil, mejor para el matrimonio."], ("Muslim", "El matrimonio más bendito es el de menor carga.")),
   ("Adelanto y aplazamiento", ["Se puede adelantar toda, aplazarla o dividirla, y se escribe en el contrato para proteger los derechos."]),
   ("Divorcio antes del consumo", ["Si la divorcia antes de consumar, tiene la mitad de la dote si se fijó, o un regalo si no se fijó."], ("Corán 2:237", "Si las divorciáis antes de tocarlas y ya fijasteis dote, la mitad de lo fijado.")),
   ("Divorcio tras el consumo", ["Si la divorcia después, tiene la dote completa y el esposo no la recupera ni toma nada sin su agrado."]),
   ("Prohibición de exagerar", ["Exagerar la dote dificulta el matrimonio y oprime a las familias; la Sunna llama a la facilidad."]),
  ],
  "qa": [
   ("¿Cuál es el juicio de la dote?", "Legítima, y es un derecho de la mujer estipulado en el contrato."),
   ("¿Se recomienda facilitar la dote?", "Sí, no exagerar; el matrimonio más bendito es el de menor carga."),
   ("¿Qué derecho tiene si la divorcian antes del consumo?", "La mitad de la dote si se fijó, o un regalo si no se fijó."),
  ],
  "summary": "La dote es un derecho de la mujer y señal de honor; se recomienda facilitarla y tiene normas precisas antes y después del consumo."
 },
 "pt": {
  "title": "O dote e suas normas",
  "intro": "O dote é um direito econômico que a mulher estipula no contrato, sinal de seriedade e honra; recomenda-se facilitá-lo e tem normas no divórcio antes da consumação.",
  "secs": [
   ("Legitimidade", ["O dote está estabelecido pelo Corão e pela Sunna; é um direito da mulher estipulado no contrato, não um preço pela noiva."]),
   ("Facilitar", ["Recomenda-se não exagerar no dote; o mínimo é o que acordarem, e quanto mais fácil, melhor para o casamento."], ("Muslim", "O casamento mais abençoado é o de menor carga.")),
   ("Adiantamento e adiamento", ["Pode-se adiantar todo, adiá-lo ou dividi-lo, e se escreve no contrato para proteger os direitos."]),
   ("Divórcio antes da consumação", ["Se a divorcia antes de consumar, tem metade do dote se foi fixado, ou um presente se não foi."], ("Corão 2:237", "Se as divorciardes antes de tocá-las e já fixastes dote, a metade do fixado.")),
   ("Divórcio após a consumação", ["Se a divorcia depois, tem o dote completo e o esposo não o recupera nem toma nada sem seu agrado."]),
   ("Proibição de exagerar", ["Exagerar o dote dificulta o casamento e oprime as famílias; a Sunna chama à facilidade."]),
  ],
  "qa": [
   ("Qual o juízo do dote?", "Legítimo, e é um direito da mulher estipulado no contrato."),
   ("Recomenda-se facilitar o dote?", "Sim, não exagerar; o casamento mais abençoado é o de menor carga."),
   ("Que direito tem se a divorciam antes da consumação?", "Metade do dote se foi fixado, ou um presente se não foi."),
  ],
  "summary": "O dote é um direito da mulher e sinal de honra; recomenda-se facilitá-lo e tem normas precisas antes e depois da consumação."
 }
},
{
 "n": 24,
 "ar": {
  "title": "الحضانة وحقوق الأولاد",
  "intro": "الحضانة رعاية الطفل وتربيته، وأولى الناس بها الأم ما لم يمنع مانع، والقاعدة فيها مصلحة الطفل، مع حفظ حق الأب في النفقة والرؤية.",
  "secs": [
   ("معنى الحضانة", ["الحضانة حفظ الولد وتربيته ورعايته في مدة محددة، وهي حق للطفل قبل أن تكون حقًا للأبوين."]),
   ("الأم أولى بها", ["الأم أولى بحضانة الطفل ما لم تتزوج أو يثبت ما يمنع، رحمةً بلطف الأم وطول صحبتها."]),
   ("شروط الحاضنة", ["تشترط الأمانة والقدرة على الرعاية والسلامة من الأمراض المعدية، وأن تكون في بيئة صالحة."]),
   ("حقوق الأب", ["على الأب النفقة، وله حق الرؤية والزيارة، ولا يجوز منعه من ولده بغير حق."]),
   ("مصلحة الطفل", ["إذا تعارضت مصلحة الطفل مع رغبة أحد الأبوين قُدّمت مصلحة الطفل، فالحضانة ليست انتقامًا."]),
   ("زواج الأم", ["إذا تزوجت الأم بأجنبي عن الطفل سقطت حضانتها عند جمهور الفقهاء، وينتقل الحق لمن بعده، مع حفظ الرؤية."]),
  ],
  "qa": [
   ("من أولى الناس بالحضانة؟", "الأم ما لم يمنع مانع كالزواج بأجنبي أو عدم الأمانة."),
   ("ما حقوق الأب في الحضانة؟", "النفقة وحق الرؤية والزيارة، ولا يجوز منعه من ولده بغير حق."),
   ("ما القاعدة في الحضانة؟", "مصلحة الطفل مقدمة على رغبة الأبوين، فالحضانة ليست انتقامًا."),
  ],
  "summary": "الحضانة حق للطفل ورعاية له، والأم أولى بها ما لم يمنع مانع، والقاعدة فيها مصلحة الطفل مع حفظ حق الأب في النفقة والرؤية."
 },
 "es": {
  "title": "La custodia y los derechos de los hijos",
  "intro": "La custodia es el cuidado y educación del niño; la madre es la más indicada salvo impedimento, y la regla es el interés del niño, con el derecho del padre al sustento y la visita.",
  "secs": [
   ("Significado", ["Es cuidar, educar y proteger al niño por un tiempo; es derecho del niño antes que de los padres."]),
   ("La madre es preferente", ["La madre es la más indicada salvo que se case o exista impedimento, por su ternura y compañía."]),
   ("Condiciones de la custodia", ["Se exige honestidad, capacidad de cuidado, salud y un ambiente adecuado."]),
   ("Derechos del padre", ["El padre debe el sustento y tiene derecho a ver y visitar a su hijo, sin impedimento injusto."]),
   ("Interés del niño", ["Si el interés del niño choca con el deseo de un progenitor, prevalece el niño; la custodia no es venganza."]),
   ("Matrimonio de la madre", ["Si la madre se casa con un extraño al niño, pierde la custodia según la mayoría, pasando al siguiente, con la visita."]),
  ],
  "qa": [
   ("¿Quién tiene preferencia en la custodia?", "La madre, salvo impedimento como casarse con un extraño o falta de honestidad."),
   ("¿Qué derechos tiene el padre?", "El sustento y el derecho a ver y visitar a su hijo, sin impedimento injusto."),
   ("¿Cuál es la regla en la custodia?", "El interés del niño prevalece sobre el deseo de los padres; no es venganza."),
  ],
  "summary": "La custodia es derecho del niño y cuidado; la madre es preferente salvo impedimento, y la regla es su interés con el derecho del padre al sustento y la visita."
 },
 "pt": {
  "title": "A guarda e os direitos dos filhos",
  "intro": "A guarda é o cuidado e educação da criança; a mãe é a mais indicada salvo impedimento, e a regra é o interesse da criança, com o direito do pai ao sustento e à visita.",
  "secs": [
   ("Significado", ["É cuidar, educar e proteger a criança por um tempo; é direito da criança antes dos pais."]),
   ("A mãe é preferente", ["A mãe é a mais indicada salvo se casar ou houver impedimento, por sua ternura e companhia."]),
   ("Condições da guarda", ["Exige-se honestidade, capacidade de cuidado, saúde e ambiente adequado."]),
   ("Direitos do pai", ["O pai deve o sustento e tem direito a ver e visitar o filho, sem impedimento injusto."]),
   ("Interesse da criança", ["Se o interesse da criança choca com o desejo de um progenitor, prevalece a criança; a guarda não é vingança."]),
   ("Casamento da mãe", ["Se a mãe se casa com um estranho à criança, perde a guarda segundo a maioria, passando ao seguinte, com a visita."]),
  ],
  "qa": [
   ("Quem tem preferência na guarda?", "A mãe, salvo impedimento como casar com um estranho ou falta de honestidade."),
   ("Que direitos tem o pai?", "O sustento e o direito a ver e visitar o filho, sem impedimento injusto."),
   ("Qual é a regra na guarda?", "O interesse da criança prevalece sobre o desejo dos pais; não é vingança."),
  ],
  "summary": "A guarda é direito da criança e cuidado; a mãe é preferente salvo impedimento, e a regra é seu interesse com o direito do pai ao sustento e à visita."
 }
},
{
 "n": 25,
 "ar": {
  "title": "التعدد والعدل",
  "intro": "أباح الإسلام تعدد الزوجات بشرط العدل والقدرة، لا إلزامًا ولا تشجيعًا على الظلم، وجعله رخصة لحاجات اجتماعية مع حفظ حقوق الزوجات.",
  "secs": [
   ("إباحة لا إلزام", ["التعدد مباح لمن قدر وعدل، وليس فرضًا ولا سنة مؤكدة على كل أحد، والأصل في الزواج واحدة."]),
   ("شرط العدل", ["أجمع العلماء على أن العدل شرط، فمن خاف ألا يعدل فالأولى أن يقتصر على واحدة."], ("النساء 3", "فإن خفتم ألا تعدلوا فواحدة.")),
   ("حكمة التشريع", ["شرع التعدد لحاجات ككثرة النساء في الحروب، ورعاية الأرامل والأيتام، وعلاج العقم، مع ضوابط شرعية."]),
   ("حقوق الزوجات", ["لكل زوجة نفقة وسكن ومعاشرة بالمعروف، ويجب العدل في المبيت والنفقة، ولا يجوز تفضيل إحداهن ظلمًا."]),
   ("إذا خاف الظلم", ["إذا علم الرجل من نفسه الظلم أو عدم القدرة فليس له أن يتزوج ثانية، فالظلم حرام في كل حال."]),
   ("الظلم حرام", ["تعدد بلا عدل ظلم يعاقب عليه صاحبه، وقد قال النبي ﷺ: من كانت له امرأتان فمال إلى إحداهما جاء يوم القيامة وشقه مائل."], ("مسلم", "من كانت له امرأتان فمال إلى إحداهما جاء يوم القيامة وشقه مائل.")),
  ],
  "qa": [
   ("هل التعدد فريضة أو سنة مؤكدة؟", "لا، هو مباح لمن قدر وعدل، والأصل في الزواج واحدة."),
   ("ما شرط التعدد؟", "العدل في النفقة والمبيت والمعاشرة، ومن خاف الظلم فالأولى أن يقتصر على واحدة."),
   ("ما حكم التعدد بلا عدل؟", "ظلم حرام يعاقب عليه صاحبه، وقد حذر النبي ﷺ من الميل الظاهر."),
  ],
  "summary": "التعدد رخصة مشروطة بالعدل والقدرة، وليس إلزامًا، ومن خاف الظلم فالواجب عليه الاقتصار على واحدة."
 },
 "es": {
  "title": "La poligamia y la justicia",
  "intro": "El Islam permitió la poligamia con condición de justicia y capacidad, no como obligación ni para la injusticia, sino como concesión para necesidades sociales.",
  "secs": [
   ("Permitido, no obligatorio", ["Es lícito para quien puede ser justo; no es deber ni Sunna confirmada, y el origen es una sola esposa."]),
   ("Condición de justicia", ["Los sabios coinciden en que la justicia es condición; quien teme no ser justo debe quedarse con una."], ("Corán 4:3", "Si teméis no ser justos, una sola.")),
   ("Sabiduría de la norma", ["Se legisló por necesidades como la abundancia de mujeres tras guerras, el cuidado de viudas y huérfanos y el tratamiento de la esterilidad."]),
   ("Derechos de las esposas", ["Cada esposa tiene sustento, vivienda y buen trato; debe haber justicia en el reparto y el sustento."]),
   ("Si teme la injusticia", ["Si sabe que será injusto o no puede, no debe casarse de nuevo; la injusticia está prohibida siempre."]),
   ("Injusticia prohibida", ["La poligamia sin justicia es opresión castigada; el Profeta advirtió al que se inclina injustamente."], ("Muslim", "Quien tiene dos esposas y se inclina a una vendrá el Día del Juicio con un lado inclinado.")),
  ],
  "qa": [
   ("¿La poligamia es deber o Sunna confirmada?", "No, es lícita para quien puede ser justo; el origen es una esposa."),
   ("¿Cuál es la condición de la poligamia?", "La justicia en sustento, reparto y trato; quien teme la injusticia se queda con una."),
   ("¿Cuál es el juicio de la poligamia sin justicia?", "Opresión prohibida y castigada; el Profeta advirtió contra la inclinación injusta."),
  ],
  "summary": "La poligamia es una concesión condicionada a la justicia y la capacidad, no una obligación; quien teme la injusticia debe quedarse con una."
 },
 "pt": {
  "title": "A poligamia e a justiça",
  "intro": "O Islã permitiu a poligamia com condição de justiça e capacidade, não como obrigação nem para a injustiça, mas como concessão para necessidades sociais.",
  "secs": [
   ("Permitida, não obrigatória", ["É lícita para quem pode ser justo; não é dever nem Sunna confirmada, e o princípio é uma só esposa."]),
   ("Condição de justiça", ["Os sábios concordam que a justiça é condição; quem teme não ser justo deve ficar com uma."], ("Corão 4:3", "Se temerdes não ser justos, uma só.")),
   ("Sabedoria da norma", ["Foi legislada por necessidades como a abundância de mulheres após guerras, o cuidado de viúvas e órfãos e o tratamento da esterilidade."]),
   ("Direitos das esposas", ["Cada esposa tem sustento, moradia e bom trato; deve haver justiça na repartição e no sustento."]),
   ("Se teme a injustiça", ["Se sabe que será injusto ou não pode, não deve casar de novo; a injustiça é proibida sempre."]),
   ("Injustiça proibida", ["A poligamia sem justiça é opressão castigada; o Profeta advertiu quem se inclina injustamente."], ("Muslim", "Quem tem duas esposas e se inclina a uma virá no Dia do Juízo com um lado inclinado.")),
  ],
  "qa": [
   ("A poligamia é dever ou Sunna confirmada?", "Não, é lícita para quem pode ser justo; o princípio é uma esposa."),
   ("Qual é a condição da poligamia?", "A justiça no sustento, na repartição e no trato; quem teme a injustiça fica com uma."),
   ("Qual o juízo da poligamia sem justiça?", "Opressão proibida e castigada; o Profeta advertiu contra a inclinação injusta."),
  ],
  "summary": "A poligamia é uma concessão condicionada à justiça e à capacidade, não uma obrigação; quem teme a injustiça deve ficar com uma."
 }
},
{
 "n": 26,
 "ar": {
  "title": "صلة الرحم",
  "intro": "صلة الرحم من أعظم القربات، وهي تعاهد الأقارب بالإحسان والزيارة والبر، وقد أمر الله بها وقرنها بتقواه، وحذر من قطعها.",
  "secs": [
   ("وجوبها", ["أمر الله بصلة الرحم وقرنها بتقواه، فهي فريضة على المسلم والمسلمة، وقطعها من كبائر الذنوب."], ("النساء 1", "واتقوا الله الذي تساءلون به والأرحام.")),
   ("معنى الصلة", ["الصلة تكون بالزيارة والسلام والهدية والاتصال والمساعدة، وتختلف بحسب الحاجة والقدرة والعرف."]),
   ("صلة من قطعك", ["من كمال الصلة أن تصل من قطعك، وتعطي من حرمك، وتعفو عمن ظلمك، فذلك أعلى درجات الإحسان."]),
   ("صلة الرحم بين النساء", ["تتواصل النساء مع أرحامهن بالزيارة والمكالمة والمساعدة، مع مراعاة الحجاب والحدود الشرعية."]),
   ("أثرها", ["صلة الرحم تجلب البركة في العمر والرزق، وتقوي الأسرة، وتقي من القطيعة والعداوة."], ("البخاري", "من أحب أن يبسط له في رزقه وينسأ له في أثره فليصل رحمه.")),
   ("صلة الرحم الكافر", ["تُصل الرحم غير المسلم بالإحسان والهدية والزيارة، ولا تجوز موافقته على الكفر، فالإحسان لا يعني الرضا بالمعصية."]),
  ],
  "qa": [
   ("ما حكم صلة الرحم؟", "واجبة، وقطعها من كبائر الذنوب."),
   ("كيف تكون صلة الرحم؟", "بالزيارة والسلام والهدية والاتصال والمساعدة بحسب الحاجة والقدرة."),
   ("هل تُصل الرحم غير المسلم؟", "نعم، بالإحسان والهدية والزيارة، دون موافقته على الكفر."),
  ],
  "summary": "صلة الرحم فريضة تجلب البركة وتقوي الأسرة، وتكون بالزيارة والإحسان، وتبلغ كمالها بصل من قطعك، وتشمل الرحم غير المسلم."
 },
 "es": {
  "title": "Mantener los lazos familiares",
  "intro": "Mantener los lazos familiares es una de las mayores obras de cercanía: cuidar a los parientes con bondad, visita y trato, ordenado por Dios junto a la piedad.",
  "secs": [
   ("Obligación", ["Dios ordenó mantener los lazos familiares junto a Su temor; es deber del musulmán y la musulmana, y cortarlos es pecado grave."], ("Corán 4:1", "Temed a Dios, por quien os pedís, y a los parientes.")),
   ("Significado", ["Se mantiene con visita, saludo, regalo, llamada y ayuda, según necesidad, capacidad y costumbre."]),
   ("Unir al que corta", ["La plenitud es unir al que corta, dar al que priva y perdonar al que oprime; es el grado más alto de bondad."]),
   ("Lazos entre mujeres", ["Las mujeres mantienen sus lazos con visitas, llamadas y ayuda, respetando el hiyab y los límites."]),
   ("Su efecto", ["Trae bendición en la vida y el sustento, fortalece la familia y previene la ruptura y la enemistad."], ("Bujari", "Quien desea que se amplíe su sustento y se prolongue su vida, que mantenga sus lazos.")),
   ("Lazos con el no musulmán", ["Se mantiene el lazo con el pariente no musulmán con bondad, regalo y visita, sin aprobar su incredulidad."]),
  ],
  "qa": [
   ("¿Cuál es el juicio de mantener los lazos?", "Obligatorio, y cortarlos es pecado grave."),
   ("¿Cómo se mantienen los lazos?", "Con visita, saludo, regalo, llamada y ayuda según necesidad y capacidad."),
   ("¿Se mantienen con el pariente no musulmán?", "Sí, con bondad, regalo y visita, sin aprobar su incredulidad."),
  ],
  "summary": "Mantener los lazos es deber que trae bendición y fortalece la familia; se hace con visita y bondad, llega a unir al que corta e incluye al pariente no musulmán."
 },
 "pt": {
  "title": "Manter os laços familiares",
  "intro": "Manter os laços familiares é uma das maiores obras de proximidade: cuidar dos parentes com bondade, visita e trato, ordenado por Deus junto à piedade.",
  "secs": [
   ("Obrigação", ["Deus ordenou manter os laços familiares junto ao Seu temor; é dever do muçulmano e da muçulmana, e cortá-los é pecado grave."], ("Corão 4:1", "Temei a Deus, por quem vos pedis, e aos parentes.")),
   ("Significado", ["Mantém-se com visita, saudação, presente, ligação e ajuda, conforme necessidade, capacidade e costume."]),
   ("Unir quem corta", ["A plenitude é unir quem corta, dar a quem priva e perdoar quem oprime; é o grau mais alto de bondade."]),
   ("Laços entre mulheres", ["As mulheres mantêm seus laços com visitas, ligações e ajuda, respeitando o hijab e os limites."]),
   ("Seu efeito", ["Traz bênção na vida e no sustento, fortalece a família e previne a ruptura e a inimizade."], ("Bujari", "Quem deseja que seu sustento se amplie e sua vida se prolongue, que mantenha seus laços.")),
   ("Laços com o não muçulmano", ["Mantém-se o laço com o parente não muçulmano com bondade, presente e visita, sem aprovar sua incredulidade."]),
  ],
  "qa": [
   ("Qual o juízo de manter os laços?", "Obrigatório, e cortá-los é pecado grave."),
   ("Como se mantêm os laços?", "Com visita, saudação, presente, ligação e ajuda conforme necessidade e capacidade."),
   ("Mantêm-se com o parente não muçulmano?", "Sim, com bondade, presente e visita, sem aprovar sua incredulidade."),
  ],
  "summary": "Manter os laços é dever que traz bênção e fortalece a família; faz-se com visita e bondade, chega a unir quem corta e inclui o parente não muçulmano."
 }
},
{
 "n": 27,
 "ar": {
  "title": "عمل المرأة في بيتها وقيمته",
  "intro": "البيت في الإسلام مسؤولية مشتركة، وعمل المرأة في بيتها ورعايتها لأسرتها عبادة عظيمة إذا احتسبت، وليس إلزامًا شرعيًا بكل خدمة البيت.",
  "secs": [
   ("مسؤولية مشتركة", ["البيت مسؤولية الزوجين، فالتعاون أساس السكن والمودة، ولا يصح تحميل المرأة كل الأعباء وحدها."]),
   ("عمل البيت عبادة", ["إذا احتسبت المرأة رعايتها لبيتها وأولادها عند الله صار عملها عبادة، ويثاب عليها كما يثاب على الصلاة."]),
   ("لا إلزام بكل الخدمة", ["لا يجب شرعًا على المرأة خدمة البيت كلها، بل تشارك بحسب قدرتها، ولها أن تطلب الإعانة."]),
   ("التعاون النبوي", ["كان النبي ﷺ يخدم نفسه ويخصف نعله ويخيط ثوبه، فالتعاون في البيت سنة نبوية."]),
   ("أثر رعاية البيت", ["رعاية البيت تنتج جيلًا صالحًا وأسرة مستقرة، وهي من أعظم الأعمال أثرًا في المجتمع."]),
   ("التوازن", ["إذا عملت المرأة خارج البيت فلا يجوز أن تُحمّل كل أعباء البيت وحدها، بل يُوزّع العمل بالعدل والتراضي."]),
  ],
  "qa": [
   ("هل عمل المرأة في بيتها عبادة؟", "نعم، إذا احتسبت رعاية بيتها وأولادها عند الله صار عبادة."),
   ("هل يجب على المرأة خدمة البيت كلها؟", "لا يجب شرعًا كل الخدمة، بل تشارك بحسب قدرتها."),
   ("كيف كان النبي ﷺ يعين في بيته؟", "كان يخدم نفسه ويخصف نعله ويخيط ثوبه، فالتعاون سنة نبوية."),
  ],
  "summary": "البيت مسؤولية مشتركة، وعمل المرأة فيه عبادة إذا احتسبت، ولا يجب عليها كل الخدمة، والتعاون سنة نبوية."
 },
 "es": {
  "title": "El trabajo de la mujer en su casa y su valor",
  "intro": "El hogar en el Islam es responsabilidad compartida; el trabajo de la mujer en su casa y el cuidado de su familia es gran adoración si lo busca de Dios, y no está obligada a todo el servicio.",
  "secs": [
   ("Responsabilidad compartida", ["El hogar es responsabilidad de ambos cónyuges; la cooperación es base del sosiego y el afecto."]),
   ("Adoración", ["Si la mujer busca con el cuidado de su hogar e hijos la recompensa de Dios, su trabajo es adoración."]),
   ("No obligación de todo", ["No está obligada por ley a todo el servicio de la casa; colabora según su capacidad y puede pedir ayuda."]),
   ("Cooperación profética", ["El Profeta servía en su casa, remendaba su sandalia y cosía su ropa; cooperar es Sunna."]),
   ("Efecto", ["El cuidado del hogar produce una generación recta y una familia estable, gran impacto social."]),
   ("Equilibrio", ["Si trabaja fuera, no se le debe cargar todo el hogar; se reparte con justicia y acuerdo."]),
  ],
  "qa": [
   ("¿Es adoración el trabajo de la mujer en casa?", "Sí, si busca con el cuidado de su hogar e hijos la recompensa de Dios."),
   ("¿Está obligada a todo el servicio de la casa?", "No por ley; colabora según su capacidad."),
   ("¿Cómo ayudaba el Profeta en casa?", "Servía en su casa, remendaba su sandalia y cosía su ropa."),
  ],
  "summary": "El hogar es responsabilidad compartida; el trabajo de la mujer en él es adoración si lo busca de Dios, no está obligada a todo el servicio y la cooperación es Sunna."
 },
 "pt": {
  "title": "O trabalho da mulher em sua casa e seu valor",
  "intro": "O lar no Islã é responsabilidade partilhada; o trabalho da mulher em sua casa e o cuidado da família é grande adoração se busca Deus, e não é obrigada a todo o serviço.",
  "secs": [
   ("Responsabilidade partilhada", ["O lar é responsabilidade de ambos os cônjuges; a cooperação é base do sossego e do afeto."]),
   ("Adoração", ["Se a mulher busca com o cuidado de seu lar e filhos a recompensa de Deus, seu trabalho é adoração."]),
   ("Não obrigação de tudo", ["Não é obrigada por lei a todo o serviço da casa; colabora conforme sua capacidade e pode pedir ajuda."]),
   ("Cooperação profética", ["O Profeta servia em sua casa, remendava sua sandália e costurava sua roupa; cooperar é Sunna."]),
   ("Efeito", ["O cuidado do lar produz uma geração reta e uma família estável, grande impacto social."]),
   ("Equilíbrio", ["Se trabalha fora, não se lhe deve carregar todo o lar; reparte-se com justiça e acordo."]),
  ],
  "qa": [
   ("O trabalho da mulher em casa é adoração?", "Sim, se busca com o cuidado do lar e dos filhos a recompensa de Deus."),
   ("É obrigada a todo o serviço da casa?", "Não por lei; colabora conforme sua capacidade."),
   ("Como o Profeta ajudava em casa?", "Servia em sua casa, remendava sua sandália e costurava sua roupa."),
  ],
  "summary": "O lar é responsabilidade partilhada; o trabalho da mulher nele é adoração se busca Deus, não é obrigada a todo o serviço e a cooperação é Sunna."
 }
},
{
 "n": 28,
 "ar": {
  "title": "المرأة والدعوة إلى الله",
  "intro": "الدعوة إلى الله مسؤولية الرجال والنساء، وقد شاركت المرأة في الدعوة في صدر الإسلام: دعوة النساء وتعليمهن وتربية الأجيال، مع الحكمة والضوابط.",
  "secs": [
   ("أصل المسؤولية", ["المؤمنون والمؤمنات أولياء بعض، يأمرون بالمعروف وينهون عن المنكر، فالدعوة ليست خاصة بالرجال."], ("التوبة 71", "والمؤمنون والمؤمنات بعضهم أولياء بعض يأمرون بالمعروف وينهون عن المنكر.")),
   ("دعوة النساء", ["الأصل أن تدعو المرأة النساء، فذلك أقرب إلى الحشمة والحياء، وقد كانت عائشة وأم سلمة تعلمان النساء."]),
   ("الأسرة أولًا", ["أول ميادين دعوة المرأة بيتها: تربية أبنائها وتعليمهم الأخلاق والصلاة، فهي مدرسة الأسرة."]),
   ("الحكمة والموعظة", ["تكون الدعوة بالحكمة والموعظة الحسنة والرفق، لا بالتعنيف ولا بالإلزام، فالنبي ﷺ كان رحيمًا."], ("النحل 125", "ادع إلى سبيل ربك بالحكمة والموعظة الحسنة.")),
   ("نماذج", ["عائشة روت العلم وعلّمته، وأم سلمة أشارت في الحديبية، وسمية ونساء صبرن على الأذى في الدعوة."]),
   ("الضوابط", ["تلتزم الداعية بالحجاب وعدم الخلوة والأخلاق، وتوازن بين الدعوة وأسرتها وبيتها."]),
  ],
  "qa": [
   ("هل الدعوة إلى الله خاصة بالرجال؟", "لا، هي مسؤولية المؤمنين والمؤمنات جميعًا."),
   ("ما أول ميدان لدعوة المرأة؟", "بيتها وأسرتها، بتربية أبنائها وتعليمهم الأخلاق والصلاة."),
   ("ما ضوابط دعوة المرأة؟", "الحجاب، وعدم الخلوة المحرمة، والأخلاق، والتوازن بين الدعوة والأسرة."),
  ],
  "summary": "الدعوة مسؤولية مشتركة، والمرأة شاركت فيها في صدر الإسلام، وأول ميدانها أسرتها، مع الحكمة والرفق والضوابط الشرعية."
 },
 "es": {
  "title": "La mujer y la llamada a Dios",
  "intro": "La llamada a Dios es responsabilidad de hombres y mujeres; la mujer participó en la primera época: llamando a mujeres, enseñando y educando generaciones, con sabiduría y límites.",
  "secs": [
   ("Base de la responsabilidad", ["Los creyentes y creyentes son aliados: ordenan el bien y prohíben el mal; la llamada no es solo de los hombres."], ("Corán 9:71", "Los creyentes y las creyentes son aliados; ordenan el bien y prohíben el mal.")),
   ("Llamar a las mujeres", ["Lo natural es que la mujer llame a las mujeres, más cercano al pudor; Aisha y Umm Salama enseñaban a mujeres."]),
   ("La familia primero", ["El primer campo es su hogar: educar a sus hijos en ética y oración; es la escuela de la familia."]),
   ("Sabiduría y buena exhortación", ["Se llama con sabiduría, buena exhortación y ternura, no con dureza ni imposición; el Profeta era misericordioso."], ("Corán 16:125", "Llama al camino de tu Señor con sabiduría y buena exhortación.")),
   ("Modelos", ["Aisha transmitió y enseñó ciencia, Umm Salama opinó en Hudaybiyya, y Sumayya y otras sufrieron con paciencia."]),
   ("Límites", ["La predicadora guarda el hiyab, evita la soledad ilícita, cuida la ética y equilibra la llamada con su familia."]),
  ],
  "qa": [
   ("¿La llamada a Dios es solo de los hombres?", "No, es responsabilidad de creyentes y creyentes por igual."),
   ("¿Cuál es el primer campo de la mujer?", "Su hogar y familia, educando a sus hijos en ética y oración."),
   ("¿Qué límites tiene la predicadora?", "Hiyab, evitar la soledad ilícita, ética y equilibrio con la familia."),
  ],
  "summary": "La llamada es responsabilidad común; la mujer participó en la primera época, su primer campo es su familia, con sabiduría, ternura y límites."
 },
 "pt": {
  "title": "A mulher e o chamado a Deus",
  "intro": "O chamado a Deus é responsabilidade de homens e mulheres; a mulher participou na primeira época: chamando mulheres, ensinando e educando gerações, com sabedoria e limites.",
  "secs": [
   ("Base da responsabilidade", ["Os crentes e crentes são aliados: ordenam o bem e proíbem o mal; o chamado não é só dos homens."], ("Corão 9:71", "Os crentes e as crentes são aliados; ordenam o bem e proíbem o mal.")),
   ("Chamar as mulheres", ["O natural é que a mulher chame as mulheres, mais próximo do pudor; Aisha e Umm Salama ensinavam mulheres."]),
   ("A família primeiro", ["O primeiro campo é seu lar: educar seus filhos em ética e oração; é a escola da família."]),
   ("Sabedoria e boa exortação", ["Chama-se com sabedoria, boa exortação e ternura, não com dureza nem imposição; o Profeta era misericordioso."], ("Corão 16:125", "Chama ao caminho de teu Senhor com sabedoria e boa exortação.")),
   ("Modelos", ["Aisha transmitiu e ensinou ciência, Umm Salama opinou em Hudaybiyya, e Sumayya e outras sofreram com paciência."]),
   ("Limites", ["A pregadora guarda o hijab, evita a solidão ilícita, cuida da ética e equilibra o chamado com sua família."]),
  ],
  "qa": [
   ("O chamado a Deus é só dos homens?", "Não, é responsabilidade de crentes e crentes igualmente."),
   ("Qual é o primeiro campo da mulher?", "Seu lar e família, educando seus filhos em ética e oração."),
   ("Que limites tem a pregadora?", "Hijab, evitar a solidão ilícita, ética e equilíbrio com a família."),
  ],
  "summary": "O chamado é responsabilidade comum; a mulher participou na primeira época, seu primeiro campo é sua família, com sabedoria, ternura e limites."
 }
},
{
 "n": 29,
 "ar": {
  "title": "أحكام الطهارة والصلاة للمرأة",
  "intro": "للمرأة أحكام خاصة في الطهارة والصلاة تراعي طبيعتها في الحيض والنفاس والاستحاضة، وهي رخص وتيسير من الله لا نقص في الدين.",
  "secs": [
   ("الحيض", ["الحيض يمنع الصلاة والصيام والصوم الواجب، لكنها تقضي الصيام ولا تقضي الصلاة، ولا يجوز الصوم في الحيض."], ("مسلم", "أليست إذا حاضت لم تصل ولم تصم؟ قلن بلى.")),
   ("النفاس", ["النفاس دم بعد الولادة، وحكمه كالحيض في منع الصلاة والصوم، وينتهي بانقطاع الدم أو بأربعين يومًا عند جمهور الفقهاء."]),
   ("الطهارة والغسل", ["تغتسل المرأة بعد انقطاع الحيض والنفاس، والغسل واجب للصلاة والصيام والطواف، ويجوز تأخيره حتى وقت الحاجة."]),
   ("الاستحاضة", ["إذا استمر الدم بعد الحيض فهو استحاضة، فتغسل وتتوضأ لكل صلاة وتصلي، ولا تترك الصلاة بسببه."]),
   ("الحجاب في الصلاة", ["تصلي المرأة في حجابها الساتر لجميع بدنها عدا الوجه والكفين، فإن انكشف شيء بطلت الصلاة عند القدرة."]),
   ("السفر والصلاة", ["تصلي المرأة في السفر قصرًا وجمعًا كما يصلي الرجل، وتراعي أحكام الطهارة والحجاب في الطريق."]),
  ],
  "qa": [
   ("هل تقضي المرأة الصلاة في الحيض؟", "لا تقضي الصلاة، وتقضي الصوم الواجب فقط."),
   ("ما مدة النفاس؟", "ينتهي بانقطاع الدم، أو بأربعين يومًا عند جمهور الفقهاء."),
   ("كيف تصلي المستحاضة؟", "تغسل وتتوضأ لكل صلاة وتصلي، ولا تترك الصلاة بسبب الدم."),
  ],
  "summary": "أحكام الطهارة والصلاة للمرأة رخص وتيسير، فالحائض تترك الصلاة وتقضي الصوم، والمستحاضة تصلي، والغسل شرط بعد انقطاع الدم."
 },
 "es": {
  "title": "Normas de pureza y oración para la mujer",
  "intro": "La mujer tiene normas propias de pureza y oración que consideran su naturaleza en menstruación, posparto y sangrado continuo; son facilidades de Dios, no defecto.",
  "secs": [
   ("La menstruación", ["Impide la oración y el ayuno obligatorio; recupera el ayuno pero no la oración, y no ayuna durante ella."], ("Muslim", "¿No es cierto que cuando menstrúa no reza ni ayuna? Dijeron: sí.")),
   ("El posparto", ["Es la sangre tras el parto, como la menstruación en impedir oración y ayuno; termina al cesar o a los cuarenta días según la mayoría."]),
   ("Pureza y baño", ["Se baña tras cesar la menstruación o el posparto; el baño es obligatorio para oración, ayuno y circunvalación."]),
   ("Sangrado continuo", ["Si la sangre continúa tras la menstruación es istihada: se lava, hace ablución para cada oración y reza."]),
   ("Vestimenta en la oración", ["Reza cubriendo todo el cuerpo salvo rostro y manos; si se descubre algo, la oración se invalida pudiendo evitarlo."]),
   ("Viaje y oración", ["Reza en viaje acortando y uniendo como el hombre, cuidando pureza y vestimenta en el camino."]),
  ],
  "qa": [
   ("¿Recupera la mujer la oración de la menstruación?", "No recupera la oración, solo el ayuno obligatorio."),
   ("¿Cuánto dura el posparto?", "Termina al cesar la sangre, o a los cuarenta días según la mayoría."),
   ("¿Cómo reza la de sangrado continuo?", "Se lava, hace ablución para cada oración y reza, sin abandonar la oración."),
  ],
  "summary": "Las normas de pureza y oración de la mujer son facilidades: la menstruante deja oración y recupera ayuno, la de sangrado continuo reza, y el baño es condición tras el cese."
 },
 "pt": {
  "title": "Normas de pureza e oração para a mulher",
  "intro": "A mulher tem normas próprias de pureza e oração que consideram sua natureza na menstruação, pós-parto e sangramento contínuo; são facilidades de Deus, não defeito.",
  "secs": [
   ("A menstruação", ["Impede a oração e o jejum obrigatório; recupera o jejum mas não a oração, e não jejua durante ela."], ("Muslim", "Não é verdade que quando menstrua não reza nem jejua? Disseram: sim.")),
   ("O pós-parto", ["É o sangue após o parto, como a menstruação em impedir oração e jejum; termina ao cessar ou aos quarenta dias segundo a maioria."]),
   ("Pureza e banho", ["Toma banho após cessar a menstruação ou o pós-parto; o banho é obrigatório para oração, jejum e circunvolução."]),
   ("Sangramento contínuo", ["Se o sangue continua após a menstruação é istihada: lava-se, faz ablução para cada oração e reza."]),
   ("Vestimenta na oração", ["Reza cobrindo todo o corpo salvo rosto e mãos; se algo se descobre, a oração se invalida podendo evitá-lo."]),
   ("Viagem e oração", ["Reza em viagem encurtando e juntando como o homem, cuidando pureza e vestimenta no caminho."]),
  ],
  "qa": [
   ("A mulher recupera a oração da menstruação?", "Não recupera a oração, apenas o jejum obrigatório."),
   ("Quanto dura o pós-parto?", "Termina ao cessar o sangue, ou aos quarenta dias segundo a maioria."),
   ("Como reza a de sangramento contínuo?", "Lava-se, faz ablução para cada oração e reza, sem abandonar a oração."),
  ],
  "summary": "As normas de pureza e oração da mulher são facilidades: a menstruada deixa oração e recupera jejum, a de sangramento contínuo reza, e o banho é condição após o cesse."
 }
},
{
 "n": 30,
 "ar": {
  "title": "مراجعة المحطة الأولى",
  "intro": "بعد ثلاثين درسًا، نراجع أسس مكانة المرأة في الإسلام: التكريم الإلهي، والحقوق في الأسرة والمال والعلم، والقدوات الصالحات، والمنهج الوسط.",
  "secs": [
   ("التكريم والإنسانية", ["المرأة والرجل من نفس واحدة، والكرامة للإنسان كله، والتفاضل بالتقوى لا بالجنس."]),
   ("الحقوق المالية", ["لها ذمة مالية مستقلة، ومهر وميراث وتملك وتصرف، ولا يجوز لأحد أخذ مالها بغير رضاها."]),
   ("الأسرة", ["الزواج ميثاق مبني على الرضا والمهر والعدل، ولكل من الزوجين حقوق وعليه واجبات، والقوامة رعاية."]),
   ("العلم والعمل", ["طلب العلم فريضة، والعمل المشروع حق، مع ضوابط الحجاب والأخلاق والتوازن مع البيت."]),
   ("القدوات", ["مريم وآسية وخديجة وفاطمة وهاجر وسارة قدوات في الإيمان والصبر والثبات."]),
   ("المنهج الوسط", ["الإسلام لا يظلم المرأة ولا يطلقها بلا مسؤولية، بل يوازن بين الحقوق والواجبات، ويردّ العادات المخالفة للشرع."]),
  ],
  "qa": [
   ("ما أساس كرامة المرأة في الإسلام؟", "الإنسانية والتقوى، لا الجنس ولا العرق ولا النسب."),
   ("ما أهم حقوقها المالية؟", "الذمة المالية المستقلة، والمهر، والميراث، والتملك والتصرف."),
   ("ما منهج الإسلام في شؤون المرأة؟", "منهج وسط يوازن بين الحقوق والواجبات ويردّ العادات الظالمة."),
  ],
  "summary": "المرأة في الإسلام مكرمة إنسانيًا، ذات حقوق مالية وأسرية وعلمية، لها قدوات صالحات، والمنهج وسط لا ظلم فيه ولا تفريط."
 },
 "es": {
  "title": "Repaso de la primera etapa",
  "intro": "Tras treinta lecciones repasamos las bases del lugar de la mujer en el Islam: el honor divino, los derechos familiares, económicos y educativos, los modelos y la vía media.",
  "secs": [
   ("Honor y humanidad", ["Hombre y mujer vienen de un solo ser; la dignidad es humana y la preferencia es por la piedad, no por el sexo."]),
   ("Derechos económicos", ["Tiene independencia económica, dote, herencia, propiedad y disposición, sin que nadie tome su dinero sin su agrado."]),
   ("La familia", ["El matrimonio es pacto basado en consentimiento, dote y justicia; cada cónyuge tiene derechos y deberes, y la autoridad es cuidado."]),
   ("Saber y trabajo", ["Buscar el saber es deber y el trabajo lícito es derecho, con hiyab, ética y equilibrio con el hogar."]),
   ("Modelos", ["Maryam, Asiya, Jadiya, Fátima, Hagar y Sara son modelos de fe, paciencia y firmeza."]),
   ("Vía media", ["El Islam no oprime a la mujer ni la libera sin responsabilidad; equilibra derechos y deberes y rechaza costumbres contrarias."]),
  ],
  "qa": [
   ("¿Cuál es la base de la dignidad de la mujer?", "La humanidad y la piedad, no el sexo, la raza ni el linaje."),
   ("¿Cuáles son sus derechos económicos?", "Independencia económica, dote, herencia, propiedad y disposición."),
   ("¿Cuál es el método del Islam?", "Una vía media que equilibra derechos y deberes y rechaza las costumbres injustas."),
  ],
  "summary": "La mujer en el Islam es honrada como ser humano, con derechos económicos, familiares y educativos, modelos rectos y una vía media sin opresión ni exceso."
 },
 "pt": {
  "title": "Revisão da primeira etapa",
  "intro": "Após trinta lições revisamos as bases do lugar da mulher no Islã: a honra divina, os direitos familiares, econômicos e educativos, os modelos e a via média.",
  "secs": [
   ("Honra e humanidade", ["Homem e mulher vêm de uma só alma; a dignidade é humana e a preferência é pela piedade, não pelo sexo."]),
   ("Direitos econômicos", ["Tem independência econômica, dote, herança, propriedade e disposição, sem que ninguém tome seu dinheiro sem seu agrado."]),
   ("A família", ["O casamento é pacto baseado em consentimento, dote e justiça; cada cônjuge tem direitos e deveres, e a autoridade é cuidado."]),
   ("Saber e trabalho", ["Buscar o saber é dever e o trabalho lícito é direito, com hijab, ética e equilíbrio com o lar."]),
   ("Modelos", ["Maryam, Asiya, Khadija, Fátima, Hagar e Sara são modelos de fé, paciência e firmeza."]),
   ("Via média", ["O Islã não oprime a mulher nem a liberta sem responsabilidade; equilibra direitos e deveres e rejeita costumes contrários."]),
  ],
  "qa": [
   ("Qual é a base da dignidade da mulher?", "A humanidade e a piedade, não o sexo, a raça nem a linhagem."),
   ("Quais são seus direitos econômicos?", "Independência econômica, dote, herança, propriedade e disposição."),
   ("Qual é o método do Islã?", "Uma via média que equilibra direitos e deveres e rejeita os costumes injustos."),
  ],
  "summary": "A mulher no Islã é honrada como ser humano, com direitos econômicos, familiares e educativos, modelos retos e uma via média sem opressão nem excesso."
 }
},
]
