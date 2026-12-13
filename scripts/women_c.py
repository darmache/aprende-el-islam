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
 "n": 6,
 "ar": {
  "title": "حق المرأة في العمل والكسب",
  "intro": "أقرّ الإسلام حق المرأة في العمل والكسب المشروع، وقد كانت خديجة رضي الله عنها تاجرة ذات مال، مع مراعاة الضوابط التي تحفظ العرض والكرامة.",
  "secs": [
   ("الأصل في الكسب", ["المال ملك لمن كسبه، والمرأة أهل للتصرف كالرجل، ولها أن تعمل وتربح بما أحل الله."]),
   ("خديجة التاجرة", ["كانت خديجة رضي الله عنها تاجرة تستأجر الرجال في تجارتها، وأسلمت وقدمت مالها لنصرة الدين."]),
   ("الضوابط الشرعية", ["يشترط في عمل المرأة الحجاب الشرعي، وعدم الخلوة المحرمة، والرفق في القول، والالتزام بأخلاق المهنة."]),
   ("التوازن مع البيت", ["يراعى ألا يضيع عمل المرأة واجباتها الأسرية، فالبيت مسؤولية مشتركة بين الزوجين."]),
   ("اختيار العمل", ["يُستحب أن تختار المرأة عملًا يناسب طبيعتها ويحفظ كرامتها، كالتعليم والطب والتمريض والحرف النافعة."]),
   ("نموذج عملي", ["إذا عملت المرأة بإذن زوجها أو مع رعاية أسرتها، فمالها لها، ولا يجوز للزوج أن يأخذ منه شيئًا بغير طيب نفسها."]),
  ],
  "qa": [
   ("هل أباح الإسلام عمل المرأة؟", "نعم، أباح لها العمل والكسب المشروع مع الضوابط التي تحفظ كرامتها."),
   ("من أول تاجرة في الإسلام؟", "خديجة رضي الله عنها، كانت ذات مال وتجارة، وقدمت مالها لنصرة الدين."),
   ("ما ضوابط عمل المرأة؟", "الحجاب، وعدم الخلوة المحرمة، والرفق في القول، والتزام أخلاق المهنة، والتوازن مع واجبات البيت."),
  ],
  "summary": "الإسلام يقر حق المرأة في العمل والكسب المشروع بضوابط تحفظ دينها وكرامتها، ولا يجوز لأحد أخذ مالها بغير رضاها."
 },
 "es": {
  "title": "El derecho de la mujer al trabajo y al sustento",
  "intro": "El Islam reconoce el derecho de la mujer al trabajo y a una ganancia lícita; Jadiya fue comerciante acaudalada, con normas que protegen su honor y dignidad.",
  "secs": [
   ("Principio de ganancia", ["El dinero pertenece a quien lo gana; la mujer puede trabajar y ganar de lo lícito como el hombre."]),
   ("Jadiya la comerciante", ["Jadiya tenía comercio y contrataba hombres, y aportó su dinero al servicio de la religión."]),
   ("Normas legales", ["Se exige vestimenta islámica, evitar la soledad ilícita, hablar con respeto y cumplir la ética profesional."]),
   ("Equilibrio con el hogar", ["El trabajo no debe descuidar los deberes familiares, responsabilidad compartida entre los cónyuges."]),
   ("Elección del trabajo", ["Conviene un trabajo acorde a su naturaleza como docencia, medicina, enfermería y oficios útiles."]),
   ("Caso práctico", ["Si trabaja con permiso o cuidando a su familia, su dinero es suyo y nadie puede tomarlo sin su agrado."]),
  ],
  "qa": [
   ("¿Permitió el Islam el trabajo de la mujer?", "Sí, permitió el trabajo y la ganancia lícita con normas que protegen su dignidad."),
   ("¿Quién fue la primera comerciante del Islam?", "Jadiya, que tenía bienes y comercio y los aportó al servicio de la religión."),
   ("¿Cuáles son las normas del trabajo femenino?", "Vestimenta islámica, evitar la soledad ilícita, respeto en el habla, ética profesional y equilibrio con el hogar."),
  ],
  "summary": "El Islam afirma el derecho de la mujer al trabajo lícito con normas que protegen su religión y dignidad; nadie puede tomar su dinero sin su consentimiento."
 },
 "pt": {
  "title": "O direito da mulher ao trabalho e ao sustento",
  "intro": "O Islã reconhece o direito da mulher ao trabalho e a um ganho lícito; Khadija foi comerciante rica, com normas que protegem sua honra e dignidade.",
  "secs": [
   ("Princípio do ganho", ["O dinheiro pertence a quem o ganha; a mulher pode trabalhar e ganhar do lícito como o homem."]),
   ("Khadija a comerciante", ["Khadija tinha comércio e contratava homens, e doou seu dinheiro ao serviço da religião."]),
   ("Normas legais", ["Exige-se vestimenta islâmica, evitar a solidão ilícita, falar com respeito e cumprir a ética profissional."]),
   ("Equilíbrio com o lar", ["O trabalho não deve descuidar os deveres familiares, responsabilidade partilhada entre os cônjuges."]),
   ("Escolha do trabalho", ["Convém um trabalho conforme sua natureza como docência, medicina, enfermagem e ofícios úteis."]),
   ("Caso prático", ["Se trabalha com permissão ou cuidando da família, seu dinheiro é seu e ninguém pode tomá-lo sem seu agrado."]),
  ],
  "qa": [
   ("O Islã permitiu o trabalho da mulher?", "Sim, permitiu o trabalho e o ganho lícito com normas que protegem sua dignidade."),
   ("Quem foi a primeira comerciante do Islã?", "Khadija, que tinha bens e comércio e os doou ao serviço da religião."),
   ("Quais são as normas do trabalho feminino?", "Vestimenta islâmica, evitar a solidão ilícita, respeito na fala, ética profissional e equilíbrio com o lar."),
  ],
  "summary": "O Islã afirma o direito da mulher ao trabalho lícito com normas que protegem sua religião e dignidade; ninguém pode tomar seu dinheiro sem seu consentimento."
 }
},
{
 "n": 7,
 "ar": {
  "title": "حق المرأة في الميراث",
  "intro": "أثبت الإسلام للمرأة نصيبًا مفروضًا من الميراث، بنتًا وزوجةً وأمًّا وأختًا، بعد أن كانت محرومة في الجاهلية، وجعل هذا الحق واجبًا لا يجوز التلاعب به.",
  "secs": [
   ("أصل التشريع", ["أنزل الله آيات المواريث مفصلة، وبدأها بالوصية بالوالدين والأقربين، وأكد أن للنساء نصيبًا."], ("النساء 7", "للرجال نصيب مما ترك الوالدان والأقربون وللنساء نصيب مما ترك الوالدان والأقربون.")),
   ("نصيب البنت", ["للبنت الواحدة النصف، وللبنتين الثلثان، مع أخيها للذكر مثل حظ الأنثيين، وهذا تنظيم لا تفضيل."]),
   ("نصيب الزوجة والأم", ["للزوجة الثمن إن كان للزوج ولد، والربع إن لم يكن، وللأم السدس أو الثلث بحسب الحال."]),
   ("الحكمة من التفاوت", ["جعل الإسلام للرجل ضعف نصيب الأنثى في بعض الحالات لأنه ملزم بالنفقة، والمرأة تحتفظ بمالها كاملًا."]),
   ("التملك الكامل", ["مال المرأة ملك خالص لها، لا يشاركها فيه أحد، ولها أن توصي منه أو تهبه في حدود الشرع."]),
   ("رد الشبهات", ["منع المرأة من الميراث بحجة العادات ظلم محرم، والواجب إعطاؤها نصيبها كاملًا."]),
  ],
  "qa": [
   ("ما نصيب البنت الواحدة من الميراث؟", "النصف، وللبنتين الثلثان، مع مراعاة أحوال الورثة."),
   ("لماذا جعل للذكر مثل حظ الأنثيين في بعض الحالات؟", "لأن الرجل ملزم بالنفقة على الأسرة، والمرأة تحتفظ بمالها كاملًا."),
   ("هل يجوز حرمان المرأة من الميراث؟", "لا، هو ظلم محرم، ونصيبها مفروض لا يجوز التلاعب به."),
  ],
  "summary": "الإسلام يثبت للمرأة نصيبًا مفروضًا في الميراث في جميع حالاتها، وحكمة التفاوت ترتبط بأعباء النفقة لا بانتقاص الكرامة."
 },
 "es": {
  "title": "El derecho de la mujer a la herencia",
  "intro": "El Islam asignó a la mujer una parte obligatoria de la herencia como hija, esposa, madre y hermana, después de haber sido privada de ella.",
  "secs": [
   ("Fundamento legal", ["Dios reveló versículos detallados sobre la herencia y afirmó que las mujeres tienen una parte."], ("Corán 4:7", "A los hombres una parte de lo que dejan los padres y parientes, y a las mujeres una parte.")),
   ("Parte de la hija", ["La hija única recibe la mitad y dos hijas los dos tercios; con el hermano, al varón el doble que a la mujer."]),
   ("Parte de la esposa y la madre", ["La esposa recibe un octavo si hay hijo y un cuarto si no; la madre un sexto o un tercio según el caso."]),
   ("Sabiduría de la diferencia", ["El varón recibe el doble en algunos casos porque está obligado al sustento, y la mujer conserva todo su dinero."]),
   ("Propiedad completa", ["El dinero de la mujer es exclusivamente suyo y puede legarlo o donarlo dentro de la ley."]),
   ("Refutar dudas", ["Privarla de la herencia por costumbre es opresión prohibida; hay que darle su parte completa."]),
  ],
  "qa": [
   ("¿Qué parte recibe la hija única?", "La mitad; dos hijas reciben los dos tercios, según el caso de los herederos."),
   ("¿Por qué el varón recibe el doble en algunos casos?", "Porque está obligado al sustento familiar, mientras la mujer conserva todo su dinero."),
   ("¿Se puede privar a la mujer de la herencia?", "No, es opresión prohibida y su parte es obligatoria."),
  ],
  "summary": "El Islam asigna a la mujer una parte obligatoria de la herencia en todas sus situaciones; la diferencia responde a las cargas del sustento, no a su dignidad."
 },
 "pt": {
  "title": "O direito da mulher à herança",
  "intro": "O Islã atribuiu à mulher uma parte obrigatória da herança como filha, esposa, mãe e irmã, depois de ela ter sido privada dela.",
  "secs": [
   ("Fundamento legal", ["Deus revelou versículos detalhados sobre a herança e afirmou que as mulheres têm uma parte."], ("Corão 4:7", "Aos homens uma parte do que deixam os pais e parentes, e às mulheres uma parte.")),
   ("Parte da filha", ["A filha única recebe a metade e duas filhas os dois terços; com o irmão, ao varão o dobro da mulher."]),
   ("Parte da esposa e da mãe", ["A esposa recebe um oitavo se há filho e um quarto se não; a mãe um sexto ou um terço conforme o caso."]),
   ("Sabedoria da diferença", ["O varão recebe o dobro em alguns casos porque é obrigado ao sustento, e a mulher conserva todo o seu dinheiro."]),
   ("Propriedade completa", ["O dinheiro da mulher é exclusivamente seu e pode legá-lo ou doá-lo dentro da lei."]),
   ("Refutar dúvidas", ["Privá-la da herança por costume é opressão proibida; deve-se dar sua parte completa."]),
  ],
  "qa": [
   ("Que parte recebe a filha única?", "A metade; duas filhas recebem os dois terços, conforme o caso dos herdeiros."),
   ("Por que o varão recebe o dobro em alguns casos?", "Porque é obrigado ao sustento familiar, enquanto a mulher conserva todo o seu dinheiro."),
   ("Pode-se privar a mulher da herança?", "Não, é opressão proibida e sua parte é obrigatória."),
  ],
  "summary": "O Islã atribui à mulher uma parte obrigatória da herança em todas as situações; a diferença responde às cargas do sustento, não à sua dignidade."
 }
},
{
 "n": 8,
 "ar": {
  "title": "الذمة المالية للمرأة",
  "intro": "للمرأة في الإسلام ذمة مالية مستقلة، فمالها لها، ولها أن تبيع وتشتري وتهب وتوصي وتتصدق، ولا ولاية لأحد على مالها بغير رضاها.",
  "secs": [
   ("استقلال الذمة", ["المرأة أهل للتصرف في مالها كالرجل، فلا يملك الأب ولا الزوج منعها من التصرف بغير حق."], ("النساء 32", "للرجال نصيب مما اكتسبوا وللنساء نصيب مما اكتسبن.")),
   ("المهر ملكها", ["المهر حق خالص للمرأة، تأخذه كاملًا، ولا يجوز لأحد من أهلها أن يأخذ منه شيئًا بغير طيب نفسها."]),
   ("التجارة والصدقة", ["لها أن تتجر وتبيع وتشتري وتتصدق، وقد كانت نساء الصحابة يتصدقن ويبعن ويشترين."]),
   ("الوصية", ["لها أن توصي بثلث مالها أو أقل لجهة خيرية أو قريب، والوصية نافذة بعد موتها."]),
   ("الإنفاق", ["لا يجب على المرأة النفقة على زوجها ولا على أبنائها إن كان لهم من ينفق، لكنها تُثاب إن تطوعت."]),
   ("حفظ المال", ["عليها أن تحفظ مالها من الحرام والربا والغش، وأن تستعمله فيما يرضي الله."]),
  ],
  "qa": [
   ("هل للمرأة ذمة مالية مستقلة؟", "نعم، مالها ملك لها، ولها أن تتصرف فيه بالبيع والشراء والهبة والوصية."),
   ("لمن يعود المهر؟", "المهر حق خالص للمرأة، ولا يجوز لأحد أن يأخذ منه بغير رضاها."),
   ("هل يجب على المرأة النفقة على أسرتها؟", "لا يجب عليها ذلك إن كان هناك من ينفق، لكنها تُثاب إن تطوعت."),
  ],
  "summary": "الإسلام يقر استقلال الذمة المالية للمرأة، فمالها لها تتصرف فيه بما أحل الله، ولا يجوز لأحد أن يأخذ منه بغير رضاها."
 },
 "es": {
  "title": "La independencia económica de la mujer",
  "intro": "En el Islam la mujer tiene personalidad económica independiente: su dinero es suyo y puede comprar, vender, donar, legar y dar caridad sin tutela ajena.",
  "secs": [
   ("Independencia económica", ["La mujer puede disponer de su dinero como el hombre; ni el padre ni el esposo pueden impedírselo sin derecho."], ("Corán 4:32", "A los hombres una parte de lo que ganan y a las mujeres una parte de lo que ganan.")),
   ("La dote es suya", ["La dote es un derecho exclusivo de la mujer; la recibe completa y nadie puede tomarla sin su agrado."]),
   ("Comercio y caridad", ["Puede comerciar, comprar, vender y dar caridad; las mujeres de los Compañeros lo hacían."]),
   ("El testamento", ["Puede legar un tercio de sus bienes o menos a una causa benéfica o a un pariente."]),
   ("El gasto", ["No está obligada a mantener al esposo ni a los hijos si hay quien los mantenga, pero es recompensada si lo hace voluntariamente."]),
   ("Cuidar el dinero", ["Debe preservar su dinero de lo ilícito, la usura y el engaño, y usarlo en lo que agrada a Dios."]),
  ],
  "qa": [
   ("¿Tiene la mujer independencia económica?", "Sí, su dinero es suyo y puede disponer de él comprando, vendiendo, donando y legando."),
   ("¿A quién pertenece la dote?", "Es un derecho exclusivo de la mujer y nadie puede tomarla sin su consentimiento."),
   ("¿Debe la mujer mantener a su familia?", "No está obligada si hay quien mantenga, pero es recompensada si lo hace voluntariamente."),
  ],
  "summary": "El Islam afirma la independencia económica de la mujer: su dinero es suyo y lo dispone lícitamente, sin que nadie pueda tomarlo sin su consentimiento."
 },
 "pt": {
  "title": "A independência econômica da mulher",
  "intro": "No Islã a mulher tem personalidade econômica independente: seu dinheiro é seu e pode comprar, vender, doar, legar e dar caridade sem tutela alheia.",
  "secs": [
   ("Independência econômica", ["A mulher pode dispor de seu dinheiro como o homem; nem o pai nem o esposo podem impedi-la sem direito."], ("Corão 4:32", "Aos homens uma parte do que ganham e às mulheres uma parte do que ganham.")),
   ("O dote é dela", ["O dote é um direito exclusivo da mulher; recebe-o completo e ninguém pode tomá-lo sem seu agrado."]),
   ("Comércio e caridade", ["Pode comerciar, comprar, vender e dar caridade; as mulheres dos Companheiros faziam isso."]),
   ("O testamento", ["Pode legar um terço de seus bens ou menos a uma causa beneficente ou a um parente."]),
   ("O gasto", ["Não é obrigada a sustentar o esposo nem os filhos se há quem os sustente, mas é recompensada se o faz voluntariamente."]),
   ("Cuidar do dinheiro", ["Deve preservar seu dinheiro do ilícito, da usura e do engano, e usá-lo no que agrada a Deus."]),
  ],
  "qa": [
   ("A mulher tem independência econômica?", "Sim, seu dinheiro é seu e pode dispor dele comprando, vendendo, doando e legando."),
   ("A quem pertence o dote?", "É um direito exclusivo da mulher e ninguém pode tomá-lo sem seu consentimento."),
   ("A mulher deve sustentar sua família?", "Não é obrigada se há quem sustente, mas é recompensada se o faz voluntariamente."),
  ],
  "summary": "O Islã afirma a independência econômica da mulher: seu dinheiro é seu e o dispõe licitamente, sem que ninguém possa tomá-lo sem seu consentimento."
 }
},
{
 "n": 9,
 "ar": {
  "title": "الزواج: الرضا والمهر",
  "intro": "الزواج في الإسلام ميثاق غليظ يقوم على الرضا والاختيار، لا على الإكراه، ويشترط فيه المهر والولي والشهود والإعلان، ليُبنى على علم ومسؤولية.",
  "secs": [
   ("الرضا شرط", ["لا يصح نكاح المرأة بغير رضاها، ولها أن ترفض من لا ترضاه، وقد أبطل الإسلام الإجبار."], ("مسلم", "لا تنكح البكر حتى تستأذن.")),
   ("الاختيار والاستشارة", ["للمرأة أن تنظر إلى الخاطب وتستشير أهلها، فالدين والخلق أساس الاختيار، مع مراعاة الكفاءة."]),
   ("المهر", ["المهر حق للمرأة تجعله شرطًا في العقد، وهو دليل الجدية والتكريم، ويجوز أن يكون قليلًا."]),
   ("الولي والشهود", ["الولي يعقد بإذنها، والشهود يحفظون الحقوق، والإعلان يمنع الشبهات ويحفظ النسب."]),
   ("الخطبة", ["الخطبة وعد بالزواج، ولا يجوز الخطبة على خطبة المسلم، ولا الخلوة المحرمة قبل العقد."]),
   ("الوفاء بالعقد", ["إذا تم العقد وجب الوفاء بالشروط، وحُرم الجمع بين ما حرم الله، وأصبحت الحقوق والواجبات واضحة."]),
  ],
  "qa": [
   ("هل يصح زواج المرأة بغير رضاها؟", "لا، الرضا شرط، ولها أن ترفض من لا ترضاه."),
   ("ما حكم المهر في الزواج؟", "المهر حق للمرأة، وهو دليل الجدية والتكريم، ويجوز أن يكون قليلًا."),
   ("ما وظيفة الولي والشهود في العقد؟", "الولي يعقد بإذنها، والشهود يحفظون الحقوق ويمنعون الشبهات."),
  ],
  "summary": "الزواج في الإسلام ميثاق قائم على الرضا والمهر والولي والشهود والإعلان، ليحفظ الحقوق ويبني الأسرة على مسؤولية."
 },
 "es": {
  "title": "El matrimonio: consentimiento y dote",
  "intro": "El matrimonio en el Islam es un pacto firme basado en el consentimiento y la elección, no en la coacción, con dote, tutor, testigos y publicidad.",
  "secs": [
   ("El consentimiento", ["No es válido casar a la mujer sin su consentimiento, y puede rechazar a quien no acepte; el Islam anuló la imposición."], ("Muslim", "No se case a la virgen hasta pedir su permiso.")),
   ("Elección y consulta", ["Puede ver al pretendiente y consultar a su familia; la religión y el carácter son la base, con compatibilidad."]),
   ("La dote", ["Es un derecho de la mujer que se estipula en el contrato, señal de seriedad y honor, y puede ser modesta."]),
   ("Tutor y testigos", ["El tutor contrata con su permiso, los testigos protegen los derechos y la publicidad evita dudas."]),
   ("El compromiso", ["Es una promesa de matrimonio; no se pretende sobre el compromiso de otro ni hay soledad ilícita antes del contrato."]),
   ("Cumplir el contrato", ["Al celebrarse el contrato se cumplen las condiciones y quedan claros los derechos y deberes."]),
  ],
  "qa": [
   ("¿Es válido el matrimonio sin consentimiento?", "No, el consentimiento es condición y puede rechazar a quien no acepte."),
   ("¿Qué es la dote?", "Un derecho de la mujer, señal de seriedad y honor, y puede ser modesta."),
   ("¿Qué función tienen el tutor y los testigos?", "El tutor contrata con su permiso y los testigos protegen los derechos."),
  ],
  "summary": "El matrimonio islámico es un pacto basado en consentimiento, dote, tutor, testigos y publicidad, para proteger derechos y construir la familia."
 },
 "pt": {
  "title": "O casamento: consentimento e dote",
  "intro": "O casamento no Islã é um pacto firme baseado no consentimento e na escolha, não na coerção, com dote, tutor, testemunhas e publicidade.",
  "secs": [
   ("O consentimento", ["Não é válido casar a mulher sem seu consentimento, e ela pode recusar quem não aceita; o Islã anulou a imposição."], ("Muslim", "Não se casa a virgem até pedir sua permissão.")),
   ("Escolha e consulta", ["Pode ver o pretendente e consultar sua família; a religião e o caráter são a base, com compatibilidade."]),
   ("O dote", ["É um direito da mulher estipulado no contrato, sinal de seriedade e honra, e pode ser modesto."]),
   ("Tutor e testemunhas", ["O tutor contrata com sua permissão, as testemunhas protegem os direitos e a publicidade evita dúvidas."]),
   ("O noivado", ["É uma promessa de casamento; não se propõe sobre o noivado de outro nem há solidão ilícita antes do contrato."]),
   ("Cumprir o contrato", ["Ao celebrar o contrato cumprem-se as condições e ficam claros os direitos e deveres."]),
  ],
  "qa": [
   ("O casamento sem consentimento é válido?", "Não, o consentimento é condição e ela pode recusar quem não aceita."),
   ("O que é o dote?", "Um direito da mulher, sinal de seriedade e honra, e pode ser modesto."),
   ("Qual a função do tutor e das testemunhas?", "O tutor contrata com sua permissão e as testemunhas protegem os direitos."),
  ],
  "summary": "O casamento islâmico é um pacto baseado em consentimento, dote, tutor, testemunhas e publicidade, para proteger direitos e construir a família."
 }
},
]
