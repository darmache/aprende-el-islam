package com.islam.paratodos.content

import com.google.gson.JsonObject
import com.google.gson.JsonParser
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

/**
 * Prueba el contenido real empaquetado (islam-0001) con el validador y la
 * búsqueda de la aplicación. No sustituye la prueba visual en el teléfono,
 * pero comprueba que el archivo se interpreta, valida y completa sin recortes.
 */
class RealLessonContentTest {
    private val file = File("src/main/assets/content/islam/islam-0001.json")

    private fun parse(lang: String, element: com.google.gson.JsonElement): ContentPart {
        val blocks = element.asJsonArray.map { item ->
            val obj = item.asJsonObject
            val type = when (obj["t"].asString) {
                "p" -> ContentBlockType.PARAGRAPH
                "h2" -> ContentBlockType.SUBHEADING
                "list" -> ContentBlockType.LIST
                "q" -> ContentBlockType.QURAN
                "h" -> ContentBlockType.HADITH
                "img" -> ContentBlockType.IMAGE
                else -> error("tipo desconocido")
            }
            ContentBlock(
                type = type,
                text = obj["x"]?.asString ?: "",
                reference = obj["ref"]?.asString ?: "",
                items = obj["items"]?.asJsonArray?.map { it.asString } ?: emptyList(),
            )
        }
        return ContentPart(mapOf(ContentLang.from(lang) to blocks))
    }

    private fun lesson(status: LessonStatus): ContentLesson {
        val root = JsonParser.parseString(file.readText()).asJsonObject
        val titles = root["titles"].asJsonObject
        val parts = root["parts"].asJsonObject
        fun part(name: String) = ContentPart(
            ContentLang.entries.associateWith { lang ->
                parse(lang.code, parts[name].asJsonObject[lang.code]).blocks(lang)
            },
        )
        return ContentLesson(
            id = root["id"].asString,
            windowId = root["windowId"].asString,
            number = root["number"].asInt,
            status = status,
            titles = ContentLang.entries.associateWith { titles[it.code].asString },
            lesson = part("lesson"),
            explanation = part("explanation"),
            summary = part("summary"),
        )
    }

    @Test
    fun `file exists and matches the internal schema`() {
        assertTrue(file.isFile)
        val root = JsonParser.parseString(file.readText()).asJsonObject
        assertEquals(1, root["schemaVersion"].asInt)
        assertEquals("islam-0001", root["id"].asString)
        assertEquals("islam", root["windowId"].asString)
        assertEquals("published", root["status"].asString)
    }

    @Test
    fun `lesson is valid in both languages`() {
        assertTrue(ContentValidator.validateLesson(lesson(LessonStatus.PUBLISHED)).isEmpty())
    }

    @Test
    fun `only published lessons are displayable`() {
        assertFalse(ContentValidator.isDisplayable(lesson(LessonStatus.DRAFT)))
        assertTrue(ContentValidator.isDisplayable(lesson(LessonStatus.PUBLISHED)))
    }

    @Test
    fun `quran references are preserved in both languages`() {
        val published = lesson(LessonStatus.PUBLISHED)
        val ar = published.plainText(ContentLang.AR)
        assertTrue(ar, ar.contains("آل عمران"))
        assertTrue(ar, ar.contains("19"))
        val es = published.plainText(ContentLang.ES)
        assertTrue(es, es.contains("Corán"))
        assertTrue(es, es.contains("3:19"))
    }

    @Test
    fun `full lesson text is searchable offline in both languages`() {
        val published = lesson(LessonStatus.PUBLISHED)
        assertTrue(ContentText.matches(published.plainText(ContentLang.AR), "الإسلام", ContentLang.AR))
        assertTrue(ContentText.matches(published.plainText(ContentLang.ES), "islam", ContentLang.ES))
        assertFalse(ContentText.matches(published.plainText(ContentLang.ES), "burbuja", ContentLang.ES))
    }

    @Test
    fun `summary text is kept completely`() {
        val published = lesson(LessonStatus.PUBLISHED)
        val summaryEs = published.summary.blocks(ContentLang.ES).first().text
        val root = JsonParser.parseString(file.readText()).asJsonObject
        val expected = root["parts"].asJsonObject["summary"].asJsonObject["es"]
            .asJsonArray[0].asJsonObject["x"].asString
        assertEquals(expected, summaryEs)
        assertTrue(published.summary.blocks(ContentLang.AR).isNotEmpty())
        assertTrue(summaryEs.trim().isNotEmpty())
    }
}

