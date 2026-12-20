package com.islam.paratodos.supabase

import com.islam.paratodos.BuildConfig

/**
 * Configuración de Supabase leída de local.properties en tiempo de build:
 *
 *   supabaseUrl=https://xxxx.supabase.co
 *   supabaseAnonKey=eyJ...
 *
 * La anon key es pública (publishable): la seguridad real está en las
 * políticas RLS de la tabla user_progress, nunca en ocultar la clave.
 * Sin estos valores la app usa solo cuentas locales del dispositivo.
 */
object SupabaseConfig {
    val baseUrl: String = BuildConfig.SUPABASE_URL.trim().trimEnd('/')
    val anonKey: String = BuildConfig.SUPABASE_ANON_KEY.trim()

    val isConfigured: Boolean
        get() = baseUrl.startsWith("https://") && anonKey.isNotBlank()
}
