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
 "n": 31,
 "ar": {
  "title": "الحياء: جوهر أخلاق المرأة",
  "intro": "الحياء خلق يبعث على ترك القبيح ويمنع من التقصير في الحق، وهو شعبة من الإيمان، وبه تُحفظ الأعراض وتستقيم العلاقات، وهو زينة المرأة المسلمة.",
  "secs": [
   ("معنى الحياء", ["الحياء انكسار في النفس يمنع صاحبه من فعل ما يُستقبح، وهو خلق يظهر في اللباس والقول والنظرة والسلوك، وليس مجرد خجل عابر."]),
   ("من الإيمان", ["جعل النبي ﷺ الحياء شعبة من شعب الإيمان، لأنه يردع عن المعصية ويحمل على الطاعة، فمن لا حياء فيه لا وازع له."], ("البخاري", "الحياء شعبة من الإيمان.")),
   ("حياء النبي ﷺ", ["كان النبي ﷺ أشد حياء من العروس في خدرها، لا يُرى منه إلا ما يدل على كرم أخلاقه، فصار القدوة في الحياء مع القوة."], ("البخاري", "كان النبي ﷺ أشد حياء من العروس في خدرها.")),
   ("الحياء مع الله", ["أعلى درجات الحياء أن يستحي العبد من ربه في الخلوة، فلا يعصيه سرًّا وهو يراه، وهذا أصل المراقبة والإحسان."]),
   ("الفرق بين الحياء والعجز", ["الحياء محمود لأنه يمنع من القبيح، والعجز خجل مذموم يمنع من الحق، فالحياء لا يمنع المرأة من طلب العلم أو قول الحق."]),
   ("ثمرات الحياء", ["يحفظ العرض، ويجمل اللسان، ويقوي العفة، ويجعل المجتمع أكثر رحمة واحترامًا، وهو أجمل ما تتحلى به الفتاة والزوجة والأم."]),
  ],
  "qa": [
   ("ما معنى الحياء؟", "خلق يبعث على ترك القبيح ويمنع من التقصير في الحق، ويظهر في اللباس والقول والسلوك."),
   ("هل الحياء يمنع المرأة من العلم والعمل؟", "لا، الحياء المحمود لا يمنع من الحق، وإنما يمنع من القبيح، والعجز هو المذموم."),
   ("كيف يكون الحياء مع الله؟", "أن يستحي العبد من ربه في الخلوة فلا يعصيه سرًّا، وهو أصل المراقبة."),
  ],
  "summary": "الحياء خلق إيماني يزين المرأة ويحفظ المجتمع، وهو غير العجز، ويتحقق بأعلى درجاته في مراقبة الله في السر والعلن."
 },
 "es": {
  "title": "El pudor: esencia de la ética de la mujer",
  "intro": "El pudor es un carácter que impulsa a dejar lo feo y evita faltar al derecho; es una rama de la fe, protege el honor y embellece a la mujer musulmana.",
  "secs": [
   ("Significado", ["Es una humildad interior que impide hacer lo reprochable; aparece en el vestido, la palabra, la mirada y la conducta, no es timidez pasajera."]),
   ("Parte de la fe", ["El Profeta lo hizo una rama de la fe, porque frena del pecado y lleva a la obediencia; quien no tiene pudor no tiene freno."], ("Bujari", "El pudor es una rama de la fe.")),
   ("Pudor del Profeta", ["Era más pudoroso que una novia en su alcoba, y solo se veía de él la nobleza de su carácter; modelo de pudor con fuerza."], ("Bujari", "El Profeta era más pudoroso que una novia en su alcoba.")),
   ("Pudor ante Dios", ["El grado más alto es avergonzarse de Dios en privado, no desobedecerle a solas sabiendo que ve; es la base de la vigilancia."]),
   ("Pudor y cobardía", ["El pudor es loable porque impide lo feo; la cobardía es un pudor reprochable que impide el derecho, y no impide estudiar ni decir la verdad."]),
   ("Frutos", ["Protege el honor, embellece la lengua, fortalece la castidad y hace la sociedad más respetuosa; es adorno de la joven, la esposa y la madre."]),
  ],
  "qa": [
   ("¿Qué es el pudor?", "Un carácter que impulsa a dejar lo feo y evita faltar al derecho, visible en el vestido, la palabra y la conducta."),
   ("¿Impide a la mujer estudiar o trabajar?", "No, el pudor loable no impide el derecho, solo lo feo; la cobardía es lo reprochable."),
   ("¿Cómo es el pudor ante Dios?", "Avergonzarse de desobedecerle en privado, sabiendo que ve; es la base de la vigilancia."),
  ],
  "summary": "El pudor es una virtud de fe que adorna a la mujer y protege a la sociedad; no es cobardía y alcanza su grado más alto en la vigilancia de Dios."
 },
 "pt": {
  "title": "O pudor: essência da ética da mulher",
  "intro": "O pudor é um caráter que impulsiona a deixar o feio e evita faltar ao direito; é um ramo da fé, protege a honra e embeleza a mulher muçulmana.",
  "secs": [
   ("Significado", ["É uma humildade interior que impede fazer o reprovável; aparece no vestido, na palavra, no olhar e na conduta, não é timidez passageira."]),
   ("Parte da fé", ["O Profeta o fez um ramo da fé, porque freia do pecado e leva à obediência; quem não tem pudor não tem freio."], ("Bujari", "O pudor é um ramo da fé.")),
   ("Pudor do Profeta", ["Era mais pudico que uma noiva em seu quarto, e só se via dele a nobreza de caráter; modelo de pudor com força."], ("Bujari", "O Profeta era mais pudico que uma noiva em seu quarto.")),
   ("Pudor diante de Deus", ["O grau mais alto é ter vergonha de Deus em privado, não desobedecê-lo a sós sabendo que vê; é a base da vigilância."]),
   ("Pudor e covardia", ["O pudor é louvável porque impede o feio; a covardia é um pudor reprovável que impede o direito, e não impede estudar nem dizer a verdade."]),
   ("Frutos", ["Protege a honra, embeleza a língua, fortalece a castidade e torna a sociedade mais respeitosa; é adorno da jovem, da esposa e da mãe."]),
  ],
  "qa": [
   ("O que é o pudor?", "Um caráter que impulsiona a deixar o feio e evita faltar ao direito, visível no vestido, na palavra e na conduta."),
   ("Impede a mulher de estudar ou trabalhar?", "Não, o pudor louvável não impede o direito, só o feio; a covardia é o reprovável."),
   ("Como é o pudor diante de Deus?", "Ter vergonha de desobedecê-lo em privado, sabendo que vê; é a base da vigilância."),
  ],
  "summary": "O pudor é uma virtude de fé que adorna a mulher e protege a sociedade; não é covardia e alcança seu grau mais alto na vigilância de Deus."
 }
},
{
 "n": 32,
 "ar": {
  "title": "العفة وحفظ النفس",
  "intro": "العفة امتناع النفس عن الحرام ورضاها بالحلال، وهي أشرف ما تحفظ به المرأة نفسها وعرضها، وتشمل العفة عن الفواحش وعن المال الحرام واللسان.",
  "secs": [
   ("معنى العفة", ["العفة كف النفس عن الشهوات المحرمة، وليست خاصة بالنساء، لكنها في المرأة أعظم أثرًا لأنها تحفظ العرض والنسب."]),
   ("عفة البصر", ["غض البصر أصل العفة، فمن حفظ نظره حفظ قلبه، ومن أطلق بصره وقع في الحرام تدريجًا."], ("النور 30", "قل للمؤمنين يغضوا من أبصارهم ويحفظوا فروجهم.")),
   ("عفة اللسان", ["العفة تشمل الكلام: ترك الفحش والغيبة والنميمة والخضوع في القول، فاللسان أعظم ما يورط الإنسان."]),
   ("العفة عن المال الحرام", ["تعفف المرأة عن مال الغير والربا والرشوة والغش، ورضاها بما قسم الله، من كمال عفتها وكرامتها."]),
   ("العفة مع الفقر", ["قد يدفع الفقر إلى ما لا يحل، والإسلام يأمر بالاستعفاف وطلب الرزق الحلال، ووعد المتعفف بالغنى."], ("البخاري", "ومن يستعفف يعفه الله.")),
   ("ثمرات العفة", ["تحفظ الشرف، وتطهر القلب، وتقوي الثقة، وتجعل الزواج قائمًا على الطهر، وتربي جيلًا سليمًا."]),
  ],
  "qa": [
   ("ما معنى العفة؟", "كف النفس عن الشهوات المحرمة، وعن المال الحرام والكلام الفاحش."),
   ("ما أول درجات العفة؟", "غض البصر، لأنه أصل حفظ القلب، ومن أطلق بصره وقع في الحرام."),
   ("كيف يتعفف الفقير؟", "بطلب الرزق الحلال والاستعفاف عن الحرام، وقد وعد الله المتعفف بالغنى."),
  ],
  "summary": "العفة حفظ للنفس والعرض عن كل حرام، وتشمل البصر واللسان والمال، وتثمر طهارة القلب وكرامة المرأة وسلامة المجتمع."
 },
 "es": {
  "title": "La castidad y la protección del alma",
  "intro": "La castidad es abstenerse de lo prohibido y contentarse con lo lícito; es lo más noble con que la mujer protege su honor, e incluye la mirada, la palabra y el dinero.",
  "secs": [
   ("Significado", ["Es refrenar el alma de los deseos prohibidos; no es solo de la mujer, pero en ella tiene mayor efecto porque protege el honor y la filiación."]),
   ("Castidad de la mirada", ["Bajar la mirada es la base; quien guarda su vista guarda su corazón, y quien la suelta cae poco a poco."], ("Corán 24:30", "Di a los creyentes que bajen la mirada y guarden su castidad.")),
   ("Castidad de la lengua", ["Incluye dejar la obscenidad, la maledicencia, la calumnia y la dulzura en el habla; la lengua es lo que más hunde."]),
   ("Del dinero ilícito", ["Abstenerse del dinero ajeno, la usura, el soborno y el engaño, y contentarse con lo que Dios dio, es plenitud de castidad."]),
   ("Con la pobreza", ["La pobreza puede empujar a lo ilícito; el Islam ordena buscar lo lícito y pide castidad, prometiendo riqueza al casto."], ("Bujari", "Quien se abstiene, Dios lo enriquece.")),
   ("Frutos", ["Protege el honor, purifica el corazón, fortalece la confianza y hace el matrimonio puro y la generación sana."]),
  ],
  "qa": [
   ("¿Qué es la castidad?", "Refrenar el alma de los deseos prohibidos, del dinero ilícito y de la palabra obscena."),
   ("¿Cuál es su primer grado?", "Bajar la mirada, base de guardar el corazón; quien la suelta cae en lo prohibido."),
   ("¿Cómo se protege el pobre?", "Buscando sustento lícito y absteniéndose de lo prohibido; Dios prometió riqueza al casto."),
  ],
  "summary": "La castidad protege el alma y el honor de todo lo prohibido, abarca mirada, lengua y dinero, y da frutos de pureza y dignidad."
 },
 "pt": {
  "title": "A castidade e a proteção da alma",
  "intro": "A castidade é abster-se do proibido e contentar-se com o lícito; é o mais nobre com que a mulher protege sua honra, e inclui o olhar, a palavra e o dinheiro.",
  "secs": [
   ("Significado", ["É refrear a alma dos desejos proibidos; não é só da mulher, mas nela tem maior efeito porque protege a honra e a filiação."]),
   ("Castidade do olhar", ["Baixar o olhar é a base; quem guarda a vista guarda o coração, e quem a solta cai aos poucos."], ("Corão 24:30", "Diz aos crentes que baixem o olhar e guardem sua castidade.")),
   ("Castidade da língua", ["Inclui deixar a obscenidade, a maledicência, a calúnia e a doçura na fala; a língua é o que mais afunda."]),
   ("Do dinheiro ilícito", ["Abster-se do dinheiro alheio, da usura, do suborno e do engano, e contentar-se com o que Deus deu, é plenitude de castidade."]),
   ("Com a pobreza", ["A pobreza pode empurrar ao ilícito; o Islã ordena buscar o lícito e pede castidade, prometendo riqueza ao casto."], ("Bujari", "Quem se abstém, Deus o enriquece.")),
   ("Frutos", ["Protege a honra, purifica o coração, fortalece a confiança e torna o casamento puro e a geração sã."]),
  ],
  "qa": [
   ("O que é a castidade?", "Refrear a alma dos desejos proibidos, do dinheiro ilícito e da palavra obscena."),
   ("Qual é seu primeiro grau?", "Baixar o olhar, base de guardar o coração; quem o solta cai no proibido."),
   ("Como se protege o pobre?", "Buscando sustento lícito e abstendo-se do proibido; Deus prometeu riqueza ao casto."),
  ],
  "summary": "A castidade protege a alma e a honra de todo o proibido, abrange olhar, língua e dinheiro, e dá frutos de pureza e dignidade."
 }
},
{
 "n": 33,
 "ar": {
  "title": "الغيرة المحمودة والمذمومة",
  "intro": "الغيرة فطرة في الإنسان، وهي محمودة إذا كانت على العرض والدين، ومذمومة إذا صارت شكًّا وظلمًا، والإسلام يربي الغيرة ويضبطها.",
  "secs": [
   ("الغيرة فطرة", ["جعل الله في النفوس غيرة على الأعراض، وهي دافع لحفظ الأسرة، لكنها تحتاج إلى عقل وشرع حتى لا تفسد."]),
   ("غيرة الله", ["يغار الله على محارمه، فحرّم الفواحش وأمر بالستر، وغيرة العبد على دينه تابعة لغيرة ربه."], ("البخاري", "إن الله يغار، وغيرة الله أن يأتي المؤمن ما حرم الله.")),
   ("غيرة النبي ﷺ", ["كان النبي ﷺ يغار على أهله غيرة كريمة، وأقر الغيرة المحمودة، ونهى عن التهمة بغير بينة."]),
   ("الغيرة المحمودة", ["تكون عند وجود سبب حقيقي، فتحفظ الزوجة عرضها، ويحفظ الزوج أسرته، وتدفع إلى الوقاية لا إلى الاتهام."]),
   ("الغيرة المذمومة", ["الشك الدائم وتتبع العورات وسوء الظن بلا دليل ظلم يهدم البيوت، وقد نهى الله عن كثير من الظن."]),
   ("ضبط الغيرة", ["تضبط الغيرة بالعلم والرفق والحوار، وبالرجوع إلى أهل الصلاح عند الاختلاف، لا بالغضب والتشهير."]),
  ],
  "qa": [
   ("هل الغيرة محمودة دائمًا؟", "لا، هي محمودة إذا كانت على العرض والدين، ومذمومة إذا صارت شكًّا وظلمًا."),
   ("ما غيرة الله؟", "أن يغار على محارمه فيحرّم الفواحش ويأمر بالستر."),
   ("كيف تُضبط الغيرة؟", "بالعلم والرفق والحوار والرجوع إلى أهل الصلاح، لا بالشك والتشهير."),
  ],
  "summary": "الغيرة فطرة تحتاج ضبطًا، فهي محمودة على العرض والدين ومذمومة إذا صارت شكًّا وظلمًا، وتُضبط بالعلم والرفق."
 },
 "es": {
  "title": "Los celos loables y los reprochables",
  "intro": "Los celos son naturales; son loables si protegen el honor y la religión, y reprochables si se vuelven sospecha e injusticia; el Islam los educa y controla.",
  "secs": [
   ("Naturales", ["Dios puso en el alma celos por el honor, impulso para proteger la familia, pero necesitan razón y ley para no corromperse."]),
   ("Celos de Dios", ["Dios celan sus límites: prohibió las inmoralidades y ordenó cubrir; los celos del siervo por su religión siguen a los de su Señor."], ("Bujari", "Dios celan, y sus celos son que el creyente haga lo que prohibió.")),
   ("Celos del Profeta", ["Celaba a su familia con celo noble, aprobó el celo loable y prohibió acusar sin prueba."]),
   ("Celos loables", ["Se dan ante causa real: la esposa guarda su honor, el esposo protege su familia, y llevan a prevenir, no a acusar."]),
   ("Celos reprochables", ["La sospecha constante, espiar defectos y pensar mal sin prueba es injusticia que destruye hogares; Dios prohibió mucho de la sospecha."]),
   ("Control", ["Se controlan con conocimiento, ternura, diálogo y consulta a gente recta, no con ira ni difamación."]),
  ],
  "qa": [
   ("¿Son siempre loables los celos?", "No, son loables sobre el honor y la religión, y reprochables si se vuelven sospecha e injusticia."),
   ("¿Qué son los celos de Dios?", "Celar sus límites, prohibiendo las inmoralidades y ordenando cubrir."),
   ("¿Cómo se controlan?", "Con conocimiento, ternura, diálogo y consulta a gente recta, no con sospecha ni difamación."),
  ],
  "summary": "Los celos son naturales y necesitan control: son loables por el honor y la religión, reprochables como sospecha e injusticia, y se educan con sabiduría."
 },
 "pt": {
  "title": "O ciúme louvável e o reprovável",
  "intro": "O ciúme é natural; é louvável se protege a honra e a religião, e reprovável se se torna suspeita e injustiça; o Islã o educa e controla.",
  "secs": [
   ("Naturais", ["Deus pôs na alma ciúme pela honra, impulso para proteger a família, mas precisam de razão e lei para não se corromperem."]),
   ("Ciúme de Deus", ["Deus zela por seus limites: proibiu as imoralidades e ordenou cobrir; o ciúme do servo por sua religião segue o de seu Senhor."], ("Bujari", "Deus zela, e seu ciúme é que o crente faça o que proibiu.")),
   ("Ciúme do Profeta", ["Zelava por sua família com zelo nobre, aprovou o ciúme louvável e proibiu acusar sem prova."]),
   ("Ciúme louvável", ["Ocorre diante de causa real: a esposa guarda sua honra, o esposo protege sua família, e levam a prevenir, não a acusar."]),
   ("Ciúme reprovável", ["A suspeita constante, espiar defeitos e pensar mal sem prova é injustiça que destrói lares; Deus proibiu muita suspeita."]),
   ("Controle", ["Controla-se com conhecimento, ternura, diálogo e consulta a gente reta, não com ira nem difamação."]),
  ],
  "qa": [
   ("O ciúme é sempre louvável?", "Não, é louvável sobre a honra e a religião, e reprovável se se torna suspeita e injustiça."),
   ("O que é o ciúme de Deus?", "Zelar por seus limites, proibindo as imoralidades e ordenando cobrir."),
   ("Como se controla?", "Com conhecimento, ternura, diálogo e consulta a gente reta, não com suspeita nem difamação."),
  ],
  "summary": "O ciúme é natural e precisa de controle: é louvável pela honra e religião, reprovável como suspeita e injustiça, e se educa com sabedoria."
 }
},
{
 "n": 34,
 "ar": {
  "title": "بر الوالدين بعد الزواج",
  "intro": "بر الوالدين لا ينقطع بالزواج، بل يبقى واجبًا على البنت والابن، ويحتاج إلى توفيق بين حق الوالدين وحق الزوج والأولاد، دون تفريط ولا ظلم.",
  "secs": [
   ("البر لا ينقطع", ["زواج البنت لا يسقط حق والديها، فتبقى تبرهما بالزيارة والاتصال والإحسان، وتستأذن زوجها في الخروج بحسب العرف."], ("الأحقاف 15", "ووصينا الإنسان بوالديه إحسانًا.")),
   ("التوفيق بين الحقوق", ["البر لا يعني إهمال الزوج، ولا الزواج يعني قطع الوالدين، بل يوازن المسلم بين الحقوق بحكمة ورضا الطرفين."]),
   ("زيارة الوالدين", ["تزور البنت والديها وتصلهم بالهدية والمساعدة، وإذا منع الزوج بغير حق فلها أن تطلب الإصلاح بالحوار."]),
   ("صلة الأم أولًا", ["الأم أولى بالبر والعناية، وخاصة عند الكبر والمرض، ولا يجوز أن يشغلها عن ذلك شيء من متع الدنيا."]),
   ("احترام الزوج للوالدين", ["على الزوج أن يكرم والدي زوجته ويحسن إليهما، فذلك من حسن العشرة وبره بزوجته."]),
   ("البر بعد الموت", ["يستمر البر بالدعاء والصدقة وصلة الرحم وإكرام أصدقاء الوالدين، فيبقى الأثر بعد الفراق."]),
  ],
  "qa": [
   ("هل يسقط بر الوالدين بالزواج؟", "لا، يبقى واجبًا، وتبقى البنت تبرهما بالزيارة والاتصال والإحسان."),
   ("كيف توازن المرأة بين زوجها ووالديها؟", "بالتوفيق بين الحقوق بحكمة، فلا تهمل الزوج ولا تقطع الوالدين."),
   ("كيف يستمر البر بعد الموت؟", "بالدعاء والصدقة وصلة الرحم وإكرام أصدقاء الوالدين."),
  ],
  "summary": "بر الوالدين واجب لا ينقطع بالزواج، ويحتاج توفيقًا بين الحقوق، ويستمر بعد الموت بالدعاء والصدقة وصلة الرحم."
 },
 "es": {
  "title": "La bondad con los padres después del matrimonio",
  "intro": "La bondad con los padres no termina con el matrimonio; sigue siendo deber de la hija y del hijo, y requiere equilibrar el derecho de los padres con el del cónyuge y los hijos.",
  "secs": [
   ("No termina", ["El matrimonio de la hija no anula el derecho de sus padres; los honra con visitas, llamadas y bondad, y pide permiso al esposo según la costumbre."], ("Corán 46:15", "Y recomendamos al hombre bondad con sus padres.")),
   ("Equilibrar derechos", ["La bondad no significa descuidar al esposo, ni el matrimonio cortar a los padres; se equilibra con sabiduría y satisfacción de ambos."]),
   ("Visitas", ["La hija visita y ayuda a sus padres; si el esposo lo impide sin derecho, puede pedir reforma mediante el diálogo."]),
   ("La madre primero", ["La madre merece prioridad en la bondad, sobre todo en la vejez y la enfermedad, sin que nada mundano lo impida."]),
   ("Respeto del esposo", ["El esposo debe honrar a los padres de su esposa y tratarlos bien; es parte del buen trato y de la bondad con ella."]),
   ("Tras la muerte", ["La bondad continúa con súplicas, caridad, mantener los lazos y honrar a los amigos de los padres."]),
  ],
  "qa": [
   ("¿Termina la bondad con los padres al casarse?", "No, sigue siendo deber; la hija los honra con visitas, llamadas y bondad."),
   ("¿Cómo equilibra la mujer entre esposo y padres?", "Equilibrando derechos con sabiduría, sin descuidar al esposo ni cortar a los padres."),
   ("¿Cómo continúa tras la muerte?", "Con súplicas, caridad, mantener los lazos y honrar a los amigos de los padres."),
  ],
  "summary": "La bondad con los padres es deber que no termina con el matrimonio, requiere equilibrar derechos y continúa tras la muerte con súplicas y caridad."
 },
 "pt": {
  "title": "A bondade com os pais após o casamento",
  "intro": "A bondade com os pais não termina com o casamento; continua sendo dever da filha e do filho, e exige equilibrar o direito dos pais com o do cônjuge e dos filhos.",
  "secs": [
   ("Não termina", ["O casamento da filha não anula o direito de seus pais; ela os honra com visitas, ligações e bondade, e pede permissão ao esposo conforme o costume."], ("Corão 46:15", "E recomendamos ao homem bondade com seus pais.")),
   ("Equilibrar direitos", ["A bondade não significa descuidar do esposo, nem o casamento cortar os pais; equilibra-se com sabedoria e satisfação de ambos."]),
   ("Visitas", ["A filha visita e ajuda os pais; se o esposo impede sem direito, pode pedir reforma por meio do diálogo."]),
   ("A mãe primeiro", ["A mãe merece prioridade na bondade, sobretudo na velhice e na doença, sem que nada mundano o impeça."]),
   ("Respeito do esposo", ["O esposo deve honrar os pais de sua esposa e tratá-los bem; é parte do bom trato e da bondade com ela."]),
   ("Após a morte", ["A bondade continua com súplicas, caridade, manter os laços e honrar os amigos dos pais."]),
  ],
  "qa": [
   ("A bondade com os pais termina ao casar?", "Não, continua sendo dever; a filha os honra com visitas, ligações e bondade."),
   ("Como a mulher equilibra esposo e pais?", "Equilibrando direitos com sabedoria, sem descuidar do esposo nem cortar os pais."),
   ("Como continua após a morte?", "Com súplicas, caridade, manter os laços e honrar os amigos dos pais."),
  ],
  "summary": "A bondade com os pais é dever que não termina com o casamento, exige equilibrar direitos e continua após a morte com súplicas e caridade."
 }
},
{
 "n": 35,
 "ar": {
  "title": "العلاقة بين الزوجة وأهل زوجها",
  "intro": "حسن العلاقة مع أهل الزوج من حسن العشرة، ويقوم على الاحترام والحدود والحكمة، فليست الزوجة ملزمة بخدمتهم، وليست معفاة من الإحسان إليهم.",
  "secs": [
   ("أصل الإحسان", ["أهل الزوج أقارب له، والإحسان إليهم من حسن العشرة، لكنه لا يعني التنازل عن الحقوق ولا تحمّل ما لا يجب."]),
   ("الحدود الشرعية", ["لا تجوز الخلوة بأحد من أقارب الزوج غير المحارم، ولا المصافحة، ولا التجرد من الحجاب، فالحذر واجب."]),
   ("عدم التدخل", ["من الحكمة ألا تتدخل الزوجة في شؤون أهل زوجها الداخلية، ولا أن يتدخلوا في شؤون بيتها، فكل بيت له خصوصيته."]),
   ("الصبر والحكمة", ["قد تحدث خلافات، والحكمة أن تُحل بالحوار والاحترام وطلب الإصلاح، لا بالغضب والقطيعة والتشهير."]),
   ("الزوجة وأم الزوج", ["أم الزوج لها مكانة الأم، فيُحسن إليها وتُقدّر، مع حفظ الحدود وعدم تحميل الزوجة ما لا تطيق."]),
   ("استشارة الزوج", ["عند الاختلاف يستشار الزوج للصلح بين الطرفين، ولا يجوز أن يكون طرفًا ظالمًا، بل يحكم بالعدل."]),
  ],
  "qa": [
   ("هل يجب على الزوجة خدمة أهل زوجها؟", "لا يجب عليها خدمتهم، لكن يُستحب الإحسان إليهم مع حفظ الحقوق."),
   ("ما حدود العلاقة بأقارب الزوج؟", "الاحترام مع الحجاب وعدم الخلوة والمصافحة، وعدم التدخل في شؤونهم."),
   ("كيف تُحل الخلافات مع أهل الزوج؟", "بالحوار والاحترام وطلب الإصلاح، واستشارة الزوج ليحكم بالعدل."),
  ],
  "summary": "العلاقة بأهل الزوج تقوم على الإحسان والاحترام والحدود والحكمة، دون إلزام بخدمتهم أو تدخل في الخصوصيات، وتحل الخلافات بالحوار."
 },
 "es": {
  "title": "La relación de la esposa con la familia del esposo",
  "intro": "La buena relación con la familia del esposo es parte del buen trato y se basa en respeto, límites y sabiduría; no está obligada a servirlos ni exenta de bondad.",
  "secs": [
   ("Base de bondad", ["La familia del esposo son sus parientes, y la bondad con ellos es buen trato, sin renunciar a derechos ni cargar lo que no corresponde."]),
   ("Límites legales", ["No es lícita la soledad con parientes no cercanos del esposo, ni el apretón de manos, ni quitarse el hiyab; la prudencia es deber."]),
   ("No intervenir", ["Es sabio no intervenir en los asuntos internos de su familia, ni que ellos intervengan en su hogar; cada casa tiene privacidad."]),
   ("Paciencia y sabiduría", ["Puede haber diferencias; se resuelven con diálogo, respeto y reforma, no con ira, ruptura ni difamación."]),
   ("La esposa y la madre del esposo", ["La madre del esposo tiene rango de madre: se la honra y valora, guardando límites y sin cargar a la esposa lo que no puede."]),
   ("Consultar al esposo", ["Ante el desacuerdo se consulta al esposo para reconciliar, sin que sea parte injusta, sino que juzgue con justicia."]),
  ],
  "qa": [
   ("¿Debe la esposa servir a la familia del esposo?", "No está obligada a servirlos, pero se recomienda la bondad guardando los derechos."),
   ("¿Qué límites hay con los parientes del esposo?", "Respeto con hiyab, sin soledad ni apretón de manos, y sin intervenir en sus asuntos."),
   ("¿Cómo se resuelven las diferencias?", "Con diálogo, respeto y reforma, consultando al esposo para que juzgue con justicia."),
  ],
  "summary": "La relación con la familia del esposo se basa en bondad, respeto, límites y sabiduría, sin obligación de servir ni intervenir, y se resuelve con diálogo."
 },
 "pt": {
  "title": "A relação da esposa com a família do esposo",
  "intro": "A boa relação com a família do esposo é parte do bom trato e se baseia em respeito, limites e sabedoria; não é obrigada a servi-los nem isenta de bondade.",
  "secs": [
   ("Base da bondade", ["A família do esposo são seus parentes, e a bondade com eles é bom trato, sem renunciar a direitos nem carregar o que não corresponde."]),
   ("Limites legais", ["Não é lícita a solidão com parentes não próximos do esposo, nem o aperto de mão, nem tirar o hijab; a prudência é dever."]),
   ("Não intervir", ["É sábio não intervir nos assuntos internos da família dele, nem que eles interfiram em seu lar; cada casa tem privacidade."]),
   ("Paciência e sabedoria", ["Pode haver diferenças; resolvem-se com diálogo, respeito e reforma, não com ira, ruptura nem difamação."]),
   ("A esposa e a mãe do esposo", ["A mãe do esposo tem grau de mãe: honra-se e valoriza-se, guardando limites e sem carregar a esposa além do que pode."]),
   ("Consultar o esposo", ["Diante do desacordo consulta-se o esposo para reconciliar, sem que seja parte injusta, mas que julgue com justiça."]),
  ],
  "qa": [
   ("A esposa deve servir à família do esposo?", "Não é obrigada a servi-los, mas recomenda-se a bondade guardando os direitos."),
   ("Que limites há com os parentes do esposo?", "Respeito com hijab, sem solidão nem aperto de mão, e sem intervir em seus assuntos."),
   ("Como se resolvem as diferenças?", "Com diálogo, respeito e reforma, consultando o esposo para que julgue com justiça."),
  ],
  "summary": "A relação com a família do esposo se baseia em bondade, respeito, limites e sabedoria, sem obrigação de servir nem intervir, e se resolve com diálogo."
 }
},
{
 "n": 36,
 "ar": {
  "title": "تربية البنت على الحياء",
  "intro": "تربية البنت على الحياء والعفة تبدأ من الصغر بالقدوة والرفق، وتحتاج إلى حوار وتعليم تدريجي، لا إلى عنف وتشديد ينفرها من الدين.",
  "secs": [
   ("القدوة أولًا", ["أعظم تربية أن ترى البنت أمها محتشمة رحيمة، وأباها غاضًّا لبصره، فالنموذج العملي أبلغ من ألف موعظة."]),
   ("التعليم التدريجي", ["تُعلَّم البنت آداب الاستئذان واللباس والحوار بحسب عمرها، فلا يُحمَّل الصغير ما لا يفهم ولا يُترك الكبير بلا توجيه."]),
   ("الرفق لا العنف", ["التشديد الزائد والضرب يورث الخوف والانحراف، والرفق يورث الثقة والطاعة، وكان النبي ﷺ رحيمًا بالصغار."]),
   ("مرحلة البلوغ", ["عند البلوغ تحتاج البنت إلى شرح فقهي هادئ لأحكام الطهارة والصلاة والحجاب، من أمها أو من امرأة ثقة."]),
   ("الحوار", ["تفتح الأم باب الحوار مع ابنتها في الأسئلة المحرجة، وتجيبها بصدق وحياء، فالإغلاق يدفعها إلى مصادر فاسدة."]),
   ("الثمرات", ["التربية على الحياء تنتج فتاة واثقة محتشمة، تحفظ نفسها وتنجح في حياتها، وتكون أمًّا مربية لأجيال."]),
  ],
  "qa": [
   ("ما أعظم وسيلة لتربية البنت على الحياء؟", "القدوة، بأن ترى أمها محتشمة وأباها غاضًّا لبصره."),
   ("هل يصلح العنف في التربية؟", "لا، التشديد يورث الخوف والانحراف، والرفق يورث الثقة والطاعة."),
   ("كيف تُعلَّم البنت أحكام البلوغ؟", "بشرح هادئ من الأم أو امرأة ثقة، بحسب عمرها وفهمها."),
  ],
  "summary": "تربية البنت على الحياء تبدأ بالقدوة والرفق والتعليم التدريجي والحوار، وتثمر فتاة واثقة محتشمة وأمًّا مربية."
 },
 "es": {
  "title": "Educar a la hija en el pudor",
  "intro": "La educación de la hija en pudor y castidad empieza pequeño con ejemplo y ternura, y requiere diálogo y enseñanza gradual, no violencia que la aleje.",
  "secs": [
   ("El ejemplo primero", ["La mejor educación es ver a su madre recatada y misericordiosa y a su padre bajando la mirada; el modelo práctico vale más que mil sermones."]),
   ("Enseñanza gradual", ["Se le enseñan normas de permiso, vestido y habla según su edad; no se carga al pequeño lo que no entiende ni se deja al mayor sin guía."]),
   ("Ternura, no violencia", ["El exceso de rigor y el golpe crían miedo y desvío; la ternura cría confianza y obediencia, y el Profeta era misericordioso con los niños."]),
   ("La pubertad", ["Al llegar, necesita una explicación serena de pureza, oración e hiyab, de su madre o de una mujer de confianza."]),
   ("Diálogo", ["La madre abre el diálogo ante preguntas difíciles y responde con verdad y pudor; el silencio la empuja a fuentes corruptas."]),
   ("Frutos", ["La educación en pudor produce una joven segura y recatada, que se protege y triunfa, y será madre educadora de generaciones."]),
  ],
  "qa": [
   ("¿Cuál es el mejor medio para educar en pudor?", "El ejemplo: ver a su madre recatada y a su padre bajando la mirada."),
   ("¿Sirve la violencia en la educación?", "No, el rigor cría miedo y desvío; la ternura cría confianza y obediencia."),
   ("¿Cómo se le enseñan las normas de la pubertad?", "Con explicación serena de la madre o una mujer de confianza, según su edad y comprensión."),
  ],
  "summary": "Educar a la hija en pudor empieza con ejemplo, ternura, enseñanza gradual y diálogo, y produce una joven segura, recatada y buena madre."
 },
 "pt": {
  "title": "Educar a filha no pudor",
  "intro": "A educação da filha no pudor e castidade começa cedo com exemplo e ternura, e requer diálogo e ensino gradual, não violência que a afaste.",
  "secs": [
   ("O exemplo primeiro", ["A melhor educação é ver sua mãe recatada e misericordiosa e seu pai baixando o olhar; o modelo prático vale mais que mil sermões."]),
   ("Ensino gradual", ["Ensinam-se normas de permissão, vestido e fala conforme a idade; não se carrega o pequeno com o que não entende nem se deixa o maior sem guia."]),
   ("Ternura, não violência", ["O excesso de rigor e a surra criam medo e desvio; a ternura cria confiança e obediência, e o Profeta era misericordioso com as crianças."]),
   ("A puberdade", ["Ao chegar, precisa de explicação serena de pureza, oração e hijab, de sua mãe ou de uma mulher de confiança."]),
   ("Diálogo", ["A mãe abre o diálogo diante de perguntas difíceis e responde com verdade e pudor; o silêncio a empurra a fontes corruptas."]),
   ("Frutos", ["A educação no pudor produz uma jovem segura e recatada, que se protege e triunfa, e será mãe educadora de gerações."]),
  ],
  "qa": [
   ("Qual é o melhor meio de educar no pudor?", "O exemplo: ver sua mãe recatada e seu pai baixando o olhar."),
   ("A violência serve na educação?", "Não, o rigor cria medo e desvio; a ternura cria confiança e obediência."),
   ("Como se ensinam as normas da puberdade?", "Com explicação serena da mãe ou de uma mulher de confiança, conforme idade e compreensão."),
  ],
  "summary": "Educar a filha no pudor começa com exemplo, ternura, ensino gradual e diálogo, e produz uma jovem segura, recatada e boa mãe."
 }
},
{
 "n": 37,
 "ar": {
  "title": "المرأة وحسن الجوار",
  "intro": "حسن الجوار من كمال الإيمان، والمرأة المسلمة تحسن إلى جارتها وجارها بالكلمة والهدية والستر، وتتقي أذاهم، فالجار له حق عظيم.",
  "secs": [
   ("حق الجار", ["أوصى الله ورسوله بالجار، وجعل النبي ﷺ إكرام الجار من علامات الإيمان، فليس الجار مجرد ساكن قريب."], ("البخاري", "ما زال جبريل يوصيني بالجار حتى ظننت أنه سيورثه.")),
   ("الإحسان إلى الجار", ["يكون الإحسان بالسلام والزيارة والهدية وقضاء الحاجة، وبكف الأذى عن الجار، فالأذى يفسد الجوار."]),
   ("الجار غير المسلم", ["الإحسان إلى الجار غير المسلم من مكارم الأخلاق، ويجوز بره وهديته، ولا يجوز موافقته على ما يخالف الدين."]),
   ("آداب الجوار", ["من الآداب عدم رفع الصوت وإيذاء الجيران، واحترام خصوصيتهم، وعدم التجسس عليهم، والستر عليهم."]),
   ("المرأة والجار", ["تحفظ المرأة حدودها مع الجيران: الحجاب، وعدم الخلوة، والحديث الجاد، مع الإحسان والاحترام."]),
   ("التحذير من الأذى", ["أذية الجار من أعظم الذنوب، وقد ورد الوعي به شديدًا، فمن آذى جاره فقد أساء إلى نفسه ودينه."], ("البخاري", "من كان يؤمن بالله واليوم الآخر فليكرم جاره.")),
  ],
  "qa": [
   ("ما حق الجار في الإسلام؟", "الإحسان إليه بالسلام والزيارة والهدية والستر، وكف الأذى عنه."),
   ("هل يُحسن إلى الجار غير المسلم؟", "نعم، الإحسان إليه من مكارم الأخلاق، دون موافقته على ما يخالف الدين."),
   ("ما آداب الجوار للمرأة؟", "الحجاب، وعدم الخلوة، والحديث الجاد، مع الإحسان والاحترام وكف الأذى."),
  ],
  "summary": "حسن الجوار من الإيمان، ويكون بالإحسان والستر وكف الأذى، ويشمل الجار غير المسلم، مع حفظ حدود المرأة."
 },
 "es": {
  "title": "La mujer y el buen trato al vecino",
  "intro": "El buen trato al vecino es plenitud de fe; la mujer musulmana es buena con su vecina y su vecino con palabra, regalo y discreción, y evita dañarlos.",
  "secs": [
   ("Derecho del vecino", ["Dios y Su Mensajero recomendaron al vecino, y el Profeta hizo honrarlo signo de fe; no es solo un habitante cercano."], ("Bujari", "Gibril no dejó de recomendarme al vecino hasta que pensé que lo haría heredar.")),
   ("Bondad", ["Se da con saludo, visita, regalo y ayuda, y evitando dañarlo, pues el daño corrompe la vecindad."]),
   ("Vecino no musulmán", ["La bondad con el vecino no musulmán es de las nobles virtudes; se le puede honrar y dar, sin aprobar lo contrario a la religión."]),
   ("Normas", ["No levantar la voz ni molestar, respetar la privacidad, no espiar y cubrir sus defectos."]),
   ("La mujer y el vecino", ["Guarda sus límites: hiyab, evitar la soledad y conversación seria, con bondad y respeto."]),
   ("Advertencia", ["Dañar al vecino es pecado grave, y quien lo daña se daña a sí mismo y a su religión."], ("Bujari", "Quien cree en Dios y el Último Día, que honre a su vecino.")),
  ],
  "qa": [
   ("¿Qué derecho tiene el vecino?", "Bondad con saludo, visita, regalo y discreción, y evitar dañarlo."),
   ("¿Se es bueno con el vecino no musulmán?", "Sí, es de las nobles virtudes, sin aprobar lo contrario a la religión."),
   ("¿Qué normas guarda la mujer?", "Hiyab, evitar la soledad, conversación seria, bondad, respeto y no dañar."),
  ],
  "summary": "El buen trato al vecino es parte de la fe, con bondad, discreción y evitar daño, incluye al no musulmán y respeta los límites de la mujer."
 },
 "pt": {
  "title": "A mulher e o bom trato ao vizinho",
  "intro": "O bom trato ao vizinho é plenitude de fé; a mulher muçulmana é boa com sua vizinha e seu vizinho com palavra, presente e discrição, e evita prejudicá-los.",
  "secs": [
   ("Direito do vizinho", ["Deus e Seu Mensageiro recomendaram o vizinho, e o Profeta fez honrá-lo sinal de fé; não é apenas um morador próximo."], ("Bujari", "Gibril não deixou de me recomendar o vizinho até que pensei que o faria herdar.")),
   ("Bondade", ["Dá-se com saudação, visita, presente e ajuda, e evitando prejudicá-lo, pois o dano corrompe a vizinhança."]),
   ("Vizinho não muçulmano", ["A bondade com o vizinho não muçulmano é das nobres virtudes; pode-se honrá-lo e dar, sem aprovar o contrário à religião."]),
   ("Normas", ["Não levantar a voz nem incomodar, respeitar a privacidade, não espiar e cobrir seus defeitos."]),
   ("A mulher e o vizinho", ["Guarda seus limites: hijab, evitar a solidão e conversa séria, com bondade e respeito."]),
   ("Advertência", ["Prejudicar o vizinho é pecado grave, e quem o prejudica prejudica a si e à sua religião."], ("Bujari", "Quem crê em Deus e no Último Dia, que honre seu vizinho.")),
  ],
  "qa": [
   ("Que direito tem o vizinho?", "Bondade com saudação, visita, presente e discrição, e evitar prejudicá-lo."),
   ("É-se bom com o vizinho não muçulmano?", "Sim, é das nobres virtudes, sem aprovar o contrário à religião."),
   ("Que normas guarda a mulher?", "Hijab, evitar a solidão, conversa séria, bondade, respeito e não prejudicar."),
  ],
  "summary": "O bom trato ao vizinho é parte da fé, com bondade, discrição e evitar dano, inclui o não muçulmano e respeita os limites da mulher."
 }
},
{
 "n": 38,
 "ar": {
  "title": "الصداقة بين النساء وآدابها",
  "intro": "الصديقة الصالحة نعمة تعين على الخير، والصداقة بين النساء تحتاج إلى آداب: صدق ونصيحة وحفظ سر، وحذر من صحبة السوء.",
  "secs": [
   ("أثر الصحبة", ["المرء على دين خليله، فالصديقة الصالحة تدل على الخير وتعين عليه، والصديقة السيئة تجر إلى المعصية."], ("أبو داود", "المرء على دين خليله فلينظر أحدكم من يخالل.")),
   ("الصدق والنصيحة", ["الصداقة الحقة تقوم على الصدق والنصيحة، فتنصح الصديقة أختها في السر والعلن، ولا تغشها ولا تكذب عليها."]),
   ("حفظ الأسرار", ["من آداب الصداقة حفظ سر الصديقة، وعدم نشر ما استؤمنت عليه، فإفشاء السر خيانة تقطع الثقة."]),
   ("الغيرة والحسد", ["ينبغي أن تفرح الصديقة لنجاح أختها، ويحذرن من الحسد والغيرة التي تفسد القلوب وتقطع الصحبة."]),
   ("صحبة السوء", ["من علامات صحبة السوء الدعوة إلى المعصية والاستهزاء بالدين، والواجب الابتعاد عنها واختيار الصحبة الصالحة."]),
   ("الصداقة بعد الزواج", ["تبقى الصداقة بعد الزواج مع مراعاة حقوق الزوج والبيت، فلا تشغل الصديقة صاحبتها عن أسرتها."]),
  ],
  "qa": [
   ("ما أثر الصديقة الصالحة؟", "تعين على الخير وتدل عليه، والصديقة السيئة تجر إلى المعصية."),
   ("ما آداب الصداقة بين النساء؟", "الصدق والنصيحة وحفظ السر والفرح بالخير، والحذر من الحسد."),
   ("كيف تبقى الصداقة بعد الزواج؟", "مع مراعاة حقوق الزوج والبيت، فلا تشغل الصديقة صاحبتها عن أسرتها."),
  ],
  "summary": "الصداقة بين النساء نعمة تحتاج صدقًا ونصيحة وحفظ سر، وفرحًا بالخير، وحذرًا من صحبة السوء، مع مراعاة الأسرة بعد الزواج."
 },
 "es": {
  "title": "La amistad entre mujeres y sus normas",
  "intro": "Una buena amiga es una bendición que ayuda al bien; la amistad entre mujeres necesita sinceridad, consejo, guardar secretos y cuidado con malas compañías.",
  "secs": [
   ("Efecto de la compañía", ["El hombre sigue la religión de su amigo; la buena amiga guía al bien, y la mala arrastra al pecado."], ("Abu Dawud", "El hombre sigue la religión de su amigo; que cada uno mire a quién toma por amigo.")),
   ("Sinceridad y consejo", ["La amistad verdadera se basa en sinceridad y consejo: aconseja en privado y en público, sin engañar ni mentir."]),
   ("Guardar secretos", ["Es norma guardar el secreto de la amiga y no divulgar lo confiado; revelarlo es traición que rompe la confianza."]),
   ("Envidia y celos", ["La amiga debe alegrarse del éxito de su hermana y cuidarse de la envidia que corrompe corazones y rompe amistades."]),
   ("Malas compañías", ["Señal de mala compañía es llamar al pecado y burlarse de la religión; hay que alejarse y elegir buena compañía."]),
   ("Amistad tras el matrimonio", ["Continúa tras el matrimonio respetando los derechos del esposo y el hogar, sin que la amiga la aparte de su familia."]),
  ],
  "qa": [
   ("¿Qué efecto tiene una buena amiga?", "Ayuda al bien y guía a él; la mala arrastra al pecado."),
   ("¿Qué normas tiene la amistad entre mujeres?", "Sinceridad, consejo, guardar secretos, alegrarse del bien y cuidado con la envidia."),
   ("¿Cómo continúa tras el matrimonio?", "Respetando los derechos del esposo y el hogar, sin apartarla de su familia."),
  ],
  "summary": "La amistad entre mujeres es bendición que requiere sinceridad, consejo, guardar secretos y alegría por el bien, con cuidado de malas compañías."
 },
 "pt": {
  "title": "A amizade entre mulheres e suas normas",
  "intro": "Uma boa amiga é uma bênção que ajuda no bem; a amizade entre mulheres precisa de sinceridade, conselho, guardar segredos e cuidado com más companhias.",
  "secs": [
   ("Efeito da companhia", ["O homem segue a religião de seu amigo; a boa amiga guia ao bem, e a má arrasta ao pecado."], ("Abu Dawud", "O homem segue a religião de seu amigo; que cada um veja a quem toma por amigo.")),
   ("Sinceridade e conselho", ["A amizade verdadeira se baseia em sinceridade e conselho: aconselha em privado e em público, sem enganar nem mentir."]),
   ("Guardar segredos", ["É norma guardar o segredo da amiga e não divulgar o confiado; revelá-lo é traição que rompe a confiança."]),
   ("Inveja e ciúme", ["A amiga deve alegrar-se com o sucesso da irmã e cuidar-se da inveja que corrompe corações e rompe amizades."]),
   ("Más companhias", ["Sinal de má companhia é chamar ao pecado e zombar da religião; deve-se afastar e escolher boa companhia."]),
   ("Amizade após o casamento", ["Continua após o casamento respeitando os direitos do esposo e do lar, sem que a amiga a afaste de sua família."]),
  ],
  "qa": [
   ("Que efeito tem uma boa amiga?", "Ajuda no bem e guia a ele; a má arrasta ao pecado."),
   ("Que normas tem a amizade entre mulheres?", "Sinceridade, conselho, guardar segredos, alegrar-se pelo bem e cuidado com a inveja."),
   ("Como continua após o casamento?", "Respeitando os direitos do esposo e do lar, sem afastá-la de sua família."),
  ],
  "summary": "A amizade entre mulheres é bênção que requer sinceridade, conselho, guardar segredos e alegria pelo bem, com cuidado de más companhias."
 }
},
{
 "n": 39,
 "ar": {
  "title": "المرأة في العمل التطوعي",
  "intro": "العمل التطوعي من أعظم أبواب الخير، والمرأة المسلمة تشارك فيه بما ينفع الناس، مع التوازن بين الأسرة والضوابط الشرعية.",
  "secs": [
   ("أصل التطوع", ["حث الإسلام على التعاون على البر والتقوى، وعدّ خدمة الناس من أفضل الأعمال، فالمسلم والمسلمة شريكان في الخير."], ("المائدة 2", "وتعاونوا على البر والتقوى ولا تعاونوا على الإثم والعدوان.")),
   ("مجالات التطوع", ["تخدم المرأة في تعليم القرآن والأطفال، ورعاية الأيتام والأرامل، والتمريض، وإغاثة المحتاجين، والأعمال الخيرية المنظمة."]),
   ("الأجر", ["العمل التطوعي يثاب عليه صاحبه إذا احتسبه لله، ولو كان قليلًا، وقد يكون نفعه متعديًا إلى آلاف الناس."]),
   ("الضوابط", ["تلتزم المتطوعة بالحجاب وعدم الخلوة والأخلاق، وبإذن الزوج عند الحاجة، وبعدم إهمال واجبات البيت."]),
   ("التوازن", ["لا يجوز أن يتحول التطوع إلى إهمال الأسرة والأولاد، فالأقربون أولى بالمعروف، والتوازن مطلوب."]),
   ("أثر المرأة", ["تطوع المرأة يربي أبناءها على الخير، ويقدم للمجتمع خدمات لا يستغني عنها، ويعزز صورتها كشريكة في البناء."]),
  ],
  "qa": [
   ("ما أصل العمل التطوعي في الإسلام؟", "التعاون على البر والتقوى، وخدمة الناس من أفضل الأعمال."),
   ("ما مجالات تطوع المرأة؟", "تعليم القرآن والأطفال، رعاية الأيتام والأرامل، التمريض، والإغاثة والأعمال الخيرية."),
   ("ما ضوابط التطوع؟", "الحجاب، وعدم الخلوة، والأخلاق، وإذن الزوج عند الحاجة، وعدم إهمال الأسرة."),
  ],
  "summary": "العمل التطوعي باب خير تشارك فيه المرأة بضوابط شرعية وتوازن مع الأسرة، ويثمر نفعًا للناس وتربية للأجيال."
 },
 "es": {
  "title": "La mujer en el voluntariado",
  "intro": "El voluntariado es una de las mayores puertas del bien; la mujer musulmana participa en lo que beneficia a la gente, equilibrando familia y normas.",
  "secs": [
   ("Base", ["El Islam llama a cooperar en el bien y la piedad, y considera el servicio a la gente de las mejores obras; hombre y mujer son socios en el bien."], ("Corán 5:2", "Cooperad en el bien y la piedad, y no en el pecado y la agresión.")),
   ("Campos", ["Enseñar el Corán y a los niños, cuidar huérfanos y viudas, enfermería, auxilio a necesitados y obras benéficas organizadas."]),
   ("Recompensa", ["El voluntariado se recompensa si se busca a Dios, aunque sea poco, y su beneficio puede alcanzar a miles."]),
   ("Normas", ["Hiyab, evitar la soledad, ética, permiso del esposo si corresponde y no descuidar el hogar."]),
   ("Equilibrio", ["El voluntariado no debe descuidar la familia y los hijos; los cercanos tienen prioridad y el equilibrio es necesario."]),
   ("Impacto", ["El voluntariado educa a los hijos en el bien, ofrece servicios necesarios y refuerza la imagen de la mujer como socia en la construcción."]),
  ],
  "qa": [
   ("¿Cuál es la base del voluntariado?", "Cooperar en el bien y la piedad, y servir a la gente como de las mejores obras."),
   ("¿Qué campos tiene el voluntariado femenino?", "Enseñar el Corán y a niños, cuidar huérfanos y viudas, enfermería, auxilio y obras benéficas."),
   ("¿Qué normas tiene?", "Hiyab, evitar la soledad, ética, permiso del esposo si corresponde y no descuidar la familia."),
  ],
  "summary": "El voluntariado es puerta de bien donde la mujer participa con normas y equilibrio familiar, y da fruto para la gente y las generaciones."
 },
 "pt": {
  "title": "A mulher no voluntariado",
  "intro": "O voluntariado é uma das maiores portas do bem; a mulher muçulmana participa no que beneficia as pessoas, equilibrando família e normas.",
  "secs": [
   ("Base", ["O Islã chama a cooperar no bem e na piedade, e considera o serviço às pessoas das melhores obras; homem e mulher são sócios no bem."], ("Corão 5:2", "Cooperai no bem e na piedade, e não no pecado e na agressão.")),
   ("Campos", ["Ensinar o Corão e as crianças, cuidar de órfãos e viúvas, enfermagem, auxílio a necessitados e obras beneficentes organizadas."]),
   ("Recompensa", ["O voluntariado é recompensado se busca Deus, ainda que pouco, e seu benefício pode alcançar milhares."]),
   ("Normas", ["Hijab, evitar a solidão, ética, permissão do esposo se corresponder e não descuidar o lar."]),
   ("Equilíbrio", ["O voluntariado não deve descuidar a família e os filhos; os próximos têm prioridade e o equilíbrio é necessário."]),
   ("Impacto", ["O voluntariado educa os filhos no bem, oferece serviços necessários e reforça a imagem da mulher como sócia na construção."]),
  ],
  "qa": [
   ("Qual é a base do voluntariado?", "Cooperar no bem e na piedade, e servir as pessoas como das melhores obras."),
   ("Que campos tem o voluntariado feminino?", "Ensinar o Corão e crianças, cuidar de órfãos e viúvas, enfermagem, auxílio e obras beneficentes."),
   ("Que normas tem?", "Hijab, evitar a solidão, ética, permissão do esposo se corresponder e não descuidar a família."),
  ],
  "summary": "O voluntariado é porta de bem onde a mulher participa com normas e equilíbrio familiar, e dá fruto para as pessoas e gerações."
 }
},
{
 "n": 40,
 "ar": {
  "title": "مراجعة المحطة الثانية",
  "intro": "بعد أربعين درسًا نراجع أخلاق المرأة المسلمة وعلاقاتها: الحياء والعفة، والغيرة، وبر الوالدين، وأهل الزوج، والتربية، والجوار، والصداقة، والتطوع.",
  "secs": [
   ("الحياء والعفة", ["الحياء خلق إيماني يمنع من القبيح، والعفة حفظ للنفس عن الحرام، وهما أساس كرامة المرأة وطهارة المجتمع."]),
   ("الغيرة", ["الغيرة محمودة على العرض والدين، ومذمومة إذا صارت شكًّا وظلمًا، وتُضبط بالعلم والرفق والحوار."]),
   ("الأسرة والبر", ["بر الوالدين لا ينقطع بالزواج، والعلاقة بأهل الزوج تقوم على الإحسان والحدود، والتربية على الحياء تبدأ بالقدوة والرفق."]),
   ("المجتمع", ["حسن الجوار والصداقة الصالحة والعمل التطوعي تربي المرأة على الإحسان وخدمة الناس، بضوابط تحفظ دينها وأسرتها."]),
   ("التوازن", ["كل هذه الواجبات تحتاج توازنًا: لا إفراط يظلم المرأة، ولا تفريط يضيع الحقوق، بل منهج وسط."]),
   ("الأثر", ["المرأة المؤمنة الملتزمة تكون قدوة في بيتها ومجتمعها، تنفع الناس وتنجح في الدنيا والآخرة."]),
  ],
  "qa": [
   ("ما أساس كرامة المرأة في هذه الدروس؟", "الحياء والعفة وحفظ الحقوق، والمنهج الوسط بين الإفراط والتفريط."),
   ("كيف تُضبط الغيرة؟", "بالعلم والرفق والحوار، لا بالشك والتشهير، فهي محمودة على العرض والدين."),
   ("ما أهم دروس العلاقات الاجتماعية؟", "الصدق والنصيحة وحفظ السر، وحسن الجوار، والعمل التطوعي بضوابط وتوازن."),
  ],
  "summary": "تراجع المحطة الثانية أخلاق المرأة وعلاقاتها: الحياء والعفة والغيرة وبر الوالدين وأهل الزوج والتربية والجوار والصداقة والتطوع، في منهج وسط."
 },
 "es": {
  "title": "Repaso de la segunda etapa",
  "intro": "Tras cuarenta lecciones repasamos la ética de la mujer y sus relaciones: pudor y castidad, celos, bondad con los padres, familia del esposo, educación, vecindad, amistad y voluntariado.",
  "secs": [
   ("Pudor y castidad", ["El pudor es carácter de fe que impide lo feo, y la castidad protege el alma de lo prohibido; son base de la dignidad y la pureza social."]),
   ("Celos", ["Son loables por el honor y la religión, y reprochables como sospecha e injusticia; se controlan con conocimiento, ternura y diálogo."]),
   ("Familia y bondad", ["La bondad con los padres no termina con el matrimonio; la relación con la familia del esposo se basa en bondad y límites, y la educación en pudor empieza con ejemplo."]),
   ("Sociedad", ["Buena vecindad, amistad recta y voluntariado educan a la mujer en la bondad y el servicio, con normas que protegen su religión y familia."]),
   ("Equilibrio", ["Todo esto requiere equilibrio: sin exceso que oprima ni descuido que pierda derechos, una vía media."]),
   ("Impacto", ["La mujer creyente comprometida es modelo en su casa y sociedad, beneficia a la gente y triunfa en esta vida y la otra."]),
  ],
  "qa": [
   ("¿Cuál es la base de la dignidad en estas lecciones?", "Pudor, castidad y protección de derechos, con una vía media entre exceso y descuido."),
   ("¿Cómo se controlan los celos?", "Con conocimiento, ternura y diálogo, no con sospecha ni difamación; son loables por el honor y la religión."),
   ("¿Qué destaca en las relaciones sociales?", "Sinceridad, consejo, guardar secretos, buena vecindad y voluntariado con normas y equilibrio."),
  ],
  "summary": "La segunda etapa repasa la ética y relaciones de la mujer: pudor, castidad, celos, padres, familia del esposo, educación, vecindad, amistad y voluntariado."
 },
 "pt": {
  "title": "Revisão da segunda etapa",
  "intro": "Após quarenta lições revisamos a ética da mulher e suas relações: pudor e castidade, ciúme, bondade com os pais, família do esposo, educação, vizinhança, amizade e voluntariado.",
  "secs": [
   ("Pudor e castidade", ["O pudor é caráter de fé que impede o feio, e a castidade protege a alma do proibido; são base da dignidade e da pureza social."]),
   ("Ciúme", ["É louvável pela honra e religião, e reprovável como suspeita e injustiça; controla-se com conhecimento, ternura e diálogo."]),
   ("Família e bondade", ["A bondade com os pais não termina com o casamento; a relação com a família do esposo se baseia em bondade e limites, e a educação no pudor começa com exemplo."]),
   ("Sociedade", ["Boa vizinhança, amizade reta e voluntariado educam a mulher na bondade e no serviço, com normas que protegem sua religião e família."]),
   ("Equilíbrio", ["Tudo isso requer equilíbrio: sem excesso que oprima nem descuido que perca direitos, uma via média."]),
   ("Impacto", ["A mulher crente comprometida é modelo em sua casa e sociedade, beneficia as pessoas e triunfa nesta vida e na outra."]),
  ],
  "qa": [
   ("Qual é a base da dignidade nestas lições?", "Pudor, castidade e proteção de direitos, com uma via média entre excesso e descuido."),
   ("Como se controla o ciúme?", "Com conhecimento, ternura e diálogo, não com suspeita nem difamação; é louvável pela honra e religião."),
   ("O que se destaca nas relações sociais?", "Sinceridade, conselho, guardar segredos, boa vizinhança e voluntariado com normas e equilíbrio."),
  ],
  "summary": "A segunda etapa repassa a ética e relações da mulher: pudor, castidade, ciúme, pais, família do esposo, educação, vizinhança, amizade e voluntariado."
 }
},
]
