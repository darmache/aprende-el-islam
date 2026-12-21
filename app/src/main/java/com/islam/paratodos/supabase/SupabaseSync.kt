package com.islam.paratodos.supabase

import android.content.Context
import com.islam.paratodos.auth.AuthStore
import com.islam.paratodos.content.ContentProgressStore
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/**
 * Sincronización con Supabase: al iniciar sesión y al abrir la app con
 * sesión activa se fusiona el progreso local con el remoto (unión de
 * conjuntos) y se sube el resultado. Sin configuración, no hace nada.
 * Cualquier fallo de red o respuesta inesperada se traga: la sincronización
 * jamás debe cerrar la app (se llama justo tras iniciar sesión).
 */
object SupabaseSync {
    suspend fun syncNow(context: Context): Boolean = withContext(Dispatchers.IO) {
        try {
            if (!SupabaseConfig.isConfigured) return@withContext false
            val token = AuthStore.supabaseAccessToken(context) ?: return@withContext false
            val userId = AuthStore.supabaseUserId(context) ?: return@withContext false
            val client = SupabaseClient()
            val remote = client.fetchProgress(token, userId)
                ?: return@withContext false
            val local = ContentProgressStore.snapshot(context)
            val merged = ContentProgressStore.ProgressSnapshot(
                opened = local.opened + remote.opened,
                completed = local.completed + remote.completed,
                favorites = local.favorites + remote.favorites,
                last = local.last ?: remote.last,
            )
            ContentProgressStore.restore(context, merged)
            client.upsertProgress(token, userId, merged)
        } catch (_: Exception) {
            false
        }
    }
}
