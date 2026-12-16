package com.islam.paratodos

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity

/**
 * Puerta de entrada de los alias del icono (LauncherRose, LauncherEmerald...).
 *
 * Los alias del lanzador abren esta actividad, que arranca [MainActivity] y se
 * cierra de inmediato. Así la tarea queda enraizada en MainActivity y cambiar
 * el icono del tema (habilitar/deshabilitar alias) ya no cierra la aplicación.
 */
class EntryActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        startActivity(
            Intent(this, MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP),
        )
        finish()
    }
}
