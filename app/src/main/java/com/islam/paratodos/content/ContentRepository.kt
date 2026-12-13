package com.islam.paratodos.content

import android.content.Context
import android.util.Log
import android.util.LruCache
import java.util.concurrent.ConcurrentHashMap

/**
 * Acceso sin conexión al contenido empaquetado en assets/content.
 *
 * - Los índices de las 15 ventanas se leen una sola vez y se mantienen en
 *   memoria (son pequeños).
 * - Las lecciones completas se cargan bajo demanda y se guardan en una caché
 *   LRU de tamaño fijo, para que 1800 lecciones no consuman memoria.
 * - Nunca se muestran lecciones en borrador, ocultas, mal formadas o que no
 *   pasen la validación.
 */
object ContentRepository {
    private const val TAG = "ContentRepository"
    private const val ROOT = "content"

    private var windowsCache: ContentWindowCatalog? = null
    private val indexCache = ConcurrentHashMap<String, WindowIndex>()
    private val lessonCache = object : LruCache<String, ContentLesson>(12) {}

    @Volatile
    var lastError: String? = null
        private set

    @Synchronized
    fun catalog(context: Context): ContentWindowCatalog? {
        windowsCache?.let { return it }
        val raw = readAsset(context, "$ROOT/windows.json") ?: return null
        return try {
            val parsed = ContentJson.parseWindows(raw)
            val errors = ContentValidator.validateCatalog(parsed)
            if (errors.isNotEmpty()) {
                lastError = errors.joinToString("; ")
                Log.e(TAG, "windows.json inválido: $lastError")
                null
            } else {
                windowsCache = parsed
                parsed
            }
        } catch (error: ContentFormatException) {
            lastError = error.message
            Log.e(TAG, "No se pudo leer windows.json", error)
            null
        }
    }

    fun windows(context: Context): List<ContentWindow> =
        catalog(context)?.windows?.sortedBy { it.order } ?: emptyList()

    fun windowForSection(context: Context, sectionIndex: Int): ContentWindow? =
        windows(context).firstOrNull { it.sectionIndex == sectionIndex }

    fun index(context: Context, windowId: String): WindowIndex {
        indexCache[windowId]?.let { return it }
        val raw = readAsset(context, "$ROOT/$windowId/index.json")
            ?: return WindowIndex(windowId, emptyList())
        return try {
            val parsed = ContentJson.parseIndex(raw, windowId)
            indexCache[windowId] = parsed
            parsed
        } catch (error: ContentFormatException) {
            lastError = error.message
            Log.e(TAG, "Índice inválido: $windowId", error)
            WindowIndex(windowId, emptyList())
        }
    }

    fun published(context: Context, windowId: String): List<ContentLessonSummary> =
        index(context, windowId).published

    fun hasContent(context: Context, sectionIndex: Int): Boolean {
        val window = windowForSection(context, sectionIndex) ?: return false
        return published(context, window.id).isNotEmpty()
    }

    /** Carga una lección por su id único; devuelve null si no es mostrable. */
    fun load(context: Context, windowId: String, lessonId: String): ContentLesson? {
        val key = "$windowId/$lessonId"
        lessonCache.get(key)?.let { return it }
        val raw = readAsset(context, "$ROOT/$windowId/$lessonId.json") ?: return null
        return try {
            val lesson = ContentJson.parseLesson(raw, windowId)
            if (!ContentValidator.isDisplayable(lesson)) {
                Log.w(TAG, "Lección oculta por validación: $lessonId")
                null
            } else {
                lessonCache.put(key, lesson)
                lesson
            }
        } catch (error: ContentFormatException) {
            lastError = error.message
            Log.e(TAG, "Lección inválida: $lessonId", error)
            null
        }
    }

    /** Carga por posición (1..N) dentro de las lecciones publicadas. */
    fun loadByPosition(
        context: Context,
        windowId: String,
        position: Int,
    ): ContentLesson? {
        val summary = published(context, windowId).getOrNull(position - 1) ?: return null
        return load(context, windowId, summary.id)
    }

    /**
     * Búsqueda bilingüe. Primero busca en títulos (rápido) y después, si hace
     * falta, recorre las lecciones publicadas bajo demanda. Debe llamarse
     * fuera del hilo principal.
     */
    fun search(
        context: Context,
        query: String,
        displayLang: ContentLang,
        limit: Int = 40,
    ): List<SearchHit> {
        if (query.isBlank()) return emptyList()
        val results = mutableListOf<SearchHit>()
        val seen = mutableSetOf<String>()
        val windows = windows(context)

        // 1) Coincidencias en títulos de las 15 ventanas.
        windows.forEach { window ->
            published(context, window.id).forEachIndexed { index, summary ->
                val titleMatches = ContentLang.entries.any { lang ->
                    ContentText.matches(summary.title(lang), query, lang)
                }
                if (titleMatches) {
                    val hit = SearchHit(
                        id = summary.id,
                        windowId = window.id,
                        windowTitle = window.title(displayLang),
                        sectionIndex = window.sectionIndex,
                        position = index + 1,
                        number = summary.number,
                        title = summary.title(displayLang),
                        snippet = summary.title(displayLang),
                        matchedTitle = true,
                    )
                    if (seen.add(hit.id)) results.add(hit)
                }
            }
        }
        if (results.size >= limit) return results.take(limit)

        // 2) Coincidencias en el texto completo, solo si aún hay espacio.
        windows.forEach { window ->
            if (results.size >= limit) return@forEach
            published(context, window.id).forEachIndexed { index, summary ->
                if (results.size >= limit) return@forEach
                if (summary.id in seen) return@forEach
                val lesson = load(context, window.id, summary.id) ?: return@forEach
                val match = findMatch(lesson, query) ?: return@forEach
                val hit = SearchHit(
                    id = summary.id,
                    windowId = window.id,
                    windowTitle = window.title(displayLang),
                    sectionIndex = window.sectionIndex,
                    position = index + 1,
                    number = summary.number,
                    title = summary.title(displayLang),
                    snippet = match,
                    matchedTitle = false,
                )
                if (seen.add(hit.id)) results.add(hit)
            }
        }
        return results.take(limit)
    }

    private fun findMatch(lesson: ContentLesson, query: String): String? {
        ContentLang.entries.forEach { lang ->
            val parts = listOf(lesson.lesson, lesson.explanation, lesson.summary)
            parts.forEach { part ->
                part.blocks(lang).forEach { block ->
                    val candidate = when (block.type) {
                        ContentBlockType.LIST -> block.items.joinToString(" ")
                        else -> block.text
                    }
                    if (ContentText.matches(candidate, query, lang)) {
                        return ContentText.snippet(candidate, query, lang)
                    }
                }
            }
        }
        return null
    }

    /** Limpia la caché en memoria; útil al recargar contenido o en pruebas. */
    @Synchronized
    fun clearMemoryCache() {
        windowsCache = null
        indexCache.clear()
        lessonCache.evictAll()
        lastError = null
    }

    private fun readAsset(context: Context, path: String): String? = try {
        context.assets.open(path).bufferedReader().use { it.readText() }
    } catch (error: Exception) {
        null
    }
}
