package com.islam.paratodos.content

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class ContentLessonTextTest {
    @Test
    fun `long text is preserved completely in plain text`() {
        val long = "جملة طويلة. ".repeat(600).trim()
        val part = ContentPart(
            mapOf(
                ContentLang.AR to listOf(
                    ContentBlock(ContentBlockType.PARAGRAPH, text = long),
                ),
                ContentLang.ES to listOf(
                    ContentBlock(ContentBlockType.PARAGRAPH, text = "texto"),
                ),
            ),
        )
        val lesson = ContentLesson(
            id = "islam-0001",
            windowId = "islam",
            number = 1,
            status = LessonStatus.PUBLISHED,
            titles = mapOf(ContentLang.AR to "عنوان", ContentLang.ES to "Título"),
            lesson = part,
            explanation = part,
            summary = part,
        )
        val text = lesson.plainText(ContentLang.AR)
        assertEquals(3, Regex(Regex.escape(long)).findAll(text).count())
        assertTrue(text.length > long.length * 3)
    }
}
