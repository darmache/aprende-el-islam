package com.islam.paratodos.auth

import android.content.Context
import com.islam.paratodos.content.ContentProgressStore

/**
 * Sincronización del progreso por cuenta dentro del dispositivo: al
 * entrar con una cuenta se guarda la instantánea de la anterior y se
 * restaura la de la nueva. La primera cuenta creada en un dispositivo
 * con progreso previo lo conserva (migración).
 *
 * La subida a la nube (Firebase Firestore) se conectará en
 * [saveFor] cuando exista configuración del proyecto; la estructura
 * local ya está preparada por cuenta.
 */
object AccountSync {
    private const val PREFS = "account_progress_v1"

    private fun prefs(context: Context) =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    private fun key(email: String, name: String) = "$name:${AuthCrypto.normalizeEmail(email)}"

    fun saveFor(context: Context, email: String) {
        val snapshot = ContentProgressStore.snapshot(context)
        prefs(context).edit()
            .putStringSet(key(email, "opened"), snapshot.opened)
            .putStringSet(key(email, "completed"), snapshot.completed)
            .putStringSet(key(email, "favorites"), snapshot.favorites)
            .apply()
        val editor = prefs(context).edit()
        if (snapshot.last != null) {
            editor.putString(key(email, "last"), snapshot.last)
        } else {
            editor.remove(key(email, "last"))
        }
        editor.apply()
    }

    fun loadFor(context: Context, email: String) {
        val prefs = prefs(context)
        val hasSaved = prefs.contains(key(email, "opened")) ||
            prefs.contains(key(email, "completed")) ||
            prefs.contains(key(email, "favorites"))
        if (!hasSaved) {
            // Primera vez de esta cuenta en el dispositivo: se queda
            // con el progreso actual (migración del usuario anterior).
            saveFor(context, email)
            return
        }
        ContentProgressStore.restore(
            context,
            ContentProgressStore.ProgressSnapshot(
                opened = prefs.getStringSet(key(email, "opened"), emptySet())?.toSet() ?: emptySet(),
                completed = prefs.getStringSet(key(email, "completed"), emptySet())?.toSet() ?: emptySet(),
                favorites = prefs.getStringSet(key(email, "favorites"), emptySet())?.toSet() ?: emptySet(),
                last = prefs.getString(key(email, "last"), null),
            ),
        )
    }

    /** Elimina la instantánea local de progreso de una cuenta borrada. */
    fun deleteFor(context: Context, email: String) {
        val suffix = ":${AuthCrypto.normalizeEmail(email)}"
        val editor = prefs(context).edit()
        prefs(context).all.keys.filter { it.endsWith(suffix) }.forEach { editor.remove(it) }
        editor.apply()
    }

    /** Guarda lo de la cuenta anterior (si la hay) y carga la de la nueva. */
    fun switchTo(context: Context, previousEmail: String?, newEmail: String) {
        val normalizedNew = AuthCrypto.normalizeEmail(newEmail)
        if (previousEmail != null && AuthCrypto.normalizeEmail(previousEmail) != normalizedNew) {
            saveFor(context, previousEmail)
        }
        loadFor(context, normalizedNew)
    }
}
