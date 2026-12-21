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
    INVALID_RECOVERY_CODE,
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
            .remove("rec_salt:$normalized")
            .remove("rec_hash:$normalized")
            .apply()
        logout(context)
        return true
    }

    // Código de recuperación mostrado una sola vez tras registrarse.
    private var pendingRecoveryCode: String? = null

    fun takePendingRecoveryCode(): String? {
        val code = pendingRecoveryCode
        pendingRecoveryCode = null
        return code
    }

    private fun newRecoveryCode(): String {
        val alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
        val random = java.security.SecureRandom()
        return (1..8).map { alphabet[random.nextInt(alphabet.length)] }.joinToString("")
    }

    private fun storeRecoveryCode(context: Context, normalizedEmail: String, code: String) {
        val salt = AuthCrypto.randomSalt()
        val hash = AuthCrypto.hashPassword(code, salt)
        accounts(context).edit()
            .putString("rec_salt:$normalizedEmail", Base64.getEncoder().encodeToString(salt))
            .putString("rec_hash:$normalizedEmail", Base64.getEncoder().encodeToString(hash))
            .apply()
    }

    /** Crea (o rota) el código de recuperación de la cuenta activa. */
    fun createRecoveryCode(context: Context): String? {
        val normalized = AuthCrypto.normalizeEmail(currentEmail(context) ?: return null)
        if (!accounts(context).contains("salt:$normalized")) return null
        val code = newRecoveryCode()
        storeRecoveryCode(context, normalized, code)
        return code
    }

    fun changePassword(context: Context, current: String, newPassword: String): AuthResult {
        val email = currentEmail(context) ?: return AuthResult.NO_ACCOUNT
        if (newPassword.length < MIN_PASSWORD_LENGTH) return AuthResult.WEAK_PASSWORD
        if (login(context, email, current) != AuthResult.SUCCESS) return AuthResult.WRONG_PASSWORD
        val normalized = AuthCrypto.normalizeEmail(email)
        val salt = AuthCrypto.randomSalt()
        val hash = AuthCrypto.hashPassword(newPassword, salt)
        accounts(context).edit()
            .putString("salt:$normalized", Base64.getEncoder().encodeToString(salt))
            .putString("hash:$normalized", Base64.getEncoder().encodeToString(hash))
            .apply()
        return AuthResult.SUCCESS
    }

    /** Restablece la contraseña con el código de recuperación (un solo uso). */
    fun resetPasswordWithRecovery(
        context: Context,
        emailRaw: String,
        codeRaw: String,
        newPassword: String,
    ): AuthResult {
        val normalized = AuthCrypto.normalizeEmail(emailRaw)
        if (!AuthCrypto.isValidEmail(normalized)) return AuthResult.INVALID_EMAIL
        if (newPassword.length < MIN_PASSWORD_LENGTH) return AuthResult.WEAK_PASSWORD
        val prefs = accounts(context)
        if (!prefs.contains("salt:$normalized")) return AuthResult.NO_ACCOUNT
        val recSaltEncoded = prefs.getString("rec_salt:$normalized", null)
            ?: return AuthResult.INVALID_RECOVERY_CODE
        val recHashEncoded = prefs.getString("rec_hash:$normalized", null)
            ?: return AuthResult.INVALID_RECOVERY_CODE
        val code = codeRaw.uppercase().replace("-", "").replace(" ", "").trim()
        val recSalt = Base64.getDecoder().decode(recSaltEncoded)
        val recHash = Base64.getDecoder().decode(recHashEncoded)
        if (!AuthCrypto.verify(code, recSalt, recHash)) return AuthResult.INVALID_RECOVERY_CODE
        val salt = AuthCrypto.randomSalt()
        val hash = AuthCrypto.hashPassword(newPassword, salt)
        prefs.edit()
            .putString("salt:$normalized", Base64.getEncoder().encodeToString(salt))
            .putString("hash:$normalized", Base64.getEncoder().encodeToString(hash))
            .remove("rec_salt:$normalized")
            .remove("rec_hash:$normalized")
            .apply()
        return AuthResult.SUCCESS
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
        val code = newRecoveryCode()
        storeRecoveryCode(context, normalized, code)
        pendingRecoveryCode = code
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
