package com.islam.paratodos

import android.content.Context
import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * Registra el último fallo no capturado en un archivo local para poder
 * mostrarlo y diagnosticarlo. No envía nada a ningún servidor: el informe
 * solo se guarda en el dispositivo (copia manual del usuario si quiere).
 */
object CrashLogger {
    private const val FILE = "crash_last.txt"

    fun install(context: Context) {
        val previous = Thread.getDefaultUncaughtExceptionHandler()
        Thread.setDefaultUncaughtExceptionHandler { thread, throwable ->
            try {
                val header = SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US).format(Date()) +
                    "\nIslam Para Todos " + BuildConfig.VERSION_NAME +
                    " (" + BuildConfig.VERSION_CODE + ")\n\n"
                val text = header + throwable.stackTraceToString()
                runCatching {
                    File(context.filesDir, FILE).writeText(text)
                    context.getExternalFilesDir(null)?.let { File(it, FILE).writeText(text) }
                }
            } catch (_: Exception) {
                // Si ni el registro funciona, que siga el manejador original.
            }
            if (previous != null) {
                previous.uncaughtException(thread, throwable)
            } else {
                android.os.Process.killProcess(android.os.Process.myPid())
            }
        }
    }

    fun read(context: Context): String? = runCatching {
        File(context.filesDir, FILE).takeIf { it.exists() }?.readText()?.take(6000)
    }.getOrNull()?.takeIf { it.isNotBlank() }

    fun clear(context: Context) {
        runCatching { File(context.filesDir, FILE).delete() }
    }
}
