package com.islam.paratodos.content

import org.junit.Assert.assertTrue
import org.junit.Test

class ContentValidatorTest {
    private val titles = mapOf(ContentLang.AR to "عنوان", ContentLang.ES to "Título")

    private fun paragraph(text: String) =
        ContentBlock(type = ContentBlockType.PARAGRAPH, text = text)

    private fun part(text: String = "texto") = ContentPart(
        mapOf(
            ContentLang.AR to listOf(paragraph("نص")),
            ContentLang.ES to listOf(paragraph(text)),
        ),
    )

    private fun lesson(
        id: String = "islam-0001",
        number: Int = 1,
        summary: ContentPart = part("resumen"),
        status: LessonStatus = LessonStatus.PUBLISHED,
    ) = ContentLesson(
        id = id,
        windowId = "islam",
        number = number,
        status = status,
        titles = titles,
        lesson = part("lección"),
        explanation = part("explicación"),
        summary = summary,
    )

    private val catalog = ContentWindowCatalog(
        limits = ContentLimits(15, 120, 1800),
        windows = listOf(
            ContentWindow(
                id = "islam",
                order = 1,
                sectionIndex = 0,
                titles = titles,
            ),
        ),
    )

    @Test
    fun `complete lesson is valid and displayable`() {
        val item = lesson()
        assertTrue(ContentValidator.validateLesson(item).isEmpty())
        assertTrue(ContentValidator.isDisplayable(item))
    }

    @Test
    fun `draft lesson is never displayable`() {
        val item = lesson(status = LessonStatus.DRAFT)
        assertTrue(ContentValidator.validateLesson(item).isEmpty())
        assertTrue(!ContentValidator.isDisplayable(item))
    }

    @Test
    fun `missing language in a part is rejected`() {
        val item = lesson(
            summary = ContentPart(
                mapOf(ContentLang.AR to listOf(paragraph("خلاصة"))),
            ),
        )
        val errors = ContentValidator.validateLesson(item)
        assertTrue(errors.any { it.contains("parte vacía") })
        assertTrue(!ContentValidator.isDisplayable(item))
    }

    @Test
    fun `bad id prefix is rejected`() {
        val item = lesson(id = "fiqh-0001")
        val errors = ContentValidator.validateLesson(item, "islam")
        assertTrue(errors.any { it.contains("debe empezar") })
    }

    @Test
    fun `duplicate id and number are detected`() {
        val errors = ContentValidator.validateCollection(
            catalog,
            listOf(lesson(), lesson()),
        )
        assertTrue(errors.any { it.contains("lección duplicada") })
        assertTrue(errors.any { it.contains("número 1 duplicado") })
    }

    @Test
    fun `hadith without recognized source is rejected`() {
        val block = ContentBlock(
            type = ContentBlockType.HADITH,
            text = "texto",
            reference = "fuente desconocida",
        )
        val item = lesson(
            summary = ContentPart(
                mapOf(
                    ContentLang.AR to listOf(block),
                    ContentLang.ES to listOf(block),
                ),
            ),
        )
        assertTrue(
            ContentValidator.validateLesson(item).any {
                it.contains("fuente de hadiz no reconocida")
            },
        )
    }

    @Test
    fun `quran block requires a verse reference`() {
        val block = ContentBlock(
            type = ContentBlockType.QURAN,
            text = "texto",
            reference = "sin referencia",
        )
        val item = lesson(
            summary = ContentPart(
                mapOf(
                    ContentLang.AR to listOf(block),
                    ContentLang.ES to listOf(block),
                ),
            ),
        )
        assertTrue(
            ContentValidator.validateLesson(item).any {
                it.contains("referencia coránica inválida")
            },
        )
    }
}
