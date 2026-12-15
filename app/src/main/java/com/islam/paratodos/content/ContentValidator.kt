package com.islam.paratodos.content

/**
 * Validación en tiempo de ejecución de la estructura del contenido.
 *
 * El mismo conjunto de reglas se aplica en el script de construcción
 * (scripts/validate_content.py). Una lección solo se muestra si está
 * publicada y pasa todas las comprobaciones; las incompletas se ocultan.
 */
object ContentValidator {
    private val WINDOW_ID = Regex("^[a-z0-9_]{2,32}$")
    private val LESSON_ID = Regex("^[a-z0-9_]{2,32}-\\d{4}$")
    private val QURAN_REF = Regex("[\\p{L}\\d][\\p{L}\\d\\s'’._-]*[:：]?\\s*\\d+")

    private val AR_SOURCES = listOf(
        "صحيح", "سنن", "رواه", "مسند", "موطأ", "البخاري", "مسلم",
        "الترمذي", "أبو داود", "النسائي", "ابن ماجه",
    )
    private val ES_SOURCES = listOf(
        "sahih", "sunan", "musnad", "muwatta", "bujari", "bukhari",
        "muslim", "tirmidi", "abu dawud", "nasai", "ibn maya", "ibn mayah",
    )

    fun validateCatalog(catalog: ContentWindowCatalog): List<String> {
        val errors = mutableListOf<String>()
        val limits = catalog.limits
        if (limits.maxWindows !in 1..ContentDefaults.MAX_WINDOWS) {
            errors.add("límite maxWindows inválido: ${limits.maxWindows}")
        }
        if (limits.maxLessonsPerWindow !in 1..ContentDefaults.MAX_LESSONS_PER_WINDOW) {
            errors.add("límite maxLessonsPerWindow inválido: ${limits.maxLessonsPerWindow}")
        }
        if (limits.maxLessons != ContentDefaults.MAX_LESSONS) {
            errors.add("límite maxLessons debe ser ${ContentDefaults.MAX_LESSONS}")
        }
        if (catalog.windows.size > limits.maxWindows) {
            errors.add("hay ${catalog.windows.size} ventanas y el límite es ${limits.maxWindows}")
        }
        val ids = mutableSetOf<String>()
        val orders = mutableSetOf<Int>()
        val sections = mutableSetOf<Int>()
        catalog.windows.forEach { window ->
            if (!WINDOW_ID.matches(window.id)) {
                errors.add("id de ventana inválido: ${window.id}")
            }
            if (!ids.add(window.id)) errors.add("ventana duplicada: ${window.id}")
            if (!orders.add(window.order)) errors.add("orden de ventana duplicado: ${window.order}")
            window.sectionIndex?.let {
                if (!sections.add(it)) errors.add("sectionIndex duplicado: $it")
            }
            ContentLang.entries.forEach { lang ->
                if (window.titles[lang].isNullOrBlank()) {
                    errors.add("ventana ${window.id}: falta el título en ${lang.code}")
                }
            }
        }
        return errors
    }

    fun validateLesson(lesson: ContentLesson, expectedWindowId: String? = null): List<String> {
        val errors = mutableListOf<String>()
        val windowId = expectedWindowId ?: lesson.windowId
        if (!LESSON_ID.matches(lesson.id)) {
            errors.add("id de lección inválido: ${lesson.id}")
        }
        if (!lesson.id.startsWith("$windowId-")) {
            errors.add("${lesson.id}: el id debe empezar por «$windowId-»")
        }
        if (lesson.windowId != windowId) {
            errors.add("${lesson.id}: windowId «${lesson.windowId}» no coincide con «$windowId»")
        }
        if (lesson.number !in 1..ContentDefaults.MAX_LESSONS_PER_WINDOW) {
            errors.add("${lesson.id}: número fuera de rango (${lesson.number})")
        }
        ContentLang.entries.forEach { lang ->
            if (lesson.titles[lang].isNullOrBlank()) {
                errors.add("${lesson.id}: falta el título en ${lang.code}")
            }
            validatePart(lesson.id, "lesson", lesson.lesson, lang, errors)
            validatePart(lesson.id, "explanation", lesson.explanation, lang, errors)
            validatePart(lesson.id, "summary", lesson.summary, lang, errors)
        }
        return errors
    }

    private val LATIN_TEXT = Regex("[A-Za-zÀ-ÖØ-öø-ÿ]")
    private val ARABIC_TEXT =
        Regex("[\\u0600-\\u06FF\\u0750-\\u077F\\u08A0-\\u08FF]")
    private val CJK_TEXT = Regex("[\\u3000-\\u9FFF\\uF900-\\uFAFF]")

    private fun hasLatin(s: String) = LATIN_TEXT.containsMatchIn(s)
    private fun hasArabic(s: String) = ARABIC_TEXT.containsMatchIn(s)
    private fun hasOtherScript(s: String) = CJK_TEXT.containsMatchIn(s)

    private fun validatePart(
        lessonId: String,
        partName: String,
        part: ContentPart,
        lang: ContentLang,
        errors: MutableList<String>,
    ) {
        val blocks = part.blocks(lang)
        if (blocks.isEmpty()) {
            errors.add("$lessonId/$partName/${lang.code}: parte vacía")
            return
        }
        blocks.forEachIndexed { index, block ->
            when (block.type) {
                ContentBlockType.PARAGRAPH, ContentBlockType.SUBHEADING -> {
                    if (block.text.isBlank()) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: texto vacío")
                    }
                }
                ContentBlockType.LIST -> {
                    if (block.items.isEmpty() || block.items.any { it.isBlank() }) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: lista vacía")
                    }
                }
                ContentBlockType.IMAGE -> {
                    if (block.text.isBlank()) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: imagen sin ruta")
                    }
                }
                ContentBlockType.QURAN -> {
                    if (block.text.isBlank()) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: aleya vacía")
                    }
                    if (!QURAN_REF.containsMatchIn(block.reference)) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: referencia coránica inválida")
                    }
                }
                ContentBlockType.HADITH -> {
                    if (block.text.isBlank()) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: hadiz vacío")
                    }
                    if (block.reference.isBlank()) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: hadiz sin fuente")
                    } else if (!hasKnownSource(block.reference, lang)) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: fuente de hadiz no reconocida")
                    }
                }
            }
            // El texto debe ser íntegramente del idioma del bloque: nada de
            // palabras latinas sueltas en árabe ni de árabes sueltas en español.
            if (block.type != ContentBlockType.IMAGE) {
                val samples = listOf(block.text, block.reference) + block.items
                for (sample in samples) {
                    if (hasOtherScript(sample)) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: caracteres de otro alfabeto")
                    }
                    if (lang == ContentLang.AR && hasLatin(sample)) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: palabras en otro idioma en el texto árabe")
                    }
                    if (lang == ContentLang.ES && hasArabic(sample)) {
                        errors.add("$lessonId/$partName/${lang.code}/bloque ${index + 1}: palabras en otro idioma en el texto español")
                    }
                }
            }
        }
    }

    private fun hasKnownSource(reference: String, lang: ContentLang): Boolean {
        val text = reference.lowercase()
        return if (lang == ContentLang.AR) {
            AR_SOURCES.any { reference.contains(it) }
        } else {
            ES_SOURCES.any { text.contains(it) }
        }
    }

    /** Una lección se muestra solo si está publicada y es válida. */
    fun isDisplayable(lesson: ContentLesson): Boolean =
        lesson.status == LessonStatus.PUBLISHED &&
            validateLesson(lesson, lesson.windowId).isEmpty()

    fun validateCollection(
        catalog: ContentWindowCatalog,
        lessons: List<ContentLesson>,
    ): List<String> {
        val errors = validateCatalog(catalog).toMutableList()
        if (lessons.size > catalog.limits.maxLessons) {
            errors.add("hay ${lessons.size} lecciones y el límite es ${catalog.limits.maxLessons}")
        }
        val ids = mutableSetOf<String>()
        val numbersByWindow = mutableMapOf<String, MutableSet<Int>>()
        val windows = catalog.windows.associateBy { it.id }
        lessons.forEach { lesson ->
            if (lesson.windowId !in windows) {
                errors.add("${lesson.id}: ventana desconocida «${lesson.windowId}»")
            }
            if (!ids.add(lesson.id)) errors.add("lección duplicada: ${lesson.id}")
            val numbers = numbersByWindow.getOrPut(lesson.windowId) { mutableSetOf() }
            if (!numbers.add(lesson.number)) {
                errors.add("número ${lesson.number} duplicado en la ventana ${lesson.windowId}")
            }
            errors.addAll(validateLesson(lesson, lesson.windowId))
        }
        numbersByWindow.forEach { (windowId, numbers) ->
            val limit = catalog.limits.maxLessonsPerWindow
            if (numbers.size > limit) {
                errors.add("ventana $windowId: ${numbers.size} lecciones (máximo $limit)")
            }
        }
        return errors
    }
}
