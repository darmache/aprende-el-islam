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
