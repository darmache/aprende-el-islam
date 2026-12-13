package com.islam.paratodos.content

import android.content.Context
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.lessons.LessonTitle
import com.islam.paratodos.ui.lessons.RichLesson
import com.islam.paratodos.ui.lessons.RichLessonRepository

/**
 * Punto único que usan las pantallas.
 *
 * Si una ventana tiene lecciones nuevas en assets/content, se usa el sistema
 * nuevo (con ids únicos, tres partes y validación). Si todavía está vacía, se
 * mantiene el contenido antiguo para no romper las secciones existentes.
 */
object LessonCatalog {
    fun window(context: Context, sectionIndex: Int): ContentWindow? =
        ContentRepository.windowForSection(context, sectionIndex)

    fun hasContent(context: Context, sectionIndex: Int): Boolean =
        ContentRepository.hasContent(context, sectionIndex)

    fun titles(context: Context, lang: LessonLang, sectionIndex: Int): List<LessonTitle> {
        val window = window(context, sectionIndex)
        val published = window?.let { ContentRepository.published(context, it.id) }.orEmpty()
        if (window == null || published.isEmpty()) {
            return RichLessonRepository.titles(context, lang, sectionIndex)
        }
        val contentLang = lang.toContentLang()
        return published.mapIndexed { index, summary ->
            LessonTitle(
                number = index + 1,
                title = summary.title(contentLang),
                id = summary.id,
            )
        }
    }

    fun availableCount(context: Context, sectionIndex: Int): Int {
        val window = window(context, sectionIndex)
        val published = window?.let { ContentRepository.published(context, it.id) }.orEmpty()
        return if (window == null || published.isEmpty()) {
            RichLessonRepository.availableCount(context, sectionIndex)
        } else {
            published.size
        }
    }

    /** lessonNumber es la posición 1..N que muestra la pantalla. */
    fun load(
        context: Context,
        lessonNumber: Int,
        lang: LessonLang,
        sectionIndex: Int,
    ): RichLesson? {
        val window = window(context, sectionIndex)
        val published = window?.let { ContentRepository.published(context, it.id) }.orEmpty()
        if (window == null || published.isEmpty()) {
            return RichLessonRepository.load(context, lessonNumber, lang, sectionIndex)
        }
        val lesson = ContentRepository.loadByPosition(context, window.id, lessonNumber)
            ?: return null
        return ContentLessonAdapter.toRichLesson(lesson, lang)
    }

    fun idAt(context: Context, sectionIndex: Int, position: Int): String? {
        val window = window(context, sectionIndex) ?: return null
        return ContentRepository.published(context, window.id).getOrNull(position - 1)?.id
    }

    fun ids(context: Context, sectionIndex: Int): List<String> {
        val window = window(context, sectionIndex) ?: return emptyList()
        return ContentRepository.published(context, window.id).map { it.id }
    }

    fun pruneProgress(context: Context, sectionIndex: Int) {
        val window = window(context, sectionIndex) ?: return
        ContentProgressStore.pruneWindow(
            context = context,
            windowId = window.id,
            validIds = ContentRepository.published(context, window.id).map { it.id }.toSet(),
        )
    }

    private fun LessonLang.toContentLang(): ContentLang =
        if (this == LessonLang.AR) ContentLang.AR else ContentLang.ES
}
