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
 "n": 61,
 "ar": {
  "title": "آداب الكلام واللسان للمرأة",
  "intro": "الكلمة أمانة ومسؤولية، والمرأة المسلمة تحفظ لسانها من الفحش والغيبة والكذب، وتتكلم بالمعروف، فالكلمة الطيبة صدقة، والكلمة السيئة جرح.",
  "secs": [
   ("الكلمة أمانة", ["كل كلمة يقولها الإنسان مسجلة عليه، فإما أن تكون له أو عليه، والمرأة تحاسب على لسانها كما يحاسب الرجل."], ("ق 18", "ما يلفظ من قول إلا لديه رقيب عتيد.")),
   ("الصدق", ["الصدق أساس الكلام، والكذب يفسد العلاقات ويورث النفاق، والمسلمة تصدق ولو كان الصدق مرًّا، وتجتنب المبالغة."]),
   ("خفض الصوت", ["من آداب الكلام خفض الصوت وعدم رفعه بغير حاجة، قال الله: واغضض من صوتك، فالصوت العالي قد يجر إلى الخصام."], ("لقمان 19", "واغضض من صوتك إن أنكر الأصوات لصوت الحمير.")),
   ("الكلام الطيب", ["الكلمة الطيبة صدقة، تفتح القلوب وتصلح ذات البين، والمسلمة تختار كلماتها وتترك الفحش والسب والاستهزاء."]),
   ("الحديث مع غير المحارم", ["تلتزم المرأة بالجدية وعدم الخضوع في القول، وتتكلم بقدر الحاجة، وتجتنب المزاح المريب والخلوة."]),
   ("حفظ اللسان", ["حفظ اللسان عبادة، ويكون بترك الغيبة والنميمة والكذب والجدال، وبالاستغفار عند الزلل، ومحاسبة النفس."]),
  ],
  "qa": [
   ("لماذا الكلمة أمانة؟", "لأن كل قول مسجل، وإما أن يكون للإنسان أو عليه، فيحاسب عليه."),
   ("ما آداب الكلام مع غير المحارم؟", "الجدية وعدم الخضوع في القول، والكلام بقدر الحاجة، واجتناب المزاح المريب."),
   ("كيف تحفظ المرأة لسانها؟", "بترك الغيبة والنميمة والكذب والجدال، والاستغفار عند الزلل، ومحاسبة النفس."),
  ],
  "summary": "الكلمة أمانة، والمرأة تحفظ لسانها بالصدق وخفض الصوت والكلام الطيب، وتجتنب الفحش والغيبة والجدال."
 },
 "es": {
  "title": "Normas de la palabra y la lengua para la mujer",
  "intro": "La palabra es depósito y responsabilidad; la mujer musulmana guarda su lengua de obscenidad, maledicencia y mentira, habla bien, y la palabra buena es caridad.",
  "secs": [
   ("La palabra es depósito", ["Cada palabra queda registrada, a favor o en contra; la mujer es responsable de su lengua como el hombre."], ("Corán 50:18", "No pronuncia palabra sin que tenga un vigilante atento.")),
   ("Sinceridad", ["La sinceridad es base del habla; la mentira corrompe relaciones y cría hipocresía, y la musulmana dice la verdad aunque sea amarga."]),
   ("Bajar la voz", ["Es norma no alzar la voz sin necesidad; Dios dice: baja tu voz; la voz alta puede llevar a disputa."], ("Corán 31:19", "Baja tu voz; la más fea de las voces es la del asno.")),
   ("Palabra buena", ["La palabra buena es caridad, abre corazones y reconcilia; la musulmana elige sus palabras y deja obscenidad e insulto."]),
   ("Con no parientes", ["Guarda seriedad, no dulzura en la voz, habla lo necesario y evita bromas sospechosas y soledad."]),
   ("Guardar la lengua", ["Es adoración: dejar maledicencia, calumnia, mentira y disputa, pedir perdón al fallar y evaluarse."]),
  ],
  "qa": [
   ("¿Por qué la palabra es depósito?", "Porque cada dicho queda registrado, a favor o en contra, y se responde por él."),
   ("¿Cómo hablar con no parientes?", "Con seriedad, sin dulzura, lo necesario y evitando bromas sospechosas."),
   ("¿Cómo guarda su lengua?", "Dejando maledicencia, calumnia, mentira y disputa, pidiendo perdón y evaluándose."),
  ],
  "summary": "La palabra es depósito; la mujer guarda su lengua con sinceridad, voz baja y palabra buena, y evita obscenidad y maledicencia."
 },
 "pt": {
  "title": "Normas da palavra e da língua para a mulher",
  "intro": "A palavra é depósito e responsabilidade; a mulher muçulmana guarda a língua da obscenidade, maledicência e mentira, fala bem, e a palavra boa é caridade.",
  "secs": [
   ("A palavra é depósito", ["Cada palavra fica registrada, a favor ou contra; a mulher é responsável por sua língua como o homem."], ("Corão 50:18", "Não pronuncia palavra sem que tenha um vigilante atento.")),
   ("Sinceridade", ["A sinceridade é base da fala; a mentira corrompe relações e cria hipocrisia, e a muçulmana diz a verdade ainda que amarga."]),
   ("Baixar a voz", ["É norma não levantar a voz sem necessidade; Deus diz: baixa tua voz; a voz alta pode levar a disputa."], ("Corão 31:19", "Baixa tua voz; a mais feia das vozes é a do asno.")),
   ("Palavra boa", ["A palavra boa é caridade, abre corações e reconcilia; a muçulmana escolhe suas palavras e deixa obscenidade e insulto."]),
   ("Com não parentes", ["Guarda seriedade, sem doçura na voz, fala o necessário e evita brincadeiras suspeitas e solidão."]),
   ("Guardar a língua", ["É adoração: deixar maledicência, calúnia, mentira e disputa, pedir perdão ao falhar e se avaliar."]),
  ],
  "qa": [
   ("Por que a palavra é depósito?", "Porque cada dito fica registrado, a favor ou contra, e se responde por ele."),
   ("Como falar com não parentes?", "Com seriedade, sem doçura, o necessário e evitando brincadeiras suspeitas."),
   ("Como guarda a língua?", "Deixando maledicência, calúnia, mentira e disputa, pedindo perdão e se avaliando."),
  ],
  "summary": "A palavra é depósito; a mulher guarda a língua com sinceridade, voz baixa e palavra boa, e evita obscenidade e maledicência."
 }
},
{
 "n": 62,
 "ar": {
  "title": "الغيبة والنميمة وآثارهما",
  "intro": "الغيبة والنميمة من كبائر الذنوب، تهدر الحسنات وتفسد المجتمع، والمرأة المسلمة تحفظ لسانها عنهما وتتوب منهما وتردّ الحقوق.",
  "secs": [
   ("تعريف الغيبة", ["الغيبة ذكر الإنسان بما يكره في غيبته، ولو كان صحيحًا، فإن كان كذبًا فهي بهتان، وقد نهى الله عنها."], ("الحجرات 12", "ولا يغتب بعضكم بعضًا.")),
   ("تعريف النميمة", ["النميمة نقل الكلام بين الناس للإفساد بينهم، وهي من أعظم أسباب القطيعة والعداوة، وقد نهى النبي ﷺ عنها."]),
   ("آثارهما", ["الغيبة والنميمة تحرق الحسنات، وتفسد القلوب، وتقطع الأرحام، وتزرع الشقاق، وقد تكون سببًا لعذاب القبر."]),
   ("التوبة منهما", ["التوبة من الغيبة تشمل الندم والإقلاع والعزم، ورد الحقوق بالاعتذار لمن اغتبته إن علم، وإلا بالدعاء له والاستغفار."]),
   ("حفظ اللسان", ["تحفظ المرأة لسانها في المجالس، وترفض الغيبة إذا سمعتها، وتغير الموضوع أو تدافع عن المغتاب، فذلك من الإيمان."]),
   ("البديل الطيب", ["بدل الغيبة تذكر المرأة محاسن الناس، وتصلح بينهم، وتدعو لمن أساء إليها، فتكون سببًا للخير لا للشر."]),
  ],
  "qa": [
   ("ما تعريف الغيبة؟", "ذكر الإنسان بما يكره في غيبته، ولو كان صحيحًا، فإن كان كذبًا فهي بهتان."),
   ("ما تعريف النميمة؟", "نقل الكلام بين الناس للإفساد بينهم."),
   ("كيف تتوب من الغيبة؟", "بالندم والإقلاع والعزم، ورد الحق بالاعتذار أو الدعاء والاستغفار."),
  ],
  "summary": "الغيبة والنميمة تحرق الحسنات وتفسد المجتمع، والتوبة منهما بالندم والإقلاع ورد الحقوق، وحفظ اللسان في المجالس."
 },
 "es": {
  "title": "La maledicencia y el chisme y sus efectos",
  "intro": "La maledicencia y el chisme son pecados graves que destruyen buenas obras y corrompen la sociedad; la mujer musulmana guarda su lengua, se arrepiente y repara.",
  "secs": [
   ("Definición", ["Maledicencia es mencionar a alguien en su ausencia con lo que le desagrada, aunque sea cierto; si es mentira, es calumnia, y Dios lo prohibió."], ("Corán 49:12", "No murmuréis unos de otros.")),
   ("Chisme", ["Es transmitir palabras entre la gente para corromper, de las mayores causas de ruptura y enemistad, y el Profeta lo prohibió."]),
   ("Efectos", ["Queman buenas obras, corrompen corazones, cortan lazos, siembran división y pueden causar castigo en la tumba."]),
   ("Arrepentimiento", ["Incluye lamentar, dejar y decidir no volver, y reparar disculpándose si la persona lo sabe, o suplicando por ella."]),
   ("Guardar la lengua", ["La mujer guarda su lengua en las reuniones, rechaza la maledicencia, cambia el tema o defiende al ausente."]),
   ("Alternativa", ["En lugar de maledicencia, recuerda virtudes, reconcilia, suplica por quien le hizo daño y es causa de bien."]),
  ],
  "qa": [
   ("¿Qué es la maledicencia?", "Mencionar a alguien ausente con lo que le desagrada, aunque sea cierto; si es mentira, es calumnia."),
   ("¿Qué es el chisme?", "Transmitir palabras entre la gente para corromper."),
   ("¿Cómo se arrepiente?", "Lamentando, dejando, decidiendo no volver y reparando con disculpa o súplica."),
  ],
  "summary": "Maledicencia y chisme queman obras y corrompen la sociedad; el arrepentimiento exige dejar y reparar, y hay que guardar la lengua."
 },
 "pt": {
  "title": "A maledicência e a fofoca e seus efeitos",
  "intro": "A maledicência e a fofoca são pecados graves que destroem boas obras e corrompem a sociedade; a mulher muçulmana guarda a língua, arrepende-se e repara.",
  "secs": [
   ("Definição", ["Maledicência é mencionar alguém ausente com o que lhe desagrada, ainda que seja verdade; se é mentira, é calúnia, e Deus o proibiu."], ("Corão 49:12", "Não murmureis uns dos outros.")),
   ("Fofoca", ["É transmitir palavras entre as pessoas para corromper, das maiores causas de ruptura e inimizade, e o Profeta a proibiu."]),
   ("Efeitos", ["Queimam boas obras, corrompem corações, cortam laços, semeiam divisão e podem causar castigo no túmulo."]),
   ("Arrependimento", ["Inclui lamentar, deixar e decidir não voltar, e reparar desculpando-se se a pessoa sabe, ou suplicando por ela."]),
   ("Guardar a língua", ["A mulher guarda a língua nas reuniões, rejeita a maledicência, muda o assunto ou defende o ausente."]),
   ("Alternativa", ["Em vez de maledicência, lembra virtudes, reconcilia, suplica por quem lhe fez mal e é causa de bem."]),
  ],
  "qa": [
   ("O que é a maledicência?", "Mencionar alguém ausente com o que lhe desagrada, ainda que seja verdade; se é mentira, é calúnia."),
   ("O que é a fofoca?", "Transmitir palavras entre as pessoas para corromper."),
   ("Como se arrepende?", "Lamentando, deixando, decidindo não voltar e reparando com desculpa ou súplica."),
  ],
  "summary": "Maledicência e fofoca queimam obras e corrompem a sociedade; o arrependimento exige deixar e reparar, e há que guardar a língua."
 }
},
{
 "n": 63,
 "ar": {
  "title": "حسن الظن وترك التهمة",
  "intro": "حسن الظن بالمسلمين عبادة، وسوء الظن والتهمة بلا بينة ظلم، والمرأة المسلمة تتثبت من الأخبار، وتلتمس العذر، وتحسن الظن بالله.",
  "secs": [
   ("النهي عن سوء الظن", ["نهى الله عن كثير من الظن لأنه إثم، وسوء الظن يفسد القلوب ويقطع العلاقات، والواجب التثبت قبل الحكم."], ("الحجرات 12", "اجتنبوا كثيرًا من الظن إن بعض الظن إثم.")),
   ("التثبت من الأخبار", ["لا تصدق المرأة كل ما تسمع، بل تتثبت وتسأل وتتحقق، فكثير من الشائعات يفسد بين الناس."], ("الحجرات 6", "إن جاءكم فاسق بنبأ فتبينوا.")),
   ("التماس العذر", ["من كمال الإيمان التماس العذر للمسلم، وحمل فعله على المحمل الحسن إن أمكن، وعدم الحكم بالنية."]),
   ("ترك التجسس", ["التجسس على الناس وتتبع عوراتهم محرم، والمسلمة تحفظ خصوصية بيوت الناس ولا تتنصت."]),
   ("حسن الظن بالله", ["حسن الظن بالله من العبادة، فالمؤمن يرجو رحمة الله ويثق بوعده، ولا يقنط من رحمته عند البلاء."]),
   ("الأثر", ["حسن الظن يطمئن القلب، ويحفظ المجتمع، ويقلل الخصومات، ويجعل المرأة رحيمة بالناس."]),
  ],
  "qa": [
   ("ما حكم سوء الظن؟", "محرم إذا أدى إلى تهمة، وقد نهى الله عن كثير من الظن لأنه إثم."),
   ("كيف تتعامل مع الأخبار؟", "بالتثبت والسؤال والتحقق، لا بتصديق كل ما تسمع."),
   ("ما حسن الظن بالله؟", "الرجاء والثقة بوعده وعدم القنوط من رحمته عند البلاء."),
  ],
  "summary": "حسن الظن عبادة، وسوء الظن والتهمة ظلم، والمسلمة تتثبت من الأخبار وتلتمس العذر وتحسن الظن بالله."
 },
 "es": {
  "title": "Pensar bien y evitar la acusación",
  "intro": "Pensar bien de los musulmanes es adoración; la sospecha y acusación sin prueba es injusticia; la mujer verifica noticias, busca excusas y piensa bien de Dios.",
  "secs": [
   ("Prohibición", ["Dios prohibió mucha sospecha porque es pecado; corrompe corazones y rompe relaciones, y hay que verificar antes de juzgar."], ("Corán 49:12", "Evitad mucha sospecha; alguna sospecha es pecado.")),
   ("Verificar", ["No cree todo lo que oye; verifica, pregunta y comprueba, pues muchos rumores corrompen entre la gente."], ("Corán 49:6", "Si un malvado os trae una noticia, verificad.")),
   ("Buscar excusa", ["Es plenitud de fe disculpar al musulmán e interpretar su acto de la mejor forma, sin juzgar intenciones."]),
   ("No espiar", ["Espiar y seguir defectos está prohibido; la musulmana respeta la privacidad de los hogares y no escucha a escondidas."]),
   ("Pensar bien de Dios", ["Es adoración: el creyente espera la misericordia de Dios, confía en su promesa y no desespera en la prueba."]),
   ("Efecto", ["Tranquiliza el corazón, protege la sociedad, reduce disputas y hace a la mujer misericordiosa."]),
  ],
  "qa": [
   ("¿Cuál es el juicio de la sospecha?", "Prohibida si lleva a acusación; Dios prohibió mucha sospecha porque es pecado."),
   ("¿Cómo trata las noticias?", "Verificando, preguntando y comprobando, no creyendo todo."),
   ("¿Qué es pensar bien de Dios?", "Esperar y confiar en su promesa sin desesperar en la prueba."),
  ],
  "summary": "Pensar bien es adoración; sospecha y acusación son injusticia; la musulmana verifica noticias, disculpa y piensa bien de Dios."
 },
 "pt": {
  "title": "Pensar bem e evitar a acusação",
  "intro": "Pensar bem dos muçulmanos é adoração; a suspeita e acusação sem prova é injustiça; a mulher verifica notícias, busca desculpas e pensa bem de Deus.",
  "secs": [
   ("Proibição", ["Deus proibiu muita suspeita porque é pecado; corrompe corações e rompe relações, e há que verificar antes de julgar."], ("Corão 49:12", "Evitai muita suspeita; alguma suspeita é pecado.")),
   ("Verificar", ["Não crê tudo o que ouve; verifica, pergunta e comprova, pois muitos rumores corrompem entre as pessoas."], ("Corão 49:6", "Se um malvado vos traz uma notícia, verificai.")),
   ("Buscar desculpa", ["É plenitude de fé desculpar o muçulmano e interpretar seu ato da melhor forma, sem julgar intenções."]),
   ("Não espiar", ["Espiar e seguir defeitos é proibido; a muçulmana respeita a privacidade dos lares e não escuta escondido."]),
   ("Pensar bem de Deus", ["É adoração: o crente espera a misericórdia de Deus, confia em sua promessa e não desespera na prova."]),
   ("Efeito", ["Tranquiliza o coração, protege a sociedade, reduz disputas e torna a mulher misericordiosa."]),
  ],
  "qa": [
   ("Qual o juízo da suspeita?", "Proibida se leva a acusação; Deus proibiu muita suspeita porque é pecado."),
   ("Como trata as notícias?", "Verificando, perguntando e comprovando, não crendo tudo."),
   ("O que é pensar bem de Deus?", "Esperar e confiar em sua promessa sem desesperar na prova."),
  ],
  "summary": "Pensar bem é adoração; suspeita e acusação são injustiça; a muçulmana verifica notícias, desculpa e pensa bem de Deus."
 }
},
{
 "n": 64,
 "ar": {
  "title": "العفو والتسامح",
  "intro": "العفو من أعظم أخلاق المؤمنين، وهو أن تعفو المرأة عمن أساء إليها مع قدرتها على المؤاخذة، طلبًا لثواب الله وإصلاح ذات البين.",
  "secs": [
   ("العفو عبادة", ["العفو والتسامح من صفات المؤمنين، وقد أمر الله به وحث عليه، وبشر العافين عن الناس بمحبته."], ("آل عمران 134", "والعافين عن الناس والله يحب المحسنين.")),
   ("العفو عند القدرة", ["أفضل العفو ما كان عند القدرة، فتعفو المرأة عن القادر عليها، وتترك الانتقام والشماتة، فذلك أعلى درجات الكرم."]),
   ("التسامح بين الأهل", ["الخلافات بين الأهل والأقارب قد تطول، والتسامح يطفئ النار ويحفظ الرحم، وقد يعود الخصم صديقًا."]),
   ("العفو عن الإساءة", ["تعفو المرأة عن من أساء إليها في القول أو الفعل، وتدعو له، وتترك التشهير، ولا يعني العفو إقرار الظلم."]),
   ("الفرق بين العفو والتساهل", ["العفو ترك الانتقام بعد ثبوت الحق، والتساهل إهمال الحقوق والرضا بالظلم، وكلاهما ليس سواء."]),
   ("الأثر", ["العفو يطهر القلب من الحقد، ويجلب المحبة، ويصلح المجتمع، ويجعل المرأة قوية كريمة لا يهزها الانتقام."]),
  ],
  "qa": [
   ("ما أفضل أنواع العفو؟", "العفو عند القدرة على المؤاخذة، مع ترك الانتقام والشماتة."),
   ("هل العفو يعني الرضا بالظلم؟", "لا، العفو ترك الانتقام بعد ثبوت الحق، أما التساهل في الحقوق والرضا بالظلم فمذموم."),
   ("ما أثر العفو؟", "يطهر القلب، ويجلب المحبة، ويصلح المجتمع، ويحفظ الأرحام."),
  ],
  "summary": "العفو عبادة عند القدرة، ويحفظ الأرحام ويطهر القلب، وليس تساهلًا في الحقوق ولا رضا بالظلم، ويثمر المحبة والإصلاح."
 },
 "es": {
  "title": "El perdón y la tolerancia",
  "intro": "El perdón es de las mayores virtudes del creyente: perdonar a quien daña teniendo poder para reprochar, buscando la recompensa de Dios y la reconciliación.",
  "secs": [
   ("Adoración", ["Perdón y tolerancia son cualidades del creyente; Dios los ordenó y prometió su amor a quienes perdonan a la gente."], ("Corán 3:134", "Y los que perdonan a la gente; Dios ama a los que hacen el bien.")),
   ("Con poder", ["El mejor perdón es cuando se tiene poder: perdona y deja venganza y burla, y eso es el grado más alto de nobleza."]),
   ("En la familia", ["Las diferencias entre familiares pueden durar; el perdón apaga el fuego, protege los lazos y puede volver al rival amigo."]),
   ("Ante la ofensa", ["Perdona al que la ofende de palabra o hecho, suplica por él y deja la difamación, sin que ello apruebe la injusticia."]),
   ("Perdón y dejadez", ["El perdón deja la venganza tras probarse el derecho; la dejadez descuida derechos y acepta injusticia; no son iguales."]),
   ("Efecto", ["Purifica el corazón del rencor, atrae amor, reforma la sociedad y hace a la mujer fuerte y noble."]),
  ],
  "qa": [
   ("¿Cuál es el mejor perdón?", "El que se da teniendo poder para reprochar, dejando venganza y burla."),
   ("¿Perdonar significa aceptar la injusticia?", "No, el perdón deja la venganza tras probarse el derecho; la dejadez de derechos es reprochable."),
   ("¿Qué efecto tiene?", "Purifica el corazón, atrae amor, reforma la sociedad y protege los lazos."),
  ],
  "summary": "El perdón es adoración cuando se tiene poder, protege lazos y purifica el corazón; no es dejadez de derechos ni aceptación de injusticia."
 },
 "pt": {
  "title": "O perdão e a tolerância",
  "intro": "O perdão é das maiores virtudes do crente: perdoar quem prejudica tendo poder para reprochar, buscando a recompensa de Deus e a reconciliação.",
  "secs": [
   ("Adoração", ["Perdão e tolerância são qualidades do crente; Deus os ordenou e prometeu seu amor a quem perdoa as pessoas."], ("Corão 3:134", "E os que perdoam as pessoas; Deus ama os que fazem o bem.")),
   ("Com poder", ["O melhor perdão é quando se tem poder: perdoa e deixa vingança e zombaria, e isso é o grau mais alto de nobreza."]),
   ("Na família", ["As diferenças entre familiares podem durar; o perdão apaga o fogo, protege os laços e pode tornar o rival amigo."]),
   ("Diante da ofensa", ["Perdoa quem a ofende de palavra ou fato, suplica por ele e deixa a difamação, sem que isso aprove a injustiça."]),
   ("Perdão e negligência", ["O perdão deixa a vingança após provar o direito; a negligência descuida direitos e aceita injustiça; não são iguais."]),
   ("Efeito", ["Purifica o coração do rancor, atrai amor, reforma a sociedade e torna a mulher forte e nobre."]),
  ],
  "qa": [
   ("Qual é o melhor perdão?", "O que se dá tendo poder para reprochar, deixando vingança e zombaria."),
   ("Perdoar significa aceitar a injustiça?", "Não, o perdão deixa a vingança após provar o direito; a negligência de direitos é reprovável."),
   ("Que efeito tem?", "Purifica o coração, atrai amor, reforma a sociedade e protege os laços."),
  ],
  "summary": "O perdão é adoração quando se tem poder, protege laços e purifica o coração; não é negligência de direitos nem aceitação de injustiça."
 }
},
{
 "n": 65,
 "ar": {
  "title": "الشكر وحسن الظن بالله",
  "intro": "الشكر اعتراف بالنعمة وحمد للمنعم، وهو عبادة تزيد النعم وتطمئن القلب، والمرأة الشاكرة ترى الخير في كل حال، وتحسن الظن بربها.",
  "secs": [
   ("الشكر عبادة", ["الشكر يكون بالقلب اعترافًا، وباللسان حمدًا، وبالعمل طاعة، وهو من أعظم العبادات التي أمر الله بها."], ("إبراهيم 7", "لئن شكرتم لأزيدنكم.")),
   ("شكر النعم", ["الصحة والمال والأهل والأمن نعم عظيمة، والشكر يحفظها ويزيدها، والكفران يجلب زوالها."]),
   ("الشكر عند البلاء", ["الشكر لا يقتصر على الرخاء، فالمؤمن يشكر الله على ما بقي، ويصبر على ما فقد، ويرى في البلاء حكمة."]),
   ("شكر الناس", ["من لم يشكر الناس لم يشكر الله، فتشكر المرأة زوجها وأهلها ومن أحسن إليها، وتدعو لهم."], ("البخاري", "من لا يشكر الناس لا يشكر الله.")),
   ("حسن الظن بالله", ["المؤمن يظن بالله خيرًا، ويثق بحكمته ورحمته، ولا يقنط عند الشدة، فإن الله عند ظن عبده به."]),
   ("الأثر", ["الشكر يجلب البركة، ويطمئن النفس، ويقوي العلاقات، ويجعل المرأة راضية سعيدة بما قسم الله."]),
  ],
  "qa": [
   ("كيف يكون الشكر؟", "بالقلب اعترافًا، وباللسان حمدًا، وبالعمل طاعة."),
   ("هل الشكر عند البلاء؟", "نعم، المؤمن يشكر على ما بقي ويصبر على ما فقد ويرى الحكمة."),
   ("ما حسن الظن بالله؟", "الثقة بحكمته ورحمته، وعدم القنوط عند الشدة."),
  ],
  "summary": "الشكر عبادة بالقلب واللسان والعمل، ويزيد النعم ويحفظها، ويشمل شكر الناس، ويقترن بحسن الظن بالله."
 },
 "es": {
  "title": "La gratitud y pensar bien de Dios",
  "intro": "La gratitud reconoce el favor y alaba al Dador; es adoración que aumenta bendiciones y tranquiliza; la mujer agradecida ve bien en todo y confía en su Señor.",
  "secs": [
   ("Adoración", ["Se agradece con el corazón reconociendo, con la lengua alabando y con la obra obedeciendo; es de las mayores adoraciones."], ("Corán 14:7", "Si sois agradecidos, os daré más.")),
   ("Por los favores", ["Salud, dinero, familia y seguridad son grandes favores; la gratitud los guarda y aumenta, la ingratitud los pierde."]),
   ("En la prueba", ["No se limita a la holgura: el creyente agradece lo que queda, tiene paciencia por lo perdido y ve sabiduría."]),
   ("Agradecer a la gente", ["Quien no agradece a la gente no agradece a Dios; la mujer agradece a su esposo, familia y benefactores y suplica por ellos."], ("Bujari", "Quien no agradece a la gente no agradece a Dios.")),
   ("Pensar bien de Dios", ["El creyente piensa bien de Dios, confía en su sabiduría y misericordia y no desespera, pues Dios está según la opinión de su siervo."]),
   ("Efecto", ["Trae bendición, sosiega el alma, fortalece relaciones y hace a la mujer contenta con lo que Dios dio."]),
  ],
  "qa": [
   ("¿Cómo es la gratitud?", "Con el corazón reconociendo, la lengua alabando y la obra obedeciendo."),
   ("¿Se agradece en la prueba?", "Sí, se agradece lo que queda, se tiene paciencia por lo perdido y se ve la sabiduría."),
   ("¿Qué es pensar bien de Dios?", "Confiar en su sabiduría y misericordia sin desesperar en la dificultad."),
  ],
  "summary": "La gratitud es adoración de corazón, lengua y obra, aumenta y guarda favores, incluye agradecer a la gente y pensar bien de Dios."
 },
 "pt": {
  "title": "A gratidão e pensar bem de Deus",
  "intro": "A gratidão reconhece o favor e louva o Doador; é adoração que aumenta bênçãos e tranquiliza; a mulher agradecida vê o bem em tudo e confia em seu Senhor.",
  "secs": [
   ("Adoração", ["Agradece-se com o coração reconhecendo, com a língua louvando e com a obra obedecendo; é das maiores adorações."], ("Corão 14:7", "Se sois agradecidos, vos darei mais.")),
   ("Pelos favores", ["Saúde, dinheiro, família e segurança são grandes favores; a gratidão os guarda e aumenta, a ingratidão os perde."]),
   ("Na prova", ["Não se limita à folga: o crente agradece o que resta, tem paciência pelo perdido e vê sabedoria."]),
   ("Agradecer às pessoas", ["Quem não agradece às pessoas não agradece a Deus; a mulher agradece ao esposo, família e benfeitores e suplica por eles."], ("Bujari", "Quem não agradece às pessoas não agradece a Deus.")),
   ("Pensar bem de Deus", ["O crente pensa bem de Deus, confia em sua sabedoria e misericórdia e não desespera, pois Deus está conforme a opinião de seu servo."]),
   ("Efeito", ["Traz bênção, sossega a alma, fortalece relações e torna a mulher contente com o que Deus deu."]),
  ],
  "qa": [
   ("Como é a gratidão?", "Com o coração reconhecendo, a língua louvando e a obra obedecendo."),
   ("Agradece-se na prova?", "Sim, agradece-se o que resta, tem-se paciência pelo perdido e vê-se a sabedoria."),
   ("O que é pensar bem de Deus?", "Confiar em sua sabedoria e misericórdia sem desesperar na dificuldade."),
  ],
  "summary": "A gratidão é adoração de coração, língua e obra, aumenta e guarda favores, inclui agradecer às pessoas e pensar bem de Deus."
 }
},
{
 "n": 66,
 "ar": {
  "title": "التوكل على الله",
  "intro": "التوكل على الله اعتماد القلب عليه مع الأخذ بالأسباب، وهو من أعظم العبادات، والمرأة المتوكلة قوية مطمئنة لا يخيفها الفقر ولا المرض.",
  "secs": [
   ("معنى التوكل", ["التوكل صدق اعتماد القلب على الله في جلب النفع ودفع الضر، مع الثقة بحكمته وتدبيره."], ("الطلاق 3", "ومن يتوكل على الله فهو حسبه.")),
   ("التوكل مع الأسباب", ["التوكل لا يعني ترك العمل، بل يأخذ المسلم بالأسباب المشروعة ثم يعتمد على الله في النتائج."]),
   ("التوكل في الرزق", ["تسعى المرأة في طلب الرزق الحلال، وتثق أن الله يرزقها، ولا تجزع إن تأخر الرزق أو ضاق الحال."]),
   ("التوكل عند الخوف", ["عند الخوف من المستقبل أو المرض أو الفتن، تلتجئ المرأة إلى الله وتدعو وتطمئن بذكره."]),
   ("الفرق بين التوكل والتواكل", ["التوكل عمل واعتماد، والتواكل ترك العمل بحجة القدر، والشرع يذم التواكل ويأمر بالسعي."]),
   ("الأثر", ["التوكل يطمئن القلب، ويقوي العزيمة، ويحفظ من القلق، ويجعل المرأة راضية بحكم الله."]),
  ],
  "qa": [
   ("ما معنى التوكل؟", "اعتماد القلب على الله في النفع والضر، مع الثقة بحكمته."),
   ("هل التوكل يعني ترك الأسباب؟", "لا، بل الأخذ بالأسباب مع اعتماد القلب على الله، أما ترك العمل فتوكل مذموم."),
   ("ما أثر التوكل؟", "يطمئن القلب، ويقوي العزيمة، ويحفظ من القلق، ويورث الرضا."),
  ],
  "summary": "التوكل اعتماد القلب على الله مع الأخذ بالأسباب، وهو عبادة تطمئن القلب، وليس تواكلًا يترك العمل."
 },
 "es": {
  "title": "La confianza en Dios",
  "intro": "La confianza en Dios es que el corazón dependa de Él tomando medios; es gran adoración, y la mujer confiada es fuerte y serena ante pobreza o enfermedad.",
  "secs": [
   ("Significado", ["Es la dependencia sincera del corazón en Dios para atraer beneficio y evitar daño, confiando en su sabiduría."], ("Corán 65:3", "Quien confía en Dios, Él le basta.")),
   ("Con medios", ["No significa dejar el trabajo: se toman medios lícitos y se confía en Dios para los resultados."]),
   ("En el sustento", ["Busca sustento lícito, confía en que Dios la provee y no se desespera si tarda o se estrecha."]),
   ("Ante el miedo", ["Ante miedo al futuro, enfermedad o pruebas, se refugia en Dios, suplica y se tranquiliza con su recuerdo."]),
   ("Confianza y abandono", ["La confianza es obra y dependencia; el abandono deja el trabajo alegando el destino, y la ley lo reprocha."]),
   ("Efecto", ["Tranquiliza el corazón, fortalece la voluntad, protege de la ansiedad y da satisfacción con el decreto."]),
  ],
  "qa": [
   ("¿Qué es la confianza en Dios?", "Dependencia del corazón en Dios para beneficio y daño, confiando en su sabiduría."),
   ("¿Significa dejar los medios?", "No, se toman medios y se confía en Dios; dejar el trabajo es abandono reprochable."),
   ("¿Qué efecto tiene?", "Tranquiliza el corazón, fortalece la voluntad, protege de la ansiedad y da satisfacción."),
  ],
  "summary": "La confianza en Dios es dependencia del corazón con medios, es adoración que tranquiliza, y no es abandono del trabajo."
 },
 "pt": {
  "title": "A confiança em Deus",
  "intro": "A confiança em Deus é o coração depender dele tomando meios; é grande adoração, e a mulher confiante é forte e serena diante de pobreza ou doença.",
  "secs": [
   ("Significado", ["É a dependência sincera do coração em Deus para atrair benefício e evitar dano, confiando em sua sabedoria."], ("Corão 65:3", "Quem confia em Deus, Ele lhe basta.")),
   ("Com meios", ["Não significa deixar o trabalho: tomam-se meios lícitos e confia-se em Deus para os resultados."]),
   ("No sustento", ["Busca sustento lícito, confia que Deus a provê e não se desespera se tarda ou se estreita."]),
   ("Diante do medo", ["Diante do medo do futuro, doença ou provas, refugia-se em Deus, suplica e se tranquiliza com sua lembrança."]),
   ("Confiança e abandono", ["A confiança é obra e dependência; o abandono deixa o trabalho alegando o destino, e a lei o reprova."]),
   ("Efeito", ["Tranquiliza o coração, fortalece a vontade, protege da ansiedade e dá satisfação com o decreto."]),
  ],
  "qa": [
   ("O que é a confiança em Deus?", "Dependência do coração em Deus para benefício e dano, confiando em sua sabedoria."),
   ("Significa deixar os meios?", "Não, tomam-se meios e confia-se em Deus; deixar o trabalho é abandono reprovável."),
   ("Que efeito tem?", "Tranquiliza o coração, fortalece a vontade, protege da ansiedade e dá satisfação."),
  ],
  "summary": "A confiança em Deus é dependência do coração com meios, é adoração que tranquiliza, e não é abandono do trabalho."
 }
},
{
 "n": 67,
 "ar": {
  "title": "الإخلاص والرياء",
  "intro": "الإخلاص إرادة وجه الله بالعمل، وهو شرط قبول الأعمال، والرياء إرادة مدح الناس، وهو يحبط العمل، والمرأة المسلمة تجاهد نفسها للإخلاص.",
  "secs": [
   ("معنى الإخلاص", ["الإخلاص أن يكون العمل لله وحده، لا يريد به العبد مدحًا ولا مالًا ولا مكانة، وهو أساس قبول الأعمال."], ("البينة 5", "وما أمروا إلا ليعبدوا الله مخلصين له الدين.")),
   ("الرياء", ["الرياء أن يعمل الإنسان ليراه الناس ويحمدوه، وهو شرك خفي، يحبط العمل ويورث التعب بلا أجر."], ("مسلم", "إن أخوف ما أخاف عليكم الشرك الأصغر، قالوا: وما الشرك الأصغر؟ قال: الرياء.")),
   ("الإخلاص في العبادة", ["تخلص المرأة في صلاتها وصيامها وصدقتها، ولا تهتم بمن يراها أو لا يراها، فالعبادة بينها وبين الله."]),
   ("الإخلاص في العمل", ["تخلص في خدمة أسرتها وتربية أبنائها وعملها، وتحتسب الأجر عند الله، فلا يضيع عملها ولو لم يشكرها الناس."]),
   ("علاج الرياء", ["يعالج الرياء بالدعاء والاستعاذة، وتذكر الموت، وإخفاء الأعمال، وعدم التشاغل بمدح الناس."]),
   ("الأثر", ["الإخلاص يبارك العمل، ويطمئن القلب، ويرفع الدرجات، ويجعل المرأة صادقة لا تبدل ولا تنافق."]),
  ],
  "qa": [
   ("ما معنى الإخلاص؟", "أن يكون العمل لله وحده، لا يريد به العبد مدحًا ولا مالًا ولا مكانة."),
   ("ما الرياء؟", "أن يعمل ليراه الناس ويحمدوه، وهو شرك خفي يحبط العمل."),
   ("كيف تعالج الرياء؟", "بالدعاء والاستعاذة، وتذكر الموت، وإخفاء الأعمال، وعدم التشاغل بمدح الناس."),
  ],
  "summary": "الإخلاص شرط قبول العمل، والرياء يحبطه، والمرأة تجاهد نفسها بالإخلاص في العبادة والعمل وتعالج الرياء بالدعاء والإخفاء."
 },
 "es": {
  "title": "La sinceridad y la ostentación",
  "intro": "La sinceridad es buscar el rostro de Dios en la obra y condición de aceptación; la ostentación busca el elogio y anula la obra; la mujer lucha por la sinceridad.",
  "secs": [
   ("Significado", ["Es hacer la obra solo por Dios, sin buscar elogio, dinero ni posición; es base de la aceptación."], ("Corán 98:5", "No se les ordenó sino adorar a Dios con religión sincera.")),
   ("Ostentación", ["Es obrar para que la gente lo vea y lo elogie; es politeísmo oculto que anula la obra y cansa sin recompensa."], ("Muslim", "Lo que más temo para vosotros es el politeísmo menor. Dijeron: ¿y qué es? Dijo: la ostentación.")),
   ("En la adoración", ["Es sincera en oración, ayuno y caridad, sin importar quién la ve; la adoración es entre ella y Dios."]),
   ("En el trabajo", ["Es sincera al servir a su familia, educar y trabajar, buscando la recompensa de Dios, aunque la gente no agradezca."]),
   ("Tratamiento", ["Se trata con súplica y refugio, recordando la muerte, ocultando obras y no pendiente del elogio."]),
   ("Efecto", ["Bendice la obra, tranquiliza el corazón, eleva grados y hace a la mujer sincera, sin doblez ni hipocresía."]),
  ],
  "qa": [
   ("¿Qué es la sinceridad?", "Hacer la obra solo por Dios, sin buscar elogio, dinero ni posición."),
   ("¿Qué es la ostentación?", "Obrar para que la gente lo vea y elogie; es politeísmo oculto que anula la obra."),
   ("¿Cómo se trata?", "Con súplica, refugio, recordar la muerte, ocultar obras y no depender del elogio."),
  ],
  "summary": "La sinceridad es condición de aceptación, la ostentación anula la obra, y la mujer se esfuerza en adoración y trabajo y la trata con súplica."
 },
 "pt": {
  "title": "A sinceridade e a ostentação",
  "intro": "A sinceridade é buscar a face de Deus na obra e condição de aceitação; a ostentação busca elogio e anula a obra; a mulher luta pela sinceridade.",
  "secs": [
   ("Significado", ["É fazer a obra só por Deus, sem buscar elogio, dinheiro nem posição; é base da aceitação."], ("Corão 98:5", "Não se lhes ordenou senão adorar a Deus com religião sincera.")),
   ("Ostentação", ["É obrar para que as pessoas o vejam e elogiem; é politeísmo oculto que anula a obra e cansa sem recompensa."], ("Muslim", "O que mais temo para vós é o politeísmo menor. Disseram: e o que é? Disse: a ostentação.")),
   ("Na adoração", ["É sincera na oração, jejum e caridade, sem importar quem a vê; a adoração é entre ela e Deus."]),
   ("No trabalho", ["É sincera ao servir a família, educar e trabalhar, buscando a recompensa de Deus, ainda que as pessoas não agradeçam."]),
   ("Tratamento", ["Trata-se com súplica e refúgio, lembrando a morte, ocultando obras e não dependendo do elogio."]),
   ("Efeito", ["Abençoa a obra, tranquiliza o coração, eleva graus e torna a mulher sincera, sem falsidade nem hipocrisia."]),
  ],
  "qa": [
   ("O que é a sinceridade?", "Fazer a obra só por Deus, sem buscar elogio, dinheiro nem posição."),
   ("O que é a ostentação?", "Obrar para que as pessoas o vejam e elogiem; é politeísmo oculto que anula a obra."),
   ("Como se trata?", "Com súplica, refúgio, lembrar a morte, ocultar obras e não depender do elogio."),
  ],
  "summary": "A sinceridade é condição de aceitação, a ostentação anula a obra, e a mulher se esforça na adoração e no trabalho e a trata com súplica."
 }
},
{
 "n": 68,
 "ar": {
  "title": "الرفق واللين في التعامل",
  "intro": "الرفق خلق يحبه الله، وهو اللين في القول والفعل مع الناس، والمرأة الرفيقة تصلح بيتها ومجتمعها، وتحل المشكلات بالحكمة لا بالعنف.",
  "secs": [
   ("الرفق خلق", ["الرفق لين في القلب يظهر في القول والفعل، وهو من صفات النبي ﷺ، وقد قال: إن الرفق لا يكون في شيء إلا زانه."], ("مسلم", "إن الرفق لا يكون في شيء إلا زانه ولا ينزع من شيء إلا شانه.")),
   ("الرفق في البيت", ["البيت أحوج ما يكون إلى الرفق، فالزوجة ترفق بزوجها وأولادها، وتحل الخلاف بالكلمة الطيبة لا بالصراخ."]),
   ("الرفق بالأبناء", ["الأبناء يحتاجون إلى الحنان والرفق، والقسوة تنفرهم وتضعف ثقتهم، والرفق يبني شخصيتهم وطاعتهم."]),
   ("الرفق في الدعوة", ["تكون الدعوة بالرفق والموعظة الحسنة، فالنفوس تنفر من الشدة، وتقبل بالرحمة والكلمة الطيبة."], ("آل عمران 159", "فبما رحمة من الله لنت لهم ولو كنت فظًّا غليظ القلب لانفضوا من حولك.")),
   ("الرفق مع النفس", ["ترفق المرأة بنفسها فلا تحملها ما لا تطيق، وتترك الكمال الزائد والقلق، وتسعى بتوازن واعتدال."]),
   ("الأثر", ["الرفق يجلب المحبة، ويصلح القلوب، ويخفف المصائب، ويجعل المجتمع أكثر رحمة وسلامًا."]),
  ],
  "qa": [
   ("ما معنى الرفق؟", "لين في القلب يظهر في القول والفعل، وهو خلق يحبه الله."),
   ("كيف ترفق المرأة بأبنائها؟", "بالحنان والرفق، لأن القسوة تنفرهم، والرفق يبني شخصيتهم."),
   ("ما أثر الرفق؟", "يجلب المحبة، ويصلح القلوب، ويخفف المصائب، وينشر الرحمة."),
  ],
  "summary": "الرفق خلق محبوب يظهر في القول والفعل، ويصلح البيت والأبناء والدعوة، ويجلب المحبة والرحمة."
 },
 "es": {
  "title": "La ternura y la suavidad en el trato",
  "intro": "La ternura es carácter que Dios ama: suavidad en palabra y obra con la gente; la mujer tierna reforma su hogar y sociedad y resuelve con sabiduría, no violencia.",
  "secs": [
   ("Carácter", ["Es suavidad del corazón manifestada en palabra y obra, de las cualidades del Profeta, que dijo: la ternura no está en algo sin adornarlo."], ("Muslim", "La ternura no está en algo sin adornarlo, ni se quita de algo sin afearlo.")),
   ("En el hogar", ["El hogar necesita ternura: la esposa trata con suavidad a esposo e hijos y resuelve con buena palabra, no gritos."]),
   ("Con los hijos", ["Los hijos necesitan cariño y ternura; la dureza los aleja y debilita su confianza, la ternura forma su personalidad."]),
   ("En la llamada", ["Se llama con ternura y buena exhortación; las almas huyen de la dureza y aceptan con misericordia y buena palabra."], ("Corán 3:159", "Por misericordia de Dios fuiste suave con ellos; si fueras duro, se habrían alejado.")),
   ("Con uno mismo", ["La mujer es suave consigo misma, no se carga lo que no puede, deja la perfección excesiva y la ansiedad, y busca equilibrio."]),
   ("Efecto", ["Atrae amor, reforma corazones, alivia desgracias y hace la sociedad más misericordiosa y pacífica."]),
  ],
  "qa": [
   ("¿Qué es la ternura?", "Suavidad del corazón en palabra y obra, carácter que Dios ama."),
   ("¿Cómo trata a sus hijos?", "Con cariño y ternura, pues la dureza los aleja y la ternura forma su personalidad."),
   ("¿Qué efecto tiene?", "Atrae amor, reforma corazones, alivia desgracias y difunde misericordia."),
  ],
  "summary": "La ternura es carácter amado que se muestra en palabra y obra, reforma hogar, hijos y llamada, y atrae amor y misericordia."
 },
 "pt": {
  "title": "A ternura e a suavidade no trato",
  "intro": "A ternura é caráter que Deus ama: suavidade na palavra e obra com as pessoas; a mulher terna reforma seu lar e sociedade e resolve com sabedoria, não violência.",
  "secs": [
   ("Caráter", ["É suavidade do coração manifestada na palavra e obra, das qualidades do Profeta, que disse: a ternura não está em algo sem adorná-lo."], ("Muslim", "A ternura não está em algo sem adorná-lo, nem se tira de algo sem enfeá-lo.")),
   ("No lar", ["O lar precisa de ternura: a esposa trata com suavidade o esposo e os filhos e resolve com boa palavra, não gritos."]),
   ("Com os filhos", ["Os filhos precisam de carinho e ternura; a dureza os afasta e enfraquece a confiança, a ternura forma sua personalidade."]),
   ("No chamado", ["Chama-se com ternura e boa exortação; as almas fogem da dureza e aceitam com misericórdia e boa palavra."], ("Corão 3:159", "Por misericórdia de Deus foste suave com eles; se fosses duro, teriam se afastado.")),
   ("Consigo mesma", ["A mulher é suave consigo, não se carrega além do que pode, deixa a perfeição excessiva e a ansiedade, e busca equilíbrio."]),
   ("Efeito", ["Atrai amor, reforma corações, alivia desgraças e torna a sociedade mais misericordiosa e pacífica."]),
  ],
  "qa": [
   ("O que é a ternura?", "Suavidade do coração na palavra e obra, caráter que Deus ama."),
   ("Como trata os filhos?", "Com carinho e ternura, pois a dureza os afasta e a ternura forma sua personalidade."),
   ("Que efeito tem?", "Atrai amor, reforma corações, alivia desgraças e difunde misericórdia."),
  ],
  "summary": "A ternura é caráter amado que se mostra na palavra e obra, reforma lar, filhos e chamado, e atrai amor e misericórdia."
 }
},
{
 "n": 69,
 "ar": {
  "title": "الحكمة في التعامل مع الناس",
  "intro": "الحكمة وضع الأمور في مواضعها، وهي نور يهدي المرأة إلى الصواب في القول والعمل، فتحل المشكلات وتصلح القلوب وتتجنب الفتن.",
  "secs": [
   ("معنى الحكمة", ["الحكمة علم نافع وعمل صالح، وهي معرفة أفضل الأمور ووضعها في موضعها، وقد وعد الله عليها خيرًا كثيرًا."], ("البقرة 269", "ومن يؤت الحكمة فقد أوتي خيرًا كثيرًا.")),
   ("الحكمة في الكلام", ["تختار المرأة كلامها وزمانه ومكانه، فتقول الحق برفق، وتترك الجدال بلا فائدة، وتعلم متى تصمت."]),
   ("الحكمة في التصرف", ["تتصرف المرأة بحكمة في المال والوقت والعلاقات، فتوازن بين الحقوق، وتترك العجلة، وتستشير أهل الخبرة."]),
   ("الحكمة في الخلاف", ["في الخلاف تهدأ المرأة وتسمع الطرف الآخر، وتبحث عن المشترك، وتترك التعصب، وتطلب الإصلاح لا الانتصار."]),
   ("الحكمة في التربية", ["تربي المرأة أبناءها بحكمة، فتعرف طبيعة كل مرحلة، وتستخدم الرفق والحوار والقدوة، وتتجنب القسوة."]),
   ("الأثر", ["الحكمة تحل المشكلات، وتصلح القلوب، وتقي من الفتن، وتجعل المرأة قدوة في عقلها وحسن تصرفها."]),
  ],
  "qa": [
   ("ما معنى الحكمة؟", "وضع الأمور في مواضعها، ومعرفة أفضل الأمور والعمل بها."),
   ("كيف تظهر الحكمة في الخلاف؟", "بالهدوء والسماع وطلب الإصلاح لا الانتصار، وترك التعصب."),
   ("ما أثر الحكمة؟", "تحل المشكلات، وتصلح القلوب، وتقي من الفتن، وتصنع القدوة."),
  ],
  "summary": "الحكمة وضع الأمور في مواضعها، وتظهر في الكلام والتصرف والخلاف والتربية، وتثمر حل المشكلات والإصلاح."
 },
 "es": {
  "title": "La sabiduría en el trato con la gente",
  "intro": "La sabiduría es poner cada cosa en su lugar; es luz que guía a la mujer en palabra y obra, resuelve problemas, reforma corazones y evita pruebas.",
  "secs": [
   ("Significado", ["Es ciencia útil y obra recta: conocer lo mejor y colocarlo en su lugar; Dios prometió por ella mucho bien."], ("Corán 2:269", "A quien se le da la sabiduría se le da mucho bien.")),
   ("En la palabra", ["Elige palabras, tiempo y lugar, dice la verdad con ternura, deja disputas inútiles y sabe cuándo callar."]),
   ("En la acción", ["Actúa con sabiduría en dinero, tiempo y relaciones, equilibra derechos, evita prisas y consulta a expertos."]),
   ("En el conflicto", ["Se calma, escucha al otro, busca lo común, deja fanatismo y busca reforma, no victoria."]),
   ("En la educación", ["Educa con sabiduría, conoce cada etapa, usa ternura, diálogo y ejemplo, y evita dureza."]),
   ("Efecto", ["Resuelve problemas, reforma corazones, previene pruebas y hace de la mujer modelo de razón y buen actuar."]),
  ],
  "qa": [
   ("¿Qué es la sabiduría?", "Poner cada cosa en su lugar, conocer lo mejor y obrar según ello."),
   ("¿Cómo se muestra en el conflicto?", "Con calma, escucha, búsqueda de reforma no victoria, y sin fanatismo."),
   ("¿Qué efecto tiene?", "Resuelve problemas, reforma corazones, previene pruebas y crea modelos."),
  ],
  "summary": "La sabiduría pone cada cosa en su lugar, se muestra en palabra, acción, conflicto y educación, y da solución y reforma."
 },
 "pt": {
  "title": "A sabedoria no trato com as pessoas",
  "intro": "A sabedoria é pôr cada coisa em seu lugar; é luz que guia a mulher na palavra e obra, resolve problemas, reforma corações e evita provas.",
  "secs": [
   ("Significado", ["É ciência útil e obra reta: conhecer o melhor e colocá-lo em seu lugar; Deus prometeu por ela muito bem."], ("Corão 2:269", "A quem se dá a sabedoria se dá muito bem.")),
   ("Na palavra", ["Escolhe palavras, tempo e lugar, diz a verdade com ternura, deixa disputas inúteis e sabe quando calar."]),
   ("Na ação", ["Age com sabedoria no dinheiro, tempo e relações, equilibra direitos, evita pressa e consulta especialistas."]),
   ("No conflito", ["Se acalma, escuta o outro, busca o comum, deixa fanatismo e busca reforma, não vitória."]),
   ("Na educação", ["Educa com sabedoria, conhece cada etapa, usa ternura, diálogo e exemplo, e evita dureza."]),
   ("Efeito", ["Resolve problemas, reforma corações, previne provas e faz da mulher modelo de razão e bom agir."]),
  ],
  "qa": [
   ("O que é a sabedoria?", "Pôr cada coisa em seu lugar, conhecer o melhor e agir segundo ele."),
   ("Como se mostra no conflito?", "Com calma, escuta, busca de reforma não vitória, e sem fanatismo."),
   ("Que efeito tem?", "Resolve problemas, reforma corações, previne provas e cria modelos."),
  ],
  "summary": "A sabedoria põe cada coisa em seu lugar, se mostra na palavra, ação, conflito e educação, e dá solução e reforma."
 }
},
{
 "n": 70,
 "ar": {
  "title": "مراجعة المحطة الخامسة",
  "intro": "بعد سبعين درسًا نراجع أخلاق اللسان والقلب: آداب الكلام، والغيبة والنميمة، وحسن الظن، والعفو، والشكر، والتوكل، والإخلاص، والرفق، والحكمة.",
  "secs": [
   ("أخلاق اللسان", ["حفظ اللسان من الغيبة والنميمة والكذب، والكلام بالمعروف، من أعظم ما يحفظ به المجتمع ويقي من الشر."]),
   ("أخلاق القلب", ["حسن الظن والعفو والشكر والتوكل والإخلاص تطهر القلب وتقويه، وتجعل المرأة مطمئنة راضية."]),
   ("الرفق والحكمة", ["الرفق يلين القلوب، والحكمة تضع الأمور في مواضعها، وبهما تحل المرأة مشكلات بيتها ومجتمعها."]),
   ("الجهاد النفسي", ["هذه الأخلاق تحتاج مجاهدة وصبرًا، ومحاسبة النفس، ودعاء الله، وترك صحبة السوء، والاستمرار ولو تعثرت."]),
   ("الأثر الاجتماعي", ["إذا صلحت أخلاق المرأة صلح بيتها وأبناؤها ومحيطها، وكانت قدوة في الصدق والرحمة والعفو."]),
   ("خطة", ["تكتب المرأة قائمة بأخلاق تحتاج إلى إصلاح، وتختار خلقًا واحدًا كل أسبوع، وتدعو الله وتعاهد نفسها."]),
  ],
  "qa": [
   ("ما أهم أخلاق اللسان؟", "الصدق والكلام الطيب وترك الغيبة والنميمة والكذب."),
   ("ما أهم أخلاق القلب؟", "حسن الظن والعفو والشكر والتوكل والإخلاص."),
   ("كيف تصلح المرأة أخلاقها؟", "بالمجاهدة والمحاسبة والدعاء وترك صحبة السوء، وخلق واحد كل أسبوع."),
  ],
  "summary": "المحطة الخامسة تجمع أخلاق اللسان والقلب والرفق والحكمة، وتحتاج مجاهدة ومحاسبة ودعاء، وأثرها يصلح البيت والمجتمع."
 },
 "es": {
  "title": "Repaso de la quinta etapa",
  "intro": "Tras setenta lecciones repasamos ética de lengua y corazón: palabra, maledicencia, buen pensar, perdón, gratitud, confianza, sinceridad, ternura y sabiduría.",
  "secs": [
   ("Lengua", ["Guardar la lengua de maledicencia, chisme y mentira, y hablar bien, es de lo que más protege la sociedad y evita el mal."]),
   ("Corazón", ["Buen pensar, perdón, gratitud, confianza y sinceridad purifican y fortalecen el corazón y dan sosiego y satisfacción."]),
   ("Ternura y sabiduría", ["La ternura suaviza corazones y la sabiduría pone cada cosa en su lugar; con ellas resuelve su hogar y sociedad."]),
   ("Esfuerzo interior", ["Estas virtudes requieren lucha, paciencia, evaluación, súplica, dejar malas compañías y continuar aunque se falle."]),
   ("Efecto social", ["Si la ética de la mujer es recta, se reforman hogar, hijos y entorno, y es modelo de verdad, misericordia y perdón."]),
   ("Plan", ["Escribe una lista de virtudes a corregir, elige una por semana, suplica a Dios y se compromete."]),
  ],
  "qa": [
   ("¿Qué ética de lengua destaca?", "Sinceridad, buena palabra y dejar maledicencia, chisme y mentira."),
   ("¿Qué ética de corazón?", "Buen pensar, perdón, gratitud, confianza y sinceridad."),
   ("¿Cómo corrige su ética?", "Con lucha, evaluación, súplica, dejando malas compañías y una virtud por semana."),
  ],
  "summary": "La quinta etapa reúne ética de lengua y corazón, ternura y sabiduría; requiere esfuerzo, evaluación y súplica, y reforma hogar y sociedad."
 },
 "pt": {
  "title": "Revisão da quinta etapa",
  "intro": "Após setenta lições revisamos ética da língua e do coração: palavra, maledicência, bom pensar, perdão, gratidão, confiança, sinceridade, ternura e sabedoria.",
  "secs": [
   ("Língua", ["Guardar a língua da maledicência, fofoca e mentira, e falar bem, é do que mais protege a sociedade e evita o mal."]),
   ("Coração", ["Bom pensar, perdão, gratidão, confiança e sinceridade purificam e fortalecem o coração e dão sossego e satisfação."]),
   ("Ternura e sabedoria", ["A ternura suaviza corações e a sabedoria põe cada coisa em seu lugar; com elas resolve seu lar e sociedade."]),
   ("Esforço interior", ["Estas virtudes requerem luta, paciência, avaliação, súplica, deixar más companhias e continuar ainda que falhe."]),
   ("Efeito social", ["Se a ética da mulher é reta, reformam-se lar, filhos e entorno, e ela é modelo de verdade, misericórdia e perdão."]),
   ("Plano", ["Escreve uma lista de virtudes a corrigir, escolhe uma por semana, suplica a Deus e se compromete."]),
  ],
  "qa": [
   ("Que ética de língua destaca?", "Sinceridade, boa palavra e deixar maledicência, fofoca e mentira."),
   ("Que ética de coração?", "Bom pensar, perdão, gratidão, confiança e sinceridade."),
   ("Como corrige sua ética?", "Com luta, avaliação, súplica, deixando más companhias e uma virtude por semana."),
  ],
  "summary": "A quinta etapa reúne ética de língua e coração, ternura e sabedoria; requer esforço, avaliação e súplica, e reforma lar e sociedade."
 }
},
]
