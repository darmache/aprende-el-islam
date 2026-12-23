package com.islam.paratodos.ui

import androidx.annotation.StringRes
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AccessTime
import androidx.compose.material.icons.rounded.Campaign
import androidx.compose.material.icons.rounded.Checklist
import androidx.compose.material.icons.rounded.Flight
import androidx.compose.material.icons.rounded.FormatListNumbered
import androidx.compose.material.icons.rounded.Map
import androidx.compose.material.icons.rounded.Mic
import androidx.compose.material.icons.rounded.NoMeals
import androidx.compose.material.icons.rounded.Payments
import androidx.compose.material.icons.rounded.Redeem
import androidx.compose.material.icons.rounded.Rule
import androidx.compose.material.icons.rounded.Savings
import androidx.compose.material.icons.rounded.Schedule
import androidx.compose.material.icons.rounded.TravelExplore
import androidx.compose.material.icons.rounded.WbSunny
import androidx.compose.ui.graphics.vector.ImageVector
import com.islam.paratodos.R

/**
 * Contenido de la sección «Los cinco pilares del Islam».
 * Español, con evidencia del Corán (sura y aleya) y de hadices
 * auténticos (Sahih Muslim). Sin hadices débiles ni citas inventadas,
 * y sin repetir las evidencias de las secciones anteriores.
 */

/** Rango de lecciones que pertenecen a cada pilar dentro de [pillarLessons]. */
data class PillarDef(
    @StringRes val titleRes: Int,
    val icon: ImageVector,
    val lessonRange: IntRange,
)

/** Los cinco pilares, en el orden establecido. */
val pillarGroups: List<PillarDef> = listOf(
    PillarDef(R.string.pillar_shahada, Icons.Rounded.Campaign, 0..1),
    PillarDef(R.string.pillar_salah, Icons.Rounded.AccessTime, 2..3),
    PillarDef(R.string.pillar_zakat, Icons.Rounded.Payments, 4..5),
    PillarDef(R.string.pillar_sawm, Icons.Rounded.WbSunny, 6..7),
    PillarDef(R.string.pillar_hajj, Icons.Rounded.Flight, 8..9),
)

val pillarLessons: List<LessonDef> = listOf(
    /* ---------------- La Shahada ---------------- */
    LessonDef(
        title = "El significado de la Shahada.",
        explanation = "La Shahada es la testificación de fe: «Atestiguo que no hay dios sino " +
            "Allah, y atestiguo que Muhammad es el mensajero de Allah». Es la puerta de entrada " +
            "al Islam y el fundamento sobre el que se construyen los demás pilares: primero se " +
            "reconoce la verdad y luego se actúa en consecuencia.",
        evidence = Evidence(
            ref = "Corán 61:11",
            text = "«Creed en Allah y en Su mensajero y en la luz que os hemos revelado; que " +
                "Allah está bien informado de lo que hacéis.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 48:29",
            text = "«Muhammad es el mensajero de Allah; y los que están con él son duros con " +
                "los incrédulos, misericordiosos entre sí...»",
            source = "Corán",
        ),
        example = "Pronuncia la Shahada sabiendo lo que significa y deja que tus actos " +
            "diarios la confirmen: eso vale más que repetirla sin entenderla.",
        summary = "La Shahada es testificar que solo Allah es Dios y que Muhammad ﷺ es Su " +
            "mensajero.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué se atestigua en la Shahada?",
                options = listOf(
                    "Que Muhammad es el mensajero de Allah",
                    "Que solo Allah es Dios y que Muhammad es Su mensajero",
                    "Que los profetas son dioses",
                ),
                correctIndex = 1,
                explanation = "Se atestiguan las dos partes: la unicidad de Allah y la " +
                    "mensajería de Muhammad ﷺ.",
            ),
            QuizQuestion(
                question = "¿Qué lugar ocupa la Shahada en el Islam?",
                options = listOf(
                    "Es solo una costumbre sin importancia",
                    "Es la puerta de entrada y el fundamento",
                    "Solo se dice una vez en la vida",
                ),
                correctIndex = 1,
                explanation = "Sobre ella se construyen los demás pilares de la religión.",
            ),
            QuizQuestion(
                question = "¿Qué da valor pleno a la Shahada?",
                options = listOf(
                    "Decirla rápido",
                    "Decirla ante los demás",
                    "Pronunciarla con conocimiento y confirmarla con las obras",
                ),
                correctIndex = 2,
                explanation = "Se requiere conocimiento, certeza y coherencia con los actos.",
            ),
        ),
    ),
    LessonDef(
        title = "Las condiciones de la Shahada.",
        explanation = "Para que la Shahada sea aceptada debe cumplir condiciones: conocer su " +
            "significado, tener certeza de su verdad, aceptarla con el corazón, pronunciarla " +
            "con la lengua, someterse a lo que implica y hacerlo con sinceridad, sin " +
            "ostentación.",
        evidence = Evidence(
            ref = "Corán 3:64",
            text = "«Di: ¡Oh, gente del Libro! Venid a una palabra común entre nosotros y " +
                "vosotros: que no adoremos sino a Allah, y no Le asociemos nada...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 10:104",
            text = "«Di: ¡Oh, gente! Soy el mensajero de Allah para vosotros todos... creed " +
                "en Allah y en Su mensajero, el profeta iletrado, que cree en Allah y en Sus " +
                "palabras, y seguidle.»",
            source = "Corán",
        ),
        example = "Si alguien te pregunta qué significa la Shahada, explícasela con tus " +
            "palabras: si puedes explicarla, es que la entiendes.",
        summary = "La Shahada se acepta con conocimiento, certeza, aceptación, sumisión y " +
            "sinceridad.",
        questions = listOf(
            QuizQuestion(
                question = "¿Cuál de estas es una condición de la Shahada?",
                options = listOf(
                    "Pronunciarla ante mucha gente",
                    "Conocer su significado",
                    "Repetirla muchas veces seguidas",
                ),
                correctIndex = 1,
                explanation = "Sin conocimiento y certeza la testificación pierde su sentido.",
            ),
            QuizQuestion(
                question = "¿Qué debe acompañar a la Shahada?",
                options = listOf(
                    "La aceptación en el corazón y la sumisión en los actos",
                    "La ostentación ante los demás",
                    "El silencio y no contarla a nadie",
                ),
                correctIndex = 0,
                explanation = "Se confiesa con la lengua y se confirma con las obras.",
            ),
            QuizQuestion(
                question = "¿Cuántas partes tiene la Shahada?",
                options = listOf(
                    "Una sola",
                    "Dos: la unicidad de Allah y la mensajería",
                    "Cinco, como los pilares",
                ),
                correctIndex = 1,
                explanation = "Primero se testifica la unicidad de Allah y luego la " +
                    "mensajería de Muhammad ﷺ.",
            ),
        ),
    ),
    /* ---------------- La oración ---------------- */
    LessonDef(
        title = "La importancia de las cinco oraciones.",
        explanation = "Las cinco oraciones diarias son el segundo pilar y el vínculo directo " +
            "del creyente con Allah. Se ofrecen en horarios fijos a lo largo del día, ordenan " +
            "la vida, purifican el recuerdo y mantienen viva la relación con el Creador.",
        evidence = Evidence(
            ref = "Corán 11:114",
            text = "«Y establece la oración en los dos extremos del día y en las partes de la " +
                "noche...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 4:103",
            text = "«Ciertamente la oración para los creyentes es un decreto en tiempo " +
                "señalado.»",
            source = "Corán",
        ),
        example = "Marca en tu teléfono las cinco horas y trata cada oración como una cita " +
            "con Allah: si te retrasas, compensa con las oraciones voluntarias.",
        summary = "Las cinco oraciones son el vínculo fijo y diario del musulmán con su " +
            "Señor.",
        questions = listOf(
            QuizQuestion(
                question = "¿Cuántas oraciones obligatorias hay cada día?",
                options = listOf("Tres", "Cinco", "Siete"),
                correctIndex = 1,
                explanation = "Fajr, Zuhr, Asr, Maghrib e Isha.",
            ),
            QuizQuestion(
                question = "¿Qué dice el Corán sobre la oración?",
                options = listOf(
                    "Que es un decreto en tiempo señalado",
                    "Que es opcional",
                    "Que solo se reza de noche",
                ),
                correctIndex = 0,
                explanation = "Corán 4:103: tiene un tiempo fijado por Allah.",
            ),
            QuizQuestion(
                question = "¿Por qué importa rezar en su hora?",
                options = listOf(
                    "Porque da prestigio ante la gente",
                    "Porque obliga a los demás a rezar",
                    "Porque ordena el día y mantiene vivo el recuerdo de Allah",
                ),
                correctIndex = 2,
                explanation = "La oración ordena la jornada y mantiene presente a Allah.",
            ),
        ),
    ),
    LessonDef(
        title = "Las obligaciones de la oración.",
        explanation = "La oración tiene obligaciones externas e internas: la purificación, " +
            "mirar a la qibla, pronunciar el takbir de apertura, mantener las posturas —de " +
            "pie, inclinado, postrado—, recitar el Corán y el tashahhud antes de terminar. " +
            "Quien las descuida, su oración queda incompleta.",
        evidence = Evidence(
            ref = "Corán 5:6",
            text = "«...cuando os pongáis en pie para rezar, lavaos las manos hasta las " +
                "muñecas...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih Muslim",
            text = "«La pureza es la mitad de la fe, y “Alabado sea Allah” llena la balanza...»",
            source = "Hadiz auténtico",
        ),
        example = "Antes de entrar en la oración, revisa tres cosas: purificación, dirección " +
            "de la qibla y la hora. Después, céntrate en cada postura sin prisa.",
        summary = "La oración se acepta con sus obligaciones: purificación, dirección, " +
            "posturas y concentración.",
        questions = listOf(
            QuizQuestion(
                question = "¿Cuál de estas es una obligación de la oración?",
                options = listOf(
                    "La purificación antes de rezar",
                    "Rezar siempre en voz alta",
                    "Rezar descalzo",
                ),
                correctIndex = 0,
                explanation = "Sin purificación no se acepta la oración.",
            ),
            QuizQuestion(
                question = "¿Qué es el tashahhud?",
                options = listOf(
                    "El takbir de apertura",
                    "La recitación que se hace antes de terminar la oración",
                    "La recitación al iniciar cada unidad",
                ),
                correctIndex = 1,
                explanation = "Se recita sentado, antes de dar el saludo final.",
            ),
            QuizQuestion(
                question = "¿Qué dice el hadiz auténtico sobre la pureza?",
                options = listOf(
                    "Que es opcional",
                    "Que no tiene importancia",
                    "Que es la mitad de la fe",
                ),
                correctIndex = 2,
                explanation = "Sahih Muslim: la pureza forma parte de la fe.",
            ),
        ),
    ),
    /* ---------------- El Zakat ---------------- */
    LessonDef(
        title = "¿Qué es el Zakat?",
        explanation = "El Zakat es la limosna obligatoria: una parte de la riqueza que " +
            "supera el umbral (nisab) y alcanza un año lunar, que se entrega a quienes tienen " +
            "derecho. Purifica la riqueza, protege al pobre y reparte el bienestar en la " +
            "sociedad.",
        evidence = Evidence(
            ref = "Corán 9:103",
            text = "«Toma de sus riquezas una limosna con la que les purifiques y les " +
                "bendigas...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih Muslim",
            text = "«Cuando muere una persona, se interrumpen sus obras salvo tres: limosna " +
                "que perdura, conocimiento del que se benefician e hijo que pide por él.»",
            source = "Hadiz auténtico",
        ),
        example = "Anota el día en que tus ahorros cumplen un año lunar y aparta el 2,5% para " +
            "entregarlo: así el Zakat no se te olvida.",
        summary = "El Zakat es un derecho de los pobres sobre la riqueza de quien posee más " +
            "de lo necesario.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es el Zakat?",
                options = listOf(
                    "Una oración voluntaria",
                    "Una limosna obligatoria de la riqueza",
                    "Un sacrificio de animales",
                ),
                correctIndex = 1,
                explanation = "Es el tercer pilar: una parte fija de la riqueza calificada.",
            ),
            QuizQuestion(
                question = "¿Qué purifica el Zakat según el Corán?",
                options = listOf(
                    "Solo las manos del que da",
                    "La riqueza y a quien la da",
                    "El dinero de los demás",
                ),
                correctIndex = 1,
                explanation = "Corán 9:103: “con la que les purifiques y les bendigas”.",
            ),
            QuizQuestion(
                question = "¿Qué obra sigue contando tras la muerte?",
                options = listOf(
                    "La limosna que perdura",
                    "El aplauso de la gente",
                    "El dinero guardado sin gastar",
                ),
                correctIndex = 0,
                explanation = "Sahih Muslim: la limosna perdura en la recompensa.",
            ),
        ),
    ),
    LessonDef(
        title = "¿Quién debe pagar y recibir el Zakat?",
        explanation = "Debe pagar quien posee el nisab durante un año lunar, siendo mayor de " +
            "edad y dueño de su riqueza. Tiene derecho a recibirlo ocho categorías: pobres, " +
            "necesitados, recaudadores, reconciliadores, cautivos, endeudados, en el camino " +
            "de Allah y viajeros.",
        evidence = Evidence(
            ref = "Corán 9:60",
            text = "«El limosna es solo para los pobres, los necesitados, los recaudadores, " +
                "los que reconcilian, los cautivos, los endeudados, en el camino de Allah y el " +
                "viajero...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:267",
            text = "«¡Oh, creyentes! Dad de las cosas buenas que habéis ganado y de lo que " +
                "hemos hecho brotar para vosotros de la tierra...»",
            source = "Corán",
        ),
        example = "Antes de entregar tu Zakat, verifica a quién la das: no es válido destinarla " +
            "a gastos propios ni a quien no corresponde según el Corán.",
        summary = "Hay condiciones para pagar y ocho categorías reconocidas para recibir.",
        questions = listOf(
            QuizQuestion(
                question = "¿A quién se puede dar el Zakat?",
                options = listOf(
                    "A las ocho categorías del Corán",
                    "A cualquier persona que pidan",
                    "Solo a la familia directa",
                ),
                correctIndex = 0,
                explanation = "Corán 9:60 lista las categorías con derecho.",
            ),
            QuizQuestion(
                question = "¿Qué es el nisab?",
                options = listOf(
                    "La cantidad máxima que se puede tener",
                    "El mínimo de riqueza que obliga a pagar Zakat",
                    "El diezmo de la cosecha",
                ),
                correctIndex = 1,
                explanation = "Es el umbral a partir del cual se debe la limosna.",
            ),
            QuizQuestion(
                question = "¿Quién no está obligado a pagar Zakat?",
                options = listOf(
                    "Quien posee el nisab durante un año",
                    "Quien no llega al nisab",
                    "Quien tiene ahorros y negocios",
                ),
                correctIndex = 1,
                explanation = "Sin llegar al nisab no nace la obligación.",
            ),
        ),
    ),
    /* ---------------- El ayuno ---------------- */
    LessonDef(
        title = "El ayuno del mes de Ramadán.",
        explanation = "Ayunar en Ramadán es abstenerse de comer, beber y de todo aquello que " +
            "invalida el ayuno, desde el alba hasta la puesta del sol, por orden de Allah. Es " +
            "un pilar obligatorio para el musulmán sano que está en su lugar.",
        evidence = Evidence(
            ref = "Corán 2:183",
            text = "«¡Oh, creyentes! Se os prescribe el ayuno, como se lo prescribió a quienes " +
                "vivieron antes de vosotros, para que alcancéis la piedad.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:185",
            text = "«...para que contéis los días, y para que el que esté enfermo o de viaje " +
                "ayune el mismo número de días...»",
            source = "Corán",
        ),
        example = "Prepara tu Ramadán con antelación: ajusta el horario de sueño, planifica " +
            "las comidas y fija una tarea de recuerdo diaria.",
        summary = "El ayuno de Ramadán es obligatorio y su objetivo es alcanzar la piedad.",
        questions = listOf(
            QuizQuestion(
                question = "¿Desde cuándo hasta cuándo dura el ayuno diario?",
                options = listOf(
                    "Del alba a la puesta del sol",
                    "Todo el día sin límite",
                    "Solo durante la noche",
                ),
                correctIndex = 0,
                explanation = "Se ayuna hasta la noche, como indica el Corán 2:187.",
            ),
            QuizQuestion(
                question = "¿Quién puede suspender el ayuno?",
                options = listOf(
                    "Cualquier persona sin motivo",
                    "El enfermo y el viajero",
                    "Solo los niños",
                ),
                correctIndex = 1,
                explanation = "El Corán permite posponerlo a enfermos y viajeros.",
            ),
            QuizQuestion(
                question = "¿Cuál es el objetivo del ayuno según el Corán?",
                options = listOf(
                    "Alcanzar la piedad",
                    "Demostrar fuerza física",
                    "Adelgazar rápidamente",
                ),
                correctIndex = 0,
                explanation = "Corán 2:183: “para que alcancéis la piedad”.",
            ),
        ),
    ),
    LessonDef(
        title = "Las normas y los beneficios del ayuno.",
        explanation = "El ayuno tiene normas: comenzar con intención, no comer ni beber " +
            "durante el día, evitar con la lengua y las manos lo ilícito, y romperlo con fe. " +
            "Sus beneficios son la disciplina, la empatía con el necesitado, la purificación " +
            "y el acercamiento a Allah.",
        evidence = Evidence(
            ref = "Corán 2:187",
            text = "«...comed y bebed hasta que se distinga para vosotros el hilo blanco del " +
                "negro por la claridad de la aurora; luego cumplid el ayuno hasta la noche...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:184",
            text = "«(Ayunad) un número de días. Quien de vosotros esté enfermo o de viaje, " +
                "que ayune otro número igual...»",
            source = "Corán",
        ),
        example = "Si algo te incomoda durante el día —hambre, sed, cansancio—, recuerda al " +
            "necesitado que vive así todo el año: la molestia se convierte en gratitud.",
        summary = "El ayuno se cumple con normas claras y aporta beneficios espirituales y " +
            "humanos.",
        questions = listOf(
            QuizQuestion(
                question = "¿Cómo se debe romper el ayuno?",
                options = listOf(
                    "Con fe y agradeciendo a Allah",
                    "Con una gran abundancia de comida",
                    "Sin orar el Maghrib",
                ),
                correctIndex = 0,
                explanation = "Se rompe con dátiles o agua si es posible, y con gratitud.",
            ),
            QuizQuestion(
                question = "¿Qué invalida el ayuno a sabiendas?",
                options = listOf(
                    "Trabajar durante el día",
                    "Comer o beber",
                    "Hablar con calma",
                ),
                correctIndex = 1,
                explanation = "Comer o beber a sabiendas anula el ayuno de ese día.",
            ),
            QuizQuestion(
                question = "¿Qué beneficio trae ayunar?",
                options = listOf(
                    "Ninguno, es solo pasar hambre",
                    "Disciplina y empatía con el necesitado",
                    "Demostrar riqueza",
                ),
                correctIndex = 1,
                explanation = "El ayuno disciplina el alma y genera empatía.",
            ),
        ),
    ),
    /* ---------------- El Hajj ---------------- */
    LessonDef(
        title = "¿Qué es el Hajj?",
        explanation = "El Hajj es la peregrinación a la Casa Sagrada de Allah en La Meca, en " +
            "los meses señalados, y es un pilar obligatorio para quien tiene los medios " +
            "físicos y económicos. Es el mayor acto de reunión de la comunidad musulmana ante " +
            "Allah.",
        evidence = Evidence(
            ref = "Corán 3:97",
            text = "«...la Casa es un signo para los hombres, y en ella hay una prueba " +
                "evidente: en ella hay huellas evidentes...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 22:28",
            text = "«...para que atestiguen los beneficios para ellos y recuerden el nombre de " +
                "Allah en los días conocidos...»",
            source = "Corán",
        ),
        example = "Si aún no puedes hacer Hajj, empieza por el Umrah y ahorra con una meta " +
            "anual: el Hajj es un derecho que se prepara con tiempo.",
        summary = "El Hajj es la peregrinación a La Meca, obligatorio para quien puede " +
            "costearlo.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es el Hajj?",
                options = listOf(
                    "La peregrinación a la Casa Sagrada",
                    "El ayuno de Ramadán",
                    "La oración del viernes",
                ),
                correctIndex = 0,
                explanation = "Es el quinto pilar, en La Meca.",
            ),
            QuizQuestion(
                question = "¿Para quién es obligatorio el Hajj?",
                options = listOf(
                    "Para todos sin excepción",
                    "Para quien tiene medios físicos y económicos",
                    "Solo para los ancianos",
                ),
                correctIndex = 1,
                explanation = "Allah no carga a nadie por encima de sus medios.",
            ),
            QuizQuestion(
                question = "¿En qué ciudad se realiza el Hajj?",
                options = listOf(
                    "En Medina",
                    "En Jerusalén",
                    "En La Meca",
                ),
                correctIndex = 2,
                explanation = "Alrededor de la Casa (la Kaaba) en La Meca.",
            ),
        ),
    ),
    LessonDef(
        title = "Las condiciones y los rituales del Hajj.",
        explanation = "El Hajj exige condiciones: intención y estado de sacralidad (ihram), " +
            "purificación y vestidura sencilla para los hombres. Sus rituales incluyen el " +
            "tawaf alrededor de la Kaaba, el sa'i entre Safa y Marwa, la estación en Arafah, " +
            "Muzdalifah y Mina, y el sacrificio.",
        evidence = Evidence(
            ref = "Corán 2:197",
            text = "«La peregrinación es en los meses señalados. Quien en ellos se haya " +
                "entregado al peregrinaje, que no se lave, ni se corte el cabello, ni se " +
                "despeine hasta terminar...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:158",
            text = "«Ciertamente Safa y Marwa son uno de los signos de Allah...»",
            source = "Corán",
        ),
        example = "Aprende los pasos del Hajj antes de viajar: el día en Arafah es el centro " +
            "de todo el Hajj, y llegar sin preparación cuesta muy caro.",
        summary = "El Hajj tiene condiciones para entrar en sacralidad y rituales fijos hasta " +
            "el final.",
        questions = listOf(
            QuizQuestion(
                question = "¿Qué es el ihram?",
                options = listOf(
                    "La intención y el estado de sacralidad",
                    "Una oración obligatoria",
                    "El sacrificio final",
                ),
                correctIndex = 0,
                explanation = "Es entrar en el estado de peregrino con intención y vestidura.",
            ),
            QuizQuestion(
                question = "¿Qué se hace el día de Arafah?",
                options = listOf(
                    "El tawaf alrededor de la Kaaba",
                    "Permanecer en oración y súplica",
                    "El sa'i entre Safa y Marwa",
                ),
                correctIndex = 1,
                explanation = "La estación en Arafah es el centro del Hajj.",
            ),
            QuizQuestion(
                question = "¿Qué es el sa'i?",
                options = listOf(
                    "Arrojar las piedras en Mina",
                    "Rodear la Kaaba siete veces",
                    "Andar entre Safa y Marwa",
                ),
                correctIndex = 2,
                explanation = "Se recorre siete veces entre ambas montañas.",
            ),
        ),
    ),
)

/** Icono de cada lección de la sección «Los pilares del Islam». */
val pillarLessonIcons: List<ImageVector> = listOf(
    Icons.Rounded.Mic,
    Icons.Rounded.Checklist,
    Icons.Rounded.Schedule,
    Icons.Rounded.FormatListNumbered,
    Icons.Rounded.Payments,
    Icons.Rounded.Redeem,
    Icons.Rounded.NoMeals,
    Icons.Rounded.Rule,
    Icons.Rounded.Map,
    Icons.Rounded.TravelExplore,
)
