package com.islam.paratodos.content

import android.content.Context

/**
 * Progreso del usuario ligado al id único de cada lección.
 *
 * Se guarda automáticamente en SharedPreferences: al abrir una lección se
 * registra como vista, y los botones de la pantalla guardan completado y
 * favorito. Al no depender del índice de la sección, mover o renumerar
 * lecciones no rompe el progreso.
 */
object ContentProgressStore {
    private const val PREFS = "content_progress_v1"
    private const val KEY_COMPLETED = "completed_ids"
    private const val KEY_FAVORITES = "favorite_ids"
    private const val KEY_OPENED = "opened_ids"
    private const val KEY_LAST = "last_lesson_id"

    private fun prefs(context: Context) =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    private fun read(context: Context, key: String): Set<String> =
        prefs(context).getStringSet(key, emptySet())?.toSet() ?: emptySet()

    private fun write(context: Context, key: String, ids: Set<String>) {
        prefs(context).edit().putStringSet(key, ids).apply()
    }

    fun openedIds(context: Context): Set<String> = read(context, KEY_OPENED)

    fun completedIds(context: Context): Set<String> = read(context, KEY_COMPLETED)

    fun favoriteIds(context: Context): Set<String> = read(context, KEY_FAVORITES)

    fun lastLessonId(context: Context): String? =
        prefs(context).getString(KEY_LAST, null)

    /** Se llama automáticamente al abrir una lección. */
    fun markOpened(context: Context, lessonId: String) {
        if (lessonId.isBlank()) return
        val opened = read(context, KEY_OPENED).toMutableSet()
        opened.add(lessonId)
        prefs(context).edit()
            .putStringSet(KEY_OPENED, opened)
            .putString(KEY_LAST, lessonId)
            .apply()
    }

    fun isCompleted(context: Context, lessonId: String): Boolean =
        lessonId in completedIds(context)

    fun setCompleted(context: Context, lessonId: String, done: Boolean) {
        if (lessonId.isBlank()) return
        val ids = completedIds(context).toMutableSet()
        if (done) ids.add(lessonId) else ids.remove(lessonId)
        write(context, KEY_COMPLETED, ids)
    }

    fun isFavorite(context: Context, lessonId: String): Boolean =
        lessonId in favoriteIds(context)

    fun toggleFavorite(context: Context, lessonId: String): Boolean {
        if (lessonId.isBlank()) return false
        val ids = favoriteIds(context).toMutableSet()
        val nowFavorite = if (ids.contains(lessonId)) {
            ids.remove(lessonId)
            false
        } else {
            ids.add(lessonId)
            true
        }
        write(context, KEY_FAVORITES, ids)
        return nowFavorite
    }

    fun progress(context: Context, lessonIds: Collection<String>): Int {
        if (lessonIds.isEmpty()) return 0
        val completed = completedIds(context)
        return lessonIds.count { it in completed }
    }

    /**
     * Elimina el progreso de lecciones que ya no existen en una ventana.
     * Se ejecuta al abrir la ventana, para no dejar referencias huérfanas
     * cuando se reemplaza contenido antiguo.
     */
    fun pruneWindow(context: Context, windowId: String, validIds: Set<String>) {
        val prefix = "$windowId-"
        val editor = prefs(context).edit()
        listOf(KEY_COMPLETED, KEY_FAVORITES, KEY_OPENED).forEach { key ->
            val current = read(context, key)
            val cleaned = current.filterNot { it.startsWith(prefix) && it !in validIds }.toSet()
            if (cleaned != current) editor.putStringSet(key, cleaned)
        }
        val last = prefs(context).getString(KEY_LAST, null)
        if (last != null && last.startsWith(prefix) && last !in validIds) {
            editor.remove(KEY_LAST)
        }
        editor.apply()
    }

    /** Instantánea completa del progreso, para sincronizar por cuenta. */
    data class ProgressSnapshot(
        val opened: Set<String>,
        val completed: Set<String>,
        val favorites: Set<String>,
        val last: String?,
    )

    fun snapshot(context: Context): ProgressSnapshot = ProgressSnapshot(
        opened = openedIds(context),
        completed = completedIds(context),
        favorites = favoriteIds(context),
        last = lastLessonId(context),
    )

    fun restore(context: Context, snapshot: ProgressSnapshot) {
        val editor = prefs(context).edit()
            .putStringSet(KEY_OPENED, snapshot.opened)
            .putStringSet(KEY_COMPLETED, snapshot.completed)
            .putStringSet(KEY_FAVORITES, snapshot.favorites)
        if (snapshot.last != null) {
            editor.putString(KEY_LAST, snapshot.last)
        } else {
            editor.remove(KEY_LAST)
        }
        editor.apply()
    }

    fun clearAll(context: Context) {
        prefs(context).edit().clear().apply()
    }
}
