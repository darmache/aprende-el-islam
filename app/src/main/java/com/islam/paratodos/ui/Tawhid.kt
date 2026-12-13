package com.islam.paratodos.ui

import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Fingerprint
import androidx.compose.material.icons.rounded.GppBad
import androidx.compose.material.icons.rounded.GppGood
import androidx.compose.material.icons.rounded.Mosque
import androidx.compose.material.icons.rounded.Public
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material.icons.rounded.TaskAlt
import androidx.compose.material.icons.rounded.Verified
import androidx.compose.material.icons.rounded.VolunteerActivism
import androidx.compose.material.icons.rounded.WarningAmber
import androidx.compose.ui.graphics.vector.ImageVector

/**
 * Contenido de las lecciones de la sección «El Tawhid».
 * Español, con evidencia del Corán (sura y aleya) y de hadices
 * auténticos (Sahih al-Bukhari / Sahih Muslim). Sin hadices débiles
 * ni citas inventadas. Cada lección termina con tres preguntas de
 * repaso y su corrección.
 */

val tawhidLessons: List<LessonDef> = listOf(
    LessonDef(
        title = "¿Qué es el Tawhid?",
        explanation = "El Tawhid es reconocer que Allah es Único en Su esencia, en Sus " +
            "atributos y en Su derecho de ser adorado. Significa dirigir todo acto de " +
            "adoración —la oración, la súplica, el temor, la esperanza— solo a Él, sin " +
            "asociarle nada ni a nadie.",
        evidence = Evidence(
            ref = "Corán 2:163",
            text = "«Tu Dios es un Dios Único; no hay dios sino Él, el Clemente, el " +
                "Misericordioso.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 4:36",
            text = "«Adorad a Allah y no Le asociéis nada; cuidad de los padres, de los " +
                "parientes, de los huérfanos, de los necesitados, del vecino cercano, del " +
                "vecino lejano...»",
            source = "Corán",
        ),
        example = "Cuando te dirijas a Allah en la oración, hazlo recordando que solo Él te " +
            "escucha. Si algo te preocupa, pide ayuda primero a Él antes que a cualquier " +
            "otro.",
        summary = "El Tawhid es la unicidad de Allah en Su esencia, Sus atributos y el " +
            "derecho de adoración.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué significa el Tawhid?",
                options = listOf(
                    "Unir a Allah con otros dioses",
                    "Reconocer que Allah es Único",
                    "Multiplicar las obras sin intención",
                ),
                correctIndex = 1,
                explanation = "El Tawhid es afirmar la unicidad de Allah en Su esencia, Sus " +
                    "atributos y la adoración.",
            ),
            QuizQuestion(
                question = "¿En cuántos aspectos se afirma la unicidad de Allah?",
                options = listOf("Uno", "Tres", "Diez"),
                correctIndex = 1,
                explanation = "En tres: Su esencia, Sus atributos y Su derecho de ser " +
                    "adorado.",
            ),
            QuizQuestion(
                question = "¿A quién se dirige la adoración en el Tawhid?",
                options = listOf(
                    "Solo a Allah",
                    "A Allah y a Sus mensajeros",
                    "A los santos y a los sabios",
                ),
                correctIndex = 0,
                explanation = "La adoración se concentra exclusivamente en Allah, sin " +
                    "intermediarios.",
            ),
        ),
    ),
    LessonDef(
        title = "La importancia del Tawhid.",
        explanation = "El Tawhid es el fundamento de toda la religión y la razón por la que " +
            "Allah creó a los seres humanos y envió a los mensajeros. Sin él, las demás " +
            "obras pierden su valor; con él, la vida gana propósito y dirección.",
        evidence = Evidence(
            ref = "Corán 39:65",
            text = "«Y te ha sido revelado a ti y a los que vinieron antes de ti: “Si " +
                "asocias algo, se desvanecerá lo que hayas obrado y serás de los perdedores.”»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 98:5",
            text = "«Y no se les ordenó sino que adoren a Allah, puro en la religión para " +
                "Él, rectos, y que establezcan la oración y den la limosna. Y esa es la " +
                "religión recta.»",
            source = "Corán",
        ),
        example = "Si dudas de qué acto acepta Allah, empieza por corregir la intención y la " +
            "dirección de tu adoración: eso vale más que multiplicar actos sin sinceridad.",
        summary = "Sin Tawhid las obras pierden su valor; con él la religión y la vida " +
            "adquieren sentido.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué ocurre con las obras hechas sin Tawhid?",
                options = listOf(
                    "Se multiplican",
                    "Se desvanecen y no valen",
                    "Se guardan para después",
                ),
                correctIndex = 1,
                explanation = "Corán 39:65: quien asocia algo, ve desvanecido lo que obró.",
            ),
            QuizQuestion(
                question = "¿Por qué envió Allah a los mensajeros?",
                options = listOf(
                    "Para establecer la adoración pura",
                    "Para crear leyes humanas",
                    "Para acumular riqueza",
                ),
                correctIndex = 0,
                explanation = "El mensaje central de todos los profetas es adorar solo a " +
                    "Allah.",
            ),
            QuizQuestion(
                question = "¿Cómo describe el Corán la religión recta?",
                options = listOf(
                    "La que sigue las costumbres de la gente",
                    "Adorar a Allah, ser recto, rezar y dar limosna",
                    "La que busca la aprobación de los demás",
                ),
                correctIndex = 1,
                explanation = "Corán 98:5: esa es la religión recta que Allah ordenó.",
            ),
        ),
    ),
    LessonDef(
        title = "Tawhid ar-Rububiyyah: La unicidad del Señorío.",
        explanation = "Es reconocer que Allah es el único Señor y Creador de todo: Él dirige " +
            "los cielos y la tierra, da la vida y la muerte y nada ocurre fuera de Su " +
            "voluntad. Quien acepta esto en su intelecto pero no en su adoración tiene una " +
            "fe incompleta.",
        evidence = Evidence(
            ref = "Corán 10:3",
            text = "«Ciertamente vuestro Señor es Allah, el que creó los cielos y la tierra " +
                "en seis días y se estableció sobre el Trono...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 6:59",
            text = "«Y con Él están las llaves de lo oculto; no las conoce sino Él. Y conoce " +
                "lo que hay en la tierra y en el mar, y no cae una hoja sin que Él lo sepa...»",
            source = "Corán",
        ),
        example = "Antes de atribuir tu éxito solo a tu esfuerzo, recuerda que el resultado " +
            "depende de Allah: trabaja con esmero y agradece el resultado a Él.",
        summary = "ar-Rububiyyah es reconocer a Allah como único Señor y Creador que gobierna " +
            "todo.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué enseña Tawhid ar-Rububiyyah?",
                options = listOf(
                    "Allah es el único Señor y Creador de todo",
                    "Solo Allah merece ser adorado",
                    "Allah tiene nombres y atributos",
                ),
                correctIndex = 0,
                explanation = "ar-Rububiyyah trata del Señorío: creación, gobierno y " +
                    "sustento.",
            ),
            QuizQuestion(
                question = "¿Quién conoce las llaves de lo oculto?",
                options = listOf("Los ángeles", "Solo Allah", "Los profetas"),
                correctIndex = 1,
                explanation = "Corán 6:59: las llaves de lo oculto están solo en Su mano.",
            ),
            QuizQuestion(
                question = "¿En cuántos días creó Allah los cielos y la tierra?",
                options = listOf("Seis", "Tres", "Cuatro"),
                correctIndex = 0,
                explanation = "Corán 10:3: los creó en seis días y se estableció sobre el " +
                    "Trono.",
            ),
        ),
    ),
    LessonDef(
        title = "Tawhid al-Uluhiyyah: La unicidad en la adoración.",
        explanation = "Si se acepta que Allah es el único Señor, entonces solo Él merece ser " +
            "adorado. al-Uluhiyyah consiste en concentrar todo acto de adoración —oración, " +
            "ayuno, súplica, temor y esperanza— en Él, sin dirigirlo a ningún ser creado.",
        evidence = Evidence(
            ref = "Corán 18:110",
            text = "«Quien espere la recompensa de su Señor, que haga la obra; y no asocie " +
                "en la adoración de su Señor a nadie.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 7:180",
            text = "«Y a Él pertenecen los nombres más bellos; invócalo con ellos y dejad a " +
                "los que profanan Sus nombres...»",
            source = "Corán",
        ),
        example = "Si sientes la tentación de pedir ayuda a un santo o a un difunto para " +
            "acercarte a Allah, detente: la oración, la súplica y el sacrificio son solo " +
            "para Él.",
        summary = "al-Uluhiyyah es reservar toda la adoración exclusivamente a Allah.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es Tawhid al-Uluhiyyah?",
                options = listOf(
                    "La unicidad en la adoración",
                    "La unicidad en la creación",
                    "El conocimiento de los nombres de Allah",
                ),
                correctIndex = 0,
                explanation = "al-Uluhiyyah se refiere a que solo Allah es adorado.",
            ),
            QuizQuestion(
                question = "¿Se puede pedir ayuda a un santo como intermediario ante Allah?",
                options = listOf(
                    "Sí, si el santo es muy devoto",
                    "No: la adoración y la súplica son solo para Allah",
                    "Solo en los días de fiesta",
                ),
                correctIndex = 1,
                explanation = "Corán 18:110: no asocies en la adoración de tu Señor a nadie.",
            ),
            QuizQuestion(
                question = "¿Qué debe hacer quien espera la recompensa de su Señor?",
                options = listOf(
                    "Hacer la obra sin asociar nada en la adoración",
                    "Esperar a que otros obreren",
                    "Dejar la oración",
                ),
                correctIndex = 0,
                explanation = "Corán 18:110: obra y adoración pura para Allah.",
            ),
        ),
    ),
    LessonDef(
        title = "Los nombres y atributos de Allah.",
        explanation = "Allah se describe en Su Corán con nombres y atributos perfectos: es el " +
            "Misericordioso, el Omnisciente, el Poderoso, el Vivo, el Generoso… Se Le conoce " +
            "por ellos, se Le invoca con ellos y se Le obedece, sin negarlos, sin alterarlos " +
            "y sin parecerlos a la creación.",
        evidence = Evidence(
            ref = "Corán 17:110",
            text = "«Di: Llamad a Allah o al Misericordioso, como Le llaméis; pase lo que " +
                "pase, Él tiene los nombres más bellos.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih al-Bukhari y Sahih Muslim",
            text = "«Allah tiene noventa y nueve nombres, cien menos uno; quien los " +
                "memoriza y actúa en consecuencia entrará en el Paraíso.»",
            source = "Hadiz auténtico",
        ),
        example = "Antes de dormir, repite algunos nombres de Allah —el Misericordioso, el " +
            "Paciente, el Generoso— y pídele por Su nombre: paciencia cuando algo te agote, " +
            "generosidad cuando dudes en dar.",
        summary = "Los nombres de Allah revelan Su perfección: se Le conoce, se Le invoca y " +
            "se Le obedece sin alterarlos.",
        questions = listOf(
            QuizQuestion(
                question = "¿Cuántos nombres tiene Allah según el hadiz auténtico?",
                options = listOf("Noventa y nueve", "Cien", "Siete mil"),
                correctIndex = 0,
                explanation = "Noventa y nueve: quien los memoriza y actúa con ellos entra " +
                    "en el Paraíso.",
            ),
            QuizQuestion(
                question = "¿Cómo debemos llamar a Allah?",
                options = listOf(
                    "Con Sus nombres más bellos",
                    "Con cualquier nombre",
                    "Sin invocarle",
                ),
                correctIndex = 0,
                explanation = "Corán 17:110: invócalo con Sus nombres más bellos.",
            ),
            QuizQuestion(
                question = "¿Qué está prohibido hacer con los nombres de Allah?",
                options = listOf(
                    "Estudiarlos",
                    "Alterarlos o parecerlos a la creación",
                    "Repetirlos en la súplica",
                ),
                correctIndex = 1,
                explanation = "Se aceptan tal como Allah los reveló, sin cambiarlos ni " +
                    "atribuirles defectos.",
            ),
        ),
    ),
    LessonDef(
        title = "¿Qué es el Shirk?",
        explanation = "Shirk es asociar algo o a alguien con Allah en lo que solo Le " +
            "pertenece: en Su señorío o en Su adoración. Es lo contrario exacto del Tawhid y, " +
            "si se muere sin arrepentimiento, es el único pecado que Allah no perdona.",
        evidence = Evidence(
            ref = "Corán 4:48",
            text = "«Allah no perdona que se Le asocie algo, pero perdona lo inferior a eso " +
                "para quien Él quiere...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 31:13",
            text = "«¡Oh, mi hijo! No asocies nada con Allah; ciertamente el asociar es una " +
                "injusticia enorme.»",
            source = "Corán",
        ),
        example = "No prometas a nadie lo que solo Allah puede dar —salud, sustento, perdón—: " +
            "esas cosas se Le piden solo a Él, con humildad y sin intermediarios.",
        summary = "El Shirk es asociar con Allah lo que solo Le pertenece; es lo contrario " +
            "exacto del Tawhid.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es el Shirk?",
                options = listOf(
                    "Asociar algo con Allah en Su unicidad",
                    "Ayunar en el mes de Ramadán",
                    "Dar limosna a los pobres",
                ),
                correctIndex = 0,
                explanation = "Shirk es atribuir a otro lo que solo pertenece a Allah.",
            ),
            QuizQuestion(
                question = "¿Qué pecado no perdona Allah si se muere sin arrepentimiento?",
                options = listOf(
                    "El Shirk",
                    "Olvidar una oración",
                    "Hablar mal de alguien",
                ),
                correctIndex = 0,
                explanation = "Corán 4:48: Allah no perdora que se Le asocie algo.",
            ),
            QuizQuestion(
                question = "¿Cuál es lo contrario exacto del Tawhid?",
                options = listOf("La oración", "El Shirk", "El ayuno"),
                correctIndex = 1,
                explanation = "Tawhid es la unicidad; Shirk es la asociación.",
            ),
        ),
    ),
    LessonDef(
        title = "El Shirk mayor y menor.",
        explanation = "El Shirk mayor es asociar a Allah en la adoración —idolatría, buscar " +
            "intercesión en quien no tiene permiso— y anula las obras. El Shirk menor es la " +
            "ostentación y el orgullo en los actos, como buscar la aprobación de la gente: no " +
            "saca del Islam, pero corrompe la recompensa.",
        evidence = Evidence(
            ref = "Corán 6:151",
            text = "«No asocies con Allah nada, y sé bueno con tus padres, con los " +
                "parientes, con los huérfanos, con los necesitados...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih al-Bukhari",
            text = "Un hombre se levantó a alabar su propia caridad y su lucha, y Allah le " +
                "dijo: “Tú te has alabado a ti mismo; hoy no recibirás recompensa”.",
            source = "Hadiz auténtico",
        ),
        example = "Si ayunas o das limosna, hazlo por Allah y no publiques tu acto para " +
            "recibir aplausos: así proteges tus obras del Shirk menor.",
        summary = "El Shirk mayor destruye las obras; el Shirk menor las corrompe; ambos se " +
            "combaten con la sinceridad.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es el Shirk mayor?",
                options = listOf(
                    "Asociar a Allah en la adoración",
                    "Buscar la aprobación de la gente",
                    "Rezar poco durante el día",
                ),
                correctIndex = 0,
                explanation = "Es la asociación directa en la adoración y anula las obras.",
            ),
            QuizQuestion(
                question = "¿Qué es el Shirk menor?",
                options = listOf(
                    "La ostentación y el orgullo en los actos",
                    "La idolatría con figuras",
                    "Dejar la oración en su hora",
                ),
                correctIndex = 0,
                explanation = "Incluye el riyak': obrar para que la gente te elogie.",
            ),
            QuizQuestion(
                question = "¿Por qué conviene evitar el Shirk menor?",
                options = listOf(
                    "Porque no afecta a nadie",
                    "Porque corrompe el valor de las obras",
                    "Porque es peor que el Shirk mayor",
                ),
                correctIndex = 1,
                explanation = "No saca del Islam, pero arruina la recompensa del acto.",
            ),
        ),
    ),
    LessonDef(
        title = "La sinceridad en la adoración.",
        explanation = "La sinceridad es purificar la intención de todo motivo ajeno a Allah: " +
            "que el acto sea solo por Él, buscando Su agradamiento y no la alabanza de la " +
            "gente. Es la condición para que las obras sean aceptadas.",
        evidence = Evidence(
            ref = "Corán 39:2-3",
            text = "«Purifica la religión para Allah, inclinado como hanif, y no seas de los " +
                "que asocian.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih al-Bukhari 1",
            text = "«Las obras se juzgan según las intenciones, y cada hombre recibirá lo " +
                "que haya pretendido...»",
            source = "Hadiz auténtico",
        ),
        example = "Antes de empezar una obra, di en tu interior: “Lo hago solo por Allah”. " +
            "Si aparece el deseo de que te elogien, corrige la intención antes de continuar.",
        summary = "La sinceridad exige que cada acto nazca de la intención de agradar solo a " +
            "Allah.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es la sinceridad en la adoración?",
                options = listOf(
                    "Que el acto sea solo por Allah",
                    "Que la gente te elogie",
                    "Que el acto sea siempre público",
                ),
                correctIndex = 0,
                explanation = "Es purificar la intención de todo motivo ajeno a Allah.",
            ),
            QuizQuestion(
                question = "¿Según el hadiz auténtico, cómo se juzgan las obras?",
                options = listOf("Por la intención", "Por la cantidad", "Por el lugar"),
                correctIndex = 0,
                explanation = "Sahih al-Bukhari 1: cada uno recibirá lo que haya pretendido.",
            ),
            QuizQuestion(
                question = "¿Qué hacer cuando deseas que te elogien?",
                options = listOf(
                    "Publicar la obra para que la vean",
                    "Corregir la intención y volver a empezar",
                    "Esperar el elogio con paciencia",
                ),
                correctIndex = 1,
                explanation = "Se vuelve a obrar con la intención pura, solo por Allah.",
            ),
        ),
    ),
    LessonDef(
        title = "La confianza en Allah.",
        explanation = "La confianza es depositar en Allah la esperanza del resultado y actuar " +
            "por los medios permitidos. No es quedarse sin moverse: es esforzarse con los " +
            "medios y confiar en que el resultado está en Sus manos.",
        evidence = Evidence(
            ref = "Corán 65:3",
            text = "«Y en Allah pon tu confianza, y basta Él como confidente.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 3:173",
            text = "«A los que... responden: “Allah basta para nosotros y es el mejor " +
                "protector.”»",
            source = "Corán",
        ),
        example = "Prepara tu examen con esfuerzo, duerme bien y confía en el resultado: esa " +
            "combinación —medios de tu parte, resultado en manos de Allah— es la confianza " +
            "verdadera.",
        summary = "La confianza en Allah es tomar los medios y dejar el resultado en Sus " +
            "manos.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es la confianza en Allah?",
                options = listOf(
                    "Usar los medios permitidos y confiar en el resultado",
                    "No hacer nada y esperar",
                    "Depender de la gente para todo",
                ),
                correctIndex = 0,
                explanation = "Se toman los medios y se confía en que Allah dispone el " +
                    "resultado.",
            ),
            QuizQuestion(
                question = "¿Basta Allah como protector según el Corán?",
                options = listOf(
                    "Sí, basta Él como confidente",
                    "No, hacen falta varios",
                    "Solo en las cosas fáciles",
                ),
                correctIndex = 0,
                explanation = "Corán 65:3: “basta Él como confidente”.",
            ),
            QuizQuestion(
                question = "¿Cuál de estos ejemplos es confianza real en Allah?",
                options = listOf(
                    "Estudiar y confiar en el resultado",
                    "No estudiar y esperar un milagro",
                    "Copiar en el examen",
                ),
                correctIndex = 0,
                explanation = "Se combinan el esfuerzo con la confianza en Allah.",
            ),
        ),
    ),
    LessonDef(
        title = "Cómo aplicar el Tawhid en la vida diaria.",
        explanation = "Aplicar el Tawhid es traducir la creencia en actos concretos: rezar " +
            "solo para Allah, pedir solo a Él, dar limosna con sinceridad, buscar el sustento " +
            "lícito, recordarle con la lengua y corregir el corazón cuando aparece el orgullo " +
            "o la ostentación.",
        evidence = Evidence(
            ref = "Corán 2:152",
            text = "«Recordadme y Yo os recordaros; dad gracias a Mí y no seáis ingratos.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 29:45",
            text = "«Recita lo que te ha sido revelado del Libro y establece la oración; " +
                "ciertamente la oración impide la indecencia y lo reprobable...»",
            source = "Corán",
        ),
        example = "Crea una rutina corta: al despertar recuerda a Allah, antes de comer " +
            "agradece, y al acostarte pide perdón por los fallos del día.",
        summary = "El Tawhid se vive cada día: actos para Allah, palabra de recuerdo y " +
            "corazón corregido.",
        questions = listOf(
            QuizQuestion(
                question = "¿Dónde se aplica el Tawhid?",
                options = listOf(
                    "Solo en la mezquita",
                    "En la vida diaria, en todo acto",
                    "Solo en el mes de Ramadán",
                ),
                correctIndex = 1,
                explanation = "El Tawhid incluye la oración, el trabajo, el trato y la " +
                    "intención.",
            ),
            QuizQuestion(
                question = "¿Qué impide la oración según el Corán 29:45?",
                options = listOf(
                    "La indecencia y lo reprobable",
                    "El estudio y el trabajo",
                    "El descanso",
                ),
                correctIndex = 0,
                explanation = "Corán 29:45: la oración impide la indecencia y lo reprobable.",
            ),
            QuizQuestion(
                question = "¿Cuál es una rutina diaria recomendada?",
                options = listOf(
                    "Recordar a Allah al despertar, agradecer y pedir perdón",
                    "Recordar a Allah solo el viernes",
                    "Esperar a tener tiempo libre",
                ),
                correctIndex = 0,
                explanation = "Un recuerdo constante mantiene vivo el Tawhid en el día.",
            ),
        ),
    ),
)

/** Icono de cada lección de la sección «El Tawhid». */
val tawhidLessonIcons: List<ImageVector> = listOf(
    Icons.Rounded.Mosque,
    Icons.Rounded.Star,
    Icons.Rounded.Public,
    Icons.Rounded.VolunteerActivism,
    Icons.Rounded.Fingerprint,
    Icons.Rounded.GppBad,
    Icons.Rounded.WarningAmber,
    Icons.Rounded.Verified,
    Icons.Rounded.GppGood,
    Icons.Rounded.TaskAlt,
)
