package com.islam.paratodos.ui.lessons

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

/**
 * Idiomas disponibles para el contenido de las lecciones.
 * La interfaz sigue en español, pero el texto de cada lección se puede
 * leer en español, portugués o árabe sin conexión.
 */
enum class LessonLang(
    val code: String,
    val chip: String,
    val rtl: Boolean = false,
    val introLabel: String = "",
    val evidenceLabel: String = "",
    val exampleLabel: String = "",
    val qaLabel: String = "",
    val summaryLabel: String = "",
    val copyLabel: String = "",
    val copiedLabel: String = "",
    val lessonWord: String = "",
    val partLabel: String = "",
    val questionWord: String = "",
    val answerWord: String = "",
) {
    ES(
        code = "es",
        chip = "ES",
        introLabel = "Introducción",
        evidenceLabel = "Evidencia",
        exampleLabel = "Ejemplo práctico",
        qaLabel = "Preguntas y respuestas",
        summaryLabel = "Resumen",
        copyLabel = "Copiar lección",
        copiedLabel = "Lección copiada al portapapeles",
        lessonWord = "Lección",
        partLabel = "Parte",
        questionWord = "Pregunta",
        answerWord = "Respuesta",
    ),
    PT(
        code = "pt",
        chip = "PT",
        introLabel = "Introdução",
        evidenceLabel = "Evidência",
        exampleLabel = "Exemplo prático",
        qaLabel = "Perguntas e respostas",
        summaryLabel = "Resumo",
        copyLabel = "Copiar lição",
        copiedLabel = "Lição copiada para a área de transferência",
        lessonWord = "Lição",
        partLabel = "Parte",
        questionWord = "Pergunta",
        answerWord = "Resposta",
    ),
    AR(
        code = "ar",
        chip = "AR",
        rtl = true,
        introLabel = "مقدمة",
        evidenceLabel = "الدليل",
        exampleLabel = "مثال عملي",
        qaLabel = "أسئلة وأجوبة",
        summaryLabel = "الخلاصة",
        copyLabel = "نسخ الدرس",
        copiedLabel = "تم نسخ الدرس إلى الحافظة",
        lessonWord = "الدرس",
        partLabel = "المحور",
        questionWord = "سؤال",
        answerWord = "جواب",
    );

    companion object {
        fun from(code: String?): LessonLang =
            entries.firstOrNull { it.code.equals(code, ignoreCase = true) } ?: ES
    }
}

enum class BlockType { PARAGRAPH, SUBHEADING, QURAN, HADITH, LIST }

/** Bloque de contenido dentro de una sección. */
data class LessonBlock(
    val type: BlockType,
    val text: String = "",
    val reference: String = "",
    val items: List<String> = emptyList(),
)

/** Sección principal de una lección (título + contenido). */
data class LessonSection(
    val heading: String,
    val blocks: List<LessonBlock>,
)

/** Pregunta de comprensión con su respuesta. */
data class LessonQA(
    val question: String,
    val answer: String,
)

/** Lección completa en un idioma concreto. */
data class RichLesson(
    val number: Int,
    val lang: LessonLang,
    val title: String,
    val intro: String,
    val sections: List<LessonSection>,
    val example: String,
    val qa: List<LessonQA>,
    val summary: String,
) {
    /** Texto plano completo, listo para copiar y compartir. */
    fun asPlainText(): String = buildString {
        appendLine("${lang.lessonWord} ${number.toString().padStart(3, '0')} — $title")
        appendLine()
        appendLine("${lang.introLabel}:")
        appendLine(intro)
        appendLine()
        sections.forEachIndexed { index, section ->
            appendLine("${index + 1}. ${section.heading}")
            section.blocks.forEach { block ->
                when (block.type) {
                    BlockType.PARAGRAPH -> {
                        appendLine(block.text)
                        appendLine()
                    }
                    BlockType.SUBHEADING -> {
                        appendLine("— ${block.text}")
                        appendLine()
                    }
                    BlockType.LIST -> {
                        block.items.forEach { appendLine("• $it") }
                        appendLine()
                    }
                    BlockType.QURAN, BlockType.HADITH -> {
                        appendLine("«${block.text}»")
                        appendLine("(${block.reference})")
                        appendLine()
                    }
                }
            }
            appendLine()
        }
        appendLine("${lang.exampleLabel}:")
        appendLine(example)
        appendLine()
        if (qa.isNotEmpty()) {
            appendLine("${lang.qaLabel}:")
            qa.forEachIndexed { index, item ->
                appendLine("${index + 1}. ${item.question}")
                appendLine("   ${item.answer}")
                appendLine()
            }
        }
        appendLine("${lang.summaryLabel}:")
        appendLine(summary)
    }.trim()
}

/** Título de una lección para el listado de la sección. */
data class LessonTitle(
    val number: Int,
    val title: String,
)

/**
 * Acceso sin conexión a las lecciones guardadas en assets.
 *
 * Estructura:
 *   assets/lessons/islam/index.json   -> títulos de los tres idiomas
 *   assets/lessons/islam/001.json    -> lección completa (es, pt, ar)
 */
object RichLessonRepository {
    const val SECTION_ISLAM = 0
    const val SECTION_AQEEDAH = 1
    const val SECTION_PILLARS = 3
    const val SECTION_QURAN = 5
    const val SECTION_WOMEN = 8
    const val TOTAL_PLANNED = 150

    private val sectionDirs = mapOf(
        SECTION_ISLAM to "lessons/islam",
        SECTION_AQEEDAH to "lessons/aqeedah",
        2 to "lessons/tawhid",
        SECTION_PILLARS to "lessons/pillars",
        SECTION_QURAN to "lessons/quran",
        SECTION_WOMEN to "lessons/women",
    )

    private fun dirFor(sectionIndex: Int): String =
        sectionDirs[sectionIndex] ?: sectionDirs.getValue(SECTION_ISLAM)

    private val cache = mutableMapOf<String, RichLesson>()

    /** Números de lección realmente incluidos en la aplicación. */
    fun availableNumbers(context: Context, sectionIndex: Int = SECTION_ISLAM): List<Int> =
        try {
            val dir = dirFor(sectionIndex)
            context.assets.list(dir)
                ?.mapNotNull { it.removeSuffix(".json").toIntOrNull() }
                ?.sorted()
                ?: emptyList()
        } catch (_: Exception) {
            emptyList()
        }

    fun availableCount(context: Context, sectionIndex: Int = SECTION_ISLAM): Int =
        availableNumbers(context, sectionIndex).size

    /** Títulos traducidos de las lecciones disponibles. */
    fun titles(
        context: Context,
        lang: LessonLang,
        sectionIndex: Int = SECTION_ISLAM,
    ): List<LessonTitle> {
        val dir = dirFor(sectionIndex)
        val numbers = availableNumbers(context, sectionIndex)
        if (numbers.isEmpty()) return emptyList()

        val indexed = try {
            val raw = context.assets.open("$dir/index.json")
                .bufferedReader().use { it.readText() }
            val array = JSONObject(raw).optJSONArray("lessons") ?: JSONArray()
            buildList(numbers.size) {
                for (i in 0 until array.length()) {
                    val item = array.getJSONObject(i)
                    val number = item.optInt("n", -1)
                    if (number in numbers) {
                        add(
                        LessonTitle(
                            number,
                            item.optString(lang.code).ifBlank { item.optString("es") },
                        ),
                    )
                    }
                }
            }
        } catch (_: Exception) {
            emptyList()
        }

        if (indexed.size == numbers.size) return indexed.sortedBy { it.number }

        // Respaldo: si el índice no está actualizado, se lee el título del archivo.
        return numbers.mapNotNull { number ->
            load(context, number, lang, sectionIndex)?.let { LessonTitle(number, it.title) }
        }
    }

    /** Carga una lección completa (con memoria intermedia por sección e idioma). */
    fun load(
        context: Context,
        number: Int,
        lang: LessonLang,
        sectionIndex: Int = SECTION_ISLAM,
    ): RichLesson? {
        val key = "$sectionIndex-$number-${lang.code}"
        cache[key]?.let { return it }
        return try {
            val raw = context.assets
                .open("${dirFor(sectionIndex)}/${number.toString().padStart(3, '0')}.json")
                .bufferedReader()
                .use { it.readText() }
            // Las lecciones nuevas solo traen ar/es: si falta el idioma pedido, se usa español.
            val root = JSONObject(raw)
            val effectiveLang = if (lang == LessonLang.PT && !root.has("pt")) {
                LessonLang.ES
            } else {
                lang
            }
            val lesson = parse(raw, number, effectiveLang)
            cache[key] = lesson
            lesson
        } catch (_: Exception) {
            null
        }
    }

    private fun parse(raw: String, expectedNumber: Int, lang: LessonLang): RichLesson {
        val root = JSONObject(raw)
        val number = root.optInt("n", expectedNumber)
        val body = root.getJSONObject(lang.code)

        val sectionsArray = body.optJSONArray("sections") ?: JSONArray()
        val sections = buildList(sectionsArray.length()) {
            for (i in 0 until sectionsArray.length()) {
                val sectionObj = sectionsArray.getJSONObject(i)
                val blocksArray = sectionObj.optJSONArray("blocks") ?: JSONArray()
                val blocks = buildList(blocksArray.length()) {
                    for (j in 0 until blocksArray.length()) {
                        val b = blocksArray.getJSONObject(j)
                        val type = when (b.optString("t")) {
                            "h2" -> BlockType.SUBHEADING
                            "q" -> BlockType.QURAN
                            "h" -> BlockType.HADITH
                            "list" -> BlockType.LIST
                            else -> BlockType.PARAGRAPH
                        }
                        val items = mutableListOf<String>()
                        b.optJSONArray("items")?.let { arr ->
                            for (k in 0 until arr.length()) items.add(arr.optString(k))
                        }
                        add(
                            LessonBlock(
                                type = type,
                                text = b.optString("x"),
                                reference = b.optString("ref"),
                                items = items,
                            ),
                        )
                    }
                }
                add(
                    LessonSection(
                        heading = sectionObj.optString("heading"),
                        blocks = blocks,
                    ),
                )
            }
        }

        val qaArray = body.optJSONArray("qa") ?: JSONArray()
        val qa = buildList(qaArray.length()) {
            for (i in 0 until qaArray.length()) {
                val item = qaArray.getJSONObject(i)
                add(LessonQA(item.optString("q"), item.optString("a")))
            }
        }

        return RichLesson(
            number = number,
            lang = lang,
            title = body.optString("title"),
            intro = body.optString("intro"),
            sections = sections,
            example = body.optString("example"),
            qa = qa,
            summary = body.optString("summary"),
        )
    }
}
