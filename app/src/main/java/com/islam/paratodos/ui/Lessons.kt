package com.islam.paratodos.ui

/**
 * Contenido de las lecciones de la sección «¿Qué es el Islam?».
 * Texto en español, con evidencia del Corán y de hadices auténticos
 * (Sahih al-Bukhari / Sahih Muslim). Sin hadices débiles.
 */

data class Evidence(
    /** Referencia, por ejemplo «Corán 3:19» o «Sahih al-Bukhari 13». */
    val ref: String,
    /** Texto de la evidencia. */
    val text: String,
    /** Fuente: «Corán» o «Hadiz auténtico». */
    val source: String,
)

/** Pregunta de repaso al final de una lección. */
data class QuizQuestion(
    /** Enunciado de la pregunta. */
    val question: String,
    /** Opciones de respuesta (una de ellas es la correcta). */
    val options: List<String>,
    /** Índice de la opción correcta dentro de [options]. */
    val correctIndex: Int,
    /** Corrección breve que se muestra tras responder. */
    val explanation: String,
)

data class LessonDef(
    val title: String,
    val explanation: String,
    val evidence: Evidence,
    val secondEvidence: Evidence? = null,
    val example: String? = null,
    val summary: String,
    /** Tres preguntas de repaso con su corrección (opcional). */
    val questions: List<QuizQuestion> = emptyList(),
)

val islamLessons: List<LessonDef> = listOf(
    LessonDef(
        title = "¿Qué es el Islam?",
        explanation = "El Islam significa «sumisión y entrega a Allah». " +
            "Es aceptar que solo Él merece ser adorado, seguir la guía de Sus mensajeros " +
            "y vivir de acuerdo con Sus leyes. No es una religión nueva: es la misma guía " +
            "que trajeron todos los profetas, culminada con la revelación final al profeta " +
            "Muhammad ﷺ.",
        evidence = Evidence(
            ref = "Corán 3:19",
            text = "«En verdad, la religión ante Allah es el Islam.»",
            source = "Corán",
        ),
        example = "Cuando rezas o ayunas, no lo haces por costumbre ni para mostrarlo: " +
            "lo haces porque te has entregado a Allah y obedeces Su orden.",
        summary = "El Islam es entregarse a Allah, creer en Sus mensajeros y obrar según Su guía.",
    ),
    LessonDef(
        title = "¿Quién es Allah?",
        explanation = "Allah es el único Dios verdadero: no tiene socios, no engendró ni fue " +
            "engendrado, y nada se Le asemeja. Es el Creador y Sostenedor de todo, omnisciente, " +
            "misericordioso y justo. Por eso el Islam rechaza cualquier imagen o representación " +
            "de Allah: se Le adora con el corazón y no con figuras.",
        evidence = Evidence(
            ref = "Corán 112:1-4",
            text = "«Di: Él es Allah, Único. Allah, el Eterno. No engendró ni fue engendrado, " +
                "y no hay nadie semejante a Él.»",
            source = "Corán",
        ),
        example = "Cada cosa que existe —tu cuerpo, las estrellas, las estaciones— tiene un " +
            "Creador que la hizo con propósito. Reconocer eso es el primer paso para conocer a Allah.",
        summary = "Allah es Único, Creador de todo y semejante a nada; se Le adora sin intermediarios.",
    ),
    LessonDef(
        title = "¿Cuál es el propósito de la vida?",
        explanation = "El propósito de nuestra existencia es conocer a Allah y adorarle. " +
            "La adoración no se limita a los actos rituales: incluye toda acción recta hecha " +
            "con la intención correcta, como trabajar con honestidad, cuidar de la familia " +
            "o ayudar al necesitado.",
        evidence = Evidence(
            ref = "Corán 51:56",
            text = "«No he creado a los genios y a los hombres sino para que Me adoren.»",
            source = "Corán",
        ),
        example = "Dedicar unos minutos cada día a recordar a Allah —en la oración, en la " +
            "lectura del Corán y en la súplica— da sentido y paz a la jornada.",
        summary = "Vivimos para conocer y adorar a Allah en todo momento y en todo acto.",
    ),
    LessonDef(
        title = "¿Qué significa ser musulmán?",
        explanation = "Musulmán es quien se somete a Allah y a Su mensajero: cree con el corazón, " +
            "lo confiesa con la lengua y lo confirma con las obras. Por eso el Islam habla de " +
            "niveles de fe que crecen con la constancia y la práctica.",
        evidence = Evidence(
            ref = "Corán 49:14",
            text = "«Los beduinos dicen: “Creemos”. Di: “No habéis creído; más decid: " +
                "“Nos hemos sometido (islam)”».»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih al-Bukhari · Kitab al-Iman",
            text = "«El Islam se construye sobre cinco cosas: testificar que no hay dios " +
                "sino Allah y que Muhammad es Su mensajero, establecer la oración, dar la " +
                "limosna obligatoria, hacer el peregrinaje y ayunar en Ramadán.»",
            source = "Hadiz auténtico",
        ),
        example = "Tu comportamiento diario —cómo hablas, cómo tratas a tu familia, qué haces " +
            "con tu dinero— debe ser coherente con lo que crees.",
        summary = "Ser musulmán es creer, confesar y obrar según la sumisión a Allah.",
    ),
    LessonDef(
        title = "¿Qué es la Shahada?",
        explanation = "La Shahada es la testificación de fe: «Atestiguo que no hay dios sino " +
            "Allah, y atestiguo que Muhammad es el mensajero de Allah». Es la puerta de entrada " +
            "al Islam, y se pronuncia con conocimiento, certeza y sinceridad.",
        evidence = Evidence(
            ref = "Corán 3:18",
            text = "«Allah atestigua que no hay dios sino Él...»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih Muslim · Kitab al-Iman",
            text = "«La llave del Paraíso es “no hay dios sino Allah”.»",
            source = "Hadiz auténtico",
        ),
        example = "Pronunciar la Shahada implica actuar en consecuencia: rezar, buscar lo lícito " +
            "y corregirte cuando te equivocas.",
        summary = "La Shahada es la confesión sincera de que solo Allah es Dios y que " +
            "Muhammad ﷺ es Su mensajero.",
    ),
    LessonDef(
        title = "El mensaje de los profetas.",
        explanation = "Todos los profetas —Noé, Abraham, Moisés, Jesús y Muhammad ﷺ— trajeron " +
            "el mismo mensaje: adorar solo a Allah, no asociarle nada ni a nadie y obedecer al " +
            "mensajero de su tiempo. Las leyes pueden variar según la época, pero el núcleo " +
            "del mensaje es idéntico.",
        evidence = Evidence(
            ref = "Corán 42:13",
            text = "«Él os ha prescripto la misma religión que recomendó a Noé...»",
            source = "Corán",
        ),
        example = "Cuando leas la historia de los profetas, busca ese hilo común: la invitación " +
            "a la adoración pura y la paciencia ante la oposición.",
        summary = "Un solo mensaje desde Adán hasta Muhammad ﷺ: adorar a Allah en soledad.",
    ),
    LessonDef(
        title = "El Islam y la misericordia.",
        explanation = "El Islam se construye sobre la misericordia: de Allah hacia Sus criaturas " +
            "y de las personas entre sí. Perdonar, ayudar y tratar con gentileza no son detalles: " +
            "son actos de adoración que elevan al creyente.",
        evidence = Evidence(
            ref = "Corán 21:107",
            text = "«No te he enviado sino como misericordia para los mundos.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih al-Bukhari 13",
            text = "«Ninguno de vosotros cree hasta que ame a su hermano lo que se ama a sí mismo.»",
            source = "Hadiz auténtico",
        ),
        example = "Si alguien te falla, elige perdonar y hablar con calma; ese gesto fortalece " +
            "la familia y la comunidad.",
        summary = "La misericordia es la señal del verdadero creyente, en el trato y en la palabra.",
    ),
    LessonDef(
        title = "El Islam y la justicia.",
        explanation = "El Islam ordena la justicia en todo: en el juicio, en el trato familiar, " +
            "en el trabajo y en el propio carácter. Ser justo no depende de quién tengas delante, " +
            "ni siquiera cuando la verdad va en tu contra.",
        evidence = Evidence(
            ref = "Corán 4:135",
            text = "«¡Oh, creed! Sed rectores en la justicia, testigos por Allah, aunque sea " +
                "contra vosotros mismos, vuestros padres o vuestros parientes.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 16:90",
            text = "«Allah os ordena la justicia, la bondad y dar a los parientes...»",
            source = "Corán",
        ),
        example = "Reparte con equidad en casa, cobra y paga lo justo y no escondas un error " +
            "por amistad.",
        summary = "La justicia es obligatoria siempre, incluso cuando te perjudica.",
    ),
    LessonDef(
        title = "La relación entre el ser humano y Allah.",
        explanation = "Allah está cercano a cada persona: escucha, ve y responde a quien Le llama. " +
            "Esa relación se cultiva con la oración, la súplica, la gratitud y el arrepentimiento " +
            "sincero; no necesita intermediarios ni lugares especiales.",
        evidence = Evidence(
            ref = "Corán 2:186",
            text = "«Y cuando Mis siervos te pregunten por Mí, yo estoy cerca: respondo a la " +
                "llamada de quien Me llama cuando Me llama.»",
            source = "Corán",
        ),
        example = "Haz una súplica sincera cada día, en cualquier lugar y momento, con humildad " +
            "y esperanza en la respuesta de Allah.",
        summary = "Allah está cerca: acércate a Él con la oración, la súplica y la gratitud.",
    ),
    LessonDef(
        title = "¿Cómo convertirse al Islam?",
        explanation = "Convertirse al Islam es sencillo: entender lo que implica la Shahada, " +
            "pronunciarla con convicción y empezar a cumplir los pilares poco a poco. " +
            "El arrepentimiento sincero es siempre aceptado, sin importar el pasado.",
        evidence = Evidence(
            ref = "Corán 47:19",
            text = "«Y sabe que no hay dios sino Allah, y pide perdón por tu pecado.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Sahih al-Bukhari 6683",
            text = "Un hombre mató a noventa y nueve personas y, al buscar sinceramente el " +
                "arrepentimiento, Allah aceptó su vuelta a Él.",
            source = "Hadiz auténtico",
        ),
        example = "Da el primer paso hoy: pronuncia la Shahada con entendimiento, purifícate " +
            "y aprende los pilares paso a paso, sin prisa pero con constancia.",
        summary = "Convertirse es un acto de sinceridad: reconocer la verdad, arrepentirse y " +
            "empezar de nuevo con Allah.",
    ),
)

/**
 * Progreso del usuario guardado localmente (SharedPreferences).
 * Funciona sin conexión; id = sección * 100 + lección.
 */
object LessonStore {
    private const val PREFS = "islam_para_todos_progress"
    private const val KEY_LANGUAGE = "lesson_language"

    fun lessonId(sectionIndex: Int, lessonIndex: Int): Int = sectionIndex * 100 + lessonIndex

    private fun prefs(context: android.content.Context) =
        context.getSharedPreferences(PREFS, android.content.Context.MODE_PRIVATE)

    /** Idioma elegido para leer el contenido de las lecciones. */
    fun lessonLanguage(context: android.content.Context): com.islam.paratodos.ui.lessons.LessonLang =
        com.islam.paratodos.ui.lessons.LessonLang.from(
            prefs(context).getString(KEY_LANGUAGE, null),
        )

    fun setLessonLanguage(
        context: android.content.Context,
        lang: com.islam.paratodos.ui.lessons.LessonLang,
    ) {
        prefs(context).edit().putString(KEY_LANGUAGE, lang.code).apply()
    }

    private fun readIds(context: android.content.Context, key: String): Set<Int> =
        prefs(context).getStringSet(key, emptySet())
            ?.mapNotNull { it.toIntOrNull() }
            ?.toSet()
            ?: emptySet()

    private fun writeIds(context: android.content.Context, key: String, ids: Set<Int>) {
        prefs(context).edit().putStringSet(key, ids.map { it.toString() }.toSet()).apply()
    }

    fun completed(context: android.content.Context, sectionIndex: Int): Set<Int> =
        readIds(context, "completed_$sectionIndex")

    fun isCompleted(context: android.content.Context, sectionIndex: Int, lessonIndex: Int): Boolean =
        lessonId(sectionIndex, lessonIndex) in completed(context, sectionIndex)

    fun setCompleted(
        context: android.content.Context,
        sectionIndex: Int,
        lessonIndex: Int,
        done: Boolean,
    ) {
        val ids = completed(context, sectionIndex).toMutableSet()
        val id = lessonId(sectionIndex, lessonIndex)
        if (done) ids.add(id) else ids.remove(id)
        writeIds(context, "completed_$sectionIndex", ids)
    }

    fun favorites(context: android.content.Context, sectionIndex: Int): Set<Int> =
        readIds(context, "favorites_$sectionIndex")

    /**
     * Elimina el progreso y los favoritos de una sección cuyas lecciones se han
     * retirado, para que no queden referencias a contenidos inexistentes.
     */
    fun clearSectionProgress(context: android.content.Context, sectionIndex: Int) {
        prefs(context).edit()
            .remove("completed_$sectionIndex")
            .remove("favorites_$sectionIndex")
            .apply()
    }

    fun isFavorite(context: android.content.Context, sectionIndex: Int, lessonIndex: Int): Boolean =
        lessonId(sectionIndex, lessonIndex) in favorites(context, sectionIndex)

    fun toggleFavorite(
        context: android.content.Context,
        sectionIndex: Int,
        lessonIndex: Int,
    ): Boolean {
        val ids = favorites(context, sectionIndex).toMutableSet()
        val id = lessonId(sectionIndex, lessonIndex)
        val nowFavorite = if (ids.contains(id)) {
            ids.remove(id)
            false
        } else {
            ids.add(id)
            true
        }
        writeIds(context, "favorites_$sectionIndex", ids)
        return nowFavorite
    }
}
