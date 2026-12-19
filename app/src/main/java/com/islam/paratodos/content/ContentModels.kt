package com.islam.paratodos.content

/**
 * Núcleo del sistema de contenido educativo.
 *
 * Los datos viven en assets/content y nunca dentro del código:
 *   content/windows.json          -> las 15 ventanas y sus límites
 *   content/<ventana>/index.json  -> lecciones publicadas de la ventana
 *   content/<ventana>/<id>.json   -> una lección completa e independiente
 *
 * Una lección se divide siempre en tres partes: la lección, la explicación
 * detallada y la conclusión. Cada parte conserva sus bloques (párrafos,
 * subtítulos, listas, versículos, hadices e imágenes).
 */

enum class ContentLang(val code: String, val rtl: Boolean) {
    AR("ar", true),
    ES("es", false);

    companion object {
        fun from(code: String?): ContentLang =
            entries.firstOrNull { it.code.equals(code, ignoreCase = true) } ?: ES
    }
}

enum class LessonStatus(val value: String) {
    DRAFT("draft"),
    PUBLISHED("published"),
    HIDDEN("hidden");

    companion object {
        fun from(value: String?): LessonStatus =
            entries.firstOrNull { it.value.equals(value, ignoreCase = true) } ?: DRAFT
    }
}

enum class ContentBlockType {
    PARAGRAPH,
    SUBHEADING,
    LIST,
    QURAN,
    HADITH,
    IMAGE,
}

/** Un bloque de contenido dentro de una de las tres partes. */
data class ContentBlock(
    val type: ContentBlockType,
    val text: String = "",
    val reference: String = "",
    val items: List<String> = emptyList(),
)

/** Una de las tres partes de la lección, con sus bloques por idioma. */
data class ContentPart(
    val blocksByLang: Map<ContentLang, List<ContentBlock>>,
) {
    fun blocks(lang: ContentLang): List<ContentBlock> =
        blocksByLang[lang].orEmpty()

    fun isEmpty(): Boolean = blocksByLang.values.all { it.isEmpty() }
}

/** Lección completa, ya validada y lista para mostrarse. */
data class ContentLesson(
    val id: String,
    val windowId: String,
    val number: Int,
    val status: LessonStatus,
    val titles: Map<ContentLang, String>,
    val lesson: ContentPart,
    val explanation: ContentPart,
    val summary: ContentPart,
) {
    fun title(lang: ContentLang): String =
        titles[lang]?.takeIf { it.isNotBlank() }
            ?: titles[ContentLang.ES]?.takeIf { it.isNotBlank() }
            ?: titles[ContentLang.AR].orEmpty()

    /** Texto plano completo, sin recortes, para copiar o buscar. */
    fun plainText(lang: ContentLang): String = buildString {
        appendLine(title(lang))
        appendLine()
        listOf(lesson, explanation, summary).forEach { part ->
            part.blocks(lang).forEach { block ->
                when (block.type) {
                    ContentBlockType.LIST -> block.items.forEach { appendLine("• $it") }
                    ContentBlockType.IMAGE -> {
                        if (block.reference.isNotBlank()) appendLine("[imagen] ${block.reference}")
                    }
                    else -> {
                        if (block.text.isNotBlank()) appendLine(block.text)
                        if (block.reference.isNotBlank()) appendLine("(${block.reference})")
                    }
                }
                appendLine()
            }
        }
    }.trim()
}

/** Entrada resumida del índice de una ventana. */
data class ContentLessonSummary(
    val id: String,
    val number: Int,
    val status: LessonStatus,
    val titles: Map<ContentLang, String>,
) {
    fun title(lang: ContentLang): String =
        titles[lang]?.takeIf { it.isNotBlank() }
            ?: titles[ContentLang.ES]?.takeIf { it.isNotBlank() }
            ?: titles[ContentLang.AR].orEmpty()
}

/** Definición de una ventana educativa. */
data class ContentWindow(
    val id: String,
    val order: Int,
    val sectionIndex: Int?,
    val titles: Map<ContentLang, String>,
) {
    fun title(lang: ContentLang): String =
        titles[lang]?.takeIf { it.isNotBlank() }
            ?: titles[ContentLang.ES]?.takeIf { it.isNotBlank() }
            ?: titles[ContentLang.AR].orEmpty()
}

data class ContentLimits(
    val maxWindows: Int,
    val maxLessonsPerWindow: Int,
    val maxLessons: Int,
)

data class ContentWindowCatalog(
    val limits: ContentLimits,
    val windows: List<ContentWindow>,
)

data class WindowIndex(
    val windowId: String,
    val lessons: List<ContentLessonSummary>,
) {
    /** Publicadas, sin ids repetidos, ordenadas por número. */
    val published: List<ContentLessonSummary>
        get() = lessons
            .filter { it.status == LessonStatus.PUBLISHED }
            .distinctBy { it.id }
            .sortedBy { it.number }
}

data class SearchHit(
    val id: String,
    val windowId: String,
    val windowTitle: String,
    val sectionIndex: Int?,
    /** Posición 1..N dentro de las lecciones publicadas de la ventana. */
    val position: Int,
    val number: Int,
    val title: String,
    val snippet: String,
    val matchedTitle: Boolean,
)

/** Límites por defecto si windows.json no los declara. */
object ContentDefaults {
    const val MAX_WINDOWS = 21
    const val MAX_LESSONS_PER_WINDOW = 120
    const val MAX_LESSONS = 2520
}
