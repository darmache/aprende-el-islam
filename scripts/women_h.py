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
 "n": 41,
 "ar": {
  "title": "المرأة والقرآن: تلاوة وحفظ وتدبر",
  "intro": "القرآن حبل الله المتين وهدى للناس، والمرأة المسلمة تجد فيه نورًا لحياتها وبيتها، فتقبل على تلاوته وحفظه وتدبره وتعليمه لأولادها.",
  "secs": [
   ("فضل التلاوة", ["تلاوة القرآن عبادة يثاب عليها القارئ بكل حرف، وهي أنس للقلب وشفاء للصدر، وينبغي أن تكون بخشوع وتدبر لا بهذّ سريع."], ("البخاري", "خيركم من تعلم القرآن وعلمه.")),
   ("الحفظ", ["حفظ القرآن من أشرف الأعمال، ويسّره الله لمن صدق، وتحفظ المرأة ما تيسر منه وتثبته بالمراجعة المنتظمة."]),
   ("التدبر", ["التدبر هو المقصود الأعظم من التلاوة، فتقف عند معاني الآيات وتعمل بها، لا أن تقرأ بلا فهم."], ("ص 29", "كتاب أنزلناه إليك مبارك ليدبروا آياته.")),
   ("نماذج نسائية", ["حفظت عائشة وحفصة وأم سلمة من القرآن والعلم ما صار أثرًا في الأمة، وَرَوَت النساء العلم وعلّمنه."]),
   ("تعليم الأبناء", ["تعليم الأم أبناءها القرآن هو أفضل استثمار، تبدأ بالقصار والسور السهلة، وتشجعهم بالرفق والهدية لا بالعنف."]),
   ("الورد اليومي", ["تخصيص ورد يومي ثابت ولو قليلًا أفضل من الكثير المنقطع، مع مكان هادئ ووقت مناسب، والاستماع للتلاوة يعين على الحفظ."]),
  ],
  "qa": [
   ("ما أفضل ما يعين على حفظ القرآن؟", "الاستمرار والمراجعة المنتظمة، ولو كان الورد قليلًا ثابتًا."),
   ("ما المقصود بالتدبر؟", "فهم معاني الآيات والعمل بها، لا مجرد القراءة السريعة."),
   ("كيف تعلم الأم أبناءها القرآن؟", "تبدأ بالقصار والسور السهلة، وتشجعهم بالرفق والهدية لا بالعنف."),
  ],
  "summary": "القرآن نور المرأة وبيتها، فتقبل على تلاوته وحفظه وتدبره، وتعلمه أبناءها، مع ورد ثابت ورفق ومراجعة."
 },
 "es": {
  "title": "La mujer y el Corán: recitación, memoria y meditación",
  "intro": "El Corán es la cuerda de Dios y guía para la gente; la mujer musulmana encuentra en él luz para su vida y su hogar, y lo recita, memoriza, medita y enseña.",
  "secs": [
   ("Excelencia de la recitación", ["Recitar el Corán es adoración con recompensa por cada letra; es compañía del corazón y cura del pecho, y debe ser con humildad y meditación."], ("Bujari", "El mejor de vosotros es quien aprende el Corán y lo enseña.")),
   ("La memoria", ["Memorizar el Corán es de las obras más nobles y Dios lo facilita al sincero; la mujer memoriza lo que puede y lo repasa con constancia."]),
   ("Meditación", ["La meditación es el fin mayor de la recitación: se detiene en los significados y actúa según ellos, no lee sin entender."], ("Corán 38:29", "Un libro que te revelamos bendito para que mediten sus versículos.")),
   ("Modelos femeninos", ["Aisha, Hafsa y Umm Salama memorizaron y enseñaron ciencia, y su efecto permaneció en la comunidad."]),
   ("Enseñar a los hijos", ["Enseñar el Corán a los hijos es la mejor inversión; empieza por suras cortas y fáciles y anima con ternura y premios, no con violencia."]),
   ("Constancia diaria", ["Un poco diario constante es mejor que mucho interrumpido, con lugar tranquilo y tiempo adecuado; escuchar ayuda a memorizar."]),
  ],
  "qa": [
   ("¿Qué ayuda más a memorizar el Corán?", "La constancia y el repaso regular, aunque la porción sea pequeña."),
   ("¿Qué es la meditación?", "Entender los significados y actuar según ellos, no solo leer rápido."),
   ("¿Cómo enseña la madre el Corán?", "Con suras cortas y fáciles, ánimo, ternura y premios, no violencia."),
  ],
  "summary": "El Corán es luz de la mujer y su hogar; lo recita, memoriza, medita y enseña a sus hijos con constancia y ternura."
 },
 "pt": {
  "title": "A mulher e o Corão: recitação, memória e meditação",
  "intro": "O Corão é a corda de Deus e guia para as pessoas; a mulher muçulmana encontra nele luz para sua vida e seu lar, e o recita, memoriza, medita e ensina.",
  "secs": [
   ("Excelência da recitação", ["Recitar o Corão é adoração com recompensa por cada letra; é companhia do coração e cura do peito, e deve ser com humildade e meditação."], ("Bujari", "O melhor de vós é quem aprende o Corão e o ensina.")),
   ("A memória", ["Memorizar o Corão é das obras mais nobres e Deus o facilita ao sincero; a mulher memoriza o que pode e repassa com constância."]),
   ("Meditação", ["A meditação é o fim maior da recitação: detém-se nos significados e age segundo eles, não lê sem entender."], ("Corão 38:29", "Um livro que te revelamos bendito para que meditem seus versículos.")),
   ("Modelos femininos", ["Aisha, Hafsa e Umm Salama memorizaram e ensinaram ciência, e seu efeito permaneceu na comunidade."]),
   ("Ensinar aos filhos", ["Ensinar o Corão aos filhos é o melhor investimento; começa por suras curtas e fáceis e anima com ternura e prêmios, não violência."]),
   ("Constância diária", ["Um pouco diário constante é melhor que muito interrompido, com lugar tranquilo e tempo adequado; ouvir ajuda a memorizar."]),
  ],
  "qa": [
   ("O que mais ajuda a memorizar o Corão?", "A constância e o repasse regular, ainda que a porção seja pequena."),
   ("O que é a meditação?", "Entender os significados e agir segundo eles, não só ler rápido."),
   ("Como a mãe ensina o Corão?", "Com suras curtas e fáceis, ânimo, ternura e prêmios, não violência."),
  ],
  "summary": "O Corão é luz da mulher e de seu lar; ela recita, memoriza, medita e ensina aos filhos com constância e ternura."
 }
},
{
 "n": 42,
 "ar": {
  "title": "الدعاء والذكر في حياة المرأة",
  "intro": "الدعاء عبادة وذكر الله حياة للقلب، والمرأة المسلمة تجد في الدعاء والذكر سكينة وطمأنينة، وتعلمه أبناءها ليكون سلاحهم في الحياة.",
  "secs": [
   ("الدعاء عبادة", ["الدعاء مخ العبادة، يظهر فيه افتقار العبد إلى ربه، وقد أمر الله به ووعد بالإجابة، فلا يستغني عنه كبير ولا صغير."], ("غافر 60", "وقال ربكم ادعوني أستجب لكم.")),
   ("أوقات الإجابة", ["من أوقات الإجابة ثلث الليل الآخر، وبين الأذان والإقامة، وعند السجود، وآخر ساعة من الجمعة، ويستحب تحريها."]),
   ("الذكر", ["أذكار الصباح والمساء وأذكار النوم واليقظة تحفظ العبد وتطمئن قلبه، وتكون باللسان مع حضور القلب."], ("الرعد 28", "ألا بذكر الله تطمئن القلوب.")),
   ("نماذج قرآنية", ["دعت مريم ربها فاستجاب، ودعا زكريا ربه سرًّا فوهبه يحيى، فالدعاء يفتح أبوابًا لا تفتحها الأسباب."]),
   ("آداب الدعاء", ["من آدابه الثناء على الله والصلاة على النبي ﷺ، واليقين والإلحاح، وترك الاستعجال، وتحري الحلال في المطعم."]),
   ("تعليم الأبناء", ["تعلم الأم أبناءها الأدعية النبوية والأذكار اليومية، وتربطهم بالله في السراء والضراء، فينشؤون مطمئنين."]),
  ],
  "qa": [
   ("ما منزلة الدعاء في الإسلام؟", "عبادة مخ العبادة، أمر الله به ووعد بالإجابة."),
   ("ما أفضل أوقات الدعاء؟", "ثلث الليل الآخر، وبين الأذان والإقامة، وعند السجود، وآخر ساعة من الجمعة."),
   ("ما آداب الدعاء؟", "الثناء على الله، والصلاة على النبي ﷺ، واليقين والإلحاح، وترك الاستعجال."),
  ],
  "summary": "الدعاء والذكر حياة القلب وسكينة النفس، ولهما أوقات وآداب، وعلى الأم تعليم أبنائها الأدعية والأذكار."
 },
 "es": {
  "title": "La súplica y el recuerdo de Dios en la vida de la mujer",
  "intro": "La súplica es adoración y el recuerdo de Dios es vida del corazón; la mujer musulmana halla en ellos sosiego y enseña a sus hijos a usarlos.",
  "secs": [
   ("La súplica es adoración", ["Es el núcleo de la adoración, muestra la necesidad del siervo de su Señor; Dios la ordenó y prometió responder."], ("Corán 40:60", "Vuestro Señor dice: invocadme, os responderé.")),
   ("Momentos de respuesta", ["El último tercio de la noche, entre el adhan y la iqama, en la postración y la última hora del viernes; conviene buscarlos."]),
   ("El recuerdo", ["Las súplicas de mañana y tarde, del sueño y del despertar protegen y tranquilizan, con lengua y corazón presentes."], ("Corán 13:28", "¿No es con el recuerdo de Dios que se tranquilizan los corazones?")),
   ("Modelos coránicos", ["Maryam invocó y fue respondida, y Zacarías invocó en secreto y recibió a Yahya; la súplica abre puertas que no abren las causas."]),
   ("Normas", ["Alabar a Dios, orar por el Profeta, tener certeza e insistencia, no impacientarse y cuidar lo lícito del sustento."]),
   ("Enseñar a los hijos", ["La madre enseña las súplicas proféticas y recuerdos diarios y los conecta con Dios en alegría y dificultad."]),
  ],
  "qa": [
   ("¿Qué lugar tiene la súplica?", "Es adoración, el núcleo de ella; Dios la ordenó y prometió responder."),
   ("¿Cuáles son los mejores momentos?", "El último tercio de la noche, entre adhan e iqama, en la postración y la última hora del viernes."),
   ("¿Qué normas tiene?", "Alabar a Dios, orar por el Profeta, certeza, insistencia y no impacientarse."),
  ],
  "summary": "La súplica y el recuerdo son vida del corazón y sosiego; tienen momentos y normas, y la madre los enseña a sus hijos."
 },
 "pt": {
  "title": "A súplica e a lembrança de Deus na vida da mulher",
  "intro": "A súplica é adoração e a lembrança de Deus é vida do coração; a mulher muçulmana encontra nelas sossego e ensina aos filhos a usá-las.",
  "secs": [
   ("A súplica é adoração", ["É o núcleo da adoração, mostra a necessidade do servo de seu Senhor; Deus a ordenou e prometeu responder."], ("Corão 40:60", "Vosso Senhor diz: invocai-me, vos responderei.")),
   ("Momentos de resposta", ["O último terço da noite, entre o adhan e a iqama, na prostração e a última hora da sexta; convém buscá-los."]),
   ("A lembrança", ["As súplicas de manhã e tarde, do sono e do despertar protegem e tranquilizam, com língua e coração presentes."], ("Corão 13:28", "Não é com a lembrança de Deus que os corações se tranquilizam?")),
   ("Modelos corânicos", ["Maryam invocou e foi respondida, e Zacarias invocou em segredo e recebeu Yahya; a súplica abre portas que as causas não abrem."]),
   ("Normas", ["Louvar a Deus, orar pelo Profeta, ter certeza e insistência, não se impacientar e cuidar do lícito no sustento."]),
   ("Ensinar aos filhos", ["A mãe ensina as súplicas proféticas e lembranças diárias e os conecta com Deus na alegria e na dificuldade."]),
  ],
  "qa": [
   ("Que lugar tem a súplica?", "É adoração, o núcleo dela; Deus a ordenou e prometeu responder."),
   ("Quais são os melhores momentos?", "O último terço da noite, entre adhan e iqama, na prostração e a última hora da sexta."),
   ("Que normas tem?", "Louvar a Deus, orar pelo Profeta, certeza, insistência e não se impacientar."),
  ],
  "summary": "A súplica e a lembrança são vida do coração e sossego; têm momentos e normas, e a mãe as ensina aos filhos."
 }
},
{
 "n": 43,
 "ar": {
  "title": "الصبر على البلاء",
  "intro": "الصبر خلق عظيم يثبت به المؤمن عند الشدائد، والمرأة الصابرة تكون سندًا لأسرتها، وقد وعد الله الصابرين أجرًا عظيمًا بغير حساب.",
  "secs": [
   ("معنى الصبر", ["الصبر حبس النفس عن الجزع، وليس معناه الاستسلام للظلم، بل الثبات على الحق مع الأخذ بالأسباب."], ("الزمر 10", "إنما يوفى الصابرون أجرهم بغير حساب.")),
   ("الصبر على البلاء", ["البلاء سنة في الحياة، والصبر عليه يرفع الدرجات ويكفر السيئات، وأيوب ﷺ مثل في الصبر على المرض."]),
   ("الصبر على الأذى", ["صبر الصحابيات على أذى المشركين في مكة، كسمية وبلال، أعلى راية الصبر في سبيل الله."]),
   ("الصبر على الطاعة", ["المواظبة على الصلاة والصيام والحجاب وتربية الأبناء تحتاج صبرًا، وهو صبر محمود يثاب عليه."]),
   ("الصبر عن المعصية", ["كف النفس عن الحرام عند الإغراء من أعظم الصبر، ويحتاج إلى تقوى الله ومراقبته والاستعانة بالصلاة."]),
   ("ثمرات الصبر", ["الصبر يثبت القلب، ويحفظ الأسرة، ويرفع الدرجات، ويجعل المرأة قدوة في الثبات والرضا."]),
  ],
  "qa": [
   ("ما معنى الصبر؟", "حبس النفس عن الجزع والثبات على الحق مع الأخذ بالأسباب، لا الاستسلام للظلم."),
   ("هل الصبر على البلاء يرفع الدرجات؟", "نعم، وعد الله الصابرين أجرًا عظيمًا بغير حساب."),
   ("كيف تصبر المرأة عن المعصية؟", "بتقوى الله ومراقبته والاستعانة بالصلاة وتذكر الأجر."),
  ],
  "summary": "الصبر ثبات على الحق مع الأخذ بالأسباب، ويشمل البلاء والطاعة وترك المعصية، ويثمر رفعة الدرجات وحفظ الأسرة."
 },
 "es": {
  "title": "La paciencia ante la prueba",
  "intro": "La paciencia es una gran virtud que afirma al creyente en las dificultades; la mujer paciente sostiene a su familia, y Dios prometió a los pacientes una recompensa sin límite.",
  "secs": [
   ("Significado", ["Es contener el alma de la impaciencia, no rendirse a la injusticia, sino mantenerse en la verdad tomando medios."], ("Corán 39:10", "Solo a los pacientes se les paga su recompensa sin medida.")),
   ("Ante la prueba", ["La prueba es ley de la vida; la paciencia eleva grados y borra faltas, y Job es ejemplo de paciencia en la enfermedad."]),
   ("Ante el daño", ["La paciencia de las Compañeras ante el daño de los idólatras, como Sumayya y Bilal, levantó la bandera de la paciencia."]),
   ("En la obediencia", ["Persistir en oración, ayuno, hiyab y educación de los hijos requiere paciencia, y es paciencia loable."]),
   ("Ante el pecado", ["Refrenarse del haram ante la tentación es de las mayores paciencias; requiere piedad, vigilancia y ayuda en la oración."]),
   ("Frutos", ["Asegura el corazón, protege la familia, eleva grados y hace de la mujer modelo de firmeza."]),
  ],
  "qa": [
   ("¿Qué es la paciencia?", "Contener el alma de la impaciencia y mantenerse en la verdad tomando medios, no rendirse a la injusticia."),
   ("¿La paciencia eleva grados?", "Sí, Dios prometió a los pacientes recompensa sin medida."),
   ("¿Cómo se refrena del pecado?", "Con piedad, vigilancia, oración y recuerdo de la recompensa."),
  ],
  "summary": "La paciencia es firmeza en la verdad con medios, abarca la prueba, la obediencia y dejar el pecado, y da frutos de elevación y protección familiar."
 },
 "pt": {
  "title": "A paciência diante da prova",
  "intro": "A paciência é uma grande virtude que fortalece o crente nas dificuldades; a mulher paciente sustenta sua família, e Deus prometeu aos pacientes recompensa sem limite.",
  "secs": [
   ("Significado", ["É conter a alma da impaciência, não se render à injustiça, mas manter-se na verdade tomando meios."], ("Corão 39:10", "Só aos pacientes se paga sua recompensa sem medida.")),
   ("Diante da prova", ["A prova é lei da vida; a paciência eleva graus e apaga faltas, e Ayyub é exemplo de paciência na doença."]),
   ("Diante do dano", ["A paciência das Companheiras diante do dano dos idólatras, como Sumayya e Bilal, levantou a bandeira da paciência."]),
   ("Na obediência", ["Persistir na oração, jejum, hijab e educação dos filhos exige paciência, e é paciência louvável."]),
   ("Diante do pecado", ["Refrear-se do haram diante da tentação é das maiores paciências; exige piedade, vigilância e ajuda na oração."]),
   ("Frutos", ["Firma o coração, protege a família, eleva graus e faz da mulher modelo de firmeza."]),
  ],
  "qa": [
   ("O que é a paciência?", "Conter a alma da impaciência e manter-se na verdade tomando meios, não se render à injustiça."),
   ("A paciência eleva graus?", "Sim, Deus prometeu aos pacientes recompensa sem medida."),
   ("Como se refreia do pecado?", "Com piedade, vigilância, oração e lembrança da recompensa."),
  ],
  "summary": "A paciência é firmeza na verdade com meios, abrange a prova, a obediência e deixar o pecado, e dá frutos de elevação e proteção familiar."
 }
},
{
 "n": 44,
 "ar": {
  "title": "الرضا والقناعة",
  "intro": "الرضا بالقضاء والقناعة بالرزق من أعظم ما يطمئن القلب، والمرأة الراضية تكون أغنى الناس قلبًا، وتربي أسرتها على الشكر وحسن الظن بالله.",
  "secs": [
   ("معنى الرضا", ["الرضا هو سكون القلب إلى ما اختاره الله، مع الأخذ بالأسباب والسعي في الخير، لا التكاسل ولا ترك العمل."], ("المائدة 119", "رضي الله عنهم ورضوا عنه.")),
   ("القناعة", ["القناعة الغنى الحقيقي، فمن قنع بما قسم الله استغنى قلبه، ومن طمع في مال الناس افتقر مع كثرة المال."], ("البخاري", "لو كان لابن آدم واديان من مال لابتغى ثالثًا.")),
   ("الرضا بالقسم", ["الله قسم الأرزاق والأحوال بحكمة، والرضا لا يعني عدم طلب الأفضل، بل عدم التسخط على قدر الله."]),
   ("الفرق بين الرضا والتكاسل", ["الرضا ثقة بالله مع العمل، والتكاسل ترك العمل بحجة القدر، والشرع يأمر بالسعي والتوكل."]),
   ("الرضا عند الفقد", ["عند فقد عزيز أو مال، الرضا يخفف المصاب ويثبت القلب، ويجعل المؤمن يقول: إنا لله وإنا إليه راجعون."]),
   ("ثمرات الرضا", ["يطمئن القلب، ويحفظ من الحسد، ويزيد الشكر، ويجعل البيوت هادئة مستقرة، والأسرة قنوعة."]),
  ],
  "qa": [
   ("ما معنى الرضا؟", "سكون القلب إلى ما اختاره الله مع الأخذ بالأسباب والسعي، لا التكاسل."),
   ("ما حقيقة القناعة؟", "الغنى القلبي بالقنع بما قسم الله، وعدم طمع في مال الناس."),
   ("ما الفرق بين الرضا والتكاسل؟", "الرضا ثقة بالله مع العمل، والتكاسل ترك العمل بحجة القدر."),
  ],
  "summary": "الرضا والقناعة يطمئنان القلب ويحفظان من الحسد والتسخط، وهما مع العمل لا مع التكاسل، ويثمران الشكر واستقرار الأسرة."
 },
 "es": {
  "title": "La satisfacción y el contentamiento",
  "intro": "Aceptar el decreto y contentarse con el sustento tranquiliza el corazón; la mujer satisfecha es la más rica de corazón y educa a su familia en gratitud.",
  "secs": [
   ("Significado", ["Es la quietud del corazón ante lo que Dios eligió, con medios y esfuerzo en el bien, no pereza ni abandono del trabajo."], ("Corán 5:119", "Dios está satisfecho de ellos y ellos de Él.")),
   ("Contentamiento", ["El contentamiento es la riqueza real: quien se contenta con lo que Dios dio enriquece su corazón, y la codicia lo empobrece."], ("Bujari", "Si el hijo de Adán tuviera dos valles de dinero, buscaría un tercero.")),
   ("Con el reparto", ["Dios reparte sustento y situaciones con sabiduría; la satisfacción no impide buscar lo mejor, sino que evita quejarse del decreto."]),
   ("Satisfacción y pereza", ["La satisfacción es confianza en Dios con trabajo; la pereza abandona el trabajo alegando el destino, y la ley ordena esforzarse."]),
   ("Ante la pérdida", ["Ante la pérdida de un ser o dinero, la satisfacción alivia y afirma el corazón, y el creyente dice: a Dios pertenecemos."]),
   ("Frutos", ["Tranquiliza el corazón, protege de la envidia, aumenta la gratitud y hace hogares estables y familias contentas."]),
  ],
  "qa": [
   ("¿Qué es la satisfacción?", "Quietud del corazón ante lo que Dios eligió, con medios y esfuerzo, no pereza."),
   ("¿Qué es el contentamiento?", "Riqueza del corazón al contentarse con lo que Dios dio, sin codiciar el dinero ajeno."),
   ("¿Diferencia entre satisfacción y pereza?", "La satisfacción confía en Dios con trabajo; la pereza abandona el trabajo alegando el destino."),
  ],
  "summary": "Satisfacción y contentamiento tranquilizan el corazón, protegen de la envidia y la queja, van con el trabajo y dan gratitud y estabilidad."
 },
 "pt": {
  "title": "A satisfação e o contentamento",
  "intro": "Aceitar o decreto e contentar-se com o sustento tranquiliza o coração; a mulher satisfeita é a mais rica de coração e educa a família na gratidão.",
  "secs": [
   ("Significado", ["É a quietude do coração diante do que Deus escolheu, com meios e esforço no bem, não preguiça nem abandono do trabalho."], ("Corão 5:119", "Deus está satisfeito com eles e eles com Ele.")),
   ("Contentamento", ["O contentamento é a riqueza real: quem se contenta com o que Deus deu enriquece o coração, e a cobiça o empobrece."], ("Bujari", "Se o filho de Adão tivesse dois vales de dinheiro, buscaria um terceiro.")),
   ("Com a repartição", ["Deus reparte sustento e situações com sabedoria; a satisfação não impede buscar o melhor, mas evita queixar-se do decreto."]),
   ("Satisfação e preguiça", ["A satisfação é confiança em Deus com trabalho; a preguiça abandona o trabalho alegando o destino, e a lei ordena esforçar-se."]),
   ("Diante da perda", ["Diante da perda de um ser ou dinheiro, a satisfação alivia e firma o coração, e o crente diz: a Deus pertencemos."]),
   ("Frutos", ["Tranquiliza o coração, protege da inveja, aumenta a gratidão e torna lares estáveis e famílias contentes."]),
  ],
  "qa": [
   ("O que é a satisfação?", "Quietude do coração diante do que Deus escolheu, com meios e esforço, não preguiça."),
   ("O que é o contentamento?", "Riqueza do coração ao contentar-se com o que Deus deu, sem cobiçar o dinheiro alheio."),
   ("Diferença entre satisfação e preguiça?", "A satisfação confia em Deus com trabalho; a preguiça abandona o trabalho alegando o destino."),
  ],
  "summary": "Satisfação e contentamento tranquilizam o coração, protegem da inveja e da queixa, andam com o trabalho e dão gratidão e estabilidade."
 }
},
{
 "n": 45,
 "ar": {
  "title": "التوبة والاستغفار",
  "intro": "التوبة باب مفتوح لكل من أخطأ، والاستغفار يمحو الذنوب ويرفع الدرجات، والمرأة المسلمة ترجع إلى ربها في كل حين ولا تيأس من رحمته.",
  "secs": [
   ("التوبة عبادة", ["التوبة رجوع إلى الله بترك الذنب والندم عليه والعزم على عدم العودة، وهي عبادة يحبها الله، لا مجرد كلمة باللسان."], ("البقرة 222", "إن الله يحب التوابين ويحب المتطهرين.")),
   ("الاستغفار", ["الاستغفار طلب المغفرة، وكان النبي ﷺ يستغفر في اليوم كثيرًا، وهو أمان للعبد من العذاب وسبب للرزق والفرج."], ("البخاري", "والله إني لأستغفر الله وأتوب إليه في اليوم أكثر من سبعين مرة.")),
   ("شروط التوبة", ["للتوبة شروط: الإقلاع عن الذنب، والندم عليه، والعزم على عدم العودة، ورد الحقوق إلى أصحابها إن تعلق الذنب بهم."]),
   ("حقوق الناس", ["إذا كان الذنب في مال أو عرض أو أذية، فلا تصح التوبة دون رد المال أو الاعتذار أو استحلال صاحبه، مع الدعاء له."]),
   ("عدم اليأس", ["رحمة الله واسعة، فلا ييأس العبد من مغفرته مهما عظم الذنب، لكن لا يجوز التسويف بالتوبة والاستمرار في المعصية."]),
   ("ثمرات التوبة", ["تمحو الذنب، وتطهر القلب، وتجلب البركة والرزق، وتقوي العبد على الطاعة، وتجعله حريصًا على الخير."]),
  ],
  "qa": [
   ("ما شروط التوبة؟", "الإقلاع عن الذنب، والندم، والعزم على عدم العودة، ورد الحقوق إلى أصحابها."),
   ("هل يقبل الله توبة من أذنب ذنبًا عظيمًا؟", "نعم، رحمته واسعة، والتوبة تجب ما قبلها إذا توفرت شروطها."),
   ("كيف تتوب من حقوق الناس؟", "برد المال أو الاعتذار أو استحلال صاحب الحق، مع الدعاء له."),
  ],
  "summary": "التوبة رجوع صادق إلى الله بشرط الإقلاع والندم والعزم ورد الحقوق، والاستغفار يمحو الذنوب، ولا يأس من رحمة الله."
 },
 "es": {
  "title": "El arrepentimiento y la petición de perdón",
  "intro": "El arrepentimiento es una puerta abierta para quien falla; pedir perdón borra pecados y eleva grados, y la mujer musulmana vuelve a su Señor sin desesperar.",
  "secs": [
   ("Adoración", ["Es volver a Dios dejando el pecado, lamentándolo y decidiendo no repetirlo; es adoración que Dios ama, no solo palabra."], ("Corán 2:222", "Dios ama a los que se arrepienten y a los que se purifican.")),
   ("Pedir perdón", ["Es solicitar el perdón; el Profeta lo hacía mucho cada día, y es seguridad del siervo y causa de sustento y alivio."], ("Bujari", "Por Dios, pido perdón y me arrepiento más de setenta veces al día.")),
   ("Condiciones", ["Dejar el pecado, lamentarlo, decidir no volver y devolver los derechos si el pecado afectó a otros."]),
   ("Derechos de la gente", ["Si el pecado fue en dinero, honor o daño, no vale el arrepentimiento sin devolver, disculparse o pedir perdón, y orar por él."]),
   ("No desesperar", ["La misericordia de Dios es amplia; no se desespera el siervo por grande que sea el pecado, pero no se debe postergar el arrepentimiento."]),
   ("Frutos", ["Borra el pecado, purifica el corazón, trae bendición y sustento, fortalece en la obediencia y hace amar el bien."]),
  ],
  "qa": [
   ("¿Cuáles son las condiciones del arrepentimiento?", "Dejar el pecado, lamentarlo, decidir no volver y devolver los derechos."),
   ("¿Acepta Dios el arrepentimiento de un pecado grave?", "Sí, su misericordia es amplia; el arrepentimiento borra lo anterior si cumple condiciones."),
   ("¿Cómo se repara un derecho de la gente?", "Devolviendo el dinero, disculpándose o pidiendo perdón, y orando por él."),
  ],
  "summary": "El arrepentimiento es volver sinceramente a Dios dejando, lamentando y decidiendo no volver, y reparando derechos; pedir perdón borra y no hay desesperanza."
 },
 "pt": {
  "title": "O arrependimento e o pedido de perdão",
  "intro": "O arrependimento é porta aberta para quem erra; pedir perdão apaga pecados e eleva graus, e a mulher muçulmana volta a seu Senhor sem desesperar.",
  "secs": [
   ("Adoração", ["É voltar a Deus deixando o pecado, lamentando-o e decidindo não repeti-lo; é adoração que Deus ama, não só palavra."], ("Corão 2:222", "Deus ama os que se arrependem e os que se purificam.")),
   ("Pedir perdão", ["É solicitar o perdão; o Profeta o fazia muito cada dia, e é segurança do servo e causa de sustento e alívio."], ("Bujari", "Por Deus, peço perdão e me arrependo mais de setenta vezes ao dia.")),
   ("Condições", ["Deixar o pecado, lamentá-lo, decidir não voltar e devolver os direitos se o pecado afetou outros."]),
   ("Direitos das pessoas", ["Se o pecado foi em dinheiro, honra ou dano, não vale o arrependimento sem devolver, desculpar-se ou pedir perdão, e orar por ele."]),
   ("Não desesperar", ["A misericórdia de Deus é ampla; não se desespera o servo por grande que seja o pecado, mas não se deve postergar o arrependimento."]),
   ("Frutos", ["Apaga o pecado, purifica o coração, traz bênção e sustento, fortalece na obediência e faz amar o bem."]),
  ],
  "qa": [
   ("Quais são as condições do arrependimento?", "Deixar o pecado, lamentá-lo, decidir não voltar e devolver os direitos."),
   ("Deus aceita o arrependimento de um pecado grave?", "Sim, sua misericórdia é ampla; o arrependimento apaga o anterior se cumpre condições."),
   ("Como se repara um direito das pessoas?", "Devolvendo o dinheiro, desculpando-se ou pedindo perdão, e orando por ele."),
  ],
  "summary": "O arrependimento é voltar sinceramente a Deus deixando, lamentando e decidindo não voltar, e reparando direitos; pedir perdão apaga e não há desesperança."
 }
},
{
 "n": 46,
 "ar": {
  "title": "آداب الزيارة والضيافة",
  "intro": "الزيارة والضيافة من صلات المجتمع، ولهما آداب تحفظ الحقوق والخصوصية: الاستئذان، وعدم الإطالة، وإكرام الضيف، وحفظ حدود البيوت.",
  "secs": [
   ("الاستئذان", ["لا يجوز دخول بيت غير بيتك دون استئذان، والاستئذان ثلاث مرات ثم يرجع الزائر، وفي ذلك حفظ للخصوصية."], ("النور 27", "لا تدخلوا بيوتًا غير بيوتكم حتى تستأنسوا وتسلموا على أهلها.")),
   ("عدم الإطالة", ["الزيارة الطويلة قد تثقل أهل البيت، فيستحب أن تكون بقدر الحاجة، وأن يستأذن الزائر في الانصراف بلطف."]),
   ("إكرام الضيف", ["إكرام الضيف من علامات الإيمان، ويكون بالبشاشة والطعام والراحة دون تكلف يضر بأهل البيت."], ("البخاري", "من كان يؤمن بالله واليوم الآخر فليكرم ضيفه.")),
   ("آداب الضيف", ["على الضيف أن يحفظ بيته وأسراره، ولا يتجسس، ويخفف عن أهل البيت، ولا يطالب بما لا يقدرون عليه."]),
   ("الزيارة بين النساء", ["تلتزم المرأة بالحجاب مع من يجب، وتختار أوقاتًا مناسبة، وتحفظ أسرار البيت، ولا تنقل الكلام بين البيوت."]),
   ("المناسبات", ["في الأعراس والعزاء يراعى الاعتدال وعدم الإسراف، ويُجتنب الاختلاط المحرم والنياحة، ويُحفظ حق أهل المناسبة."]),
  ],
  "qa": [
   ("كم مرة يُستأذن قبل الدخول؟", "ثلاث مرات، فإن لم يؤذن له يرجع الزائر."),
   ("ما حق الضيف؟", "إكرامه بالبشاشة والطعام والراحة دون تكلف يضر بأهل البيت."),
   ("ما آداب الزيارة بين النساء؟", "الحجاب، واختيار الوقت المناسب، وحفظ الأسرار، وعدم نقل الكلام."),
  ],
  "summary": "الزيارة والضيافة لهما آداب: استئذان وعدم إطالة وإكرام ضيف وحفظ خصوصية، مع الاعتدال في المناسبات."
 },
 "es": {
  "title": "Normas de la visita y la hospitalidad",
  "intro": "La visita y la hospitalidad unen a la sociedad y tienen normas que protegen derechos y privacidad: pedir permiso, no prolongar, honrar al huésped y respetar los hogares.",
  "secs": [
   ("Pedir permiso", ["No se entra en casa ajena sin permiso; se pide tres veces y si no se concede, el visitante vuelve, protegiendo la privacidad."], ("Corán 24:27", "No entréis en casas ajenas hasta pedir permiso y saludar a su gente.")),
   ("No prolongar", ["La visita larga puede cargar a la familia; se recomienda lo necesario y despedirse con cortesía."]),
   ("Honrar al huésped", ["Es signo de fe: recibir con alegría, comida y descanso sin exceso que dañe a la familia."], ("Bujari", "Quien cree en Dios y el Último Día, que honre a su huésped.")),
   ("Normas del huésped", ["Guardar la casa y sus secretos, no espiar, aliviar a la familia y no exigir lo que no pueden."]),
   ("Visitas entre mujeres", ["Guardar el hiyab con quien corresponde, elegir tiempo adecuado, guardar secretos y no llevar chismes entre casas."]),
   ("Ocasiones", ["En bodas y duelos, moderación sin derroche, evitando mezcla ilícita y lamentos, y respetando a los dueños."]),
  ],
  "qa": [
   ("¿Cuántas veces se pide permiso?", "Tres; si no se concede, el visitante vuelve."),
   ("¿Qué derecho tiene el huésped?", "Ser honrado con alegría, comida y descanso, sin carga que dañe a la familia."),
   ("¿Qué normas tienen las visitas entre mujeres?", "Hiyab, tiempo adecuado, guardar secretos y no llevar chismes."),
  ],
  "summary": "Visita y hospitalidad tienen normas: permiso, no prolongar, honrar al huésped y cuidar la privacidad, con moderación en las ocasiones."
 },
 "pt": {
  "title": "Normas da visita e da hospitalidade",
  "intro": "A visita e a hospitalidade unem a sociedade e têm normas que protegem direitos e privacidade: pedir permissão, não prolongar, honrar o hóspede e respeitar os lares.",
  "secs": [
   ("Pedir permissão", ["Não se entra em casa alheia sem permissão; pede-se três vezes e, se não for concedida, o visitante volta, protegendo a privacidade."], ("Corão 24:27", "Não entreis em casas alheias até pedir permissão e saudar sua gente.")),
   ("Não prolongar", ["A visita longa pode sobrecarregar a família; recomenda-se o necessário e despedir-se com cortesia."]),
   ("Honrar o hóspede", ["É sinal de fé: receber com alegria, comida e descanso sem excesso que prejudique a família."], ("Bujari", "Quem crê em Deus e no Último Dia, que honre seu hóspede.")),
   ("Normas do hóspede", ["Guardar a casa e seus segredos, não espiar, aliviar a família e não exigir o que não podem."]),
   ("Visitas entre mulheres", ["Guardar o hijab com quem corresponde, escolher tempo adequado, guardar segredos e não levar fofocas entre casas."]),
   ("Ocasiões", ["Em casamentos e lutos, moderação sem desperdício, evitando mistura ilícita e lamentações, e respeitando os donos."]),
  ],
  "qa": [
   ("Quantas vezes se pede permissão?", "Três; se não for concedida, o visitante volta."),
   ("Que direito tem o hóspede?", "Ser honrado com alegria, comida e descanso, sem carga que prejudique a família."),
   ("Que normas têm as visitas entre mulheres?", "Hijab, tempo adequado, guardar segredos e não levar fofocas."),
  ],
  "summary": "Visita e hospitalidade têm normas: permissão, não prolongar, honrar o hóspede e cuidar da privacidade, com moderação nas ocasiões."
 }
},
{
 "n": 47,
 "ar": {
  "title": "المرأة والمال: الادخار والإنفاق",
  "intro": "المال أمانة بيد الإنسان، والمرأة المسلمة تدبر مالها بالحكمة: تنفق في الحلال، وتدخر للمستقبل، وتتجنب الإسراف والتبذير والربا.",
  "secs": [
   ("المال أمانة", ["المال مال الله في الأصل، والإنسان مستخلف فيه، فينفقه فيما يرضي الله، ويؤدي حقوقه من زكاة وصدقة ونفقة."]),
   ("الادخار", ["الادخار للمستقبل من الحكمة، وليس من البخل، فالمؤمن يدخر لحاجة أسرته ويوازن بين الإنفاق والادخار."], ("الفرقان 67", "والذين إذا أنفقوا لم يسرفوا ولم يقتروا وكان بين ذلك قوامًا.")),
   ("الإنفاق", ["الإنفاق على الأسرة واجب، والصدقة مستحبة، وأفضل الصدقة ما كان عن ظهر غنى، وتبدأ بالأقربين."]),
   ("تجنب الربا", ["الربا محرم في الإسلام، ومنه القروض بفائدة، والواجب البحث عن البدائل الحلال والابتعاد عن الشبهات."], ("البقرة 275", "وأحل الله البيع وحرم الربا.")),
   ("ميزانية البيت", ["من الحكمة وضع ميزانية للبيت، وتحديد الأولويات، والابتعاد عن الديون غير الضرورية، والتراضي بين الزوجين."]),
   ("تعليم الأبناء", ["تعليم الأبناء قيمة المال والادخار والصدق في الكسب، وعدم الإسراف، يبني جيلًا مسؤولًا."]),
  ],
  "qa": [
   ("هل الادخار من البخل؟", "لا، الادخار للمستقبل من الحكمة، والبخل منع الحق، والاعتدال مطلوب."),
   ("ما حكم الربا؟", "محرم، ومنه القروض بفائدة، والواجب البدائل الحلال."),
   ("كيف تدير الأسرة ميزانيتها؟", "بوضع ميزانية وتحديد الأولويات والابتعاد عن الديون غير الضرورية بالتراضي."),
  ],
  "summary": "المال أمانة، والمرأة تدبره بالاعتدال: إنفاق في الحلال وادخار للمستقبل وتجنب الربا والإسراف، مع تعليم الأبناء."
 },
 "es": {
  "title": "La mujer y el dinero: ahorro y gasto",
  "intro": "El dinero es un depósito en manos del hombre; la mujer musulmana lo administra con sabiduría: gasta en lo lícito, ahorra y evita derroche y usura.",
  "secs": [
   ("Depósito", ["El dinero es de Dios y el hombre es su administrador; lo gasta en lo que agrada a Dios y cumple zakat, caridad y sustento."]),
   ("Ahorro", ["Ahorrar para el futuro es sabiduría, no tacañería; el creyente ahorra para su familia y equilibra gasto y ahorro."], ("Corán 25:67", "Cuando gastan no derrochan ni son tacaños, sino con equilibrio.")),
   ("Gasto", ["El sustento familiar es deber y la caridad recomendada; la mejor caridad es con holgura, empezando por los cercanos."]),
   ("Usura", ["La usura está prohibida, incluidos préstamos con interés; hay que buscar alternativas lícitas y evitar dudas."], ("Corán 2:275", "Dios permitió la venta y prohibió la usura.")),
   ("Presupuesto", ["Es sabio hacer presupuesto, fijar prioridades, evitar deudas innecesarias y acordar entre cónyuges."]),
   ("Enseñar a los hijos", ["Enseñar el valor del dinero, el ahorro, la ganancia honesta y evitar el derroche forma una generación responsable."]),
  ],
  "qa": [
   ("¿El ahorro es tacañería?", "No, ahorrar para el futuro es sabiduría; la tacañería niega el derecho, y el equilibrio es lo pedido."),
   ("¿Cuál es el juicio de la usura?", "Prohibida, incluidos préstamos con interés; hay que usar alternativas lícitas."),
   ("¿Cómo administra la familia su presupuesto?", "Con presupuesto, prioridades, sin deudas innecesarias y de mutuo acuerdo."),
  ],
  "summary": "El dinero es depósito y la mujer lo administra con equilibrio: gasto lícito, ahorro, evitar usura y derroche, y enseñar a los hijos."
 },
 "pt": {
  "title": "A mulher e o dinheiro: poupança e gasto",
  "intro": "O dinheiro é um depósito nas mãos do homem; a mulher muçulmana o administra com sabedoria: gasta no lícito, poupa e evita desperdício e usura.",
  "secs": [
   ("Depósito", ["O dinheiro é de Deus e o homem é seu administrador; gasta no que agrada a Deus e cumpre zakat, caridade e sustento."]),
   ("Poupança", ["Poupar para o futuro é sabedoria, não avareza; o crente poupa para a família e equilibra gasto e poupança."], ("Corão 25:67", "Quando gastam não desperdiçam nem são avarentos, mas com equilíbrio.")),
   ("Gasto", ["O sustento familiar é dever e a caridade recomendada; a melhor caridade é com folga, começando pelos próximos."]),
   ("Usura", ["A usura é proibida, incluindo empréstimos com juros; deve-se buscar alternativas lícitas e evitar dúvidas."], ("Corão 2:275", "Deus permitiu a venda e proibiu a usura.")),
   ("Orçamento", ["É sábio fazer orçamento, fixar prioridades, evitar dívidas desnecessárias e acordar entre os cônjuges."]),
   ("Ensinar aos filhos", ["Ensinar o valor do dinheiro, a poupança, o ganho honesto e evitar o desperdício forma uma geração responsável."]),
  ],
  "qa": [
   ("A poupança é avareza?", "Não, poupar para o futuro é sabedoria; a avareza nega o direito, e o equilíbrio é o pedido."),
   ("Qual o juízo da usura?", "Proibida, incluindo empréstimos com juros; deve-se usar alternativas lícitas."),
   ("Como a família administra o orçamento?", "Com orçamento, prioridades, sem dívidas desnecessárias e de mútuo acordo."),
  ],
  "summary": "O dinheiro é depósito e a mulher o administra com equilíbrio: gasto lícito, poupança, evitar usura e desperdício, e ensinar aos filhos."
 }
},
{
 "n": 48,
 "ar": {
  "title": "المرأة والصحة والعناية بالبدن",
  "intro": "البدن أمانة وهبة من الله، والعناية به من الإسلام لا من الترف، والمرأة المسلمة تحافظ على صحتها وقوتها لتؤدي عبادتها وواجباتها.",
  "secs": [
   ("البدن أمانة", ["جعل الله الجسد أمانة، وأمر بحفظه من الأذى والضرر، فالإهمال والتفريط في الصحة مخالف للشرع."]),
   ("الغذاء", ["الأكل المعتدل الصحي يقوي البدن، والإسراف في الطعام والشراب يضر بالصحة ويخالف الأمر الإلهي."], ("الأعراف 31", "كلوا واشربوا ولا تسرفوا إنه لا يحب المسرفين.")),
   ("النوم والراحة", ["النوم الكافي والراحة من حق البدن، والسهر المفرط يضعف الصحة والعبادة والعمل، والاعتدال مطلوب."]),
   ("الرياضة", ["الحركة والرياضة المناسبة تقوي الجسد وتنشط القلب، ويستحب أن تكون باعتدال وحشمة ومراعاة الحال."]),
   ("النظافة", ["الطهارة والنظافة من الإسلام، فيحافظ المسلم والمسلمة على نظافة البدن والثياب والبيت، والطيب من السنة."]),
   ("الوقاية", ["الفحص الدوري والعلاج عند المرض، وعدم إهمال الأعراض، واتباع إرشادات الأطباء، من حفظ النفس الواجب."]),
  ],
  "qa": [
   ("هل العناية بالبدن من الإسلام؟", "نعم، البدن أمانة، وحفظه من الأذى والضرر مطلوب شرعًا."),
   ("ما هدي الإسلام في الطعام؟", "الاعتدال، فالأكل الصحي يقوي، والإسراف يضر، قال تعالى: ولا تسرفوا."),
   ("لماذا الوقاية والفحص الدوري؟", "لأن حفظ النفس واجب، وإهمال المرض قد يضر بالبدن والدين والعمل."),
  ],
  "summary": "البدن أمانة، والعناية به من الإسلام، وتشمل الغذاء المعتدل والنوم والرياضة والنظافة والوقاية والعلاج."
 },
 "es": {
  "title": "La mujer, la salud y el cuidado del cuerpo",
  "intro": "El cuerpo es un depósito y un don de Dios; cuidarlo es parte del Islam, no lujo, y la mujer musulmana protege su salud para adorar y cumplir sus deberes.",
  "secs": [
   ("Depósito", ["Dios hizo el cuerpo un depósito y ordenó protegerlo del daño; descuidar la salud contradice la ley."]),
   ("Alimentación", ["Comer con moderación y salud fortalece; el exceso en comida y bebida daña y contradice el mandato divino."], ("Corán 7:31", "Comed y bebed, pero no os excedáis; Él no ama a los que se exceden.")),
   ("Sueño y descanso", ["Dormir lo suficiente es derecho del cuerpo; trasnochar en exceso debilita salud, adoración y trabajo, y el equilibrio es necesario."]),
   ("Ejercicio", ["El movimiento y ejercicio adecuado fortalecen y activan el corazón, con moderación, pudor y cuidado de la condición."]),
   ("Higiene", ["Pureza e higiene son del Islam; se cuida cuerpo, ropa y casa, y el perfume es de la Sunna."]),
   ("Prevención", ["Chequeos periódicos, tratamiento al enfermar, no ignorar síntomas y seguir al médico es parte de proteger la vida."]),
  ],
  "qa": [
   ("¿Cuidar el cuerpo es del Islam?", "Sí, el cuerpo es depósito, y protegerlo del daño es deber religioso."),
   ("¿Cuál es la guía en la comida?", "Moderación; comer sano fortalece y el exceso daña: no os excedáis."),
   ("¿Por qué la prevención y el chequeo?", "Porque proteger la vida es deber, y descuidar la enfermedad daña cuerpo, religión y trabajo."),
  ],
  "summary": "El cuerpo es depósito y cuidarlo es del Islam: alimentación moderada, sueño, ejercicio, higiene, prevención y tratamiento."
 },
 "pt": {
  "title": "A mulher, a saúde e o cuidado do corpo",
  "intro": "O corpo é um depósito e um dom de Deus; cuidar dele é parte do Islã, não luxo, e a mulher muçulmana protege sua saúde para adorar e cumprir deveres.",
  "secs": [
   ("Depósito", ["Deus fez o corpo um depósito e ordenou protegê-lo do dano; descuidar a saúde contradiz a lei."]),
   ("Alimentação", ["Comer com moderação e saúde fortalece; o excesso em comida e bebida prejudica e contradiz o mandamento divino."], ("Corão 7:31", "Comei e bebei, mas não vos excedais; Ele não ama os que se excedem.")),
   ("Sono e descanso", ["Dormir o suficiente é direito do corpo; virar noites em excesso enfraquece saúde, adoração e trabalho, e o equilíbrio é necessário."]),
   ("Exercício", ["O movimento e exercício adequado fortalecem e ativam o coração, com moderação, pudor e cuidado da condição."]),
   ("Higiene", ["Pureza e higiene são do Islã; cuida-se corpo, roupa e casa, e o perfume é da Sunna."]),
   ("Prevenção", ["Consultas periódicas, tratamento ao adoecer, não ignorar sintomas e seguir o médico é parte de proteger a vida."]),
  ],
  "qa": [
   ("Cuidar do corpo é do Islã?", "Sim, o corpo é depósito, e protegê-lo do dano é dever religioso."),
   ("Qual é a orientação na comida?", "Moderação; comer saudável fortalece e o excesso prejudica: não vos excedais."),
   ("Por que a prevenção e consultas?", "Porque proteger a vida é dever, e descuidar a doença prejudica corpo, religião e trabalho."),
  ],
  "summary": "O corpo é depósito e cuidá-lo é do Islã: alimentação moderada, sono, exercício, higiene, prevenção e tratamento."
 }
},
{
 "n": 49,
 "ar": {
  "title": "المرأة والوقت: تنظيمه واستثماره",
  "intro": "الوقت هو الحياة، وهو نعمة يغفل عنها كثير من الناس، والمرأة المنظمة تستثمر وقتها في العبادة والأسرة والعلم والعمل، وتحاسب نفسها كل يوم.",
  "secs": [
   ("الوقت نعمة", ["الوقت أنفس ما يملك الإنسان، وكل لحظة تمضي لا تعود، فالصحة والفراغ نعمتان يغبن فيهما كثير من الناس."], ("البخاري", "نعمتان مغبون فيهما كثير من الناس: الصحة والفراغ.")),
   ("تنظيم الوقت", ["تنظيم الوقت يكون بتحديد المهام وترتيبها بحسب الأولوية، وكتابة الجدول، والبدء بالأهم قبل المهم، وترك المشتتات."]),
   ("الأولويات", ["أولى الأولويات حق الله ثم حق النفس والأسرة، ثم العمل والواجبات الاجتماعية، فتوازن المرأة بينها بحكمة."]),
   ("الفراغ خطر", ["الفراغ يفتح باب الوسواس والكسل والانحراف، فتشغل المرأة وقتها بالنافع من عبادة وعلم وعمل وخدمة أسرتها."]),
   ("وقت الأسرة والعبادة", ["تخصص المرأة وقتًا للصلاة والذكر، ووقتًا للزوج والأولاد، ووقتًا للعلم والعمل، فلا يطغى جانب على جانب."]),
   ("محاسبة النفس", ["محاسبة النفس كل يوم ومراجعة ما أنجزته وما فرطت فيه، يعين على الإصلاح والاستمرار، ويجعل الوقت بركة."]),
  ],
  "qa": [
   ("ما نعمتان يغبن فيهما كثير من الناس؟", "الصحة والفراغ."),
   ("كيف تنظم المرأة وقتها؟", "بتحديد المهام وترتيب الأولويات وكتابة الجدول والبدء بالأهم وترك المشتتات."),
   ("كيف تستثمر وقتها؟", "بالتوازن بين العبادة والأسرة والعلم والعمل، ومحاسبة النفس يوميًا."),
  ],
  "summary": "الوقت هو الحياة، وتنظيمه يستلزم الأولويات والتوازن، والفراغ خطر، ومحاسبة النفس تعين على استثماره في الطاعة والنفع."
 },
 "es": {
  "title": "La mujer y el tiempo: organización y aprovechamiento",
  "intro": "El tiempo es la vida y una bendición que muchos descuidan; la mujer organizada lo aprovecha en adoración, familia, saber y trabajo, y se evalúa cada día.",
  "secs": [
   ("Bendición", ["El tiempo es lo más valioso; cada instante que pasa no vuelve, y salud y tiempo libre son dos bendiciones en las que muchos pierden."], ("Bujari", "Dos bendiciones en las que muchos pierden: la salud y el tiempo libre.")),
   ("Organización", ["Se organiza definiendo tareas, ordenándolas por prioridad, escribiendo un horario, empezando por lo importante y dejando distracciones."]),
   ("Prioridades", ["Primero el derecho de Dios, luego uno mismo y la familia, luego el trabajo y lo social; la mujer equilibra con sabiduría."]),
   ("Peligro del ocio", ["El ocio abre paso a la duda, la pereza y el desvío; la mujer lo ocupa en adoración, saber, trabajo y servicio a su familia."]),
   ("Familia y adoración", ["Dedica tiempo a oración y recuerdo, tiempo al esposo e hijos y tiempo al saber y al trabajo, sin que uno domine a otro."]),
   ("Evaluación", ["Revisar cada día lo logrado y lo descuidado ayuda a corregir y continuar, y hace el tiempo bendito."]),
  ],
  "qa": [
   ("¿Qué dos bendiciones se pierden mucho?", "La salud y el tiempo libre."),
   ("¿Cómo organiza su tiempo?", "Definiendo tareas, ordenando prioridades, escribiendo horario y empezando por lo importante."),
   ("¿Cómo lo aprovecha?", "Equilibrando adoración, familia, saber y trabajo, y evaluándose cada día."),
  ],
  "summary": "El tiempo es la vida; organizarlo exige prioridades y equilibrio, el ocio es peligro, y la evaluación diaria ayuda a aprovecharlo."
 },
 "pt": {
  "title": "A mulher e o tempo: organização e aproveitamento",
  "intro": "O tempo é a vida e uma bênção que muitos descuidam; a mulher organizada o aproveita na adoração, família, saber e trabalho, e se avalia cada dia.",
  "secs": [
   ("Bênção", ["O tempo é o mais valioso; cada instante que passa não volta, e saúde e tempo livre são duas bênçãos em que muitos perdem."], ("Bujari", "Duas bênçãos em que muitos perdem: a saúde e o tempo livre.")),
   ("Organização", ["Organiza-se definindo tarefas, ordenando por prioridade, escrevendo um horário, começando pelo importante e deixando distrações."]),
   ("Prioridades", ["Primeiro o direito de Deus, depois a si mesma e a família, depois o trabalho e o social; a mulher equilibra com sabedoria."]),
   ("Perigo do ócio", ["O ócio abre caminho à dúvida, preguiça e desvio; a mulher o ocupa em adoração, saber, trabalho e serviço à família."]),
   ("Família e adoração", ["Dedica tempo à oração e lembrança, tempo ao esposo e filhos e tempo ao saber e trabalho, sem que um domine o outro."]),
   ("Avaliação", ["Revisar cada dia o alcançado e o descuidado ajuda a corrigir e continuar, e torna o tempo abençoado."]),
  ],
  "qa": [
   ("Quais duas bênçãos muito perdidas?", "A saúde e o tempo livre."),
   ("Como organiza seu tempo?", "Definindo tarefas, ordenando prioridades, escrevendo horário e começando pelo importante."),
   ("Como o aproveita?", "Equilibrando adoração, família, saber e trabalho, e se avaliando cada dia."),
  ],
  "summary": "O tempo é a vida; organizá-lo exige prioridades e equilíbrio, o ócio é perigo, e a avaliação diária ajuda a aproveitá-lo."
 }
},
{
 "n": 50,
 "ar": {
  "title": "مراجعة المحطة الثالثة",
  "intro": "بعد خمسين درسًا نراجع ما تعلمناه في العبادة والعلم والأخلاق وإدارة الحياة: القرآن والدعاء والصبر والرضا والتوبة، والزيارة والمال والصحة والوقت.",
  "secs": [
   ("العبادة والعلم", ["القرآن تلاوة وحفظ وتدبر، والدعاء والذكر حياة القلب، وعلى المرأة أن تواظب على وردها وتعلم أبناءها."]),
   ("الأخلاق القلبية", ["الصبر والرضا والقناعة والتوبة تطهر القلب وتثبته، وتجعل المرأة قوية مطمئنة في الشدائد."]),
   ("العلاقات", ["آداب الزيارة والضيافة تحفظ المجتمع، وكما أمر الإسلام بحسن الجوار وصلة الرحم، فأمر بحفظ خصوصية البيوت."]),
   ("المال والصحة", ["المال أمانة تدبره المرأة بالاعتدال والادخار والإنفاق الحلال، والبدن أمانة تحفظه بالغذاء والنوم والوقاية."]),
   ("الوقت", ["الوقت هو الحياة، فتوزعه المرأة بين العبادة والأسرة والعلم والعمل، وتحاسب نفسها كل يوم."]),
   ("خطة عملية", ["تضع المرأة خطة يومية وأسبوعية تشمل وردًا قرآنيًا ودعاءً وصدقة ووقتًا للأسرة والتعلم، وتراجعها أسبوعيًا."]),
  ],
  "qa": [
   ("ما أهم ما يعين على ثبات القلب؟", "القرآن والدعاء والذكر والصبر والرضا والتوبة."),
   ("كيف تحفظ المرأة مالها وصحتها؟", "باعتدال الإنفاق والادخار، والغذاء الصحي والنوم والوقاية والعلاج."),
   ("ما أول خطوة لتنظيم الحياة؟", "وضع خطة يومية وأسبوعية بأولويات واضحة ومراجعتها باستمرار."),
  ],
  "summary": "المحطة الثالثة تجمع العبادة والعلم والأخلاق والعلاقات والمال والصحة والوقت، وتوجب خطة عملية متوازنة تراجعها المرأة باستمرار."
 },
 "es": {
  "title": "Repaso de la tercera etapa",
  "intro": "Tras cincuenta lecciones repasamos adoración, saber, ética y administración de la vida: Corán, súplica, paciencia, satisfacción, arrepentimiento, visitas, dinero, salud y tiempo.",
  "secs": [
   ("Adoración y saber", ["El Corán se recita, memoriza y medita; súplica y recuerdo son vida del corazón, y la mujer mantiene su porción y enseña a sus hijos."]),
   ("Ética del corazón", ["Paciencia, satisfacción, contentamiento y arrepentimiento purifican y afirman el corazón y la hacen fuerte y serena."]),
   ("Relaciones", ["Las normas de visita y hospitalidad protegen la sociedad, y el Islam ordena buena vecindad y lazos, y cuidar la privacidad."]),
   ("Dinero y salud", ["El dinero es depósito que se administra con equilibrio, ahorro y gasto lícito; el cuerpo es depósito que se cuida con comida, sueño y prevención."]),
   ("Tiempo", ["El tiempo es la vida; se reparte entre adoración, familia, saber y trabajo, con evaluación diaria."]),
   ("Plan práctico", ["La mujer traza un plan diario y semanal con porción coránica, súplica, caridad, familia y aprendizaje, y lo revisa cada semana."]),
  ],
  "qa": [
   ("¿Qué afirma el corazón?", "Corán, súplica, recuerdo, paciencia, satisfacción y arrepentimiento."),
   ("¿Cómo cuida dinero y salud?", "Con gasto equilibrado y ahorro, comida sana, sueño, prevención y tratamiento."),
   ("¿Cuál es el primer paso para organizar la vida?", "Un plan diario y semanal con prioridades claras y revisión constante."),
  ],
  "summary": "La tercera etapa reúne adoración, saber, ética, relaciones, dinero, salud y tiempo, y exige un plan práctico equilibrado y revisado."
 },
 "pt": {
  "title": "Revisão da terceira etapa",
  "intro": "Após cinquenta lições revisamos adoração, saber, ética e administração da vida: Corão, súplica, paciência, satisfação, arrependimento, visitas, dinheiro, saúde e tempo.",
  "secs": [
   ("Adoração e saber", ["O Corão se recita, memoriza e medita; súplica e lembrança são vida do coração, e a mulher mantém sua porção e ensina aos filhos."]),
   ("Ética do coração", ["Paciência, satisfação, contentamento e arrependimento purificam e firmam o coração e o tornam forte e sereno."]),
   ("Relações", ["As normas de visita e hospitalidade protegem a sociedade, e o Islã ordena boa vizinhança e laços, e cuidar da privacidade."]),
   ("Dinheiro e saúde", ["O dinheiro é depósito administrado com equilíbrio, poupança e gasto lícito; o corpo é depósito cuidado com comida, sono e prevenção."]),
   ("Tempo", ["O tempo é a vida; reparte-se entre adoração, família, saber e trabalho, com avaliação diária."]),
   ("Plano prático", ["A mulher traça um plano diário e semanal com porção corânica, súplica, caridade, família e aprendizagem, e o revisa toda semana."]),
  ],
  "qa": [
   ("O que firma o coração?", "Corão, súplica, lembrança, paciência, satisfação e arrependimento."),
   ("Como cuida do dinheiro e da saúde?", "Com gasto equilibrado e poupança, comida saudável, sono, prevenção e tratamento."),
   ("Qual é o primeiro passo para organizar a vida?", "Um plano diário e semanal com prioridades claras e revisão constante."),
  ],
  "summary": "A terceira etapa reúne adoração, saber, ética, relações, dinheiro, saúde e tempo, e exige um plano prático equilibrado e revisado."
 }
},
]
