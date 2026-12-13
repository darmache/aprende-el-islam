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
 "n": 81,
 "ar": {
  "title": "المرأة وحقوق الجار",
  "intro": "الجار له حق عظيم في الإسلام، والمرأة المسلمة تحسن إلى جيرانها، وتستر عيوبهم، وتشاركهم أفراحهم وأحزانهم، وتحفظ حق الجوار.",
  "secs": [
   ("حق الجار", ["أوصى الله بالإحسان إلى الجار، وقرن ذلك بعبادته، والجيران يتفاوتون في الحق بحسب القرب والصلة والحاجة."], ("النساء 36", "والجار ذي القربى والجار الجنب والصاحب بالجنب.")),
   ("الإحسان إلى الجار", ["من الإحسان إلى الجار السلام عليه، وتفقد حاله، ومساعدته عند الحاجة، وعدم إيذائه بالقول أو الفعل."]),
   ("ستر العيوب", ["تحفظ المرأة سر جارتها، ولا تنشر عيوبها، وتستر ما تراه من زلة، فذلك من كمال الإيمان وحسن الجوار."]),
   ("المشاركة", ["تشارك المرأة جيرانها أفراحهم وأحزانهم، وتواسيهم في المصائب، وتقدم لهم ما تستطيع من طعام وهدية."]),
   ("عدم الإيذاء", ["يحرم إيذاء الجار بالضوضاء أو الدخان أو إلقاء الأذى أمام بيته، والمسلمة تراعي شعور جيرانها."], ("البخاري", "من كان يؤمن بالله واليوم الآخر فليكرم جاره.")),
   ("الأثر", ["حسن الجوار يبني مجتمعًا متعاونًا، ويجلب المحبة والأمان، ويجعل الحي أسرة متكاتفة."]),
  ],
  "qa": [
   ("ما حق الجار في الإسلام؟", "الإحسان إليه وتفقد حاله ومساعدته وعدم إيذائه، والمشاركة في أفراحه وأحزانه."),
   ("كيف تحفظ المرأة سر جارتها؟", "بستر عيوبها وعدم نشر أسرارها، فذلك من حسن الجوار."),
   ("ما أثر حسن الجوار؟", "يبني مجتمعًا متعاونًا ويجلب المحبة والأمان."),
  ],
  "summary": "للجار حق عظيم، والمرأة تحسن إليه وتستر عيوبه وتشاركه وتترك أذاه، فحسن الجوار يبني مجتمعًا متكاتفًا."
 },
 "es": {
  "title": "La mujer y los derechos del vecino",
  "intro": "El vecino tiene gran derecho en el Islam; la mujer musulmana trata bien a sus vecinos, cubre sus defectos, comparte alegrías y penas y guarda el derecho de vecindad.",
  "secs": [
   ("Derecho", ["Dios ordenó bondad con el vecino y lo unió a Su adoración; los vecinos varían según cercanía, parentesco y necesidad."], ("Corán 4:36", "Al vecino cercano, al vecino lejano y al compañero de lado.")),
   ("Bondad", ["Saludarlo, interesarse por él, ayudarlo si necesita y no dañarlo de palabra ni de obra."]),
   ("Cubrir defectos", ["Guarda el secreto de su vecina, no divulga sus defectos y cubre sus tropiezos, pues es plenitud de fe."]),
   ("Compartir", ["Comparte alegrías y penas, consuela en desgracias y ofrece comida y regalos según puede."]),
   ("No dañar", ["Se prohíbe dañar al vecino con ruido, humo o basura ante su puerta; la musulmana respeta sus sentimientos."], ("Bujari", "Quien cree en Dios y el Último Día, que honre a su vecino.")),
   ("Efecto", ["La buena vecindad construye sociedad solidaria, atrae amor y seguridad y hace del barrio una familia."]),
  ],
  "qa": [
   ("¿Qué derecho tiene el vecino?", "Bondad, interés, ayuda, no dañarlo y compartir alegrías y penas."),
   ("¿Cómo guarda el secreto de su vecina?", "Cubriendo sus defectos y no divulgando sus secretos."),
   ("¿Qué efecto tiene la buena vecindad?", "Construye sociedad solidaria y atrae amor y seguridad."),
  ],
  "summary": "El vecino tiene gran derecho; la mujer lo trata bien, cubre defectos, comparte y no daña, y la buena vecindad une la sociedad."
 },
 "pt": {
  "title": "A mulher e os direitos do vizinho",
  "intro": "O vizinho tem grande direito no Islã; a mulher muçulmana trata bem seus vizinhos, cobre seus defeitos, partilha alegrias e dores e guarda o direito de vizinhança.",
  "secs": [
   ("Direito", ["Deus ordenou bondade com o vizinho e a uniu à Sua adoração; os vizinhos variam conforme proximidade, parentesco e necessidade."], ("Corão 4:36", "Ao vizinho próximo, ao vizinho distante e ao companheiro ao lado.")),
   ("Bondade", ["Cumprimentá-lo, interessar-se por ele, ajudá-lo se precisa e não prejudicá-lo de palavra nem de obra."]),
   ("Cobrir defeitos", ["Guarda o segredo da vizinha, não divulga seus defeitos e cobre seus tropeços, pois é plenitude de fé."]),
   ("Partilhar", ["Partilha alegrias e dores, consola nas desgraças e oferece comida e presentes conforme pode."]),
   ("Não prejudicar", ["Proíbe-se prejudicar o vizinho com barulho, fumaça ou lixo diante de sua porta; a muçulmana respeita seus sentimentos."], ("Bujari", "Quem crê em Deus e no Último Dia, que honre seu vizinho.")),
   ("Efeito", ["A boa vizinhança constrói sociedade solidária, atrai amor e segurança e faz do bairro uma família."]),
  ],
  "qa": [
   ("Que direito tem o vizinho?", "Bondade, interesse, ajuda, não prejudicá-lo e partilhar alegrias e dores."),
   ("Como guarda o segredo da vizinha?", "Cobrindo seus defeitos e não divulgando seus segredos."),
   ("Que efeito tem a boa vizinhança?", "Constrói sociedade solidária e atrai amor e segurança."),
  ],
  "summary": "O vizinho tem grande direito; a mulher o trata bem, cobre defeitos, partilha e não prejudica, e a boa vizinhança une a sociedade."
 }
},
{
 "n": 82,
 "ar": {
  "title": "المرأة والصديقة الصالحة",
  "intro": "الصديقة الصالحة كنز، تعين على الخير وتذكر بالله، والمرأة المسلمة تختار صديقاتها بعناية، وتؤثر فيهن بالخير، وتحفظ حدود الصداقة.",
  "secs": [
   ("أثر الصحبة", ["الصحبة تؤثر في النفس والأخلاق، فالصديقة الصالحة تعين على الطاعة، والصديقة السيئة تجر إلى المعصية."], ("أبو داود", "المرء على دين خليله فلينظر أحدكم من يخالل.")),
   ("اختيار الصديقة", ["تختار المرأة صديقة صالحة عاقلة أمينة، تعينها على الخير، وتحفظ سرها، وتصدقها النصيحة."]),
   ("الصداقة في الله", ["الصداقة الحقيقية تكون في الله، تدوم لله، وتثمر المحبة والنصيحة، لا المصالح العارضة."]),
   ("النصيحة", ["تنصح الصديقة الصالحة أختها بلطف، وتقبل النصيحة منها، ولا تجاملها في الباطل، فالنصيحة من حق الصداقة."]),
   ("حدود الصداقة", ["تحفظ المرأة حدود الصداقة، فلا تفشي السر، ولا تنافس على الدنيا، ولا تقطع الصديقة بغير عذر."]),
   ("الأثر", ["الصديقة الصالحة تعين على الصبر والعبادة، وتخفف الهموم، وتجعل طريق الخير أسهل."]),
  ],
  "qa": [
   ("كيف تؤثر الصحبة في المرأة؟", "الصديقة الصالحة تعين على الطاعة، والسيئة تجر إلى المعصية."),
   ("كيف تختار صديقتها؟", "تختار صالحة عاقلة أمينة تحفظ سرها وتصدقها النصيحة."),
   ("ما حدود الصداقة؟", "حفظ السر، وعدم منافسة الدنيا، وعدم القطع بغير عذر، والنصيحة باللطف."),
  ],
  "summary": "الصديقة الصالحة كنز يعين على الخير، والمرأة تختارها بعناية وتنصحها وتقبل النصيحة وتحفظ حدود الصداقة."
 },
 "es": {
  "title": "La mujer y la buena amiga",
  "intro": "La buena amiga es un tesoro que ayuda al bien y recuerda a Dios; la mujer elige con cuidado, influye en el bien y guarda los límites de la amistad.",
  "secs": [
   ("Influencia", ["La compañía influye en el alma y la ética: la buena amiga ayuda a obedecer, la mala arrastra al pecado."], ("Abu Dawud", "El hombre sigue la religión de su amigo; que mire con quién hace amistad.")),
   ("Elegir", ["Elige amiga recta, sensata y fiel, que ayude al bien, guarde su secreto y le diga la verdad."]),
   ("En Dios", ["La amistad verdadera es en Dios, dura por Él y da amor y consejo, no intereses pasajeros."]),
   ("Consejo", ["Aconseja con ternura, acepta consejo y no la complace en el error; el consejo es derecho de la amistad."]),
   ("Límites", ["Guarda los límites: no divulga secretos, no compite por lo mundano y no rompe sin excusa."]),
   ("Efecto", ["La buena amiga ayuda en paciencia y adoración, alivia penas y facilita el camino del bien."]),
  ],
  "qa": [
   ("¿Cómo influye la compañía?", "La buena ayuda a obedecer y la mala arrastra al pecado."),
   ("¿Cómo elige a su amiga?", "Recta, sensata y fiel, que guarde su secreto y diga la verdad."),
   ("¿Qué límites tiene la amistad?", "Guardar secretos, no competir por lo mundano, no romper sin excusa y aconsejar con ternura."),
  ],
  "summary": "La buena amiga es tesoro que ayuda al bien; la mujer la elige con cuidado, aconseja, acepta consejo y guarda los límites."
 },
 "pt": {
  "title": "A mulher e a boa amiga",
  "intro": "A boa amiga é um tesouro que ajuda no bem e lembra Deus; a mulher escolhe com cuidado, influencia no bem e guarda os limites da amizade.",
  "secs": [
   ("Influência", ["A companhia influencia a alma e a ética: a boa amiga ajuda a obedecer, a má arrasta ao pecado."], ("Abu Dawud", "O homem segue a religião de seu amigo; que veja com quem faz amizade.")),
   ("Escolher", ["Escolhe amiga reta, sensata e fiel, que ajude no bem, guarde seu segredo e diga a verdade."]),
   ("Em Deus", ["A amizade verdadeira é em Deus, dura por Ele e dá amor e conselho, não interesses passageiros."]),
   ("Conselho", ["Aconselha com ternura, aceita conselho e não a agrada no erro; o conselho é direito da amizade."]),
   ("Limites", ["Guarda os limites: não divulga segredos, não compete pelo mundano e não rompe sem escusa."]),
   ("Efeito", ["A boa amiga ajuda na paciência e adoração, alivia penas e facilita o caminho do bem."]),
  ],
  "qa": [
   ("Como influencia a companhia?", "A boa ajuda a obedecer e a má arrasta ao pecado."),
   ("Como escolhe a amiga?", "Reta, sensata e fiel, que guarde seu segredo e diga a verdade."),
   ("Que limites tem a amizade?", "Guardar segredos, não competir pelo mundano, não romper sem escusa e aconselhar com ternura."),
  ],
  "summary": "A boa amiga é tesouro que ajuda no bem; a mulher a escolhe com cuidado, aconselha, aceita conselho e guarda os limites."
 }
},
{
 "n": 83,
 "ar": {
  "title": "المرأة في العمل: الضوابط والأخلاق",
  "intro": "العمل مشروع للمرأة عند الحاجة، والإسلام يضع له ضوابط وأخلاقًا: الأمانة والإتقان والحجاب وترك الاختلاط المحرم، مع حفظ البيت والأسرة.",
  "secs": [
   ("مشروعية العمل", ["يجوز للمرأة العمل المباح إذا احتاجت أو احتاج من تعول، بشرط حفظ دينها وأخلاقها وعدم إهمال بيتها."]),
   ("الأمانة", ["العمل أمانة، والمرأة تؤدي واجبها كاملًا، ولا تغش ولا تقصر، فالأجر على قدر العمل والإتقان."], ("البخاري", "إن الله يحب إذا عمل أحدكم عملًا أن يتقنه.")),
   ("الحجاب والاختلاط", ["تلتزم المرأة بالحجاب في العمل، وتجتنب الخلوة والاختلاط المحرم، وتتعامل بجدية واحترام."]),
   ("الأخلاق", ["تتحلى العاملة بالصدق والرفق وحسن الخلق، وتترك الغيبة والكذب، فذلك يعكس أخلاق الإسلام."]),
   ("التوازن", ["توازن المرأة بين العمل والبيت، فلا يطغى العمل على واجبات أسرتها، وتطلب التعاون عند الحاجة."]),
   ("الأثر", ["العمل الشريف يعف النفس ويخدم المجتمع، ويكون عبادة إذا احتسبت المرأة وابتغت الحلال."]),
  ],
  "qa": [
   ("ما شروط عمل المرأة؟", "أن يكون مباحًا، مع حفظ الدين والأخلاق والحجاب، وعدم إهمال البيت."),
   ("كيف تؤدي المرأة عملها؟", "بالأمانة والإتقان وترك الغش والتقصير."),
   ("كيف توازن بين العمل والبيت؟", "بتنظيم الوقت والتعاون الأسري وعدم طغيان العمل على الأسرة."),
  ],
  "summary": "العمل مشروع بضوابط، والمرأة تؤديه بأمانة وإتقان وحجاب وأخلاق، وتوازن بينه وبين بيتها، ويكون عبادة بالنية."
 },
 "es": {
  "title": "La mujer en el trabajo: normas y ética",
  "intro": "El trabajo es lícito para la mujer cuando lo necesita; el Islam pone normas: honestidad, perfección, hiyab, evitar mezcla ilícita, y cuidar hogar y familia.",
  "secs": [
   ("Licitud", ["Puede trabajar en lo lícito si lo necesita ella o quien mantiene, guardando religión y ética y sin descuidar su hogar."]),
   ("Honestidad", ["El trabajo es depósito; cumple su deber completo, no engaña ni descuida, y el salario va según obra y perfección."], ("Bujari", "Dios ama que cuando uno hace una obra la haga bien.")),
   ("Hiyab y mezcla", ["Guarda el hiyab en el trabajo, evita soledad y mezcla ilícita, y trata con seriedad y respeto."]),
   ("Ética", ["La trabajadora es sincera, amable y de buen carácter, deja maledicencia y mentira, reflejando la ética del Islam."]),
   ("Equilibrio", ["Equilibra trabajo y hogar, sin que el trabajo domine sus deberes familiares, y pide cooperación si hace falta."]),
   ("Efecto", ["El trabajo digno protege el alma y sirve a la sociedad, y es adoración si busca lo lícito."]),
  ],
  "qa": [
   ("¿Qué condiciones tiene el trabajo de la mujer?", "Lícito, guardando religión, ética e hiyab, y sin descuidar el hogar."),
   ("¿Cómo cumple su trabajo?", "Con honestidad y perfección, sin engaño ni descuido."),
   ("¿Cómo equilibra trabajo y hogar?", "Organizando el tiempo, cooperando y sin que el trabajo domine la familia."),
  ],
  "summary": "El trabajo es lícito con normas; la mujer lo cumple con honestidad, perfección, hiyab y ética, equilibra hogar y trabajo, y es adoración con intención."
 },
 "pt": {
  "title": "A mulher no trabalho: normas e ética",
  "intro": "O trabalho é lícito para a mulher quando necessita; o Islã põe normas: honestidade, perfeição, hijab, evitar mistura ilícita, e cuidar do lar e da família.",
  "secs": [
   ("Licitude", ["Pode trabalhar no lícito se necessita ela ou quem sustenta, guardando religião e ética e sem descuidar do lar."]),
   ("Honestidade", ["O trabalho é depósito; cumpre seu dever completo, não engana nem descuida, e o salário vai conforme obra e perfeição."], ("Bujari", "Deus ama que quando um faz uma obra a faça bem.")),
   ("Hijab e mistura", ["Guarda o hijab no trabalho, evita solidão e mistura ilícita, e trata com seriedade e respeito."]),
   ("Ética", ["A trabalhadora é sincera, amável e de bom caráter, deixa maledicência e mentira, refletindo a ética do Islã."]),
   ("Equilíbrio", ["Equilibra trabalho e lar, sem que o trabalho domine seus deveres familiares, e pede cooperação se necessário."]),
   ("Efeito", ["O trabalho digno protege a alma e serve à sociedade, e é adoração se busca o lícito."]),
  ],
  "qa": [
   ("Que condições tem o trabalho da mulher?", "Lícito, guardando religião, ética e hijab, e sem descuidar do lar."),
   ("Como cumpre seu trabalho?", "Com honestidade e perfeição, sem engano nem descuido."),
   ("Como equilibra trabalho e lar?", "Organizando o tempo, cooperando e sem que o trabalho domine a família."),
  ],
  "summary": "O trabalho é lícito com normas; a mulher o cumpre com honestidade, perfeição, hijab e ética, equilibra lar e trabalho, e é adoração com intenção."
 }
},
{
 "n": 84,
 "ar": {
  "title": "المرأة والتطوع والعمل الخيري",
  "intro": "العمل الخيري عبادة وبناء، والمرأة المسلمة تشارك في خدمة المجتمع، وتعين المحتاج، وتنفع الناس بعلمها وجهدها، وتحتسب الأجر عند الله.",
  "secs": [
   ("فضل العمل الخيري", ["العمل الخيري من الصدقات الجارية، ينفع الناس ويبقى أثره، وقد حث الإسلام على التعاون على البر والتقوى."], ("المائدة 2", "وتعاونوا على البر والتقوى.")),
   ("مجالات التطوع", ["تتطوع المرأة في تعليم القرآن، ورعاية الأيتام، وإغاثة المحتاجين، وإصلاح ذات البين، وخدمة المسجد."]),
   ("النية", ["العمل الخيري يكون خالصًا لله، لا رياء ولا سمعة، فمن عمل للناس فقد أشرك، والأجر على قدر الإخلاص."]),
   ("التوازن", ["توازن المرأة بين التطوع وواجبات أسرتها وبيتها، فلا يشغلها الخير عن الحقوق الواجبة."]),
   ("الأثر", ["العمل الخيري يطهر النفس، ويجلب البركة، ويقوي المجتمع، ويجعل المرأة قدوة في الخير."]),
   ("الاستمرار", ["القليل الدائم خير من الكثير المنقطع، فتصغر المرأة أعمالها وتستمر، ولو ساعة في الأسبوع."], ("مسلم", "أحب الأعمال إلى الله أدومها وإن قل.")),
  ],
  "qa": [
   ("ما فضل العمل الخيري؟", "من الصدقات الجارية، ينفع الناس ويبقى أثره، ويتضاعف الأجر بالإخلاص."),
   ("كيف توازن المرأة بين التطوع وأسرتها؟", "بعدم إشغال الخير عن الحقوق الواجبة، وتنظيم الوقت."),
   ("ما أفضل العمل الخيري؟", "ما دام وإن قل، مع الإخلاص لله."),
  ],
  "summary": "العمل الخيري عبادة وبناء، والمرأة تشارك فيه بإخلاص وتوازن، وتستمر ولو قليلًا، فيبقى أثره وينفع المجتمع."
 },
 "es": {
  "title": "La mujer y el voluntariado y la obra benéfica",
  "intro": "La obra benéfica es adoración y construcción; la mujer participa en servir a la sociedad, ayudar al necesitado y beneficiar con saber y esfuerzo, buscando recompensa.",
  "secs": [
   ("Excelencia", ["Es caridad continua que beneficia y deja huella; el Islam ordena cooperar en bien y piedad."], ("Corán 5:2", "Cooperad en el bien y la piedad.")),
   ("Campos", ["Voluntariado en enseñar Corán, cuidar huérfanos, socorrer necesitados, reconciliar y servir la mezquita."]),
   ("Intención", ["Debe ser sincera por Dios, sin ostentación ni fama; quien obra para la gente asocia, y la recompensa va con sinceridad."]),
   ("Equilibrio", ["Equilibra voluntariado con deberes de familia y hogar, sin que el bien le quite derechos obligatorios."]),
   ("Efecto", ["Purifica el alma, trae bendición, fortalece la sociedad y hace de la mujer modelo en el bien."]),
   ("Continuidad", ["Poco constante es mejor que mucho interrumpido; hace pequeñas obras y persevera, aunque sea una hora semanal."], ("Muslim", "Las obras más amadas por Dios son las más constantes, aunque sean pocas.")),
  ],
  "qa": [
   ("¿Qué valor tiene la obra benéfica?", "Es caridad continua que beneficia y deja huella, y se multiplica con sinceridad."),
   ("¿Cómo equilibra voluntariado y familia?", "Sin que el bien le quite deberes obligatorios, organizando el tiempo."),
   ("¿Cuál es la mejor obra?", "La constante aunque sea poca, con sinceridad por Dios."),
  ],
  "summary": "La obra benéfica es adoración y construcción; la mujer participa con sinceridad y equilibrio, persevera aunque sea poco, y su efecto permanece."
 },
 "pt": {
  "title": "A mulher e o voluntariado e a obra beneficente",
  "intro": "A obra beneficente é adoração e construção; a mulher participa em servir a sociedade, ajudar o necessitado e beneficiar com saber e esforço, buscando recompensa.",
  "secs": [
   ("Excelência", ["É caridade contínua que beneficia e deixa marca; o Islã ordena cooperar no bem e na piedade."], ("Corão 5:2", "Cooperai no bem e na piedade.")),
   ("Campos", ["Voluntariado em ensinar Corão, cuidar de órfãos, socorrer necessitados, reconciliar e servir a mesquita."]),
   ("Intenção", ["Deve ser sincera por Deus, sem ostentação nem fama; quem obra para as pessoas associa, e a recompensa vai com a sinceridade."]),
   ("Equilíbrio", ["Equilibra voluntariado com deveres de família e lar, sem que o bem lhe tire direitos obrigatórios."]),
   ("Efeito", ["Purifica a alma, traz bênção, fortalece a sociedade e faz da mulher modelo no bem."]),
   ("Continuidade", ["Pouco constante é melhor que muito interrompido; faz pequenas obras e persevera, ainda que uma hora semanal."], ("Muslim", "As obras mais amadas por Deus são as mais constantes, ainda que poucas.")),
  ],
  "qa": [
   ("Que valor tem a obra beneficente?", "É caridade contínua que beneficia e deixa marca, e se multiplica com sinceridade."),
   ("Como equilibra voluntariado e família?", "Sem que o bem lhe tire deveres obrigatórios, organizando o tempo."),
   ("Qual é a melhor obra?", "A constante ainda que pouca, com sinceridade por Deus."),
  ],
  "summary": "A obra beneficente é adoração e construção; a mulher participa com sinceridade e equilíbrio, persevera ainda que pouco, e seu efeito permanece."
 }
},
{
 "n": 85,
 "ar": {
  "title": "المرأة والأمانة في الوظيفة",
  "intro": "الوظيفة أمانة ومسؤولية، والمرأة المسلمة تؤدي عملها بإتقان وصدق، وتحفظ مال غيرها، وتلتزم بالوقت، ولا تستغل منصبها.",
  "secs": [
   ("الأمانة", ["الوظيفة عهد وأمانة، والموظفة مسؤولة عن عملها ووقتها ومال جهة عملها، وستُسأل عن ذلك."], ("النساء 58", "إن الله يأمركم أن تؤدوا الأمانات إلى أهلها.")),
   ("الإتقان", ["تؤدي المرأة عملها بإتقان، ولا تتهاون ولا تؤجل بغير عذر، فالإتقان عبادة وسبب للبركة."]),
   ("حفظ المال", ["تحفظ الموظفة مال جهة عملها، ولا تأخذ منه بغير حق، ولا تستعمل أغراض العمل في حاجاتها الشخصية."]),
   ("الوقت", ["تحترم وقت العمل، فلا تتأخر ولا تنشغل بأمور شخصية في وقت الوظيفة، فالوقت أمانة."]),
   ("عدم الاستغلال", ["لا تستغل المرأة منصبها لمصلحة شخصية أو واسطة، ولا تقبل رشوة، فذلك خيانة للأمانة."]),
   ("الأثر", ["الأمانة في الوظيفة تجلب الثقة والبركة، وتحفظ سمعة المرأة المسلمة، وتصلح المجتمع."]),
  ],
  "qa": [
   ("ما حكم الأمانة في الوظيفة؟", "واجبة، فالوظيفة عهد ومسؤولية، والموظفة مسؤولة عن عملها ووقتها ومال جهة عملها."),
   ("كيف تحفظ المرأة مال العمل؟", "بعدم الأخذ منه بغير حق، وعدم استعمال أغراض العمل لحاجاتها الشخصية."),
   ("ما أثر الأمانة في الوظيفة؟", "تجلب الثقة والبركة، وتحفظ السمعة، وتصلح المجتمع."),
  ],
  "summary": "الوظيفة أمانة، والمرأة تؤديها بإتقان وصدق وحفظ للمال والوقت، وتترك الاستغلال والرشوة، فتجلب الثقة والبركة."
 },
 "es": {
  "title": "La mujer y la honestidad en el empleo",
  "intro": "El empleo es depósito y responsabilidad; la mujer cumple con perfección y verdad, guarda el dinero ajeno, respeta el tiempo y no abusa de su cargo.",
  "secs": [
   ("Honestidad", ["El empleo es pacto y depósito; la empleada responde por su obra, su tiempo y el dinero de su empleador, y será preguntada."], ("Corán 4:58", "Dios os ordena devolver los depósitos a sus dueños.")),
   ("Perfección", ["Cumple su obra con perfección, sin negligencia ni retraso sin excusa; la perfección es adoración y bendición."]),
   ("Guardar el dinero", ["Guarda el dinero de su empleador, no toma sin derecho ni usa cosas del trabajo para necesidades personales."]),
   ("Tiempo", ["Respeta el horario: no llega tarde ni se ocupa de asuntos personales en tiempo de trabajo; el tiempo es depósito."]),
   ("No abusar", ["No usa su cargo para interés personal o favoritismo, ni acepta soborno, pues es traición al depósito."]),
   ("Efecto", ["La honestidad en el empleo trae confianza y bendición, guarda la reputación de la musulmana y reforma la sociedad."]),
  ],
  "qa": [
   ("¿Cuál es la norma de la honestidad en el empleo?", "Obligatoria; el empleo es pacto y responsabilidad por obra, tiempo y dinero."),
   ("¿Cómo guarda el dinero del trabajo?", "Sin tomar sin derecho ni usar cosas del trabajo para necesidades personales."),
   ("¿Qué efecto tiene?", "Trae confianza y bendición, guarda la reputación y reforma la sociedad."),
  ],
  "summary": "El empleo es depósito; la mujer lo cumple con perfección, verdad, cuidado del dinero y del tiempo, y sin abuso ni soborno."
 },
 "pt": {
  "title": "A mulher e a honestidade no emprego",
  "intro": "O emprego é depósito e responsabilidade; a mulher cumpre com perfeição e verdade, guarda o dinheiro alheio, respeita o tempo e não abusa do cargo.",
  "secs": [
   ("Honestidade", ["O emprego é pacto e depósito; a empregada responde por sua obra, seu tempo e o dinheiro de seu empregador, e será perguntada."], ("Corão 4:58", "Deus vos ordena devolver os depósitos a seus donos.")),
   ("Perfeição", ["Cumpre sua obra com perfeição, sem negligência nem atraso sem escusa; a perfeição é adoração e bênção."]),
   ("Guardar o dinheiro", ["Guarda o dinheiro de seu empregador, não toma sem direito nem usa coisas do trabalho para necessidades pessoais."]),
   ("Tempo", ["Respeita o horário: não chega tarde nem se ocupa de assuntos pessoais no tempo de trabalho; o tempo é depósito."]),
   ("Não abusar", ["Não usa seu cargo para interesse pessoal ou favoritismo, nem aceita suborno, pois é traição ao depósito."]),
   ("Efeito", ["A honestidade no emprego traz confiança e bênção, guarda a reputação da muçulmana e reforma a sociedade."]),
  ],
  "qa": [
   ("Qual é a norma da honestidade no emprego?", "Obrigatória; o emprego é pacto e responsabilidade por obra, tempo e dinheiro."),
   ("Como guarda o dinheiro do trabalho?", "Sem tomar sem direito nem usar coisas do trabalho para necessidades pessoais."),
   ("Que efeito tem?", "Traz confiança e bênção, guarda a reputação e reforma a sociedade."),
  ],
  "summary": "O emprego é depósito; a mulher o cumpre com perfeição, verdade, cuidado do dinheiro e do tempo, e sem abuso nem suborno."
 }
},
{
 "n": 86,
 "ar": {
  "title": "المرأة والتعامل مع غير المسلمين",
  "intro": "الإسلام يأمر بالعدل والإحسان مع جميع الناس، والمرأة المسلمة تحسن التعامل مع غير المسلمين، وتدعوهم بأخلاقها، وتحفظ دينها وهويّتها.",
  "secs": [
   ("العدل", ["أمر الله بالعدل مع الناس جميعًا، مسلمهم وغير مسلمهم، فلا يجوز ظلم غير المسلم ولا الاعتداء عليه."], ("الممتحنة 8", "أن تبروهم وتقسطوا إليهم إن الله يحب المقسطين.")),
   ("الإحسان", ["تحسن المرأة إلى جارها وزائرها وزملائها من غير المسلمين، بالكلمة الطيبة والهدية والمعاملة الحسنة."]),
   ("الدعوة بالقدوة", ["أعظم دعوة أن يرى غير المسلم أخلاق المسلمة في الصدق والأمانة والرحمة، فيتأثر بلا كلام."]),
   ("حدود التعامل", ["تحفظ المرأة حدودها في التعامل: لا تشارك في المحرم، ولا تتنازل عن دينها، ولا تتشبه بهم."]),
   ("الحوار", ["تجيب المرأة عن أسئلة غير المسلم عن الإسلام بحكمة ورفق، وتترك الجدال العقيم، وتدعو بالحسنى."], ("النحل 125", "وجادلهم بالتي هي أحسن.")),
   ("الأثر", ["حسن التعامل يعكس صورة حسنة عن الإسلام، ويقرب القلوب، ويحفظ المجتمع من العداوة."]),
  ],
  "qa": [
   ("كيف يكون العدل مع غير المسلمين؟", "بعدم الظلم والاعتداء، والإحسان إليهم، والبر والقسط."),
   ("ما حدود التعامل مع غير المسلمين؟", "حفظ الدين والهوية، وعدم المشاركة في المحرم، وعدم التشبه بهم."),
   ("كيف تدعو المرأة غير المسلمين؟", "بالقدوة وحسن الخلق، والحوار بالحكمة والرفق."),
  ],
  "summary": "الإسلام يأمر بالعدل والإحسان مع غير المسلمين، والمرأة تحسن التعامل وتدعو بالقدوة وتحفظ حدود دينها وهويّتها."
 },
 "es": {
  "title": "La mujer y el trato con no musulmanes",
  "intro": "El Islam ordena justicia y bondad con todos; la mujer musulmana trata bien a los no musulmanes, los llama con su ética y guarda su religión e identidad.",
  "secs": [
   ("Justicia", ["Dios ordena justicia con todos, musulmanes o no; no se permite injusticia ni agresión contra el no musulmán."], ("Corán 60:8", "Que seáis buenos y justos con ellos; Dios ama a los justos.")),
   ("Bondad", ["Trata bien a su vecino, visitante y colegas no musulmanes, con buena palabra, regalo y buen trato."]),
   ("Llamada con ejemplo", ["La mayor llamada es que el no musulmán vea la ética de la musulmana en verdad, honestidad y misericordia."]),
   ("Límites", ["Guarda sus límites: no participa en lo prohibido, no cede en su religión ni imita sus costumbres."]),
   ("Diálogo", ["Responde sus preguntas sobre el Islam con sabiduría y ternura, deja disputa estéril y llama con buenos modos."], ("Corán 16:125", "Y discute con ellos de la mejor manera.")),
   ("Efecto", ["El buen trato refleja buena imagen del Islam, acerca corazones y protege la sociedad de enemistad."]),
  ],
  "qa": [
   ("¿Cómo es la justicia con no musulmanes?", "Sin injusticia ni agresión, con bondad, bien y equidad."),
   ("¿Qué límites hay en el trato?", "Guardar religión e identidad, no participar en lo prohibido ni imitarlos."),
   ("¿Cómo llama la mujer al Islam?", "Con ejemplo, buen carácter y diálogo con sabiduría y ternura."),
  ],
  "summary": "El Islam ordena justicia y bondad con no musulmanes; la mujer trata bien, llama con ejemplo y guarda los límites de su religión e identidad."
 },
 "pt": {
  "title": "A mulher e o trato com não muçulmanos",
  "intro": "O Islã ordena justiça e bondade com todos; a mulher muçulmana trata bem os não muçulmanos, os chama com sua ética e guarda sua religião e identidade.",
  "secs": [
   ("Justiça", ["Deus ordena justiça com todos, muçulmanos ou não; não se permite injustiça nem agressão contra o não muçulmano."], ("Corão 60:8", "Que sejais bondosos e justos com eles; Deus ama os justos.")),
   ("Bondade", ["Trata bem seu vizinho, visitante e colegas não muçulmanos, com boa palavra, presente e bom trato."]),
   ("Chamado com exemplo", ["O maior chamado é que o não muçulmano veja a ética da muçulmana na verdade, honestidade e misericórdia."]),
   ("Limites", ["Guarda seus limites: não participa do proibido, não cede em sua religião nem imita seus costumes."]),
   ("Diálogo", ["Responde suas perguntas sobre o Islã com sabedoria e ternura, deixa disputa estéril e chama com bons modos."], ("Corão 16:125", "E discute com eles da melhor maneira.")),
   ("Efeito", ["O bom trato reflete boa imagem do Islã, aproxima corações e protege a sociedade da inimizade."]),
  ],
  "qa": [
   ("Como é a justiça com não muçulmanos?", "Sem injustiça nem agressão, com bondade, bem e equidade."),
   ("Que limites há no trato?", "Guardar religião e identidade, não participar do proibido nem imitá-los."),
   ("Como a mulher chama ao Islã?", "Com exemplo, bom caráter e diálogo com sabedoria e ternura."),
  ],
  "summary": "O Islã ordena justiça e bondade com não muçulmanos; a mulher trata bem, chama com exemplo e guarda os limites de sua religião e identidade."
 }
},
{
 "n": 87,
 "ar": {
  "title": "المرأة والدعوة بالقدوة",
  "intro": "الدعوة إلى الله بالقدوة من أعظم الأعمال، والمرأة تدعو بأخلاقها قبل كلامها، فبيتها ومجتمعها يريان فيها الصدق والرحمة والالتزام.",
  "secs": [
   ("الدعوة بالقدوة", ["أثر القدوة أقوى من الكلام، فالناس يتأثرون بما يرون من أخلاق المسلم أكثر مما يسمعون من مواعظه."]),
   ("القدوة في البيت", ["أعظم دعوة للمرأة في بيتها: أن يرى زوجها وأبناؤها فيها الصلاة والصدق والرحمة، فيقتدوا بها."]),
   ("الكلمة الطيبة", ["تدعو المرأة بالكلمة الطيبة والموعظة الحسنة، وتترك التنفير والتشديد، فالنفوس تنفر من الشدة."], ("آل عمران 159", "ولو كنت فظًّا غليظ القلب لانفضوا من حولك.")),
   ("الصبر على الأذى", ["الداعية قد تواجه أذى أو استهزاء، فتصبر وتحتسب، وتدعو بالحكمة، ولا تقابل الإساءة بمثلها."]),
   ("الدعاء", ["تدعو المرأة لمن تدعوه بالهداية، فالدعاء سلاح الداعية، وقد دعا الأنبياء لقومهم بالهداية."]),
   ("الأثر", ["الدعوة بالقدوة تربي أجيالًا، وتصلح المجتمع، وتجعل للمرأة أثرًا باقيًا بعد موتها."]),
  ],
  "qa": [
   ("ما أقوى أنواع الدعوة؟", "الدعوة بالقدوة، لأن الناس يتأثرون بالأخلاق أكثر من الكلام."),
   ("كيف تدعو المرأة في بيتها؟", "بأن يرى زوجها وأبناؤها فيها الصلاة والصدق والرحمة."),
   ("كيف تواجه الداعية الأذى؟", "بالصبر والاحتساب والحكمة والدعاء، وعدم مقابلة الإساءة بمثلها."),
  ],
  "summary": "الدعوة بالقدوة أعظم أثرًا من الكلام، والمرأة تدعو بأخلاقها في بيتها ومجتمعها، وتصبر وتدعو بالحكمة."
 },
 "es": {
  "title": "La mujer y la llamada con el ejemplo",
  "intro": "Llamar a Dios con el ejemplo es de las mayores obras; la mujer llama con su ética antes que con palabras, y su hogar y sociedad ven verdad, misericordia y compromiso.",
  "secs": [
   ("Llamada con ejemplo", ["El ejemplo influye más que las palabras; la gente se afecta por la ética que ve más que por sermones que oye."]),
   ("En el hogar", ["La mayor llamada es que su esposo e hijos vean en ella oración, verdad y misericordia, y la imiten."]),
   ("Buena palabra", ["Llama con buena palabra y bella exhortación, deja repulsión y dureza, pues las almas huyen de la severidad."], ("Corán 3:159", "Si fueras duro de corazón, se habrían alejado de ti.")),
   ("Paciencia", ["La que llama puede sufrir daño o burla; tiene paciencia, busca recompensa, llama con sabiduría y no responde igual."]),
   ("Súplica", ["Suplica por la guía de quien llama; la súplica es su arma, y los profetas suplicaron por sus pueblos."]),
   ("Efecto", ["La llamada con ejemplo educa generaciones, reforma la sociedad y deja a la mujer huella duradera."]),
  ],
  "qa": [
   ("¿Cuál es la llamada más fuerte?", "La llamada con el ejemplo, pues la gente se afecta más por la ética que por palabras."),
   ("¿Cómo llama en su hogar?", "Haciendo que esposo e hijos vean en ella oración, verdad y misericordia."),
   ("¿Cómo enfrenta el daño?", "Con paciencia, recompensa, sabiduría y súplica, sin responder igual."),
  ],
  "summary": "La llamada con ejemplo influye más que las palabras; la mujer llama con su ética en hogar y sociedad, tiene paciencia y suplica con sabiduría."
 },
 "pt": {
  "title": "A mulher e o chamado com o exemplo",
  "intro": "Chamar a Deus com o exemplo é das maiores obras; a mulher chama com sua ética antes das palavras, e seu lar e sociedade veem verdade, misericórdia e compromisso.",
  "secs": [
   ("Chamado com exemplo", ["O exemplo influencia mais que as palavras; as pessoas se afetam pela ética que veem mais que por sermões que ouvem."]),
   ("No lar", ["O maior chamado é que seu esposo e filhos vejam nela oração, verdade e misericórdia, e a imitem."]),
   ("Boa palavra", ["Chama com boa palavra e bela exortação, deixa repulsa e dureza, pois as almas fogem da severidade."], ("Corão 3:159", "Se fosses duro de coração, teriam se afastado de ti.")),
   ("Paciência", ["A que chama pode sofrer dano ou zombaria; tem paciência, busca recompensa, chama com sabedoria e não responde igual."]),
   ("Súplica", ["Suplica pela guia de quem chama; a súplica é sua arma, e os profetas suplicaram por seus povos."]),
   ("Efeito", ["O chamado com exemplo educa gerações, reforma a sociedade e deixa à mulher marca duradoura."]),
  ],
  "qa": [
   ("Qual é o chamado mais forte?", "O chamado com o exemplo, pois as pessoas se afetam mais pela ética que por palavras."),
   ("Como chama em seu lar?", "Fazendo que esposo e filhos vejam nela oração, verdade e misericórdia."),
   ("Como enfrenta o dano?", "Com paciência, recompensa, sabedoria e súplica, sem responder igual."),
  ],
  "summary": "O chamado com exemplo influencia mais que as palavras; a mulher chama com sua ética no lar e na sociedade, tem paciência e suplica com sabedoria."
 }
},
{
 "n": 88,
 "ar": {
  "title": "المرأة ووسائل التواصل: آداب وحدود",
  "intro": "وسائل التواصل نعمة إن أحسن استعمالها، ونقمة إن أسيء، والمرأة المسلمة تستعملها في الخير، وتحفظ وقتها وعرضها ودينها.",
  "secs": [
   ("النعمة والنقمة", ["الشبكة وسيلة، فمن استعملها في العلم والخير والدعوة نفعته، ومن استعملها في الغيبة والفتنة أضرته."]),
   ("حفظ الوقت", ["تحدد المرأة وقتًا لوسائل التواصل، ولا تدعها تسرق يومها، فالوقت أمانة ومسؤولية."]),
   ("حفظ العرض", ["لا تنشر المرأة صورها وأسرارها بغير حاجة، وتحفظ خصوصيتها وأسرتها، وتحذر من المحادثات المشبوهة."]),
   ("التحقق", ["لا تنشر المرأة خبرًا قبل التثبت، ولا تشارك ما يضر بالمسلمين، وتحذر من الشائعات والأخبار الكاذبة."], ("الحجرات 6", "إن جاءكم فاسق بنبأ فتبينوا.")),
   ("الأخلاق", ["تلتزم المسلمة بأخلاق الكلمة الطيبة، وتترك الشتم والغيبة والجدال، فما تكتبه محسوب عليها."]),
   ("الحدود", ["تترك الاختلاط المحرم والتشبه، وتحفظ حدودها في الصور والتعليقات والمتابعات."]),
  ],
  "qa": [
   ("كيف تستعمل المرأة وسائل التواصل؟", "في العلم والخير والدعوة، مع حفظ الوقت والعرض والدين."),
   ("ما حكم نشر الصور والأسرار؟", "لا تنشر بغير حاجة، وتحفظ خصوصيتها وأسرتها."),
   ("كيف تتعامل مع الأخبار؟", "تتثبت قبل النشر، ولا تشارك ما يضر بالمسلمين أو الشائعات."),
  ],
  "summary": "وسائل التواصل وسيلة، والمرأة تستعملها في الخير وتحفظ وقتها وعرضها ودينها، وتتثبت من الأخبار وتلتزم الأخلاق."
 },
 "es": {
  "title": "La mujer y las redes sociales: normas y límites",
  "intro": "Las redes son don si se usan bien y daño si se usan mal; la mujer las usa en el bien y guarda su tiempo, honor y religión.",
  "secs": [
   ("Don y daño", ["La red es medio: quien la usa para saber, bien y llamada se beneficia; quien la usa para maledicencia y tentación se daña."]),
   ("Tiempo", ["Fija tiempo para redes y no deja que roben su día; el tiempo es depósito y responsabilidad."]),
   ("Honor", ["No publica sus fotos ni secretos sin necesidad, guarda su privacidad y familia y evita conversaciones sospechosas."]),
   ("Verificar", ["No publica noticia sin comprobar ni comparte lo que daña a musulmanes; evita rumores y noticias falsas."], ("Corán 49:6", "Si un malvado os trae una noticia, verificad.")),
   ("Ética", ["Mantiene buena palabra y deja insulto, maledicencia y disputa; lo que escribe se le cuenta."]),
   ("Límites", ["Deja mezcla ilícita e imitación, y guarda sus límites en fotos, comentarios y seguidos."]),
  ],
  "qa": [
   ("¿Cómo usa la mujer las redes?", "En saber, bien y llamada, guardando tiempo, honor y religión."),
   ("¿Qué norma hay sobre fotos y secretos?", "No publicar sin necesidad, y guardar privacidad y familia."),
   ("¿Cómo trata las noticias?", "Verifica antes de publicar y no comparte daño ni rumores."),
  ],
  "summary": "Las redes son medio; la mujer las usa en el bien, guarda tiempo, honor y religión, verifica noticias y mantiene la ética."
 },
 "pt": {
  "title": "A mulher e as redes sociais: normas e limites",
  "intro": "As redes são dom se usadas bem e dano se mal usadas; a mulher as usa no bem e guarda seu tempo, honra e religião.",
  "secs": [
   ("Dom e dano", ["A rede é meio: quem a usa para saber, bem e chamado se beneficia; quem a usa para maledicência e tentação se prejudica."]),
   ("Tempo", ["Fixa tempo para redes e não deixa que roubem seu dia; o tempo é depósito e responsabilidade."]),
   ("Honra", ["Não publica suas fotos nem segredos sem necessidade, guarda sua privacidade e família e evita conversas suspeitas."]),
   ("Verificar", ["Não publica notícia sem comprovar nem partilha o que prejudica muçulmanos; evita rumores e notícias falsas."], ("Corão 49:6", "Se um malvado vos traz uma notícia, verificai.")),
   ("Ética", ["Mantém boa palavra e deixa insulto, maledicência e disputa; o que escreve lhe é contado."]),
   ("Limites", ["Deixa mistura ilícita e imitação, e guarda seus limites em fotos, comentários e seguidores."]),
  ],
  "qa": [
   ("Como usa a mulher as redes?", "No saber, bem e chamado, guardando tempo, honra e religião."),
   ("Que norma há sobre fotos e segredos?", "Não publicar sem necessidade, e guardar privacidade e família."),
   ("Como trata as notícias?", "Verifica antes de publicar e não partilha dano nem rumores."),
  ],
  "summary": "As redes são meio; a mulher as usa no bem, guarda tempo, honra e religião, verifica notícias e mantém a ética."
 }
},
{
 "n": 89,
 "ar": {
  "title": "المرأة وحفظ الأسرار",
  "intro": "حفظ السر من الأمانة وقوة الشخصية، والمرأة المسلمة تحفظ أسرار بيتها وأسرتها وصديقاتها، ولا تفشي ما اؤتمنت عليه.",
  "secs": [
   ("السر أمانة", ["السر أمانة في عنق من اؤتمن عليه، وإفشاؤه خيانة، وقد أمر الإسلام بحفظ الأمانات والعهود."]),
   ("سر البيت", ["أسرار البيت بين الزوجين أمانة عظيمة، ولا يجوز إفشاؤها، وقد نهى النبي ﷺ عن إفشاء سر الفراش."]),
   ("سر الصديقة", ["تحفظ المرأة سر صديقتها، ولا تنقله لمجلس، فإفشاء السر يقطع الثقة ويورث العداوة."]),
   ("الحديث العام", ["تحذر المرأة من الحديث عن خصوصيات الناس في المجالس، وتترك نقل الكلام الذي يضر."]),
   ("الاستئذان", ["إذا احتاجت المرأة أن تذكر أمرًا يخص غيرها، استأذنت أو سترت، ولا تفشي بغير إذن."]),
   ("الأثر", ["حفظ السر يجلب الثقة والاحترام، ويحفظ البيوت من التصدع، ويجعل المرأة موضع أمانة."]),
  ],
  "qa": [
   ("لماذا السر أمانة؟", "لأن إفشاءه خيانة، وقد أمر الإسلام بحفظ الأمانات والعهود."),
   ("ما حكم إفشاء أسرار البيت؟", "محرم، وهو أمانة عظيمة بين الزوجين."),
   ("كيف تحفظ المرأة سر صديقتها؟", "بعدم نقله لمجلس، وستر ما اؤتمنت عليه."),
  ],
  "summary": "السر أمانة، والمرأة تحفظ أسرار بيتها وأسرتها وصديقاتها، وتترك الإفشاء، فتجلب الثقة وتحفظ البيوت."
 },
 "es": {
  "title": "La mujer y la guarda de secretos",
  "intro": "Guardar el secreto es honestidad y fortaleza; la mujer guarda secretos de su hogar, familia y amigas, y no divulga lo que se le confió.",
  "secs": [
   ("Depósito", ["El secreto es depósito de quien lo recibe; divulgarlo es traición, y el Islam ordena guardar depósitos y pactos."]),
   ("Del hogar", ["Los secretos del hogar entre esposos son gran depósito y no se divulgan; el Profeta prohibió divulgar el secreto conyugal."]),
   ("De la amiga", ["Guarda el secreto de su amiga y no lo lleva a reuniones; divulgarlo rompe confianza y crea enemistad."]),
   ("Charla general", ["Evita hablar de intimidades ajenas en reuniones y deja transmitir palabras dañinas."]),
   ("Permiso", ["Si necesita mencionar algo de otro, pide permiso o cubre, y no divulga sin autorización."]),
   ("Efecto", ["Guardar secretos trae confianza y respeto, protege hogares de ruptura y hace a la mujer digna de confianza."]),
  ],
  "qa": [
   ("¿Por qué el secreto es depósito?", "Porque divulgarlo es traición, y el Islam ordena guardar depósitos y pactos."),
   ("¿Cuál es la norma de divulgar secretos del hogar?", "Prohibido; es gran depósito entre los esposos."),
   ("¿Cómo guarda el secreto de su amiga?", "No llevándolo a reuniones y cubriendo lo confiado."),
  ],
  "summary": "El secreto es depósito; la mujer guarda secretos de hogar, familia y amigas, deja divulgarlos, y gana confianza y protege hogares."
 },
 "pt": {
  "title": "A mulher e a guarda de segredos",
  "intro": "Guardar o segredo é honestidade e fortaleza; a mulher guarda segredos de seu lar, família e amigas, e não divulga o que lhe foi confiado.",
  "secs": [
   ("Depósito", ["O segredo é depósito de quem o recebe; divulgá-lo é traição, e o Islã ordena guardar depósitos e pactos."]),
   ("Do lar", ["Os segredos do lar entre esposos são grande depósito e não se divulgam; o Profeta proibiu divulgar o segredo conjugal."]),
   ("Da amiga", ["Guarda o segredo de sua amiga e não o leva a reuniões; divulgá-lo rompe confiança e cria inimizade."]),
   ("Conversa geral", ["Evita falar de intimidades alheias em reuniões e deixa transmitir palavras danosas."]),
   ("Permissão", ["Se precisa mencionar algo de outro, pede permissão ou cobre, e não divulga sem autorização."]),
   ("Efeito", ["Guardar segredos traz confiança e respeito, protege lares de ruptura e torna a mulher digna de confiança."]),
  ],
  "qa": [
   ("Por que o segredo é depósito?", "Porque divulgá-lo é traição, e o Islã ordena guardar depósitos e pactos."),
   ("Qual é a norma de divulgar segredos do lar?", "Proibido; é grande depósito entre os esposos."),
   ("Como guarda o segredo da amiga?", "Não levando a reuniões e cobrindo o confiado."),
  ],
  "summary": "O segredo é depósito; a mulher guarda segredos de lar, família e amigas, deixa divulgá-los, e ganha confiança e protege lares."
 }
},
{
 "n": 90,
 "ar": {
  "title": "مراجعة المحطة السابعة",
  "intro": "بعد تسعين درسًا نراجع علاقات المرأة بمجتمعها: الجار والصديقة والعمل والتطوع والوظيفة وغير المسلمين والدعوة ووسائل التواصل وحفظ الأسرار.",
  "secs": [
   ("العلاقات", ["حسن الجوار والصديقة الصالحة يبنيان مجتمعًا متعاونًا، والمرأة تحسن الاختيار وتحفظ الحقوق."]),
   ("العمل", ["العمل مشروع بضوابط، والوظيفة أمانة، والتطوع عبادة، وكلها تحتاج إتقانًا وأخلاقًا وتوازنًا مع البيت."]),
   ("التعامل مع الآخر", ["العدل والإحسان مع غير المسلمين، والدعوة بالقدوة، والحوار بالحكمة، تعكس صورة الإسلام الحسنة."]),
   ("اللسان والقلم", ["وسائل التواصل تحتاج تثبتًا وأخلاقًا وحفظ وقت وعرض، وحفظ الأسرار أمانة في كل مجلس."]),
   ("التوازن", ["المرأة تجمع بين البيت والمجتمع والعمل والخير، وتحتاج تنظيمًا وأولويات واضحة."]),
   ("خطة", ["تضع المرأة خطة لعلاقاتها: إحسان الجار، صحبة صالحة، أمانة في العمل، وتطوع مستمر، ومراجعة دورية."]),
  ],
  "qa": [
   ("ما أهم علاقات المرأة في المجتمع؟", "الجار والصديقة والعمل والتطوع والتعامل مع الآخرين وحفظ الأسرار."),
   ("كيف تجمع المرأة بين البيت والمجتمع؟", "بالتنظيم والأولويات والتوازن، واحتساب الأعمال."),
   ("ما ضابط التعامل مع الآخرين؟", "العدل والإحسان والدعوة بالقدوة والحوار بالحكمة."),
  ],
  "summary": "المحطة السابعة تجمع علاقات المرأة بمجتمعها: الجار والصديقة والعمل والتطوع والآخرين ووسائل التواصل والأسرار، وتحتاج توازنًا وأخلاقًا."
 },
 "es": {
  "title": "Repaso de la séptima etapa",
  "intro": "Tras noventa lecciones repasamos las relaciones de la mujer con su sociedad: vecino, amiga, trabajo, voluntariado, empleo, no musulmanes, llamada, redes y secretos.",
  "secs": [
   ("Relaciones", ["Buena vecindad y buena amiga construyen sociedad solidaria; la mujer elige bien y guarda derechos."]),
   ("Trabajo", ["El trabajo es lícito con normas, el empleo es depósito, el voluntariado adoración; todo exige perfección, ética y equilibrio con el hogar."]),
   ("Trato con otros", ["Justicia y bondad con no musulmanes, llamada con ejemplo y diálogo con sabiduría reflejan buena imagen del Islam."]),
   ("Lengua y pluma", ["Las redes exigen verificación, ética y cuidado de tiempo y honor; guardar secretos es depósito en toda reunión."]),
   ("Equilibrio", ["La mujer combina hogar, sociedad, trabajo y bien; necesita organización y prioridades claras."]),
   ("Plan", ["Traza un plan de relaciones: bondad al vecino, buena compañía, honestidad laboral, voluntariado constante y revisión."]),
  ],
  "qa": [
   ("¿Cuáles son las relaciones clave?", "Vecino, amiga, trabajo, voluntariado, trato con otros y guarda de secretos."),
   ("¿Cómo combina hogar y sociedad?", "Con organización, prioridades, equilibrio y buscando recompensa."),
   ("¿Cuál es la norma del trato con otros?", "Justicia, bondad, llamada con ejemplo y diálogo con sabiduría."),
  ],
  "summary": "La séptima etapa reúne las relaciones de la mujer con su sociedad: vecino, amiga, trabajo, voluntariado, otros, redes y secretos, con equilibrio y ética."
 },
 "pt": {
  "title": "Revisão da sétima etapa",
  "intro": "Após noventa lições revisamos as relações da mulher com sua sociedade: vizinho, amiga, trabalho, voluntariado, emprego, não muçulmanos, chamado, redes e segredos.",
  "secs": [
   ("Relações", ["Boa vizinhança e boa amiga constroem sociedade solidária; a mulher escolhe bem e guarda direitos."]),
   ("Trabalho", ["O trabalho é lícito com normas, o emprego é depósito, o voluntariado adoração; tudo exige perfeição, ética e equilíbrio com o lar."]),
   ("Trato com outros", ["Justiça e bondade com não muçulmanos, chamado com exemplo e diálogo com sabedoria refletem boa imagem do Islã."]),
   ("Língua e pena", ["As redes exigem verificação, ética e cuidado de tempo e honra; guardar segredos é depósito em toda reunião."]),
   ("Equilíbrio", ["A mulher combina lar, sociedade, trabalho e bem; precisa de organização e prioridades claras."]),
   ("Plano", ["Traça um plano de relações: bondade ao vizinho, boa companhia, honestidade laboral, voluntariado constante e revisão."]),
  ],
  "qa": [
   ("Quais são as relações-chave?", "Vizinho, amiga, trabalho, voluntariado, trato com outros e guarda de segredos."),
   ("Como combina lar e sociedade?", "Com organização, prioridades, equilíbrio e buscando recompensa."),
   ("Qual é a norma do trato com outros?", "Justiça, bondade, chamado com exemplo e diálogo com sabedoria."),
  ],
  "summary": "A sétima etapa reúne as relações da mulher com sua sociedade: vizinho, amiga, trabalho, voluntariado, outros, redes e segredos, com equilíbrio e ética."
 }
},
]
