package com.islam.paratodos.content

import com.islam.paratodos.ui.lessons.BlockType
import com.islam.paratodos.ui.lessons.LessonBlock
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.lessons.LessonSection
import com.islam.paratodos.ui.lessons.RichLesson

/**
 * Adapta una lección del sistema de contenido al modelo que ya usan las
 * pantallas actuales. Así se conserva el diseño, la tipografía, las tarjetas,
 * los botones de copia y el lector de voz sin duplicar la interfaz.
 */
object ContentLessonAdapter {
    private val ES_PARTS = listOf("La lección", "Explicación detallada", "Resumen")
    private val AR_PARTS = listOf("الدرس", "الشرح المفصل", "الخلاصة")

    fun toRichLesson(lesson: ContentLesson, lang: LessonLang): RichLesson {
        val contentLang = if (lang == LessonLang.AR) ContentLang.AR else ContentLang.ES
        val labels = if (lang == LessonLang.AR) AR_PARTS else ES_PARTS
        val parts = listOf(lesson.lesson, lesson.explanation, lesson.summary)
        val sections = parts.mapIndexedNotNull { index, part ->
            if (part.blocks(contentLang).isEmpty()) {
                null
            } else {
                LessonSection(
                    heading = labels.getOrElse(index) { "" },
                    blocks = part.blocks(contentLang).map { it.toUiBlock(contentLang) },
                )
            }
        }
        return RichLesson(
            number = lesson.number,
            lang = lang,
            title = lesson.title(contentLang),
            intro = "",
            sections = sections,
            example = "",
            qa = emptyList(),
            summary = "",
            id = lesson.id,
        )
    }

    private fun ContentBlock.toUiBlock(lang: ContentLang): LessonBlock = when (type) {
        ContentBlockType.PARAGRAPH -> LessonBlock(BlockType.PARAGRAPH, text = text)
        ContentBlockType.SUBHEADING -> LessonBlock(BlockType.SUBHEADING, text = text)
        ContentBlockType.LIST -> LessonBlock(BlockType.LIST, items = items)
        ContentBlockType.QURAN -> LessonBlock(BlockType.QURAN, text = text, reference = reference)
        ContentBlockType.HADITH -> LessonBlock(BlockType.HADITH, text = text, reference = reference)
        ContentBlockType.IMAGE -> LessonBlock(
            BlockType.IMAGE,
            text = resolveImagePath(text, lang),
            reference = reference,
        )
    }

    /**
     * Las rutas de imagen se guardan relativas a assets. Si el JSON usa
     * «content/...» o «lessons/...» se respeta tal cual.
     */
    private fun resolveImagePath(path: String, lang: ContentLang): String = path.trim()
}
