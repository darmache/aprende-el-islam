package com.islam.paratodos

import android.content.Context
import android.content.Intent
import android.content.res.Configuration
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
import androidx.compose.runtime.CompositionLocalProvider
import androidx.activity.compose.LocalActivityResultRegistryOwner
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalClipboardManager
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.sp
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.unit.LayoutDirection
import android.graphics.Color
import androidx.compose.ui.graphics.Color as ComposeColor
import com.islam.paratodos.auth.AccountSync
import com.islam.paratodos.auth.AuthStore
import com.islam.paratodos.content.ContentProgressStore
import com.islam.paratodos.supabase.SupabaseSync
import com.islam.paratodos.ui.AppNav
import com.islam.paratodos.ui.screens.LoginScreen
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.theme.AppAccent
import com.islam.paratodos.ui.theme.AppFont
import com.islam.paratodos.ui.theme.IconColors
import com.islam.paratodos.ui.theme.IslamParaTodosTheme
import java.util.Locale

class MainActivity : ComponentActivity() {

    private var pendingDeepLink by mutableStateOf<String?>(null)

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        pendingDeepLink = intent.dataString
    }

    companion object {
        private const val PREFS = "islam_para_todos_progress"
        private const val KEY_UI_LANGUAGE = "ui_language"
        private const val KEY_DARK_MODE = "dark_mode"
        private const val KEY_ACCENT = "accent_index"
        private const val KEY_ICON_APPLIED = "accent_icon_applied"
        private const val KEY_ICON_PRIMARY = "icon_primary"
        private const val KEY_ICON_SECONDARY = "icon_secondary"
        private const val KEY_ICON_ONE_COLOR = "icon_one_color"
        private const val KEY_FONT = "font_choice"
        private const val KEY_FONT_SCALE = "font_scale"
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
        CrashLogger.install(this)
        super.onCreate(savedInstanceState)
        pendingDeepLink = intent?.dataString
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

            var fontChoice by remember {
                mutableStateOf(
                    AppFont.entries.getOrElse(prefs.getInt(KEY_FONT, 0)) { AppFont.SANS },
                )
            }
            var fontPercent by remember {
                mutableIntStateOf(prefs.getInt(KEY_FONT_SCALE, 100))
            }

            var uiLanguage by remember {
                mutableStateOf(
                    LessonLang.from(
                        prefs.getString(KEY_UI_LANGUAGE, null)
                            ?: runCatching { resources.configuration.locales.get(0)?.language }
                                .getOrNull()
                            ?: "es",
                    ),
                )
            }

            var crashReport by remember {
                mutableStateOf(CrashLogger.read(this@MainActivity))
            }
            val clipboard = LocalClipboardManager.current

            var sessionEmail by remember {
                mutableStateOf(AuthStore.currentEmail(this@MainActivity))
            }

            LaunchedEffect(sessionEmail) {
                if (sessionEmail != null) {
                    SupabaseSync.syncNow(this@MainActivity)
                }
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

            // Guardar ajustes de tema al cambiar, sin reiniciar la aplicación.
            LaunchedEffect(darkMode, accentIndex) {
                prefs.edit()
                    .putBoolean(KEY_DARK_MODE, darkMode)
                    .putInt(KEY_ACCENT, accentIndex)
                    .apply()
            }

            LaunchedEffect(fontChoice, fontPercent) {
                prefs.edit()
                    .putInt(KEY_FONT, fontChoice.ordinal)
                    .putInt(KEY_FONT_SCALE, fontPercent)
                    .apply()
            }

            LaunchedEffect(iconPrimary, iconSecondary, iconOneColor) {
                prefs.edit()
                    .putLong(KEY_ICON_PRIMARY, iconPrimary?.value?.toLong() ?: -1L)
                    .putLong(KEY_ICON_SECONDARY, iconSecondary?.value?.toLong() ?: -1L)
                    .putBoolean(KEY_ICON_ONE_COLOR, iconOneColor)
                    .apply()
            }

            LaunchedEffect(uiLanguage) {
                prefs.edit().putString(KEY_UI_LANGUAGE, uiLanguage.code).apply()
            }

            // Aplicar barra de estado y navegación según el modo claro/oscuro, inmediatamente.
            LaunchedEffect(darkMode, onWelcome) {
                val dark = darkMode || onWelcome
                runCatching {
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
            }

            // تطبيق اللغة المختارة على كل التطبيق فوراً (نصوص + اتجاه الكتابة).
            val locale = remember(uiLanguage) {
                Locale.forLanguageTag(uiLanguage.code + "-u-nu-latn")
            }
            val localizedContext = remember(locale) {
                val config = Configuration(this@MainActivity.resources.configuration)
                config.setLocale(locale)
                this@MainActivity.createConfigurationContext(config)
            }
            CompositionLocalProvider(
                // Explicitly provide the activity-result owner: without it,
                // rememberLauncherForActivityResult (export/import and the
                // notification-permission request) throws
                // IllegalStateException inside navigation destinations.
                LocalActivityResultRegistryOwner provides this@MainActivity,
                LocalContext provides localizedContext,
                LocalConfiguration provides localizedContext.resources.configuration,
                LocalLayoutDirection provides if (uiLanguage.rtl) {
                    LayoutDirection.Rtl
                } else {
                    LayoutDirection.Ltr
                },
            ) {
            IslamParaTodosTheme(
                accent = accent,
                darkTheme = darkMode,
                font = fontChoice,
                fontScale = fontPercent / 100f,
                iconColors = IconColors(
                    primary = iconPrimary ?: ComposeColor.Unspecified,
                    secondary = if (iconOneColor) {
                        iconPrimary ?: ComposeColor.Unspecified
                    } else {
                        iconSecondary ?: ComposeColor.Unspecified
                    },
                ),
            ) {
                crashReport?.let { report ->
                    AlertDialog(
                        onDismissRequest = {
                            CrashLogger.clear(this@MainActivity)
                            crashReport = null
                        },
                        title = { Text(stringResource(R.string.crash_report_title)) },
                        text = {
                            Column(
                                modifier = Modifier.verticalScroll(rememberScrollState()),
                            ) {
                                Text(
                                    text = report,
                                    fontSize = 11.sp,
                                    fontFamily = FontFamily.Monospace,
                                )
                            }
                        },
                        confirmButton = {
                            TextButton(
                                onClick = {
                                    clipboard.setText(AnnotatedString(report))
                                    CrashLogger.clear(this@MainActivity)
                                    crashReport = null
                                },
                            ) {
                                Text(stringResource(R.string.crash_report_copy))
                            }
                        },
                        dismissButton = {
                            TextButton(
                                onClick = {
                                    CrashLogger.clear(this@MainActivity)
                                    crashReport = null
                                },
                            ) {
                                Text(stringResource(R.string.crash_report_dismiss))
                            }
                        },
                    )
                }

                if (sessionEmail == null) {
                    LoginScreen(onAuthenticated = { sessionEmail = it })
                } else {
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
                    font = fontChoice,
                    fontPercent = fontPercent,
                    onFontChange = { chosen ->
                        fontChoice = chosen
                    },
                    onFontScaleChange = { percent ->
                        fontPercent = percent
                    },
                    onIconPrimaryChange = { color ->
                        iconPrimary = color
                    },
                    onIconSecondaryChange = { color ->
                        iconSecondary = color
                    },
                    onIconOneColorChange = { enabled ->
                        iconOneColor = enabled
                    },
                    onResetIconColors = {
                        iconPrimary = null
                        iconSecondary = null
                        iconOneColor = false
                    },
                    onSelectLanguage = { lang ->
                        prefs.edit().putString(KEY_UI_LANGUAGE, lang.code).apply()
                        LessonStore.setLessonLanguage(this@MainActivity, lang)
                        uiLanguage = lang
                    },
                    onWelcomeChanged = { onWelcome = it },
                    deepLink = pendingDeepLink,
                    onDeepLinkConsumed = { pendingDeepLink = null },
                    accountEmail = sessionEmail,
                    onLogout = {
                        val email = AuthStore.currentEmail(this@MainActivity)
                        if (email != null) AccountSync.saveFor(this@MainActivity, email)
                        AuthStore.logout(this@MainActivity)
                        ContentProgressStore.restore(
                            this@MainActivity,
                            ContentProgressStore.ProgressSnapshot(
                                opened = emptySet(),
                                completed = emptySet(),
                                favorites = emptySet(),
                                last = null,
                            ),
                        )
                        sessionEmail = null
                    },
                    onDeleteAccount = {
                        val email = AuthStore.currentEmail(this@MainActivity)
                        if (email != null) AccountSync.deleteFor(this@MainActivity, email)
                        AuthStore.deleteCurrentAccount(this@MainActivity)
                        ContentProgressStore.clearAll(this@MainActivity)
                        sessionEmail = null
                    },
                )
                }
            }
            }
        }
    }
}
