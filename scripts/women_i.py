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
 "n": 51,
 "ar": {
  "title": "المرأة في رمضان: الصيام والقيام",
  "intro": "رمضان شهر الرحمة والقرآن، والمرأة المسلمة تجتهد فيه بالصيام والقيام والقرآن، وتجمع بين عبادة نفسها ورعاية أسرتها بترتيب وحكمة.",
  "secs": [
   ("فضل رمضان", ["رمضان شهر أوله رحمة وأوسطه مغفرة وآخره عتق من النار، تضاعف فيه الحسنات، وتفتح فيه أبواب الجنان."], ("البقرة 185", "شهر رمضان الذي أنزل فيه القرآن هدى للناس.")),
   ("الصيام", ["الصيام فريضة على المرأة البالغة القادرة، والحائض والنفساء تفطران وتقضيان الصيام، ولا تقضيان الصلاة."]),
   ("القيام", ["قيام رمضان سنة مؤكدة، وللمرأة أن تصلي في بيتها أو في المسجد، وتحرص على التراويح ما استطاعت."], ("البخاري", "من قام رمضان إيمانًا واحتسابًا غفر له ما تقدم من ذنبه.")),
   ("تدبير البيت", ["تعد المرأة السحور والإفطار، وتنظم وقتها ليكون لها ورد من القرآن والذكر، فلا يشغلها الطهي عن العبادة."]),
   ("العشر الأواخر", ["تتحرى المرأة ليلة القدر في العشر الأواخر، وتكثر من الدعاء والقيام والصدقة، وتعلم أبناءها فضل هذه الليالي."]),
   ("تعليم الأبناء", ["تصوم الأم مع أبنائها ولو بعض اليوم، وتشجعهم على الصلاة والصدقة، فتربي فيهم حب رمضان وعبادته."]),
  ],
  "qa": [
   ("هل تقضي الحائض الصلاة في رمضان؟", "لا تقضي الصلاة، وتقضي الصيام الواجب فقط."),
   ("ما فضل قيام رمضان؟", "من قام رمضان إيمانًا واحتسابًا غفر له ما تقدم من ذنبه."),
   ("كيف توازن المرأة بين العبادة والبيت في رمضان؟", "بترتيب الوقت ليكون لها ورد قرآني وذكر، مع إعداد الطعام وتعليم الأبناء."),
  ],
  "summary": "رمضان فرصة للصيام والقيام والقرآن، والمرأة تجمع بين عبادة نفسها ورعاية أسرتها، وتستثمر العشر الأواخر وتربي أبناءها."
 },
 "es": {
  "title": "La mujer en Ramadán: ayuno y oración nocturna",
  "intro": "Ramadán es mes de misericordia y Corán; la mujer musulmana se esfuerza en ayuno, oración nocturna y recitación, combinando su adoración con el cuidado de su familia.",
  "secs": [
   ("Excelencia", ["Ramadán es mes de misericordia, perdón y liberación del fuego; las buenas obras se multiplican y se abren las puertas del Paraíso."], ("Corán 2:185", "El mes de Ramadán en que se reveló el Corán, guía para la gente.")),
   ("El ayuno", ["Es deber de la mujer adulta capaz; la menstruante y la puérpera no ayunan y recuperan el ayuno, pero no la oración."]),
   ("Oración nocturna", ["La oración de Ramadán es Sunna confirmada; la mujer reza en casa o en la mezquita y busca el tarawih cuanto puede."], ("Bujari", "Quien rece Ramadán con fe y esperanza, se le perdonan sus pecados.")),
   ("Organizar el hogar", ["Prepara suhur e iftar y organiza su tiempo para tener porción de Corán y recuerdo, sin que la cocina le quite la adoración."]),
   ("Últimas diez", ["Busca la noche del destino en las últimas diez, multiplica súplica, oración y caridad, y enseña a sus hijos su valor."]),
   ("Enseñar a los hijos", ["Ayuna con sus hijos aunque sea parte del día, y los anima a orar y dar caridad, sembrando amor por Ramadán."]),
  ],
  "qa": [
   ("¿Recupera la menstruante la oración?", "No recupera la oración, solo el ayuno obligatorio."),
   ("¿Cuál es la recompensa de la oración de Ramadán?", "Quien rece Ramadán con fe y esperanza, se le perdonan sus pecados."),
   ("¿Cómo equilibra adoración y hogar?", "Organizando el tiempo con porción coránica y recuerdo, comida y educación de los hijos."),
  ],
  "summary": "Ramadán es ocasión de ayuno, oración y Corán; la mujer combina su adoración con la familia, aprovecha las últimas diez y educa a sus hijos."
 },
 "pt": {
  "title": "A mulher no Ramadan: jejum e oração noturna",
  "intro": "O Ramadan é mês de misericórdia e Corão; a mulher muçulmana se esforça no jejum, oração noturna e recitação, combinando adoração e cuidado da família.",
  "secs": [
   ("Excelência", ["O Ramadan é mês de misericórdia, perdão e libertação do fogo; as boas obras se multiplicam e se abrem as portas do Paraíso."], ("Corão 2:185", "O mês do Ramadan em que se revelou o Corão, guia para as pessoas.")),
   ("O jejum", ["É dever da mulher adulta capaz; a menstruada e a puérpera não jejuam e recuperam o jejum, mas não a oração."]),
   ("Oração noturna", ["A oração do Ramadan é Sunna confirmada; a mulher reza em casa ou na mesquita e busca o tarawih quanto pode."], ("Bujari", "Quem reza o Ramadan com fé e esperança tem seus pecados perdoados.")),
   ("Organizar o lar", ["Prepara suhur e iftar e organiza o tempo para ter porção de Corão e lembrança, sem que a cozinha lhe tire a adoração."]),
   ("Últimas dez", ["Busca a noite do destino nas últimas dez, multiplica súplica, oração e caridade, e ensina aos filhos seu valor."]),
   ("Ensinar aos filhos", ["Jejua com os filhos ainda que parte do dia, e os anima a orar e dar caridade, semeando amor pelo Ramadan."]),
  ],
  "qa": [
   ("A menstruada recupera a oração?", "Não recupera a oração, apenas o jejum obrigatório."),
   ("Qual é a recompensa da oração do Ramadan?", "Quem reza o Ramadan com fé e esperança tem seus pecados perdoados."),
   ("Como equilibra adoração e lar?", "Organizando o tempo com porção corânica e lembrança, comida e educação dos filhos."),
  ],
  "summary": "O Ramadan é ocasião de jejum, oração e Corão; a mulher combina adoração e família, aproveita as últimas dez e educa os filhos."
 }
},
{
 "n": 52,
 "ar": {
  "title": "المرأة والحج والعمرة",
  "intro": "الحج ركن من أركان الإسلام على المستطيع، والمرأة تحج مع محرم، وتتعلم أحكام الإحرام والطواف والسعي، وتتحلى بالصبر وحسن الخلق.",
  "secs": [
   ("وجوب الحج", ["الحج واجب مرة في العمر على المسلم البالغ القادر، والمرأة كالرجل في الوجوب إذا توفرت الاستطاعة البدنية والمالية."], ("آل عمران 97", "ولله على الناس حج البيت من استطاع إليه سبيلًا.")),
   ("المحرم", ["تشترط الشريعة للمرأة محرمًا في الحج والسفر، وهو الزوج أو من تحرم عليه بالنسب أو الرضاع أو المصاهرة."]),
   ("الإحرام واللباس", ["تحرم المرأة في ثيابها الساترة دون لباس خاص، وتتجنب الطيب والنقاب والقفازين في الإحرام على خلاف معروف."]),
   ("الطواف والسعي", ["تطوف سبعة أشواط وتصلي ركعتين وتسعى بين الصفا والمروة، وتتحلى بالصبر على الزحام ومراعاة الضعفاء."]),
   ("العمرة", ["العمرة سنة مؤكدة في العمر، وتصح من المرأة في أي وقت مع المحرم، وهي زيارة للبيت وتكفير للذنوب."]),
   ("آداب الحج", ["من آداب الحج حسن الخلق وترك الجدال والرفث، والرفق بالنساء والعجائز، والحرص على الطاعة وذكر الله."], ("البقرة 197", "فمن فرض فيهن الحج فلا رفث ولا فسوق ولا جدال في الحج.")),
  ],
  "qa": [
   ("هل الحج واجب على المرأة؟", "نعم، مرة في العمر إذا كانت بالغة قادرة مستطيعة."),
   ("هل تشترط المحرم للمرأة في الحج؟", "نعم، تشترط الشريعة محرمًا معها في الحج والسفر."),
   ("ما آداب الحج؟", "حسن الخلق، وترك الرفث والفسوق والجدال، والرفق بالضعفاء، والذكر والطاعة."),
  ],
  "summary": "الحج واجب على المستطيعة مع محرم، ويحتاج تعلم أحكام الإحرام والطواف والسعي، ويلزمه الصبر وحسن الخلق."
 },
 "es": {
  "title": "La mujer y la peregrinación mayor y menor",
  "intro": "La peregrinación es pilar del Islam para quien puede; la mujer peregrina con un pariente cercano, aprende las normas de ihram, circumvalación y sa'i, y cultiva paciencia.",
  "secs": [
   ("Obligación", ["Es deber una vez en la vida para el musulmán adulto capaz; la mujer igual que el hombre si tiene capacidad física y económica."], ("Corán 3:97", "Dios tiene derecho a que la gente peregrine a la Casa, quien pueda.")),
   ("Pariente cercano", ["La ley exige a la mujer un pariente cercano en la peregrinación y el viaje: esposo o quien le está prohibido por sangre, lactancia o afinidad."]),
   ("Ihram y vestido", ["Entra en ihram con ropa que cubre, sin prenda especial, evitando perfume, velo facial y guantes según diferencia conocida."]),
   ("Circumvalación y sa'i", ["Da siete vueltas, reza dos unidades y hace sa'i entre Safa y Marwa, con paciencia ante multitudes y cuidado de los débiles."]),
   ("La peregrinación menor", ["La umrah es Sunna confirmada una vez en la vida, válida en cualquier tiempo con pariente cercano, y borra pecados."]),
   ("Normas", ["Buen carácter, evitar obscenidad, desvío y disputa, ternura con mujeres y ancianos, y constancia en adoración y recuerdo."], ("Corán 2:197", "Quien decide la peregrinación no tenga relación, ni desobediencia, ni disputa.")),
  ],
  "qa": [
   ("¿Es obligatoria la peregrinación para la mujer?", "Sí, una vez en la vida si es adulta, capaz y tiene medios."),
   ("¿Se exige pariente cercano?", "Sí, la ley lo exige en la peregrinación y el viaje."),
   ("¿Qué normas tiene?", "Buen carácter, evitar obscenidad y disputa, ternura con los débiles y recuerdo."),
  ],
  "summary": "La peregrinación es deber para la capaz con pariente cercano, requiere aprender ihram, circumvalación y sa'i, y paciencia y buen carácter."
 },
 "pt": {
  "title": "A mulher e a peregrinação maior e menor",
  "intro": "A peregrinação é pilar do Islã para quem pode; a mulher peregrina com um parente próximo, aprende as normas de ihram, circumvolução e sa'i, e cultiva paciência.",
  "secs": [
   ("Obrigação", ["É dever uma vez na vida para o muçulmano adulto capaz; a mulher igual ao homem se tem capacidade física e econômica."], ("Corão 3:97", "Deus tem direito a que as pessoas peregrinem à Casa, quem puder.")),
   ("Parente próximo", ["A lei exige à mulher um parente próximo na peregrinação e viagem: esposo ou quem lhe é proibido por sangue, amamentação ou afinidade."]),
   ("Ihram e vestido", ["Entra no ihram com roupa que cobre, sem peça especial, evitando perfume, véu facial e luvas conforme diferença conhecida."]),
   ("Circumvolução e sa'i", ["Dá sete voltas, reza duas unidades e faz sa'i entre Safa e Marwa, com paciência diante das multidões e cuidado dos fracos."]),
   ("A peregrinação menor", ["A umrah é Sunna confirmada uma vez na vida, válida em qualquer tempo com parente próximo, e apaga pecados."]),
   ("Normas", ["Bom caráter, evitar obscenidade, desvio e disputa, ternura com mulheres e idosos, e constância na adoração e lembrança."], ("Corão 2:197", "Quem decide a peregrinação não tenha relação, nem desobediência, nem disputa.")),
  ],
  "qa": [
   ("A peregrinação é obrigatória para a mulher?", "Sim, uma vez na vida se é adulta, capaz e tem meios."),
   ("Exige-se parente próximo?", "Sim, a lei o exige na peregrinação e na viagem."),
   ("Que normas tem?", "Bom caráter, evitar obscenidade e disputa, ternura com os fracos e lembrança."),
  ],
  "summary": "A peregrinação é dever para a capaz com parente próximo, requer aprender ihram, circumvolução e sa'i, e paciência e bom caráter."
 }
},
{
 "n": 53,
 "ar": {
  "title": "الزكاة والصدقة للمرأة",
  "intro": "الزكاة ركن من أركان الإسلام، والمرأة كالرجل في وجوبها إذا ملكت النصاب، والصدقة تطوع يزيد البركة ويطهر القلب ويواسي المحتاجين.",
  "secs": [
   ("وجوب الزكاة", ["الزكاة حق واجب في المال لمن بلغ النصاب وحال عليه الحول، والمرأة تجب عليها إذا ملكت مالًا بالغًا للنصاب."], ("التوبة 103", "خذ من أموالهم صدقة تطهرهم وتزكيهم بها.")),
   ("زكاة المال والذهب", ["تجب في النقود والذهب والفضة وعروض التجارة، بمقدار ربع العشر أي اثنان ونصف في المائة بعد بلوغ النصاب."]),
   ("زكاة الفطر", ["تجب على المسلم عن نفسه وعن من تلزمه نفقته، وتُخرج قبل صلاة العيد من الطعام أو قيمته، وهي طهرة للصائم."]),
   ("صدقة التطوع", ["الصدقة تطوع في أي وقت وبأي مبلغ، ولو كان قليلًا، وتكون في السر أفضل، وتطفئ الخطيئة وتجلب البركة."]),
   ("الإنفاق في السر", ["من أفضل الصدقة ما كان خفيًّا لا يعلمه إلا الله، ويحفظ كرامة الفقير، ويكون عن ظهر غنى، ويبدأ بالأقربين."]),
   ("تعليم الأبناء", ["تعلم الأم أبناءها أن يضعوا جزءًا من مصروفهم للصدقة، وتشركهم في اختيار المحتاجين، فتنشئ فيهم الرحمة والمسؤولية."]),
  ],
  "qa": [
   ("هل تجب الزكاة على المرأة؟", "نعم، إذا ملكت مالًا بلغ النصاب وحال عليه الحول."),
   ("كم مقدار زكاة المال؟", "ربع العشر، أي اثنان ونصف في المائة من المال."),
   ("ما فضل الصدقة في السر؟", "أفضل من الصدقة العلنية، تحفظ كرامة الفقير وتطفئ الخطيئة."),
  ],
  "summary": "الزكاة حق في المال بلغ النصاب، والصدقة تطوع يطهر القلب، ويستحب الإسرار بها، وتعليم الأبناء الرحمة والمسؤولية."
 },
 "es": {
  "title": "El zakat y la caridad para la mujer",
  "intro": "El zakat es pilar del Islam y la mujer igual al hombre en su obligación si posee el mínimo; la caridad voluntaria aumenta bendición, purifica y consuela.",
  "secs": [
   ("Obligación", ["El zakat es derecho obligatorio en el dinero que alcanza el mínimo y pasa un año; la mujer lo debe si posee ese dinero."], ("Corán 9:103", "Toma de sus bienes una caridad que los purifique y los haga crecer.")),
   ("Dinero y oro", ["Se debe en monedas, oro, plata y mercancías, un cuarto del décimo, es decir dos y medio por ciento tras el mínimo."]),
   ("Zakat al-Fitr", ["Es deber del musulmán por sí y por quien mantiene, antes de la oración del Eid, en comida o valor, y purifica al ayunante."]),
   ("Caridad voluntaria", ["Se da en cualquier tiempo y cantidad, aunque sea poca, mejor en secreto, apaga la falta y trae bendición."]),
   ("En secreto", ["La mejor caridad es la oculta que solo Dios conoce, protege la dignidad del pobre, es con holgura y empieza por los cercanos."]),
   ("Enseñar a los hijos", ["La madre enseña a dar parte de su paga en caridad y los incluye en elegir necesitados, formando misericordia y responsabilidad."]),
  ],
  "qa": [
   ("¿Es obligatorio el zakat para la mujer?", "Sí, si posee dinero que alcanza el mínimo y pasa un año."),
   ("¿Cuánto es el zakat del dinero?", "Un cuarto del décimo, dos y medio por ciento del dinero."),
   ("¿Qué valor tiene la caridad en secreto?", "Es mejor que la pública, protege la dignidad del pobre y apaga la falta."),
  ],
  "summary": "El zakat es derecho del dinero que alcanza el mínimo, y la caridad purifica; se recomienda en secreto y educar a los hijos en misericordia."
 },
 "pt": {
  "title": "O zakat e a caridade para a mulher",
  "intro": "O zakat é pilar do Islã e a mulher igual ao homem na obrigação se possui o mínimo; a caridade voluntária aumenta bênção, purifica e consola.",
  "secs": [
   ("Obrigação", ["O zakat é direito obrigatório no dinheiro que alcança o mínimo e passa um ano; a mulher o deve se possui esse dinheiro."], ("Corão 9:103", "Toma de seus bens uma caridade que os purifique e os faça crescer.")),
   ("Dinheiro e ouro", ["Deve-se em moedas, ouro, prata e mercadorias, um quarto do décimo, ou seja dois e meio por cento após o mínimo."]),
   ("Zakat al-Fitr", ["É dever do muçulmano por si e por quem sustenta, antes da oração do Eid, em comida ou valor, e purifica o jejuador."]),
   ("Caridade voluntária", ["Dá-se em qualquer tempo e quantia, ainda que pouca, melhor em segredo, apaga a falta e traz bênção."]),
   ("Em segredo", ["A melhor caridade é a oculta que só Deus conhece, protege a dignidade do pobre, é com folga e começa pelos próximos."]),
   ("Ensinar aos filhos", ["A mãe ensina a dar parte da mesada em caridade e os inclui na escolha de necessitados, formando misericórdia e responsabilidade."]),
  ],
  "qa": [
   ("O zakat é obrigatório para a mulher?", "Sim, se possui dinheiro que alcança o mínimo e passa um ano."),
   ("Quanto é o zakat do dinheiro?", "Um quarto do décimo, dois e meio por cento do dinheiro."),
   ("Que valor tem a caridade em segredo?", "É melhor que a pública, protege a dignidade do pobre e apaga a falta."),
  ],
  "summary": "O zakat é direito do dinheiro que alcança o mínimo, e a caridade purifica; recomenda-se em segredo e educar os filhos na misericórdia."
 }
},
{
 "n": 54,
 "ar": {
  "title": "المرأة والعيد والمناسبات الإسلامية",
  "intro": "العيدان من شعائر الإسلام، والمرأة المسلمة تشارك فيهما بالفرح المشروع والتكبير والصلاة وصلة الأرحام، وتجتنب البدع والإسراف.",
  "secs": [
   ("العيدان", ["عيد الفطر بعد رمضان وعيد الأضحى بعد الحج، وهما يوم فرح وعبادة، شرعهما الله لإدخال السرور على المسلمين."]),
   ("آداب العيد", ["من آداب العيد الاغتسال والتطيب ولبس أحسن الثياب، والتكبير، وإدخال السرور على الأهل والأطفال."]),
   ("صلاة العيد", ["تشرع صلاة العيد للرجال والنساء، وتخرج المرأة إليها متحجبة غير متطيبة، وتستمع للخطبة وتشارك المسلمين فرحهم."], ("البخاري", "كان النبي ﷺ يأمر النساء بالخروج إلى العيد.")),
   ("صلة الرحم", ["يستحب في العيد زيارة الأرحام والجيران، وتهنئة المسلمين، وإصلاح ذات البين، وترك القطيعة والخصام."]),
   ("إدخال السرور", ["من السنة إدخال السرور على الأطفال والضعفاء، بالهدية والكلمة الطيبة، فالعيد فرصة لتقوية الروابط الأسرية."]),
   ("تجنب البدع", ["يجب تجنب البدع في العيد كالاجتماع على أمور لم تشرع، والإسراف في الطعام واللباس، والاختلاط المحرم."]),
  ],
  "qa": [
   ("هل تخرج المرأة لصلاة العيد؟", "نعم، تشرع لها المشاركة متحجبة غير متطيبة، وتستمع للخطبة."),
   ("ما آداب العيد؟", "الاغتسال والتطيب ولبس أحسن الثياب والتكبير وإدخال السرور وصلة الأرحام."),
   ("ما البدع التي تجتنب في العيد؟", "الاجتماع على أمور لم تشرع، والإسراف، والاختلاط المحرم، والغلو في الزينة."),
  ],
  "summary": "العيدان شعيرة فرح وعبادة، والمرأة تشارك بالصلاة والتكبير وصلة الأرحام وإدخال السرور، وتجتنب البدع والإسراف."
 },
 "es": {
  "title": "La mujer, las fiestas y las ocasiones islámicas",
  "intro": "Las dos fiestas son ritos del Islam; la mujer participa con alegría lícita, takbir, oración y lazos familiares, y evita innovaciones y derroche.",
  "secs": [
   ("Las dos fiestas", ["Eid al-Fitr tras Ramadán y Eid al-Adha tras la peregrinación; son días de alegría y adoración, ordenados para alegrar a los musulmanes."]),
   ("Normas", ["Bañarse, perfumarse, vestir lo mejor, hacer takbir y alegrar a la familia y los niños."]),
   ("Oración del Eid", ["Se legisla para hombres y mujeres; la mujer sale con hiyab, sin perfume, escucha el sermón y comparte la alegría."], ("Bujari", "El Profeta ordenaba a las mujeres salir al Eid.")),
   ("Lazos familiares", ["Se recomienda visitar parientes y vecinos, felicitar, reconciliar y dejar rupturas y disputas."]),
   ("Alegrar", ["Es Sunna alegrar a niños y débiles con regalos y buenas palabras; la fiesta fortalece los lazos familiares."]),
   ("Evitar innovaciones", ["Evitar innovaciones como reuniones no legisladas, derroche en comida y ropa, y mezcla ilícita."]),
  ],
  "qa": [
   ("¿Sale la mujer a la oración del Eid?", "Sí, se legisla que participe con hiyab y sin perfume, y escuche el sermón."),
   ("¿Qué normas tiene el Eid?", "Baño, perfume, mejor ropa, takbir, alegrar y visitar parientes."),
   ("¿Qué innovaciones se evitan?", "Reuniones no legisladas, derroche, mezcla ilícita y exceso en adornos."),
  ],
  "summary": "Las dos fiestas son rito de alegría y adoración; la mujer participa con oración, takbir, lazos y alegría, evitando innovación y derroche."
 },
 "pt": {
  "title": "A mulher, as festas e as ocasiões islâmicas",
  "intro": "As duas festas são ritos do Islã; a mulher participa com alegria lícita, takbir, oração e laços familiares, e evita inovações e desperdício.",
  "secs": [
   ("As duas festas", ["Eid al-Fitr após o Ramadan e Eid al-Adha após a peregrinação; são dias de alegria e adoração, ordenados para alegrar os muçulmanos."]),
   ("Normas", ["Banhar-se, perfumar-se, vestir o melhor, fazer takbir e alegrar a família e as crianças."]),
   ("Oração do Eid", ["É legislada para homens e mulheres; a mulher sai com hijab, sem perfume, ouve o sermão e partilha a alegria."], ("Bujari", "O Profeta ordenava às mulheres sair no Eid.")),
   ("Laços familiares", ["Recomenda-se visitar parentes e vizinhos, felicitar, reconciliar e deixar rupturas e disputas."]),
   ("Alegrar", ["É Sunna alegrar crianças e fracos com presentes e boas palavras; a festa fortalece os laços familiares."]),
   ("Evitar inovações", ["Evitar inovações como reuniões não legisladas, desperdício em comida e roupa, e mistura ilícita."]),
  ],
  "qa": [
   ("A mulher sai para a oração do Eid?", "Sim, legisla-se que participe com hijab e sem perfume, e ouça o sermão."),
   ("Que normas tem o Eid?", "Banho, perfume, melhor roupa, takbir, alegrar e visitar parentes."),
   ("Que inovações se evitam?", "Reuniões não legisladas, desperdício, mistura ilícita e excesso em adornos."),
  ],
  "summary": "As duas festas são rito de alegria e adoração; a mulher participa com oração, takbir, laços e alegria, evitando inovação e desperdício."
 }
},
{
 "n": 55,
 "ar": {
  "title": "المرأة والمسجد: أحكام حضور المسجد",
  "intro": "المسجد بيت الله، وحضور المرأة إليه مشروع بشروط وآداب، وصلاتها في بيتها أفضل، لكن لا يجوز منعها من المسجد بغير حق.",
  "secs": [
   ("حكم الحضور", ["يجوز للمرأة حضور المسجد للصلاة والذكر والعلم، وقد كان النساء يحضرن المسجد في عهد النبي ﷺ، ولا يجوز منعهن بغير عذر."], ("مسلم", "لا تمنعوا إماء الله مساجد الله.")),
   ("أفضلية البيت", ["صلاة المرأة في بيتها أفضل من صلاتها في المسجد، لما فيه من الستر، لكن حضورها جائز ويثاب عليه إذا احتسبت."]),
   ("آداب المسجد", ["تخرج متحجبة غير متطيبة، وتلتزم بالسكينة، وتجتنب الزحام والاختلاط، وتحافظ على نظافة المسجد وسكينته."]),
   ("صلاة التراويح", ["يجوز للمرأة حضور التراويح والقيام في المسجد، مع مراعاة رعاية أسرتها واتفاقها مع زوجها على تنظيم البيت."]),
   ("الاعتكاف", ["يجوز للمرأة الاعتكاف في المسجد بإذن زوجها إن كان لها زوج، ومع حفظ أحكام الحيض والطهارة."]),
   ("الاختلاط", ["يجب اجتناب الاختلاط المحرم في المسجد، ويكون دخول النساء وخروجهن من باب مخصص، مع الالتزام بالأدب."]),
  ],
  "qa": [
   ("هل يجوز منع المرأة من المسجد؟", "لا يجوز منعها بغير حق، وقد نهى النبي ﷺ عن منع إماء الله مساجد الله."),
   ("أين صلاة المرأة أفضل؟", "في بيتها أفضل لما فيه من الستر، وحضورها المسجد جائز."),
   ("ما آداب حضور المرأة المسجد؟", "الحجاب، وترك الطيب، والسكينة، واجتناب الزحام والاختلاط، وحفظ نظافة المسجد."),
  ],
  "summary": "حضور المرأة المسجد مشروع بآداب، وصلاتها في بيتها أفضل، ولا يجوز منعها بغير حق، مع الحجاب وترك الطيب واجتناب الاختلاط."
 },
 "es": {
  "title": "La mujer y la mezquita: normas de asistencia",
  "intro": "La mezquita es la casa de Dios; la asistencia de la mujer es lícita con condiciones y normas, su oración en casa es mejor, pero no se le impide sin derecho.",
  "secs": [
   ("Asistencia", ["Es lícito que la mujer vaya a la mezquita a orar, recordar y aprender; las mujeres asistían en tiempo del Profeta y no se les impide sin causa."], ("Muslim", "No impidáis a las siervas de Dios las mezquitas de Dios.")),
   ("Mejor en casa", ["La oración de la mujer en casa es mejor por el recato, pero su asistencia es lícita y recompensada si busca a Dios."]),
   ("Normas", ["Sale con hiyab, sin perfume, con calma, evitando aglomeración y mezcla, y cuidando la limpieza y el silencio."]),
   ("Tarawih", ["Puede asistir al tarawih y la oración nocturna, cuidando a su familia y coordinando con su esposo el hogar."]),
   ("Retiro", ["Puede hacer retiro en la mezquita con permiso del esposo si lo tiene, cuidando normas de menstruación y pureza."]),
   ("Mezcla", ["Debe evitarse la mezcla ilícita; la entrada y salida de mujeres por puerta propia, con buenos modales."]),
  ],
  "qa": [
   ("¿Se puede impedir a la mujer la mezquita?", "No sin derecho; el Profeta prohibió impedir a las siervas de Dios sus mezquitas."),
   ("¿Dónde es mejor su oración?", "En su casa, por el recato; asistir es lícito."),
   ("¿Qué normas guarda?", "Hiyab, sin perfume, calma, evitar aglomeración y mezcla, y cuidar la mezquita."),
  ],
  "summary": "La asistencia de la mujer a la mezquita es lícita con normas, su oración en casa es mejor, no se le impide sin derecho y evita mezcla y perfume."
 },
 "pt": {
  "title": "A mulher e a mesquita: normas de frequência",
  "intro": "A mesquita é a casa de Deus; a frequência da mulher é lícita com condições e normas, sua oração em casa é melhor, mas não se lhe impede sem direito.",
  "secs": [
   ("Frequência", ["É lícito que a mulher vá à mesquita orar, lembrar e aprender; as mulheres frequentavam no tempo do Profeta e não se lhes impede sem causa."], ("Muslim", "Não impedais às servas de Deus as mesquitas de Deus.")),
   ("Melhor em casa", ["A oração da mulher em casa é melhor pelo recato, mas sua frequência é lícita e recompensada se busca Deus."]),
   ("Normas", ["Sai com hijab, sem perfume, com calma, evitando aglomeração e mistura, e cuidando da limpeza e do silêncio."]),
   ("Tarawih", ["Pode frequentar o tarawih e a oração noturna, cuidando da família e coordenando com o esposo o lar."]),
   ("Retiro", ["Pode fazer retiro na mesquita com permissão do esposo se o tem, cuidando normas de menstruação e pureza."]),
   ("Mistura", ["Deve-se evitar a mistura ilícita; a entrada e saída das mulheres por porta própria, com bons modos."]),
  ],
  "qa": [
   ("Pode-se impedir a mulher da mesquita?", "Não sem direito; o Profeta proibiu impedir as servas de Deus de suas mesquitas."),
   ("Onde é melhor sua oração?", "Em sua casa, pelo recato; frequentar é lícito."),
   ("Que normas guarda?", "Hijab, sem perfume, calma, evitar aglomeração e mistura, e cuidar da mesquita."),
  ],
  "summary": "A frequência da mulher à mesquita é lícita com normas, sua oração em casa é melhor, não se lhe impede sem direito e evita mistura e perfume."
 }
},
{
 "n": 56,
 "ar": {
  "title": "المرأة والفتوى: سؤال أهل العلم",
  "intro": "سؤال أهل العلم واجب عند الحاجة، والمرأة تسأل بثقة وأدب، وتتثبت من الفتوى، ولا تفتي بغير علم، وترجع إذا تبين لها الخطأ.",
  "secs": [
   ("وجوب السؤال", ["ما لا يعرفه المسلم يجب أن يسأل عنه أهل العلم، قال الله: فاسألوا أهل الذكر إن كنتم لا تعلمون، والمرأة كالرجل في ذلك."], ("النحل 43", "فاسألوا أهل الذكر إن كنتم لا تعلمون.")),
   ("آداب السؤال", ["تسأل المرأة سؤالًا واضحًا محددًا، وتذكر تفاصيل الحال، وتستمع للجواب، ولا تجادل بغير علم."]),
   ("التثبت من الفتوى", ["تتحرى العالم الثقة المعروف بالعلم والورع، وتتأكد من الفتوى من مصادرها، ولا تعتمد على رسائل مجهولة أو شائعات."]),
   ("الفتوى عبر الوسائل", ["يجوز السؤال عبر الهاتف أو الشبكة إذا كان المسؤول عالمًا ثقة، مع مراعاة الخصوصية وعدم نشر الأسرار."]),
   ("عدم الفتوى بغير علم", ["لا يجوز للمرأة ولا للرجل أن يفتي بغير علم، فمن سئل عن علم فليجب، ومن لا يعلم فليقل: لا أعلم أو يسأل غيره."]),
   ("الرجوع عند الخطأ", ["إذا أفتت بغير علم أو تبين لها الخطأ وجب الرجوع والاعتذار، فالحق يُرجع إليه، ولا يجوز التمادي في الباطل."]),
  ],
  "qa": [
   ("ما حكم سؤال أهل العلم؟", "واجب عند الحاجة في العبادات والمعاملات، قال تعالى: فاسألوا أهل الذكر."),
   ("كيف تتثبت المرأة من الفتوى؟", "بسؤال عالم ثقة معروف، والتأكد من المصادر، وعدم الاعتماد على رسائل مجهولة."),
   ("ماذا تفعل إذا أفتت بخطأ؟", "ترجع إلى الحق وتعتذر، ولا تتمادى في الباطل."),
  ],
  "summary": "السؤال عند الحاجة واجب، ويكون بوضوح وأدب، مع التثبت من الفتوى من عالم ثقة، وعدم الفتوى بغير علم، والرجوع عند الخطأ."
 },
 "es": {
  "title": "La mujer y la consulta jurídica: preguntar a los sabios",
  "intro": "Preguntar a los sabios es deber cuando hace falta; la mujer pregunta con confianza y modales, verifica la respuesta, no dictamina sin saber y corrige si se equivoca.",
  "secs": [
   ("Deber de preguntar", ["Lo que el musulmán no sabe debe preguntarlo a los sabios: preguntad a la gente del recuerdo; la mujer igual que el hombre."], ("Corán 16:43", "Preguntad a la gente del recuerdo si no sabéis.")),
   ("Normas", ["Pregunta de forma clara y concreta, describe la situación, escucha la respuesta y no discute sin conocimiento."]),
   ("Verificar", ["Busca un sabio de confianza conocido por ciencia y piedad, verifica la respuesta en sus fuentes y no se fía de mensajes anónimos."]),
   ("Por medios", ["Se puede preguntar por teléfono o red si el responsable es sabio de confianza, cuidando la privacidad y los secretos."]),
   ("No dictaminar sin saber", ["No es lícito dictaminar sin ciencia; quien sabe responde y quien no, dice no sé o pregunta a otro."]),
   ("Corregir", ["Si dictaminó sin saber o descubre el error, debe volver y disculparse; la verdad se sigue y no se persiste en el error."]),
  ],
  "qa": [
   ("¿Es deber preguntar a los sabios?", "Sí, cuando hace falta en adoración y tratos: preguntad a la gente del recuerdo."),
   ("¿Cómo verifica la respuesta?", "Consultando a un sabio de confianza, revisando fuentes y no fiándose de mensajes anónimos."),
   ("¿Qué hace si se equivocó?", "Vuelve a la verdad, se disculpa y no persiste en el error."),
  ],
  "summary": "Preguntar es deber cuando hace falta, con claridad y modales, verificando de sabio confiable, sin dictaminar sin saber y corrigiendo el error."
 },
 "pt": {
  "title": "A mulher e a consulta jurídica: perguntar aos sábios",
  "intro": "Perguntar aos sábios é dever quando necessário; a mulher pergunta com confiança e modos, verifica a resposta, não emite parecer sem saber e corrige se erra.",
  "secs": [
   ("Dever de perguntar", ["O que o muçulmano não sabe deve perguntar aos sábios: perguntai à gente da lembrança; a mulher igual ao homem."], ("Corão 16:43", "Perguntai à gente da lembrança se não sabeis.")),
   ("Normas", ["Pergunta de forma clara e concreta, descreve a situação, escuta a resposta e não discute sem conhecimento."]),
   ("Verificar", ["Busca um sábio de confiança conhecido por ciência e piedade, verifica a resposta em suas fontes e não confia em mensagens anônimas."]),
   ("Por meios", ["Pode-se perguntar por telefone ou rede se o responsável é sábio de confiança, cuidando da privacidade e dos segredos."]),
   ("Não emitir sem saber", ["Não é lícito emitir parecer sem ciência; quem sabe responde e quem não sabe diz não sei ou pergunta a outro."]),
   ("Corrigir", ["Se emitiu sem saber ou descobre o erro, deve voltar e desculpar-se; a verdade é seguida e não se persiste no erro."]),
  ],
  "qa": [
   ("É dever perguntar aos sábios?", "Sim, quando necessário na adoração e nos tratos: perguntai à gente da lembrança."),
   ("Como verifica a resposta?", "Consultando um sábio de confiança, revisando fontes e não confiando em mensagens anônimas."),
   ("O que faz se errou?", "Volta à verdade, desculpa-se e não persiste no erro."),
  ],
  "summary": "Perguntar é dever quando necessário, com clareza e modos, verificando de sábio confiável, sem emitir parecer sem saber e corrigindo o erro."
 }
},
{
 "n": 57,
 "ar": {
  "title": "المرأة والخلاف الزوجي: الحوار وحل المشكلات",
  "intro": "الخلاف بين الزوجين أمر طبيعي، والإسلام يوجه إلى حله بالحوار والاحترام والتحكيم، لا بالعنف والتشهير والقطيعة، حفظًا للأسرة.",
  "secs": [
   ("أصل الحوار", ["الزواج ميثاق مبني على المودة والرحمة، والحوار الصادق هو طريق حل الخلاف، وترك الكلام والهجر يزيد المشكلة."]),
   ("آداب الخلاف", ["من آداب الخلاف: اختيار الوقت المناسب، والكلام الهادئ، والتركيز على المشكلة لا الشخص، والاعتراف بالخطأ."]),
   ("عدم التشهير", ["لا يجوز نشر أسرار البيت ولا شتم الزوج ولا التشهير به أمام الناس، فذلك يهدم الثقة ويقطع ما أمر الله به أن يوصل."]),
   ("التحكيم", ["إذا تعذر الإصلاح بعث حكمًا من أهله وحكمًا من أهلها للصلح، وإذا فشل التحكيم كان الطلاق آخر الحلول."], ("النساء 35", "وإن خفتم شقاق بينهما فابعثوا حكمًا من أهله وحكمًا من أهلها.")),
   ("الاعتذار", ["الاعتذار عند الخطأ من شيم الكرام، ولا ينقص من قدر الزوجين، بل يزيد المحبة ويحفظ الأسرة من التصدع."]),
   ("الأثر على الأبناء", ["الخلاف أمام الأبناء يضر بنفسيتهم، فينبغي حل المشكلات بعيدًا عنهم، وطمأنتهم بأن العلاقة سليمة."]),
  ],
  "qa": [
   ("ما سبيل حل الخلاف الزوجي؟", "الحوار والاحترام والتحكيم، لا العنف والتشهير والقطيعة."),
   ("ما حكم نشر أسرار البيت؟", "محرم، يهدم الثقة ويقطع ما أمر الله به أن يوصل."),
   ("ما آخر الحلول عند فشل الإصلاح؟", "الطلاق، وهو آخر الحلول بعد التحكيم."),
  ],
  "summary": "الخلاف الزوجي يحل بالحوار والاحترام والتحكيم، ويحرم التشهير ونشر الأسرار، ويجب حماية الأبناء من آثاره."
 },
 "es": {
  "title": "La mujer y el conflicto conyugal: diálogo y solución",
  "intro": "El desacuerdo entre cónyuges es natural; el Islam guía a resolverlo con diálogo, respeto y arbitraje, no con violencia, difamación ni ruptura.",
  "secs": [
   ("Base del diálogo", ["El matrimonio es pacto de afecto y misericordia; el diálogo sincero resuelve, mientras el silencio y el abandono agravan."]),
   ("Normas", ["Elegir buen momento, hablar con calma, centrarse en el problema no en la persona, y reconocer el error."]),
   ("No difamar", ["No se divulgan los secretos del hogar ni se insulta o difama al cónyuge; eso rompe la confianza y corta lo que Dios ordenó unir."]),
   ("Arbitraje", ["Si no se logra la reforma, se envía un árbitro de cada familia; si falla, el divorcio es el último recurso."], ("Corán 4:35", "Si teméis ruptura, enviad un árbitro de su familia y otro de la de ella.")),
   ("Disculparse", ["Disculparse ante el error es de los nobles y no rebaja; aumenta el amor y protege la familia."]),
   ("Efecto en los hijos", ["Discutir ante los hijos daña su psicología; se resuelve lejos de ellos y se les tranquiliza de que la relación está bien."]),
  ],
  "qa": [
   ("¿Cuál es el camino para resolver el conflicto?", "Diálogo, respeto y arbitraje, no violencia, difamación ni ruptura."),
   ("¿Cuál es el juicio de divulgar secretos del hogar?", "Prohibido; rompe la confianza y corta lo que Dios ordenó unir."),
   ("¿Cuál es el último recurso si falla la reforma?", "El divorcio, tras el arbitraje."),
  ],
  "summary": "El conflicto conyugal se resuelve con diálogo, respeto y arbitraje; se prohíbe difamar y divulgar secretos, y hay que proteger a los hijos."
 },
 "pt": {
  "title": "A mulher e o conflito conjugal: diálogo e solução",
  "intro": "O desacordo entre cônjuges é natural; o Islã guia a resolvê-lo com diálogo, respeito e arbitragem, não com violência, difamação nem ruptura.",
  "secs": [
   ("Base do diálogo", ["O casamento é pacto de afeto e misericórdia; o diálogo sincero resolve, enquanto o silêncio e o abandono agravam."]),
   ("Normas", ["Escolher bom momento, falar com calma, centrar-se no problema não na pessoa, e reconhecer o erro."]),
   ("Não difamar", ["Não se divulgam os segredos do lar nem se insulta ou difama o cônjuge; isso rompe a confiança e corta o que Deus ordenou unir."]),
   ("Arbitragem", ["Se não se alcança a reforma, envia-se um árbitro de cada família; se falhar, o divórcio é o último recurso."], ("Corão 4:35", "Se temerdes ruptura, enviai um árbitro de sua família e outro da dela.")),
   ("Desculpar-se", ["Desculpar-se diante do erro é dos nobres e não rebaixa; aumenta o amor e protege a família."]),
   ("Efeito nos filhos", ["Discutir diante dos filhos prejudica sua psicologia; resolve-se longe deles e se lhes tranquiliza de que a relação está bem."]),
  ],
  "qa": [
   ("Qual é o caminho para resolver o conflito?", "Diálogo, respeito e arbitragem, não violência, difamação nem ruptura."),
   ("Qual o juízo de divulgar segredos do lar?", "Proibido; rompe a confiança e corta o que Deus ordenou unir."),
   ("Qual é o último recurso se falha a reforma?", "O divórcio, após a arbitragem."),
  ],
  "summary": "O conflito conjugal se resolve com diálogo, respeito e arbitragem; proíbe-se difamar e divulgar segredos, e há que proteger os filhos."
 }
},
{
 "n": 58,
 "ar": {
  "title": "المرأة وتربية الأبناء في زمن الفتن",
  "intro": "التربية مسؤولية عظيمة، وفي زمن الفتن تحتاج الأم إلى وعي وحكمة، فتربي أبناءها على العقيدة الصحيحة والأخلاق، وتحميهم من التأثيرات الفاسدة.",
  "secs": [
   ("مسؤولية التربية", ["الأم مدرسة الأسرة، ومسؤوليتها في التربية عظيمة، والأب شريك، والتربية تبدأ من الطفولة بالقدوة والكلام الطيب."]),
   ("القدوة", ["أعظم تربية أن يرى الأبناء أمهم صادقة مصلية محتشمة، فتنطبع فيهم الأخلاق قبل أن تُلقى عليهم المواعظ."]),
   ("تعليم العقيدة", ["تبدأ الأم بتعليم الأبناء توحيد الله وأسماءه وصفاته، وتحببهم في الصلاة والقرآن، وتربطهم بالله لا بالخوف."]),
   ("الحوار", ["تفتح الأم باب الحوار مع أبنائها حول ما يسمعونه ويشاهدونه، وتجيب عن أسئلتهم بصدق وحكمة، ولا تتركهم للشبكة وحدها."]),
   ("الحماية من الفتن", ["تحمي الأم أبناءها من رفقاء السوء والبرامج الضارة، وتضع ضوابط للاستخدام، وتشغل وقتهم بالنافع."]),
   ("الدعاء", ["تدعو الأم لأبنائها بالهداية والصلاح، فالدعاء سلاحها في كل وقت، وقد دعا الأنبياء لأولادهم."]),
  ],
  "qa": [
   ("ما مسؤولية الأم في التربية؟", "مسؤولية عظيمة، والأب شريك، والتربية بالقدوة والكلام الطيب من الطفولة."),
   ("كيف تحمي الأم أبناءها من الفتن؟", "بالحوار والضوابط، وحمايتهم من رفقاء السوء والبرامج الضارة، وشغل وقتهم بالنافع."),
   ("ما سلاح الأم في تربية أبنائها؟", "الدعاء بالهداية والصلاح، مع القدوة والتربية العملية."),
  ],
  "summary": "تربية الأبناء مسؤولية تحتاج قدوة وتعليم عقيدة وحوارًا وحماية من الفتن ودعاء، والأم مدرسة الأسرة."
 },
 "es": {
  "title": "La mujer y la educación de los hijos en tiempos de pruebas",
  "intro": "La educación es gran responsabilidad; en tiempos de pruebas la madre necesita conciencia y sabiduría, educa en creencia y ética y protege de influencias corruptas.",
  "secs": [
   ("Responsabilidad", ["La madre es escuela de la familia y su responsabilidad es grande; el padre es socio, y la educación empieza en la infancia con ejemplo."]),
   ("Ejemplo", ["La mejor educación es ver a la madre sincera, orante y recatada; los valores se imprimen antes de los sermones."]),
   ("Enseñar la creencia", ["Empieza por el monoteísmo, los nombres y atributos, y les hace amar oración y Corán, conectándolos con Dios sin miedo."]),
   ("Diálogo", ["Abre el diálogo sobre lo que oyen y ven, responde con verdad y sabiduría, y no los deja solos con la red."]),
   ("Protección", ["Los protege de malas compañías y programas dañinos, pone límites al uso y ocupa su tiempo en lo útil."]),
   ("Súplica", ["Pide a Dios guía y rectitud para sus hijos; la súplica es su arma, y los profetas suplicaron por sus hijos."]),
  ],
  "qa": [
   ("¿Cuál es la responsabilidad de la madre?", "Gran responsabilidad, compartida con el padre, con ejemplo y buenas palabras desde la infancia."),
   ("¿Cómo protege a sus hijos?", "Con diálogo, límites, alejándolos de malas compañías y programas dañinos, y ocupando su tiempo."),
   ("¿Cuál es su arma en la educación?", "La súplica por guía y rectitud, con ejemplo y educación práctica."),
  ],
  "summary": "Educar a los hijos exige ejemplo, creencia, diálogo, protección y súplica; la madre es escuela de la familia."
 },
 "pt": {
  "title": "A mulher e a educação dos filhos em tempos de provações",
  "intro": "A educação é grande responsabilidade; em tempos de provações a mãe precisa de consciência e sabedoria, educa na crença e ética e protege de influências corruptas.",
  "secs": [
   ("Responsabilidade", ["A mãe é escola da família e sua responsabilidade é grande; o pai é sócio, e a educação começa na infância com exemplo."]),
   ("Exemplo", ["A melhor educação é ver a mãe sincera, orante e recatada; os valores se imprimem antes dos sermões."]),
   ("Ensinar a crença", ["Começa pelo monoteísmo, os nomes e atributos, e os faz amar oração e Corão, conectando-os com Deus sem medo."]),
   ("Diálogo", ["Abre o diálogo sobre o que ouvem e veem, responde com verdade e sabedoria, e não os deixa sozinhos com a rede."]),
   ("Proteção", ["Protege de más companhias e programas danosos, põe limites ao uso e ocupa o tempo no útil."]),
   ("Súplica", ["Pede a Deus guia e retidão para os filhos; a súplica é sua arma, e os profetas suplicaram pelos filhos."]),
  ],
  "qa": [
   ("Qual é a responsabilidade da mãe?", "Grande responsabilidade, partilhada com o pai, com exemplo e boas palavras desde a infância."),
   ("Como protege os filhos?", "Com diálogo, limites, afastando de más companhias e programas danosos, e ocupando o tempo."),
   ("Qual é sua arma na educação?", "A súplica por guia e retidão, com exemplo e educação prática."),
  ],
  "summary": "Educar os filhos exige exemplo, crença, diálogo, proteção e súplica; a mãe é escola da família."
 }
},
{
 "n": 59,
 "ar": {
  "title": "المرأة ورعاية كبار السن",
  "intro": "رعاية الوالدين المسنين من أعظم البر، والمرأة المسلمة تجد في خدمتهما أجرًا عظيمًا، وتوازن بين رعايتهما وبيتها وأبنائها بحكمة.",
  "secs": [
   ("فضل الرعاية", ["بر الوالدين في الكبر من أعظم القربات، وقد قرن الله الإحسان إليهما بعبادته، ونهى عن التأفف والزجر."], ("الإسراء 23", "إما يبلغن عندك الكبر أحدهما أو كلاهما فلا تقل لهما أف ولا تنهرهما.")),
   ("الرعاية الصحية", ["تعنى المرأة بصحة والديها، وتتابع أدويتهما ومواعيد الأطباء، وتوفر لهما الغذاء المناسب والراحة."]),
   ("الصبر", ["رعاية المسنين تحتاج صبرًا طويلًا، وقد يكون المريض صعب الطباع، والصبر عليها مأجور ومكفر للسيئات."]),
   ("الرعاية النفسية", ["ليس الطعام والدواء كل شيء، فالمسن يحتاج إلى الأنس والكلام والاحترام، وإشعاره بأنه ليس عبئًا."]),
   ("إشراك الأبناء", ["تشرك الأم أبناءها في رعاية أجدادهم، فتربيهم على البر والرحمة، ويتعلمون المسؤولية منذ الصغر."]),
   ("التوازن", ["توازن المرأة بين رعاية والديها ورعاية زوجها وأبنائها، بالتعاون مع الإخوة والأخوات، وطلب العون عند الحاجة."]),
  ],
  "qa": [
   ("ما فضل رعاية الوالدين المسنين؟", "من أعظم القربات والبر، وقد نهى الله عن التأفف والزجر."),
   ("ما حاجة المسن غير الطعام والدواء؟", "الأنس والكلام والاحترام، وإشعاره بأنه ليس عبئًا."),
   ("كيف توازن المرأة بين الرعاية والأسرة؟", "بالتعاون مع الإخوة والأخوات، وطلب العون، وتنظيم الوقت."),
  ],
  "summary": "رعاية المسنين من أعظم البر، وتشمل الصحة والنفس والصبر، وتشرك الأبناء، وتحتاج توازنًا وتعاونًا أسريًا."
 },
 "es": {
  "title": "La mujer y el cuidado de los mayores",
  "intro": "Cuidar a los padres ancianos es de las mayores bondades; la mujer musulmana halla gran recompensa, y equilibra su cuidado con hogar e hijos con sabiduría.",
  "secs": [
   ("Excelencia", ["Honrar a los padres en la vejez es de las mayores cercanías; Dios unió la bondad con ellos a Su adoración y prohibió quejarse y reprender."], ("Corán 17:23", "Si llegan a la vejez uno o ambos, no les digas uf ni les reprendas.")),
   ("Cuidado de salud", ["Atiende su salud, medicinas y citas médicas, y les procura alimento adecuado y descanso."]),
   ("Paciencia", ["Cuidar mayores requiere mucha paciencia; el enfermo puede ser difícil, y la paciencia es recompensada y borra faltas."]),
   ("Cuidado emocional", ["No todo es comida y medicina; el mayor necesita compañía, conversación y respeto, y sentirse no una carga."]),
   ("Involucrar a los hijos", ["La madre incluye a sus hijos en cuidar a los abuelos, educándolos en bondad y misericordia y responsabilidad."]),
   ("Equilibrio", ["Equilibra el cuidado de sus padres con esposo e hijos, cooperando con hermanos y pidiendo ayuda cuando hace falta."]),
  ],
  "qa": [
   ("¿Qué valor tiene cuidar a los padres mayores?", "Es de las mayores cercanías y bondades; Dios prohibió quejarse y reprender."),
   ("¿Qué necesita el mayor además de comida y medicina?", "Compañía, conversación, respeto y sentirse no una carga."),
   ("¿Cómo equilibra cuidado y familia?", "Cooperando con hermanos, pidiendo ayuda y organizando el tiempo."),
  ],
  "summary": "Cuidar mayores es de las mayores bondades, incluye salud, trato y paciencia, involucra a los hijos y requiere equilibrio y cooperación."
 },
 "pt": {
  "title": "A mulher e o cuidado dos idosos",
  "intro": "Cuidar dos pais idosos é das maiores bondades; a mulher muçulmana encontra grande recompensa, e equilibra o cuidado com lar e filhos com sabedoria.",
  "secs": [
   ("Excelência", ["Honrar os pais na velhice é das maiores proximidades; Deus uniu a bondade com eles à Sua adoração e proibiu queixar-se e repreender."], ("Corão 17:23", "Se chegam à velhice um ou ambos, não lhes digas uf nem os repreendas.")),
   ("Cuidado de saúde", ["Atende a saúde, remédios e consultas, e lhes proporciona alimento adequado e descanso."]),
   ("Paciência", ["Cuidar de idosos exige muita paciência; o doente pode ser difícil, e a paciência é recompensada e apaga faltas."]),
   ("Cuidado emocional", ["Não é só comida e remédio; o idoso precisa de companhia, conversa e respeito, e de sentir que não é carga."]),
   ("Incluir os filhos", ["A mãe inclui os filhos no cuidado dos avós, educando-os na bondade, misericórdia e responsabilidade."]),
   ("Equilíbrio", ["Equilibra o cuidado dos pais com esposo e filhos, cooperando com irmãos e pedindo ajuda quando necessário."]),
  ],
  "qa": [
   ("Que valor tem cuidar dos pais idosos?", "É das maiores proximidades e bondades; Deus proibiu queixar-se e repreender."),
   ("O que o idoso precisa além de comida e remédio?", "Companhia, conversa, respeito e sentir que não é carga."),
   ("Como equilibra cuidado e família?", "Cooperando com irmãos, pedindo ajuda e organizando o tempo."),
  ],
  "summary": "Cuidar de idosos é das maiores bondades, inclui saúde, trato e paciência, envolve os filhos e requer equilíbrio e cooperação."
 }
},
{
 "n": 60,
 "ar": {
  "title": "مراجعة المحطة الرابعة",
  "intro": "بعد ستين درسًا نراجع العبادات الموسمية والاجتماعية: رمضان والحج والزكاة والعيد والمسجد والفتوى والخلاف الزوجي وتربية الأبناء ورعاية المسنين.",
  "secs": [
   ("العبادات الموسمية", ["رمضان للصيام والقيام، والحج للطاعة والصبر، والزكاة لتطهير المال، والعيد للفرح والعبادة، وكلها مواسم ترتفع فيها الهمم."]),
   ("المسجد والعلم", ["حضور المسجد مشروع بآداب، وسؤال أهل العلم واجب عند الحاجة، مع التثبت من الفتوى وعدم الفتوى بغير علم."]),
   ("الأسرة", ["الخلاف الزوجي يحل بالحوار والتحكيم، وتربية الأبناء تحتاج قدوة وحوارًا وحماية من الفتن، ورعاية المسنين من أعظم البر."]),
   ("التوازن", ["المرأة تجمع بين العبادة والأسرة والعلم والعمل، وتحتاج تنظيمًا للوقت وتعاونًا أسريًا لتؤدي الجميع."]),
   ("النية", ["الأعمال بالنيات، فإذا احتسبت المرأة خدمة أسرتها ورعاية والديها وتربية أبنائها صارت عبادة، وارتفعت درجاتها."]),
   ("خطة", ["تضع المرأة تقويمًا سنويًا يشمل الصيام والحج والزكاة والزيارات، وخطة يومية للعبادة والأسرة، وتراجعها باستمرار."]),
  ],
  "qa": [
   ("ما أهم العبادات الموسمية؟", "رمضان والحج والزكاة والعيد، وكلها مواسم لرفعة الهمة."),
   ("كيف تحل الأسرة خلافاتها؟", "بالحوار والاحترام والتحكيم، وحماية الأبناء من آثار الخلاف."),
   ("كيف تجمع المرأة بين الواجبات؟", "بالتنظيم والتعاون الأسري واحتساب الأعمال، ووضع خطة ومراجعتها."),
  ],
  "summary": "المحطة الرابعة تجمع العبادات الموسمية والعلم والأسرة والتربية ورعاية المسنين، وتحتاج توازنًا وتنظيمًا واحتسابًا للأعمال."
 },
 "es": {
  "title": "Repaso de la cuarta etapa",
  "intro": "Tras sesenta lecciones repasamos adoraciones estacionales y sociales: Ramadán, peregrinación, zakat, Eid, mezquita, consulta, conflicto conyugal, educación y cuidado de mayores.",
  "secs": [
   ("Adoraciones estacionales", ["Ramadán para ayuno y oración, peregrinación para obediencia y paciencia, zakat para purificar el dinero, Eid para alegría y adoración."]),
   ("Mezquita y saber", ["Asistir a la mezquita es lícito con normas, y preguntar a los sabios es deber cuando hace falta, verificando y sin dictaminar sin saber."]),
   ("La familia", ["El conflicto conyugal se resuelve con diálogo y arbitraje; educar exige ejemplo, diálogo y protección; cuidar mayores es gran bondad."]),
   ("Equilibrio", ["La mujer combina adoración, familia, saber y trabajo, y necesita organizar el tiempo y cooperación familiar."]),
   ("Intención", ["Las obras por las intenciones; si busca a Dios al servir a su familia, cuidar a sus padres y educar, se vuelve adoración."]),
   ("Plan", ["Traza un calendario anual con ayuno, peregrinación, zakat y visitas, y un plan diario de adoración y familia, revisándolo."]),
  ],
  "qa": [
   ("¿Cuáles son las adoraciones estacionales?", "Ramadán, peregrinación, zakat y Eid; tiempos de gran esfuerzo."),
   ("¿Cómo resuelve la familia sus diferencias?", "Con diálogo, respeto y arbitraje, protegiendo a los hijos de los efectos."),
   ("¿Cómo combina la mujer sus deberes?", "Con organización, cooperación familiar, intención y un plan revisado."),
  ],
  "summary": "La cuarta etapa reúne adoraciones estacionales, saber, familia, educación y cuidado de mayores, y requiere equilibrio, organización e intención."
 },
 "pt": {
  "title": "Revisão da quarta etapa",
  "intro": "Após sessenta lições revisamos adorações sazonais e sociais: Ramadan, peregrinação, zakat, Eid, mesquita, consulta, conflito conjugal, educação e cuidado de idosos.",
  "secs": [
   ("Adorações sazonais", ["Ramadan para jejum e oração, peregrinação para obediência e paciência, zakat para purificar o dinheiro, Eid para alegria e adoração."]),
   ("Mesquita e saber", ["Frequentar a mesquita é lícito com normas, e perguntar aos sábios é dever quando necessário, verificando e sem emitir parecer sem saber."]),
   ("A família", ["O conflito conjugal se resolve com diálogo e arbitragem; educar exige exemplo, diálogo e proteção; cuidar de idosos é grande bondade."]),
   ("Equilíbrio", ["A mulher combina adoração, família, saber e trabalho, e precisa organizar o tempo e cooperação familiar."]),
   ("Intenção", ["As obras pelas intenções; se busca Deus ao servir a família, cuidar dos pais e educar, torna-se adoração."]),
   ("Plano", ["Traça um calendário anual com jejum, peregrinação, zakat e visitas, e um plano diário de adoração e família, revisando-o."]),
  ],
  "qa": [
   ("Quais são as adorações sazonais?", "Ramadan, peregrinação, zakat e Eid; tempos de grande esforço."),
   ("Como a família resolve suas diferenças?", "Com diálogo, respeito e arbitragem, protegendo os filhos dos efeitos."),
   ("Como a mulher combina seus deveres?", "Com organização, cooperação familiar, intenção e um plano revisado."),
  ],
  "summary": "A quarta etapa reúne adorações sazonais, saber, família, educação e cuidado de idosos, e requer equilíbrio, organização e intenção."
 }
},
]
