# -*- coding: utf-8 -*-
"""Lección 001 de «الوضوء»: cómo realizar la ablución paso a paso.

Contenido redactado a partir del método descrito en la lección «La ablución
(wudú)» de NewMuslims.com, con las citas coránicas y los hadices verificados.
No se copia el artículo: se explica el mismo procedimiento con palabras
propias, en árabe y español.
"""

LESSONS = [
    {
        "n": 1,
        "ar": {
            "title": "الوضوء: كيف يتوضأ المسلم خطوة بخطوة",
            "intro": "الوضوء طهارة بالماء تشمل أعضاء مخصوصة، وهو شرط لصحة الصلاة. نبيّن هنا معناه وفضله، ثم صفة عمله خطوة بخطوة كما جاءت في السنة، مع التفريق بين الفرض والسنة. الدرس مستفاد من موقع نيو مسلمز التعليمي.",
            "secs": [
                (
                    "ما الوضوء ولماذا نتطهر؟",
                    [
                        "الوضوء عبادة يتطهر بها المسلم من الحدث الأصغر، فيغسل أعضاء معلومة بالنية، ليقف بين يدي الله طاهرًا.",
                        "لا تصح الصلاة بغير طهارة؛ قال النبي صلى الله عليه وسلم: «لَا يَقْبَلُ اللَّهُ صَلَاةَ أَحَدِكُمْ إِذَا أَحْدَثَ حَتَّى يَتَوَضَّأَ».",
                        "يشترط أن يكون الماء طاهرًا، وأن تزيل ما يمنع وصوله إلى البشرة، كالعجين أو الطلاء أو الشمع.",
                    ],
                    ("h", "صحيح البخاري: 135", "لَا يَقْبَلُ اللَّهُ صَلَاةَ أَحَدِكُمْ إِذَا أَحْدَثَ حَتَّى يَتَوَضَّأَ"),
                ),
                (
                    "فضل الوضوء",
                    [
                        "الوضوء سبب لتكفير الذنوب الصغيرة، ويكون نورًا للعبد يوم القيامة؛ فأعضاء الوضوء تأتي يومئذ بيضاء مضيئة.",
                        "قال النبي صلى الله عليه وسلم: «إِنَّ أُمَّتِي يُدْعَوْنَ يَوْمَ الْقِيَامَةِ غُرًّا مُحَجَّلِينَ مِنْ آثَارِ الْوُضُوءِ».",
                        "وقال أيضًا: «الطُّهُورُ شَطْرُ الْإِيمَانِ»، أي أن الطهارة جزء من الإيمان.",
                    ],
                    [
                        ("h", "صحيح البخاري: 136", "إِنَّ أُمَّتِي يُدْعَوْنَ يَوْمَ الْقِيَامَةِ غُرًّا مُحَجَّلِينَ مِنْ آثَارِ الْوُضُوءِ"),
                        ("h", "صحيح مسلم: 223", "الطُّهُورُ شَطْرُ الْإِيمَانِ"),
                    ],
                ),
                (
                    "النية والتسمية",
                    [
                        "النية محلها القلب: أن تقصد بوضوئك التطهر للصلاة، ولا تُنطق باللسان.",
                        "يُستحب أن تبدأ بقول «بسم الله»، وهو ذكر الله عند الشروع في الطهارة.",
                    ],
                ),
                (
                    "غسل الكفين",
                    [
                        "اغسل كفيك ثلاث مرات قبل أن تدخلهما في إناء الماء.",
                        "ابدأ باليمنى، وخلّل بين الأصابع، وبلغ بالغسل إلى الرسغين.",
                        "غسل الكفين في أول الوضوء سنة، وهو من تمام النظافة قبل استعمال الماء.",
                    ],
                ),
                (
                    "المضمضة والاستنشاق",
                    [
                        "خذ الماء بيمينك فمضمض فمك ثلاث مرات، وأدر الماء في فمك.",
                        "ثم استنشق الماء في أنفك ثلاث مرات، وأنثره باليد اليسرى.",
                        "بالغ في المضمضة والاستنشاق إلا أن تكون صائمًا، خشية أن يصل الماء إلى الحلق.",
                    ],
                ),
                (
                    "غسل الوجه",
                    [
                        "اغسل وجهك ثلاث مرات، من منابت الشعر إلى أسفل الذقن، ومن الأذن إلى الأذن.",
                        "أوصل الماء إلى البشرة كلها؛ فإن كانت اللحية خفيفة فخلّلها، وإن كانت كثيفة فبلّل ظاهرها وأدخل أصابعك المبللة بين الشعر.",
                        "غسل الوجه ركن من أركان الوضوء، لا يصح الوضوء بدونه.",
                    ],
                ),
                (
                    "غسل الذراعين",
                    [
                        "اغسل يدك اليمنى مع المرفق ثلاث مرات، ثم اليسرى كذلك.",
                        "ابدأ من أطراف الأصابع مرورًا بالكف والذراع حتى المرفق، ولا تنسَ ما تحت الأظافر.",
                        "أزل قبل الغسل كل ما يمنع وصول الماء إلى الجلد، كالعجين أو الطين أو الطلاء.",
                    ],
                ),
                (
                    "مسح الرأس والأذنين",
                    [
                        "امسح رأسك مرة واحدة بيدين مبللتين، تبدأ من مقدمة الرأس وتذهب إلى القفا ثم ترجع.",
                        "امسح أذنيك مرة واحدة: باطنهما بالسبابتين وظاهرهما بالإبهامين.",
                        "لا تمسح الرقبة؛ فمسحها ليس من صفة وضوء النبي صلى الله عليه وسلم.",
                    ],
                ),
                (
                    "غسل القدمين",
                    [
                        "اغسل قدمك اليمنى ثلاث مرات إلى الكعبين، ثم اليسرى.",
                        "خلّل بين أصابع قدميك بأصبعك الصغير، ليصل الماء إلى ما بينها.",
                        "غسل القدمين إلى الكعبين ركن من أركان الوضوء.",
                    ],
                ),
                (
                    "الشهادة بعد الوضوء",
                    [
                        "إذا فرغت من الوضوء فقل: «أشهد أن لا إله إلا الله وحده لا شريك له، وأشهد أن محمدًا عبده ورسوله».",
                        "ثبت في صحيح مسلم أن من قالها بعد وضوئه فُتحت له أبواب الجنة الثمانية يدخل من أيها شاء.",
                    ],
                    ("h", "صحيح مسلم: 234", "أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ"),
                ),
                (
                    "بين الفرض والسنة",
                    [
                        "فرائض الوضوء: النية، وغسل الوجه، وغسل اليدين إلى المرفقين، ومسح الرأس، وغسل الرجلين إلى الكعبين، مع الترتيب والموالاة.",
                        "سننه: التسمية، وغسل الكفين في البداية، والمضمضة والاستنشاق، والتثليث، ومسح الأذنين، والتيامن في الأعضاء.",
                        "من ترك فريضة بطل وضوؤه ولزمه الإتيان به، ومن ترك سنة صح وضوؤه ولم يأثم.",
                    ],
                    ("q", "5:6"),
                ),
            ],
            "example": "تريد أن تصلي، فتقف أمام الماء، وتنوي في قلبك التطهر للصلاة، وتقول «بسم الله»، ثم تغسل كفيك ثلاثًا، وتتمضمض وتستنشق، وتغسل وجهك وذراعيك، وتمسح رأسك وأذنيك، وتغسل قدميك، وتختم بالشهادة. بهذا تكون طاهرًا مستعدًا للصلاة.",
            "qa": [],
            "summary": "الوضوء طهارة شرعية تجمع بين النية وغسل الأعضاء المخصوصة. أركانه: الوجه والذراعان والرأس والرجلان مع الترتيب والموالاة، وما زاد على ذلك من التسمية والتثليث ومسح الأذنين فسنة. ومن أتى به على صفته كان طاهرًا للصلاة.",
        },
        "es": {
            "title": "La ablución (wudu): cómo realizarla paso a paso",
            "intro": "El wudu es una purificación con agua de partes determinadas del cuerpo y una condición para que la oración sea válida. Veremos su significado y su virtud, y después cómo realizarlo paso a paso según la Sunna, distinguiendo lo obligatorio de lo recomendado. Lección basada en el curso de NewMuslims.com.",
            "secs": [
                (
                    "Qué es el wudu y por qué purificarse",
                    [
                        "El wudu es una adoración con la que el musulmán se purifica de la impureza menor: lava unas partes concretas del cuerpo con intención, para presentarse ante Allah en estado de pureza.",
                        "Sin pureza no se acepta la oración. El Profeta ﷺ dijo: «Allah no acepta la oración de ninguno de vosotros cuando ha roto su pureza hasta que realice el wudu».",
                        "Se requiere agua pura y retirar lo que impida que llegue a la piel, como masa, pintura o cera.",
                    ],
                    ("h", "Sahih Bujari: 135", "Allah no acepta la oración de ninguno de vosotros cuando ha roto su pureza hasta que realice el wudu"),
                ),
                (
                    "Las virtudes del wudu",
                    [
                        "El wudu borra las faltas pequeñas y será una luz para el siervo en el Día del Juicio; las partes que se lavan llegarán resplandecientes.",
                        "El Profeta ﷺ dijo: «Mi comunidad será llamada el Día de la Resurrección con rostros, manos y pies luminosos por el efecto del wudu».",
                        "También dijo: «La purificación es la mitad de la fe», pues la limpieza forma parte del iman.",
                    ],
                    [
                        ("h", "Sahih Bujari: 136", "Mi comunidad será llamada el Día de la Resurrección con rostros, manos y pies luminosos por el efecto del wudu"),
                        ("h", "Sahih Muslim: 223", "La purificación es la mitad de la fe"),
                    ],
                ),
                (
                    "La intención y el nombre de Allah",
                    [
                        "La intención está en el corazón: proponerte purificarte para la oración; no se pronuncia con los labios.",
                        "Es recomendable comenzar diciendo «Bismillah» (en el nombre de Allah), recordándolo al iniciar la purificación.",
                    ],
                ),
                (
                    "Lavarse las manos",
                    [
                        "Lávate las manos tres veces antes de introducirlas en el recipiente del agua.",
                        "Empieza siempre por la derecha, pasa los dedos entre sí y llega hasta las muñecas.",
                        "Lavarse las manos al inicio es una sunna del wudu y completa la limpieza antes de usar el agua.",
                    ],
                ),
                (
                    "Enjuagarse la boca y aspirar agua por la nariz",
                    [
                        "Toma agua con la mano derecha y enjuágate la boca tres veces, moviéndola con fuerza.",
                        "Después aspira agua por la nariz tres veces y expúlsala con la mano izquierda.",
                        "Exagera en el enjuague y la aspiración, salvo si ayunas, para que el agua no llegue a la garganta.",
                    ],
                ),
                (
                    "Lavarse la cara",
                    [
                        "Lávate la cara tres veces, desde el nacimiento del cabello hasta la barbilla y de una oreja a la otra.",
                        "Haz llegar el agua a toda la piel; si la barba es clara, pásale los dedos, y si es espesa, humedece su superficie y mete los dedos mojados entre el pelo.",
                        "Lavarse la cara es uno de los actos obligatorios del wudu; sin él no es válido.",
                    ],
                ),
                (
                    "Lavarse los brazos",
                    [
                        "Lávate el brazo derecho tres veces, desde los dedos hasta el codo incluido, y luego el izquierdo.",
                        "Comienza por las puntas de los dedos y no olvides lo que hay bajo las uñas.",
                        "Retira antes cualquier cosa que impida que el agua llegue a la piel, como masa, barro o pintura de uñas.",
                    ],
                ),
                (
                    "Pasar las manos por la cabeza y las orejas",
                    [
                        "Con las manos húmedas, pasa una sola vez desde la frente hasta la nuca y vuelve al punto de partida.",
                        "Limpia el interior de las orejas con los índices y el exterior con los pulgares, una sola vez.",
                        "No pases las manos por el cuello; no forma parte de la descripción del wudu del Profeta ﷺ.",
                    ],
                ),
                (
                    "Lavarse los pies",
                    [
                        "Lávate el pie derecho tres veces hasta el tobillo incluido, y después el izquierdo.",
                        "Pasa los dedos entre los dedos de los pies para que el agua llegue a todos.",
                        "Lavarse los pies hasta los tobillos es obligatorio.",
                    ],
                ),
                (
                    "La shahada después del wudu",
                    [
                        "Al terminar, di: «Atestiguo que no hay dios sino Allah, Único, sin asociado, y atestiguo que Muhammad es Su siervo y Su Mensajero».",
                        "En Sahih Muslim se narra que a quien la dice después de su wudu se le abren las ocho puertas del Paraíso y entra por la que quiera.",
                    ],
                    ("h", "Sahih Muslim: 234", "Atestiguo que no hay dios sino Allah, Único, sin asociado, y atestiguo que Muhammad es Su siervo y Su Mensajero"),
                ),
                (
                    "Lo obligatorio y lo recomendado",
                    [
                        "Son obligatorios: la intención, lavar la cara, los brazos hasta los codos, pasar las manos por la cabeza, lavar los pies hasta los tobillos, el orden y la continuidad.",
                        "Son recomendados: decir «Bismillah», lavarse las manos al inicio, enjuagarse la boca y la nariz, repetir tres veces cada lavado, limpiar las orejas y empezar por la derecha.",
                        "Quien omite un acto obligatorio debe repetir el wudu; quien omite un acto recomendado, su wudu es válido y no incurre en falta.",
                    ],
                    ("q", "5:6"),
                ),
            ],
            "example": "Vas a rezar: te colocas ante el agua, formulas en tu corazón la intención de purificarte para la oración, dices «Bismillah», lavas tus manos tres veces, enjuagas tu boca, aspiras agua por la nariz, lavas tu cara y tus brazos, pasas las manos por la cabeza y las orejas, lavas tus pies y terminas con la shahada. Así quedas puro para la oración.",
            "qa": [],
            "summary": "El wudu es una purificación ritual que une la intención y el lavado de partes determinadas. Sus pilares son la cara, los brazos, la cabeza y los pies, con orden y continuidad; lo demás —como decir «Bismillah», repetir tres veces y limpiar las orejas— es sunna. Quien lo realiza con su descripción queda puro para la oración.",
        },
    },
]
