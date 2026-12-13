package com.islam.paratodos.content

import org.json.JSONArray
import org.json.JSONException
import org.json.JSONObject

class ContentFormatException(message: String, cause: Throwable? = null) : Exception(message, cause)

/**
 * Lectura de los JSON de contenido. Cualquier archivo mal formado lanza
 * ContentFormatException y el repositorio lo oculta en lugar de mostrar una
 * lección rota.
 */
object ContentJson {
    private const val SCHEMA_VERSION = 1

    fun parseWindows(raw: String): ContentWindowCatalog = try {
        val root = JSONObject(raw)
        if (root.optInt("schemaVersion", -1) != SCHEMA_VERSION) {
            throw ContentFormatException("windows.json: schemaVersion no soportada")
        }
        val limitsObj = root.optJSONObject("limits")
        val limits = ContentLimits(
            maxWindows = limitsObj?.optInt("maxWindows", ContentDefaults.MAX_WINDOWS)
                ?: ContentDefaults.MAX_WINDOWS,
            maxLessonsPerWindow = limitsObj
                ?.optInt("maxLessonsPerWindow", ContentDefaults.MAX_LESSONS_PER_WINDOW)
                ?: ContentDefaults.MAX_LESSONS_PER_WINDOW,
            maxLessons = limitsObj?.optInt("maxLessons", ContentDefaults.MAX_LESSONS)
                ?: ContentDefaults.MAX_LESSONS,
        )
        val array = root.optJSONArray("windows")
            ?: throw ContentFormatException("windows.json: falta el arreglo windows")
        val windows = buildList(array.length()) {
            for (i in 0 until array.length()) {
                val obj = array.optJSONObject(i)
                    ?: throw ContentFormatException("windows.json: ventana $i inválida")
                val id = obj.optString("id")
                if (id.isBlank()) throw ContentFormatException("windows.json: ventana sin id")
                val sectionIndex = if (obj.has("sectionIndex") && !obj.isNull("sectionIndex")) {
                    obj.optInt("sectionIndex")
                } else {
                    null
                }
                add(
                    ContentWindow(
                        id = id,
                        order = obj.optInt("order", i + 1),
                        sectionIndex = sectionIndex,
                        titles = parseTitles(obj.optJSONObject("titles")),
                    ),
                )
            }
        }
        ContentWindowCatalog(limits = limits, windows = windows)
    } catch (error: JSONException) {
        throw ContentFormatException("windows.json mal formado", error)
    }

    fun parseIndex(raw: String, expectedWindowId: String): WindowIndex = try {
        val root = JSONObject(raw)
        if (root.optInt("schemaVersion", -1) != SCHEMA_VERSION) {
            throw ContentFormatException("índice $expectedWindowId: schemaVersion no soportada")
        }
        val windowId = root.optString("windowId", expectedWindowId)
        if (windowId != expectedWindowId) {
            throw ContentFormatException("índice $expectedWindowId: windowId no coincide")
        }
        val array = root.optJSONArray("lessons") ?: JSONArray()
        val lessons = buildList(array.length()) {
            for (i in 0 until array.length()) {
                val obj = array.optJSONObject(i)
                    ?: throw ContentFormatException("índice $windowId: lección $i inválida")
                val id = obj.optString("id")
                if (id.isBlank()) throw ContentFormatException("índice $windowId: lección sin id")
                add(
                    ContentLessonSummary(
                        id = id,
                        number = obj.optInt("number", i + 1),
                        status = LessonStatus.from(obj.optString("status")),
                        titles = parseTitles(obj.optJSONObject("titles")),
                    ),
                )
            }
        }
        WindowIndex(windowId = windowId, lessons = lessons)
    } catch (error: JSONException) {
        throw ContentFormatException("índice $expectedWindowId mal formado", error)
    }

    fun parseLesson(raw: String, expectedWindowId: String): ContentLesson = try {
        val root = JSONObject(raw)
        if (root.optInt("schemaVersion", -1) != SCHEMA_VERSION) {
            throw ContentFormatException("lección: schemaVersion no soportada")
        }
        val windowId = root.optString("windowId", expectedWindowId)
        if (windowId != expectedWindowId) {
            throw ContentFormatException("lección: windowId no coincide con la ventana")
        }
        val id = root.optString("id")
        if (id.isBlank()) throw ContentFormatException("lección sin id")
        val parts = root.optJSONObject("parts")
            ?: throw ContentFormatException("$id: faltan las tres partes")
        ContentLesson(
            id = id,
            windowId = windowId,
            number = root.optInt("number", 1),
            status = LessonStatus.from(root.optString("status")),
            titles = parseTitles(root.optJSONObject("titles")),
            lesson = parsePart(parts, "lesson", id),
            explanation = parsePart(parts, "explanation", id),
            summary = parsePart(parts, "summary", id),
        )
    } catch (error: JSONException) {
        throw ContentFormatException("lección mal formada", error)
    }

    private fun parseTitles(obj: JSONObject?): Map<ContentLang, String> {
        if (obj == null) return emptyMap()
        return buildMap {
            ContentLang.entries.forEach { lang ->
                val value = obj.optString(lang.code)
                if (value.isNotBlank()) put(lang, value)
            }
        }
    }

    private fun parsePart(parts: JSONObject, name: String, lessonId: String): ContentPart {
        val part = parts.optJSONObject(name)
            ?: throw ContentFormatException("$lessonId: falta la parte «$name»")
        val byLang = buildMap {
            ContentLang.entries.forEach { lang ->
                val array = part.optJSONArray(lang.code)
                    ?: throw ContentFormatException("$lessonId/$name: falta el idioma ${lang.code}")
                val blocks = mutableListOf<ContentBlock>()
                for (i in 0 until array.length()) {
                    val obj = array.optJSONObject(i)
                        ?: throw ContentFormatException("$lessonId/$name/${lang.code}: bloque $i inválido")
                    val type = when (obj.optString("t")) {
                        "p" -> ContentBlockType.PARAGRAPH
                        "h2" -> ContentBlockType.SUBHEADING
                        "list" -> ContentBlockType.LIST
                        "q" -> ContentBlockType.QURAN
                        "h" -> ContentBlockType.HADITH
                        "img" -> ContentBlockType.IMAGE
                        else -> throw ContentFormatException(
                            "$lessonId/$name/${lang.code}: tipo de bloque desconocido",
                        )
                    }
                    val items = mutableListOf<String>()
                    obj.optJSONArray("items")?.let { itemArray ->
                        for (j in 0 until itemArray.length()) {
                            items.add(itemArray.optString(j))
                        }
                    }
                    blocks.add(
                        ContentBlock(
                            type = type,
                            text = obj.optString("x"),
                            reference = obj.optString("ref"),
                            items = items,
                        ),
                    )
                }
                put(lang, blocks)
            }
        }
        return ContentPart(byLang)
    }
}
