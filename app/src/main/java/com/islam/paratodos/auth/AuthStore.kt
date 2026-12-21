package com.islam.paratodos.auth

import android.content.Context
import java.util.Base64

enum class AuthResult {
    SUCCESS,
    INVALID_EMAIL,
    WEAK_PASSWORD,
    EMAIL_EXISTS,
    NO_ACCOUNT,
    WRONG_PASSWORD,
    NETWORK_ERROR,
    EMAIL_CONFIRM_REQUIRED,
    SUPABASE_ERROR,
}

/**
 * Cuentas locales por correo en el dispositivo: la contraseña jamás se
 * guarda en claro, solo sal + hash PBKDF2 (ver [AuthCrypto]). La sesión
 * activa se persiste para no pedir acceso en cada apertura.
 *
 * Cuando se añada Firebase (google-services.json), la sincronización
 * entre dispositivos se conectará sobre esta misma sesión sin cambiar
 * la pantalla de acceso.
 */
object AuthStore {
    private const val ACCOUNTS_PREFS = "auth_accounts_v1"
    private const val SESSION_PREFS = "auth_session_v1"
    private const val KEY_SESSION_EMAIL = "session_email"
    private const val MIN_PASSWORD_LENGTH = 6

    private fun accounts(context: Context) =
        context.getSharedPreferences(ACCOUNTS_PREFS, Context.MODE_PRIVATE)

    private fun session(context: Context) =
        context.getSharedPreferences(SESSION_PREFS, Context.MODE_PRIVATE)

    fun currentEmail(context: Context): String? =
        session(context).getString(KEY_SESSION_EMAIL, null)

    // Sesión de Supabase (token de acceso): se guarda junto a la sesión
    // local para poder sincronizar con PostgREST sin volver a pedir clave.
    fun saveSupabaseSession(context: Context, accessToken: String, refreshToken: String, userId: String) {
        session(context).edit()
            .putString("supabase_access", accessToken)
            .putString("supabase_refresh", refreshToken)
            .putString("supabase_user_id", userId)
            .apply()
    }

    fun supabaseAccessToken(context: Context): String? =
        session(context).getString("supabase_access", null)

    fun supabaseUserId(context: Context): String? =
        session(context).getString("supabase_user_id", null)

    fun logout(context: Context) {
        session(context).edit().clear().apply()
    }

    /** Elimina la cuenta local activa (credenciales) y cierra la sesión. */
    fun deleteCurrentAccount(context: Context): Boolean {
        val email = currentEmail(context) ?: return false
        val normalized = AuthCrypto.normalizeEmail(email)
        accounts(context).edit()
            .remove("salt:$normalized")
            .remove("hash:$normalized")
            .apply()
        logout(context)
        return true
    }

    fun register(context: Context, email: String, password: String): AuthResult {
        val normalized = AuthCrypto.normalizeEmail(email)
        if (!AuthCrypto.isValidEmail(normalized)) return AuthResult.INVALID_EMAIL
        if (password.length < MIN_PASSWORD_LENGTH) return AuthResult.WEAK_PASSWORD
        val prefs = accounts(context)
        val saltKey = "salt:$normalized"
        if (prefs.contains(saltKey)) return AuthResult.EMAIL_EXISTS
        val salt = AuthCrypto.randomSalt()
        val hash = AuthCrypto.hashPassword(password, salt)
        prefs.edit()
            .putString(saltKey, Base64.getEncoder().encodeToString(salt))
            .putString("hash:$normalized", Base64.getEncoder().encodeToString(hash))
            .apply()
        session(context).edit().putString(KEY_SESSION_EMAIL, normalized).apply()
        return AuthResult.SUCCESS
    }

    fun login(context: Context, email: String, password: String): AuthResult {
        val normalized = AuthCrypto.normalizeEmail(email)
        if (!AuthCrypto.isValidEmail(normalized)) return AuthResult.INVALID_EMAIL
        val prefs = accounts(context)
        val saltEncoded = prefs.getString("salt:$normalized", null) ?: return AuthResult.NO_ACCOUNT
        val hashEncoded = prefs.getString("hash:$normalized", null) ?: return AuthResult.NO_ACCOUNT
        val salt = Base64.getDecoder().decode(saltEncoded)
        val expected = Base64.getDecoder().decode(hashEncoded)
        if (!AuthCrypto.verify(password, salt, expected)) return AuthResult.WRONG_PASSWORD
        session(context).edit().putString(KEY_SESSION_EMAIL, normalized).apply()
        return AuthResult.SUCCESS
    }
}
