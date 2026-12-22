package com.islam.paratodos.prayer

import android.content.Context

/**
 * Ajustes del reloj de la pantalla principal:
 * tema de fondo (0 automático cambiante, 1 insignia, 2 Kaaba,
 * 3 esmeralda, 4 azul marino, 5 burdeos) y posición (0 esquina circular,
 * 1 centro, 2 banda inferior).
 */
object HomeClockSettings {
    private const val PREFS = "home_clock_v1"

    fun theme(context: Context): Int =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .getInt("theme", 1).coerceIn(0, 5)

    fun position(context: Context): Int =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .getInt("position", 0).coerceIn(0, 2)

    fun save(context: Context, theme: Int, position: Int) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit()
            .putInt("theme", theme.coerceIn(0, 5))
            .putInt("position", position.coerceIn(0, 2))
            .apply()
    }
}
