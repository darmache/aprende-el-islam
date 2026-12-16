package com.islam.paratodos.ui.theme

import android.content.ComponentName
import android.content.Context
import android.content.pm.PackageManager

/**
 * El icono de lanzamiento es ahora único y fijo (mipmap/ic_launcher).
 *
 * Esta clase se mantiene por compatibilidad, pero ya no habilita ni deshabilita
 * activity-aliases del lanzador, que era la causa del cierre de la aplicación
 * al cambiar de tema. Los cambios de color se aplican solo dentro de la app
 * a través de [IslamParaTodosTheme] y nunca afectan al icono de la pantalla principal.
 */
object LauncherIcons {

    private val aliases = mapOf(
        AppAccent.ROSE to "com.islam.paratodos.LauncherRose",
        AppAccent.EMERALD to "com.islam.paratodos.LauncherEmerald",
        AppAccent.AZURE to "com.islam.paratodos.LauncherAzure",
        AppAccent.VIOLET to "com.islam.paratodos.LauncherViolet",
        AppAccent.GOLD to "com.islam.paratodos.LauncherGold",
    )

    /**
     * No-op: el icono exterior es fijo y no cambia con el tema interior.
     * Se conserva el método para evitar referencias rotas en el código existente.
     */
    fun apply(context: Context, accent: AppAccent, protectedComponent: String? = null) {
        // No se toca ningún alias: el lanzador usa un único icono fijo.
    }

    /** Siempre devuelve falso: no hay alias activos como lanzador. */
    fun isAlias(className: String?): Boolean = false
}
