package com.islam.paratodos.ui.theme

import android.content.ComponentName
import android.content.Context
import android.content.pm.PackageManager

/**
 * Cambia el icono exterior (pantalla principal) según el tema elegido.
 * Usa activity-alias: solo un alias está habilitado a la vez.
 *
 * `protectedComponent` evita deshabilitar el alias desde el que se lanzó la
 * tarea actual (eso haría que Android cerrara la aplicación).
 */
object LauncherIcons {

    private val aliases = mapOf(
        AppAccent.ROSE to "com.islam.paratodos.LauncherRose",
        AppAccent.EMERALD to "com.islam.paratodos.LauncherEmerald",
        AppAccent.AZURE to "com.islam.paratodos.LauncherAzure",
        AppAccent.VIOLET to "com.islam.paratodos.LauncherViolet",
        AppAccent.GOLD to "com.islam.paratodos.LauncherGold",
    )

    fun apply(context: Context, accent: AppAccent, protectedComponent: String? = null) {
        val pm = context.packageManager
        val keep = aliases.getValue(accent)
        // Habilitar primero el elegido para no quedarse nunca sin icono.
        try {
            pm.setComponentEnabledSetting(
                ComponentName(context, keep),
                PackageManager.COMPONENT_ENABLED_STATE_ENABLED,
                PackageManager.DONT_KILL_APP,
            )
        } catch (_: Exception) {
        }
        aliases.values.filter { it != keep && it != protectedComponent }.forEach { name ->
            try {
                pm.setComponentEnabledSetting(
                    ComponentName(context, name),
                    PackageManager.COMPONENT_ENABLED_STATE_DISABLED,
                    PackageManager.DONT_KILL_APP,
                )
            } catch (_: Exception) {
            }
        }
    }

    /** Nombres de los alias, para saber si la tarea se lanzó desde uno de ellos. */
    fun isAlias(className: String?): Boolean = className != null && className in aliases.values
}
