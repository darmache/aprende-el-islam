package com.islam.paratodos

import android.content.Context
import android.content.res.Configuration
import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.Color as ComposeColor
import com.islam.paratodos.ui.AppNav
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.theme.AppAccent
import com.islam.paratodos.ui.theme.IconColors
import com.islam.paratodos.ui.theme.IslamParaTodosTheme
import com.islam.paratodos.ui.theme.LauncherIcons
import java.util.Locale

class MainActivity : ComponentActivity() {

    companion object {
        private const val PREFS = "islam_para_todos_progress"
        private const val KEY_UI_LANGUAGE = "ui_language"
        private const val KEY_DARK_MODE = "dark_mode"
        private const val KEY_ACCENT = "accent_index"
        private const val KEY_ICON_PRIMARY = "icon_primary"
        private const val KEY_ICON_SECONDARY = "icon_secondary"
        private const val KEY_ICON_ONE_COLOR = "icon_one_color"
    }

    override fun attachBaseContext(newBase: Context) {
        val prefs = newBase.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        val lang = prefs.getString(KEY_UI_LANGUAGE, null)
        val wrapped = if (lang.isNullOrBlank()) {
            newBase
        } else {
            val config = Configuration(newBase.resources.configuration)
            config.setLocale(Locale(lang))
            newBase.createConfigurationContext(config)
        }
        super.attachBaseContext(wrapped)
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()

        setContent {
            val prefs = remember {
                getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            }

            // Modo claro / oscuro y color del tema (guardados en preferencias).
            var darkMode by remember {
                mutableStateOf(prefs.getBoolean(KEY_DARK_MODE, false))
            }
            var accentIndex by remember {
                mutableIntStateOf(prefs.getInt(KEY_ACCENT, 0))
            }
            val accent = AppAccent.entries.getOrElse(accentIndex) { AppAccent.ROSE }

            // El icono exterior sigue al tema elegido.
            LaunchedEffect(accent) {
                LauncherIcons.apply(this@MainActivity, accent)
            }

            var uiLanguage by remember {
                mutableStateOf(
                    LessonLang.from(
                        prefs.getString(KEY_UI_LANGUAGE, null)
                            ?: resources.configuration.locales[0].language,
                    ),
                )
            }

            fun storedColor(key: String): ComposeColor? {
                val value = prefs.getLong(key, -1L)
                return if (value < 0L) null else ComposeColor(value.toULong())
            }

            var iconPrimary by remember {
                mutableStateOf(storedColor(KEY_ICON_PRIMARY))
            }
            var iconSecondary by remember {
                mutableStateOf(storedColor(KEY_ICON_SECONDARY))
            }
            var iconOneColor by remember {
                mutableStateOf(prefs.getBoolean(KEY_ICON_ONE_COLOR, false))
            }

            var onWelcome by remember { mutableStateOf(true) }

            LaunchedEffect(darkMode, accentIndex) {
                prefs.edit()
                    .putBoolean(KEY_DARK_MODE, darkMode)
                    .putInt(KEY_ACCENT, accentIndex)
                    .apply()
            }

            LaunchedEffect(darkMode, onWelcome) {
                val dark = darkMode || onWelcome
                this@MainActivity.enableEdgeToEdge(
                    statusBarStyle = if (dark) {
                        SystemBarStyle.dark(Color.TRANSPARENT)
                    } else {
                        SystemBarStyle.light(Color.TRANSPARENT, Color.TRANSPARENT)
                    },
                    navigationBarStyle = if (dark) {
                        SystemBarStyle.dark(Color.TRANSPARENT)
                    } else {
                        SystemBarStyle.light(Color.TRANSPARENT, Color.TRANSPARENT)
                    },
                )
            }

            IslamParaTodosTheme(
                accent = accent,
                darkTheme = darkMode,
                iconColors = IconColors(
                    primary = iconPrimary ?: ComposeColor.Unspecified,
                    secondary = if (iconOneColor) {
                        iconPrimary ?: ComposeColor.Unspecified
                    } else {
                        iconSecondary ?: ComposeColor.Unspecified
                    },
                ),
            ) {
                AppNav(
                    darkMode = darkMode,
                    accent = accent,
                    uiLanguage = uiLanguage,
                    iconPrimary = iconPrimary,
                    iconSecondary = iconSecondary,
                    iconOneColor = iconOneColor,
                    onToggleDark = { darkMode = !darkMode },
                    onSetDarkMode = { darkMode = it },
                    onAccentChange = { chosen -> accentIndex = chosen.ordinal },
                    onIconPrimaryChange = { color ->
                        iconPrimary = color
                        prefs.edit()
                            .putLong(KEY_ICON_PRIMARY, color?.value?.toLong() ?: -1L)
                            .apply()
                    },
                    onIconSecondaryChange = { color ->
                        iconSecondary = color
                        prefs.edit()
                            .putLong(KEY_ICON_SECONDARY, color?.value?.toLong() ?: -1L)
                            .apply()
                    },
                    onIconOneColorChange = { enabled ->
                        iconOneColor = enabled
                        prefs.edit().putBoolean(KEY_ICON_ONE_COLOR, enabled).apply()
                    },
                    onResetIconColors = {
                        iconPrimary = null
                        iconSecondary = null
                        iconOneColor = false
                        prefs.edit()
                            .putLong(KEY_ICON_PRIMARY, -1L)
                            .putLong(KEY_ICON_SECONDARY, -1L)
                            .putBoolean(KEY_ICON_ONE_COLOR, false)
                            .apply()
                    },
                    onSelectLanguage = { lang ->
                        prefs.edit().putString(KEY_UI_LANGUAGE, lang.code).apply()
                        LessonStore.setLessonLanguage(this@MainActivity, lang)
                        uiLanguage = lang
                        recreate()
                    },
                    onWelcomeChanged = { onWelcome = it },
                )
            }
        }
    }
}
