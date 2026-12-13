package com.islam.paratodos.ui.theme

import android.content.ComponentName
import android.content.Context
import android.content.pm.PackageManager

/**
 * Cambia el icono exterior (pantalla principal) según el tema elegido.
 * Usa activity-alias: solo un alias está habilitado a la vez.
 */
object LauncherIcons {

    private val aliases = mapOf(
        AppAccent.ROSE to "com.islam.paratodos.LauncherRose",
        AppAccent.EMERALD to "com.islam.paratodos.LauncherEmerald",
        AppAccent.AZURE to "com.islam.paratodos.LauncherAzure",
        AppAccent.VIOLET to "com.islam.paratodos.LauncherViolet",
        AppAccent.GOLD to "com.islam.paratodos.LauncherGold",
    )

    fun apply(context: Context, accent: AppAccent) {
        val pm = context.packageManager
        // Habilitar primero el elegido para no quedarse nunca sin icono.
        try {
            pm.setComponentEnabledSetting(
                ComponentName(context, aliases.getValue(accent)),
                PackageManager.COMPONENT_ENABLED_STATE_ENABLED,
                PackageManager.DONT_KILL_APP,
            )
        } catch (_: Exception) {
        }
        aliases.filterKeys { it != accent }.values.forEach { name ->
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
}
