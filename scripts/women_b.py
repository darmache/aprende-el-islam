# -*- coding: utf-8 -*-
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
 "n": 3,
 "ar": {
  "title": "المرأة قبل الإسلام وبعده",
  "intro": "عاشت المرأة في الجاهلية تحت ظلم كثير: وأد البنات، والإكراه على النكاح، والحرمان من الميراث. فجاء الإسلام فحرّرها وأعاد لها حقها في الحياة والتعليم والمال والاختيار.",
  "secs": [
   ("وأد البنات", ["كان بعض العرب يدفنون بناتهم أحياء خوفًا من العار والفقر، فحرّم القرآن ذلك وعدّه جريمة عظيمة."], ("التكوير 8-9", "وإذا الموؤودة سئلت بأي ذنب قتلت.")),
   ("الإكراه على النكاح", ["كانت المرأة تُورّث كالمال أو تُزوّج بغير رضاها، فقرر الإسلام أن لا نكاح إلا برضاها."]),
   ("الحرمان من الميراث", ["كان الميراث للذكور فقط، فأثبت الإسلام للمرأة نصيبًا مفروضًا لا يجوز حرمانها منه."]),
   ("الحرمان من العلم", ["كان تعليم النساء مهملًا، فصار طلب العلم في الإسلام حقًّا وفريضة على الجنسين."]),
   ("بعد الإسلام", ["أصبحت المرأة شريكة في بناء الأسرة والمجتمع، وأمًّا للمؤمنين، وعالمة ومعلّمة، وصاحبة رأي ومشورة."]),
   ("نماذج التغيير", ["خديجة تاجرة، وعائشة عالمة، وأسماء بطلة، وسمية أول شهيدة، فهنّ دليل على ما أحدثه الإسلام."]),
  ],
  "qa": [
   ("ماذا كان موقف الجاهلية من البنات؟", "كان بعضهم يئد البنات خوفًا من العار والفقر، وقد حرّم القرآن ذلك."),
   ("هل كانت المرأة تُزوّج بغير رضاها في الجاهلية؟", "نعم، وكانت تُورّث كالمال، فأبطل الإسلام ذلك واشترط الرضا."),
   ("ما أثر الإسلام على تعليم المرأة؟", "جعل طلب العلم حقًّا وفريضة، وظهرت عالمات ومحدّثات في صدر الإسلام."),
  ],
  "summary": "الإسلام نقل المرأة من ظلم الجاهلية إلى كرامة التشريع، فأثبت حقها في الحياة والرضا والميراث والعلم والمشاركة."
 },
 "es": {
  "title": "La mujer antes y después del Islam",
  "intro": "En la época preislámica la mujer sufría el entierro de las niñas, el matrimonio forzado y la privación de la herencia. El Islam la liberó y le devolvió la vida, la educación, el dinero y la elección.",
  "secs": [
   ("El entierro de las niñas", ["Algunos árabes enterraban vivas a sus hijas por miedo a la vergüenza y la pobreza, y el Corán lo prohibió."], ("Corán 81:8-9", "Cuando se pregunte a la niña enterrada por qué fue matada.")),
   ("El matrimonio forzado", ["La mujer era heredada como un bien o casada sin su consentimiento, y el Islam estableció que no hay matrimonio sin su aceptación."]),
   ("La privación de la herencia", ["La herencia era solo para los varones, y el Islam asignó a la mujer una parte obligatoria."]),
   ("La privación del saber", ["La educación de las mujeres era descuidada, y en el Islam pedir conocimiento es un derecho y un deber para ambos sexos."]),
   ("Después del Islam", ["La mujer pasó a ser socia en la familia y la sociedad, madre de los creyentes, sabia y maestra, con opinión y consulta."]),
   ("Modelos del cambio", ["Jadiya comerciante, Aisha sabia, Asma valiente y Sumayya primera mártir, prueba de lo que trajo el Islam."]),
  ],
  "qa": [
   ("¿Cuál era la actitud preislámica hacia las niñas?", "Algunos enterraban vivas a sus hijas por miedo a la vergüenza y la pobreza, y el Corán lo prohibió."),
   ("¿Se casaba a la mujer sin su consentimiento?", "Sí, y era heredada como un bien; el Islam lo anuló y exigió su consentimiento."),
   ("¿Qué efecto tuvo el Islam en la educación de la mujer?", "Hizo del saber un derecho y un deber, y surgieron sabias y transmisoras de hadiz."),
  ],
  "summary": "El Islam llevó a la mujer de la opresión preislámica a la dignidad de la ley, afirmando su derecho a la vida, el consentimiento, la herencia, el saber y la participación."
 },
 "pt": {
  "title": "A mulher antes e depois do Islã",
  "intro": "Na época pré-islâmica a mulher sofria o enterro das meninas, o casamento forçado e a privação da herança. O Islã a libertou e devolveu a vida, a educação, o dinheiro e a escolha.",
  "secs": [
   ("O enterro das meninas", ["Alguns árabes enterravam vivas suas filhas por medo da vergonha e da pobreza, e o Corão proibiu isso."], ("Corão 81:8-9", "Quando se perguntar à menina enterrada por que foi morta.")),
   ("O casamento forçado", ["A mulher era herdada como um bem ou casada sem seu consentimento, e o Islã estabeleceu que não há casamento sem sua aceitação."]),
   ("A privação da herança", ["A herança era só para os varões, e o Islã atribuiu à mulher uma parte obrigatória."]),
   ("A privação do saber", ["A educação das mulheres era negligenciada, e no Islã buscar conhecimento é direito e dever para ambos os sexos."]),
   ("Depois do Islã", ["A mulher passou a ser sócia na família e na sociedade, mãe dos crentes, sábia e mestra, com opinião e consulta."]),
   ("Modelos da mudança", ["Khadija comerciante, Aisha sábia, Asma valente e Sumayya primeira mártir, prova do que o Islã trouxe."]),
  ],
  "qa": [
   ("Qual era a atitude pré-islâmica para com as meninas?", "Alguns enterravam vivas suas filhas por medo da vergonha e da pobreza, e o Corão proibiu isso."),
   ("A mulher era casada sem consentimento?", "Sim, e era herdada como um bem; o Islã anulou isso e exigiu seu consentimento."),
   ("Que efeito teve o Islã na educação da mulher?", "Fez do saber um direito e um dever, e surgiram sábias e transmissoras de hadiz."),
  ],
  "summary": "O Islã levou a mulher da opressão pré-islâmica à dignidade da lei, afirmando seu direito à vida, ao consentimento, à herança, ao saber e à participação."
 }
},
{
 "n": 4,
 "ar": {
  "title": "المساواة في التكليف والجزاء",
  "intro": "سوّى الإسلام بين الرجل والمرأة في أصل الإنسانية، وفي التكليف بالعبادة، وفي الجزاء على العمل الصالح، والفروق الفقهية بينهما تعود إلى طبيعة التكوين لا إلى نقص في الكرامة.",
  "secs": [
   ("وحدة الأصل", ["الرجل والمرأة من نفس واحدة، فلا فضل لأحدهما على الآخر إلا بالتقوى والعمل الصالح."]),
   ("الجزاء الأخروي", ["وعد الله الذكر والأنثى بالمغفرة والأجر نفسه مقابل الإيمان والعمل الصالح."], ("النحل 97", "من عمل صالحًا من ذكر أو أنثى وهو مؤمن فلنحيينه حياة طيبة.")),
   ("التكليف بالعبادة", ["الصلاة والصيام والزكاة والحج واجبة على الجنسين، مع رخص خاصة بالمرأة في الحيض والنفاس والحمل."]),
   ("طلب العلم", ["العلم فريضة على كل مسلم ومسلمة، ولا يقتصر على الرجال دون النساء."]),
   ("الفروق الفقهية", ["بعض الأحكام كالإعفاء من الصيام في الحيض أو النفقة على الزوج تناسب التكوين، ولا تعني تفضيلًا أو انتقاصًا."]),
   ("العدل في المعاملة", ["أمر الله بالعدل بين الأبناء وبين الزوجات، وحرّم الظلم مهما كان جنس الفاعل أو المفعول."]),
  ],
  "qa": [
   ("ما معنى المساواة في التكليف؟", "أن الرجال والنساء مخاطبون بالعبادة والعمل الصالح والجزاء على حد سواء."),
   ("لماذا توجد فروق فقهية بين الرجل والمرأة؟", "لأنها تراعي طبيعة التكوين كالحمل والحيض، ولا تعني نقصًا في الكرامة."),
   ("هل الأجر عند الله يتفاوت بحسب الجنس؟", "لا، الأجر بحسب الإيمان والعمل، قال تعالى: من عمل صالحًا من ذكر أو أنثى وهو مؤمن."),
  ],
  "summary": "الإسلام يسوّي بين الجنسين في الإنسانية والتكليف والجزاء، وتُفهم الفروق الفقهية في سياق طبيعة التكوين لا التفضيل."
 },
 "es": {
  "title": "Igualdad en la responsabilidad y la recompensa",
  "intro": "El Islam igualó al hombre y a la mujer en su humanidad, en la obligación de adorar y en la recompensa por la obra recta; las diferencias jurídicas responden a la naturaleza, no a una menor dignidad.",
  "secs": [
   ("Unidad de origen", ["El hombre y la mujer vienen de un solo ser; no hay preferencia sino por la piedad y la obra recta."]),
   ("Recompensa en el Más Allá", ["Dios prometió a varones y mujeres el mismo perdón y premio por la fe y la obra recta."], ("Corán 16:97", "Quien obre rectamente, sea varón o mujer, y sea creyente, le daremos vida buena.")),
   ("La obligación de adorar", ["Oración, ayuno, limosna y peregrinación obligan a ambos, con facilidades para la mujer en menstruación, posparto y embarazo."]),
   ("Buscar el saber", ["El conocimiento es deber de todo musulmán y musulmana, y no se limita a los hombres."]),
   ("Diferencias jurídicas", ["Normas como la dispensa del ayuno o el sustento del esposo responden a la naturaleza y no implican superioridad ni defecto."]),
   ("Justicia en el trato", ["Dios ordenó la justicia entre los hijos y entre las esposas, y prohibió la opresión venga de quien venga."]),
  ],
  "qa": [
   ("¿Qué significa igualdad en la responsabilidad?", "Que hombres y mujeres son llamados por igual a la adoración, la obra recta y la recompensa."),
   ("¿Por qué hay diferencias jurídicas?", "Porque consideran la naturaleza como el embarazo y la menstruación, sin menoscabo de la dignidad."),
   ("¿Varía la recompensa según el sexo?", "No, depende de la fe y la obra: quien obre rectamente, varón o mujer, será recompensado."),
  ],
  "summary": "El Islam iguala a ambos sexos en humanidad, responsabilidad y recompensa, y las diferencias jurídicas se entienden en el marco de la naturaleza, no de la preferencia."
 },
 "pt": {
  "title": "Igualdade na responsabilidade e na recompensa",
  "intro": "O Islã igualou o homem e a mulher na humanidade, na obrigação de adorar e na recompensa pela obra reta; as diferenças jurídicas respondem à natureza, não a uma menor dignidade.",
  "secs": [
   ("Unidade de origem", ["O homem e a mulher vêm de uma só alma; não há preferência senão pela piedade e pela obra reta."]),
   ("Recompensa no Além", ["Deus prometeu a homens e mulheres o mesmo perdão e prêmio pela fé e pela obra reta."], ("Corão 16:97", "Quem obrar retamente, seja homem ou mulher, e for crente, daremos vida boa.")),
   ("A obrigação de adorar", ["Oração, jejum, caridade e peregrinação obrigam a ambos, com facilidades para a mulher na menstruação, pós-parto e gravidez."]),
   ("Buscar o saber", ["O conhecimento é dever de todo muçulmano e muçulmana, e não se limita aos homens."]),
   ("Diferenças jurídicas", ["Normas como a dispensa do jejum ou o sustento do esposo respondem à natureza e não implicam superioridade nem defeito."]),
   ("Justiça no trato", ["Deus ordenou a justiça entre os filhos e entre as esposas, e proibiu a opressão venha de quem vier."]),
  ],
  "qa": [
   ("O que significa igualdade na responsabilidade?", "Que homens e mulheres são chamados igualmente à adoração, à obra reta e à recompensa."),
   ("Por que há diferenças jurídicas?", "Porque consideram a natureza como a gravidez e a menstruação, sem menosprezo da dignidade."),
   ("A recompensa varia conforme o sexo?", "Não, depende da fé e da obra: quem obrar retamente, homem ou mulher, será recompensado."),
  ],
  "summary": "O Islã iguala ambos os sexos na humanidade, responsabilidade e recompensa, e as diferenças jurídicas se entendem no marco da natureza, não da preferência."
 }
},
{
 "n": 5,
 "ar": {
  "title": "حق المرأة في طلب العلم",
  "intro": "العلم في الإسلام فريضة على كل مسلم، رجلًا كان أو امرأة، وقد برزت في صدر الإسلام عالمات ومحدّثات، وكان النبي ﷺ يخصّ النساء بمجالس التعليم ويأمر بالرفق بهنّ.",
  "secs": [
   ("فرضية العلم", ["طلب العلم الشرعي والنافع فريضة على كل مسلم ومسلمة، فالبنت كالابن في وجوب التعلم."]),
   ("نساء الصحابة", ["روت عائشة كثيرًا من حديث النبي ﷺ، وكان كبار الصحابة يرجعون إليها في الفتوى."], ("البخاري", "كان أصحاب رسول الله ﷺ يسألون عائشة عن الفتوى.")),
   ("مجالس التعليم", ["خصص النبي ﷺ يومًا للنساء يعظهنّ فيه، وحثّ الأزواج على تعليم أهليهم."]),
   ("التعليم في الأسرة", ["الأسرة مسؤولة عن تعليم البنت القرآن والأخلاق والعلوم النافعة، فلا يجوز إهمالها."]),
   ("العلوم النافعة", ["التعليم لا يقتصر على الدين، بل يشمل الطب والهندسة والتعليم والحرف التي تنفع المجتمع."]),
   ("الأثر", ["المرأة العالمة تكون أمًّا مربّية ومعلّمة لأبنائها، فينتشر أثرها في أجيال كثيرة."]),
  ],
  "qa": [
   ("هل طلب العلم خاص بالرجال؟", "لا، هو فريضة على كل مسلم ومسلمة، والبنت كالابن في وجوبه."),
   ("اذكر عالمة من نساء الصحابة.", "عائشة رضي الله عنها، روت كثيرًا من الحديث ورجع إليها كبار الصحابة في الفتوى."),
   ("هل يقتصر التعليم على العلوم الشرعية؟", "لا، يشمل كل علم نافع كالطب والهندسة والتعليم والحرف."),
  ],
  "summary": "الإسلام يوجب العلم على الجنسين، وقد أثبتت نساء الصحابة قدرة المرأة على العلم والفتوى والتعليم، فالتعليم حق ومسؤولية."
 },
 "es": {
  "title": "El derecho de la mujer a la educación",
  "intro": "En el Islam el saber es deber de todo musulmán, hombre o mujer. En la primera generación destacaron sabias y transmisoras de hadiz, y el Profeta dedicaba un día a enseñar a las mujeres.",
  "secs": [
   ("El deber del saber", ["Buscar el conocimiento religioso y útil es deber de todo musulmán y musulmana; la hija es como el hijo en esta obligación."]),
   ("Mujeres de los Compañeros", ["Aisha transmitió mucho hadiz y los grandes Compañeros acudían a ella para consultas jurídicas."], ("Bujari", "Los Compañeros preguntaban a Aisha sobre cuestiones de derecho.")),
   ("Sesiones de enseñanza", ["El Profeta dedicó un día a exhortar a las mujeres y animó a los esposos a enseñar a sus familias."]),
   ("La educación en la familia", ["La familia es responsable de enseñar a la hija el Corán, la ética y las ciencias útiles."]),
   ("Ciencias útiles", ["La educación no se limita a la religión: abarca medicina, ingeniería, docencia y oficios beneficiosos."]),
   ("El impacto", ["Una mujer sabia educa a sus hijos y su influencia se extiende a generaciones."]),
  ],
  "qa": [
   ("¿El saber es solo para los hombres?", "No, es deber de todo musulmán y musulmana; la hija es como el hijo."),
   ("Menciona una sabia de las Compañeras.", "Aisha, que transmitió mucho hadiz y fue consultada por los grandes Compañeros."),
   ("¿Se limita a las ciencias religiosas?", "No, abarca toda ciencia útil como medicina, ingeniería, docencia y oficios."),
  ],
  "summary": "El Islam obliga el saber a ambos sexos; las mujeres de los Compañeros demostraron su capacidad de ciencia, consulta y enseñanza."
 },
 "pt": {
  "title": "O direito da mulher à educação",
  "intro": "No Islã o saber é dever de todo muçulmano, homem ou mulher. Na primeira geração destacaram-se sábias e transmissoras de hadiz, e o Profeta dedicava um dia a ensinar as mulheres.",
  "secs": [
   ("O dever do saber", ["Buscar o conhecimento religioso e útil é dever de todo muçulmano e muçulmana; a filha é como o filho nesta obrigação."]),
   ("Mulheres dos Companheiros", ["Aisha transmitiu muito hadiz e os grandes Companheiros recorriam a ela para consultas jurídicas."], ("Bujari", "Os Companheiros perguntavam a Aisha sobre questões de direito.")),
   ("Sessões de ensino", ["O Profeta dedicou um dia a exortar as mulheres e incentivou os esposos a ensinar suas famílias."]),
   ("A educação na família", ["A família é responsável por ensinar à filha o Corão, a ética e as ciências úteis."]),
   ("Ciências úteis", ["A educação não se limita à religião: abrange medicina, engenharia, docência e ofícios benéficos."]),
   ("O impacto", ["Uma mulher sábia educa seus filhos e sua influência se estende a gerações."]),
  ],
  "qa": [
   ("O saber é só para os homens?", "Não, é dever de todo muçulmano e muçulmana; a filha é como o filho."),
   ("Mencione uma sábia das Companheiras.", "Aisha, que transmitiu muito hadiz e foi consultada pelos grandes Companheiros."),
   ("Limita-se às ciências religiosas?", "Não, abrange toda ciência útil como medicina, engenharia, docência e ofícios."),
  ],
  "summary": "O Islã obriga o saber a ambos os sexos; as mulheres dos Companheiros demonstraram capacidade de ciência, consulta e ensino."
 }
},
]
