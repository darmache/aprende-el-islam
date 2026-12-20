package com.islam.paratodos.supabase

import com.islam.paratodos.auth.AuthResult
import com.islam.paratodos.content.ContentProgressStore
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

data class SupabaseSession(
    val accessToken: String,
    val refreshToken: String,
    val userId: String,
    val email: String,
)

sealed interface SupabaseOutcome {
    data class Ok(val session: SupabaseSession) : SupabaseOutcome
    data class Fail(val result: AuthResult) : SupabaseOutcome
}

/**
 * Cliente Supabase mínimo sobre HttpURLConnection (sin dependencias
 * nuevas): Auth REST + PostgREST para la tabla user_progress.
 * Todos los métodos son bloqueantes: deben llamarse desde Dispatchers.IO.
 */
class SupabaseClient(
    private val baseUrl: String = SupabaseConfig.baseUrl,
    private val anonKey: String = SupabaseConfig.anonKey,
) {
    private data class HttpResult(val code: Int, val body: String)

    private fun request(
        method: String,
        path: String,
        bearer: String,
        jsonBody: JSONObject? = null,
        extraHeaders: Map<String, String> = emptyMap(),
    ): HttpResult {
        val connection = (URL(baseUrl + path).openConnection() as HttpURLConnection).apply {
            requestMethod = method
            connectTimeout = 15_000
            readTimeout = 20_000
            setRequestProperty("apikey", anonKey)
            setRequestProperty("Authorization", "Bearer $bearer")
            setRequestProperty("Content-Type", "application/json")
            extraHeaders.forEach { (k, v) -> setRequestProperty(k, v) }
            if (jsonBody != null) {
                doOutput = true
                outputStream.use { it.write(jsonBody.toString().toByteArray(Charsets.UTF_8)) }
            }
        }
        return try {
            val stream = if (connection.responseCode < 400) connection.inputStream else connection.errorStream
            val text = stream?.bufferedReader(Charsets.UTF_8)?.readText() ?: ""
            HttpResult(connection.responseCode, text)
        } finally {
            connection.disconnect()
        }
    }

    private fun parseSession(json: JSONObject): SupabaseSession? {
        val access = json.optString("access_token")
        val user = json.optJSONObject("user") ?: return null
        val id = user.optString("id")
        if (access.isBlank() || id.isBlank()) return null
        return SupabaseSession(
            accessToken = access,
            refreshToken = json.optString("refresh_token"),
            userId = id,
            email = user.optString("email"),
        )
    }

    private fun errorMessage(body: String): String =
        runCatching { JSONObject(body).optString("msg", JSONObject(body).optString("message")) }
            .getOrDefault(body)

    fun signUp(email: String, password: String): SupabaseOutcome {
        val body = JSONObject()
            .put("email", email)
            .put("password", password)
        return try {
            val res = request("POST", "/auth/v1/signup", anonKey, body)
            val json = runCatching { JSONObject(res.body) }.getOrDefault(JSONObject())
            when {
                res.code in 200..299 -> {
                    val session = parseSession(json)
                    if (session != null) SupabaseOutcome.Ok(session)
                    else SupabaseOutcome.Fail(AuthResult.EMAIL_CONFIRM_REQUIRED)
                }
                res.code == 422 || errorMessage(res.body).contains("already", ignoreCase = true) ->
                    SupabaseOutcome.Fail(AuthResult.EMAIL_EXISTS)
                else -> SupabaseOutcome.Fail(AuthResult.SUPABASE_ERROR)
            }
        } catch (e: Exception) {
            SupabaseOutcome.Fail(AuthResult.NETWORK_ERROR)
        }
    }

    fun signIn(email: String, password: String): SupabaseOutcome {
        val body = JSONObject()
            .put("email", email)
            .put("password", password)
        return try {
            val res = request("POST", "/auth/v1/token?grant_type=password", anonKey, body)
            val json = runCatching { JSONObject(res.body) }.getOrDefault(JSONObject())
            when {
                res.code in 200..299 -> {
                    val session = parseSession(json)
                    if (session != null) SupabaseOutcome.Ok(session)
                    else SupabaseOutcome.Fail(AuthResult.SUPABASE_ERROR)
                }
                res.code == 400 || res.code == 401 -> SupabaseOutcome.Fail(AuthResult.WRONG_PASSWORD)
                else -> SupabaseOutcome.Fail(AuthResult.SUPABASE_ERROR)
            }
        } catch (e: Exception) {
            SupabaseOutcome.Fail(AuthResult.NETWORK_ERROR)
        }
    }

    fun fetchProgress(accessToken: String, userId: String): ContentProgressStore.ProgressSnapshot? {
        return try {
            val path = "/rest/v1/user_progress?select=opened,completed,favorites,last_lesson_id&user_id=eq.$userId"
            val res = request("GET", path, accessToken)
            if (res.code !in 200..299) return null
            val array = JSONArray(res.body)
            val row = array.optJSONObject(0) ?: return null
            ContentProgressStore.ProgressSnapshot(
                opened = row.stringSet("opened"),
                completed = row.stringSet("completed"),
                favorites = row.stringSet("favorites"),
                last = row.optString("last_lesson_id").takeIf { it.isNotBlank() },
            )
        } catch (e: Exception) {
            null
        }
    }

    fun upsertProgress(
        accessToken: String,
        userId: String,
        snapshot: ContentProgressStore.ProgressSnapshot,
    ): Boolean {
        return try {
            val body = JSONObject()
                .put("user_id", userId)
                .put("opened", JSONArray(snapshot.opened.toList()))
                .put("completed", JSONArray(snapshot.completed.toList()))
                .put("favorites", JSONArray(snapshot.favorites.toList()))
                .put("last_lesson_id", snapshot.last ?: JSONObject.NULL)
                .put("updated_at", java.time.Instant.now().toString())
            val res = request(
                method = "POST",
                path = "/rest/v1/user_progress?on_conflict=user_id",
                bearer = accessToken,
                jsonBody = body,
                extraHeaders = mapOf("Prefer" to "resolution=merge-duplicates,return=minimal"),
            )
            res.code in 200..299
        } catch (e: Exception) {
            false
        }
    }

    private fun JSONObject.stringSet(key: String): Set<String> {
        val arr = optJSONArray(key) ?: return emptySet()
        return (0 until arr.length()).mapNotNull { arr.optString(it).takeIf { s -> s.isNotBlank() } }.toSet()
    }
}
