package com.islam.paratodos.ui.screens

import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.annotation.StringRes
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.ColorLens
import androidx.compose.material.icons.rounded.DarkMode
import androidx.compose.material.icons.rounded.Language
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.Palette
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material.icons.rounded.TextFields
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.auth.AccountSync
import com.islam.paratodos.auth.AuthResult
import com.islam.paratodos.auth.AuthStore
import com.islam.paratodos.content.ContentProgressStore
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.theme.AppAccent
import com.islam.paratodos.ui.theme.AppFont
import org.json.JSONArray
import org.json.JSONObject

private const val WHATSAPP_NUMBER = "+213770339835"
private const val WHATSAPP_LINK = "https://wa.me/213770339835"
private val WhatsAppGreen = Color(0xFF25D366)

private fun jsonStringSet(root: JSONObject, key: String): Set<String> {
    val arr = root.optJSONArray(key) ?: return emptySet()
    return (0 until arr.length()).map { arr.optString(it) }.filter { it.isNotBlank() }.toSet()
}

@StringRes
private fun AppAccent.labelRes(): Int = when (this) {
    AppAccent.ROSE -> R.string.theme_rose
    AppAccent.EMERALD -> R.string.theme_emerald
    AppAccent.AZURE -> R.string.theme_azure
    AppAccent.VIOLET -> R.string.theme_violet
    AppAccent.GOLD -> R.string.theme_gold
}

/**
 * Pantalla de ajustes: modo claro/oscuro, color del tema con vista previa,
 * idioma de la interfaz (español, árabe, portugués) y pie con el desarrollador.
 */
@Composable
fun SettingsScreen(
    darkMode: Boolean,
    accent: AppAccent,
    uiLanguage: LessonLang,
    iconPrimary: Color?,
    iconSecondary: Color?,
    iconOneColor: Boolean,
    onSetDarkMode: (Boolean) -> Unit,
    onAccentChange: (AppAccent) -> Unit,
    onSelectLanguage: (LessonLang) -> Unit,
    font: AppFont,
    fontPercent: Int,
    onFontChange: (AppFont) -> Unit,
    onFontScaleChange: (Int) -> Unit,
    onIconPrimaryChange: (Color?) -> Unit,
    onIconSecondaryChange: (Color?) -> Unit,
    onIconOneColorChange: (Boolean) -> Unit,
    onResetIconColors: () -> Unit,
    accountEmail: String? = null,
    onLogout: () -> Unit = {},
    onDeleteAccount: () -> Unit = {},
) {
    val scheme = MaterialTheme.colorScheme
    val context = LocalContext.current
    var showDeleteConfirm by remember { mutableStateOf(false) }
    var showChangePw by remember { mutableStateOf(false) }
    var showRecoveryDialog by remember { mutableStateOf(false) }
    var curPw by remember { mutableStateOf("") }
    var newPwCh by remember { mutableStateOf("") }
    var createdCode by remember { mutableStateOf<String?>(null) }
    val pwChangedMsg = stringResource(R.string.auth_password_changed)
    val pwWrongMsg = stringResource(R.string.auth_err_wrong_password)
    val pwWeakMsg = stringResource(R.string.auth_err_weak_password)
    val exportDoneMsg = stringResource(R.string.settings_export_done)
    val importDoneMsg = stringResource(R.string.settings_import_done)
    val importInvalidMsg = stringResource(R.string.settings_import_invalid)
    val exportLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.CreateDocument("application/json"),
    ) { uri ->
        if (uri != null) {
            try {
                val snap = ContentProgressStore.snapshot(context)
                val root = JSONObject()
                root.put("app", "islamparatodos")
                root.put("version", 1)
                root.put("opened", JSONArray(snap.opened.toList()))
                root.put("completed", JSONArray(snap.completed.toList()))
                root.put("favorites", JSONArray(snap.favorites.toList()))
                root.put("last", snap.last ?: JSONObject.NULL)
                context.contentResolver.openOutputStream(uri)?.use {
                    it.write(root.toString(2).toByteArray(Charsets.UTF_8))
                }
                Toast.makeText(context, exportDoneMsg, Toast.LENGTH_SHORT).show()
            } catch (e: Exception) {
                Toast.makeText(context, importInvalidMsg, Toast.LENGTH_LONG).show()
            }
        }
    }
    val importLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.OpenDocument(),
    ) { uri ->
        if (uri != null) {
            try {
                val text = context.contentResolver.openInputStream(uri)
                    ?.bufferedReader(Charsets.UTF_8)?.use { it.readText() }
                    ?: throw IllegalArgumentException("empty")
                val root = JSONObject(text)
                require(root.optString("app") == "islamparatodos")
                ContentProgressStore.restore(
                    context,
                    ContentProgressStore.ProgressSnapshot(
                        opened = jsonStringSet(root, "opened"),
                        completed = jsonStringSet(root, "completed"),
                        favorites = jsonStringSet(root, "favorites"),
                        last = root.optString("last").takeIf { it.isNotBlank() },
                    ),
                )
                accountEmail?.let { AccountSync.saveFor(context, it) }
                Toast.makeText(context, importDoneMsg, Toast.LENGTH_SHORT).show()
            } catch (e: Exception) {
                Toast.makeText(context, importInvalidMsg, Toast.LENGTH_LONG).show()
            }
        }
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
    ) {
        Column(
            modifier = Modifier
                .weight(1f)
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            Spacer(modifier = Modifier.height(14.dp))

            Text(
                text = stringResource(R.string.settings_title),
                fontSize = 28.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = scheme.onBackground,
            )

            // ---------- Apariencia: claro / oscuro ----------
            SettingsSectionLabel(
                text = stringResource(R.string.settings_appearance),
                icon = if (darkMode) Icons.Rounded.DarkMode else Icons.Rounded.LightMode,
            )
            Row(
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier.fillMaxWidth(),
            ) {
                AppearanceOption(
                    label = stringResource(R.string.settings_light),
                    icon = Icons.Rounded.LightMode,
                    selected = !darkMode,
                    modifier = Modifier.weight(1f),
                    onClick = { onSetDarkMode(false) },
                )
                AppearanceOption(
                    label = stringResource(R.string.settings_dark),
                    icon = Icons.Rounded.DarkMode,
                    selected = darkMode,
                    modifier = Modifier.weight(1f),
                    onClick = { onSetDarkMode(true) },
                )
            }

            // ---------- Fuente: tipo y tamaño ----------
            SettingsSectionLabel(
                text = stringResource(R.string.settings_font),
                icon = Icons.Rounded.TextFields,
            )
            Text(
                text = stringResource(R.string.settings_font_family),
                fontSize = 13.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground.copy(alpha = 0.65f),
            )
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                FontFamilyOption(
                    label = stringResource(R.string.settings_font_sans),
                    option = AppFont.SANS,
                    selected = font == AppFont.SANS,
                    onClick = { onFontChange(AppFont.SANS) },
                )
                FontFamilyOption(
                    label = stringResource(R.string.settings_font_serif),
                    option = AppFont.SERIF,
                    selected = font == AppFont.SERIF,
                    onClick = { onFontChange(AppFont.SERIF) },
                )
                FontFamilyOption(
                    label = stringResource(R.string.settings_font_mono),
                    option = AppFont.MONO,
                    selected = font == AppFont.MONO,
                    onClick = { onFontChange(AppFont.MONO) },
                )
            }
            Text(
                text = stringResource(R.string.settings_font_size),
                fontSize = 13.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground.copy(alpha = 0.65f),
            )
            Row(
                horizontalArrangement = Arrangement.spacedBy(8.dp),
                modifier = Modifier.fillMaxWidth(),
            ) {
                FontSizeChip(
                    label = stringResource(R.string.settings_font_small),
                    percent = 85,
                    selected = fontPercent == 85,
                    modifier = Modifier.weight(1f),
                    onClick = { onFontScaleChange(85) },
                )
                FontSizeChip(
                    label = stringResource(R.string.settings_font_normal),
                    percent = 100,
                    selected = fontPercent == 100,
                    modifier = Modifier.weight(1f),
                    onClick = { onFontScaleChange(100) },
                )
                FontSizeChip(
                    label = stringResource(R.string.settings_font_large),
                    percent = 115,
                    selected = fontPercent == 115,
                    modifier = Modifier.weight(1f),
                    onClick = { onFontScaleChange(115) },
                )
                FontSizeChip(
                    label = stringResource(R.string.settings_font_xlarge),
                    percent = 130,
                    selected = fontPercent == 130,
                    modifier = Modifier.weight(1f),
                    onClick = { onFontScaleChange(130) },
                )
            }
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(16.dp))
                    .background(scheme.surface)
                    .border(1.dp, scheme.outlineVariant, RoundedCornerShape(16.dp))
                    .padding(horizontal = 16.dp, vertical = 12.dp),
            ) {
                Text(
                    text = "السلام عليكم ورحمة الله · AaBbCc 123",
                    fontFamily = font.family,
                    fontSize = (15f * fontPercent / 100f).sp,
                    lineHeight = (23f * fontPercent / 100f).sp,
                    color = scheme.onSurface,
                )
            }

            Spacer(modifier = Modifier.height(4.dp))

            // ---------- Color del tema ----------
            SettingsSectionLabel(
                text = stringResource(R.string.settings_theme_color),
                icon = Icons.Rounded.Palette,
            )
            AppAccent.entries.chunked(2).forEach { rowAccents ->
                Row(
                    horizontalArrangement = Arrangement.spacedBy(12.dp),
                    modifier = Modifier.fillMaxWidth(),
                ) {
                    rowAccents.forEach { option ->
                        AccentOption(
                            accentOption = option,
                            selected = option == accent,
                            modifier = Modifier.weight(1f),
                            onClick = { onAccentChange(option) },
                        )
                    }
                    if (rowAccents.size == 1) {
                        Spacer(modifier = Modifier.weight(1f))
                    }
                }
            }

            ThemePreview(accent = accent, dark = darkMode)

            Spacer(modifier = Modifier.height(4.dp))

            // ---------- Colores de iconos ----------
            SettingsSectionLabel(
                text = stringResource(R.string.settings_icon_colors),
                icon = Icons.Rounded.ColorLens,
            )

            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(18.dp))
                    .background(scheme.surface)
                    .border(1.dp, scheme.outlineVariant, RoundedCornerShape(18.dp))
                    .padding(horizontal = 16.dp, vertical = 10.dp),
            ) {
                Text(
                    text = stringResource(R.string.settings_icon_one_color),
                    fontSize = 15.sp,
                    fontWeight = FontWeight.Medium,
                    color = scheme.onSurface,
                    modifier = Modifier.weight(1f),
                )
                Switch(
                    checked = iconOneColor,
                    onCheckedChange = onIconOneColorChange,
                )
            }

            IconColorSwatches(
                label = stringResource(R.string.settings_icon_primary),
                themeColor = scheme.primary,
                selected = iconPrimary,
                onSelect = onIconPrimaryChange,
            )

            if (!iconOneColor) {
                IconColorSwatches(
                    label = stringResource(R.string.settings_icon_secondary),
                    themeColor = scheme.secondary,
                    selected = iconSecondary,
                    onSelect = onIconSecondaryChange,
                )
            }

            Row(
                horizontalArrangement = Arrangement.End,
                modifier = Modifier.fillMaxWidth(),
            ) {
                TextButton(onClick = onResetIconColors) {
                    Text(
                        text = stringResource(R.string.settings_icon_reset),
                        fontSize = 14.sp,
                        fontWeight = FontWeight.Bold,
                        color = scheme.primary,
                    )
                }
            }

            Spacer(modifier = Modifier.height(4.dp))

            // ---------- Idioma ----------
            SettingsSectionLabel(
                text = stringResource(R.string.settings_language),
                icon = Icons.Rounded.Language,
            )
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                LanguageOption(
                    lang = LessonLang.ES,
                    nativeName = "Español",
                    selected = uiLanguage == LessonLang.ES,
                    onClick = { onSelectLanguage(LessonLang.ES) },
                )
                LanguageOption(
                    lang = LessonLang.AR,
                    nativeName = "العربية",
                    selected = uiLanguage == LessonLang.AR,
                    onClick = { onSelectLanguage(LessonLang.AR) },
                )
            }

            Spacer(modifier = Modifier.height(10.dp))

            // ---------- Cuenta ----------
            SettingsSectionLabel(
                text = stringResource(R.string.auth_account),
                icon = Icons.Rounded.Person,
            )
            Text(
                text = accountEmail ?: "",
                fontSize = 15.sp,
                color = scheme.onBackground.copy(alpha = 0.8f),
            )
            TextButton(onClick = onLogout) {
                Text(stringResource(R.string.auth_logout))
            }
            TextButton(onClick = { showDeleteConfirm = true }) {
                Text(
                    text = stringResource(R.string.auth_delete_account),
                    color = MaterialTheme.colorScheme.error,
                )
            }

            if (showDeleteConfirm) {
                AlertDialog(
                    onDismissRequest = { showDeleteConfirm = false },
                    title = { Text(stringResource(R.string.auth_delete_confirm_title)) },
                    text = { Text(stringResource(R.string.auth_delete_confirm_body)) },
                    confirmButton = {
                        TextButton(
                            onClick = {
                                showDeleteConfirm = false
                                onDeleteAccount()
                            },
                        ) {
                            Text(
                                text = stringResource(R.string.auth_delete_confirm_button),
                                color = MaterialTheme.colorScheme.error,
                            )
                        }
                    },
                    dismissButton = {
                        TextButton(onClick = { showDeleteConfirm = false }) {
                            Text(stringResource(R.string.auth_cancel))
                        }
                    },
                )
            }
            TextButton(onClick = { exportLauncher.launch("islamparatodos-progress.json") }) {
                Text(stringResource(R.string.settings_export_progress))
            }
            TextButton(onClick = { importLauncher.launch(arrayOf("application/json")) }) {
                Text(stringResource(R.string.settings_import_progress))
            }
            TextButton(onClick = { showChangePw = true }) {
                Text(stringResource(R.string.auth_change_password))
            }
            TextButton(
                onClick = {
                    createdCode = null
                    showRecoveryDialog = true
                },
            ) {
                Text(stringResource(R.string.auth_recovery_code_create))
            }

            if (showChangePw) {
                AlertDialog(
                    onDismissRequest = { showChangePw = false },
                    title = { Text(stringResource(R.string.auth_change_password)) },
                    text = {
                        Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                            OutlinedTextField(
                                value = curPw,
                                onValueChange = { curPw = it },
                                label = { Text(stringResource(R.string.auth_current_password)) },
                                singleLine = true,
                                modifier = Modifier.fillMaxWidth(),
                            )
                            OutlinedTextField(
                                value = newPwCh,
                                onValueChange = { newPwCh = it },
                                label = { Text(stringResource(R.string.auth_new_password_label)) },
                                singleLine = true,
                                modifier = Modifier.fillMaxWidth(),
                            )
                        }
                    },
                    confirmButton = {
                        TextButton(
                            onClick = {
                                when (AuthStore.changePassword(context, curPw, newPwCh)) {
                                    AuthResult.SUCCESS -> {
                                        showChangePw = false
                                        curPw = ""
                                        newPwCh = ""
                                        Toast.makeText(context, pwChangedMsg, Toast.LENGTH_SHORT).show()
                                    }
                                    AuthResult.WEAK_PASSWORD ->
                                        Toast.makeText(context, pwWeakMsg, Toast.LENGTH_LONG).show()
                                    else ->
                                        Toast.makeText(context, pwWrongMsg, Toast.LENGTH_LONG).show()
                                }
                            },
                        ) {
                            Text(stringResource(R.string.auth_done))
                        }
                    },
                    dismissButton = {
                        TextButton(onClick = { showChangePw = false }) {
                            Text(stringResource(R.string.auth_cancel))
                        }
                    },
                )
            }

            if (showRecoveryDialog) {
                AlertDialog(
                    onDismissRequest = { showRecoveryDialog = false },
                    title = { Text(stringResource(R.string.auth_recovery_save_title)) },
                    text = {
                        Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                            Text(stringResource(R.string.auth_recovery_save_body))
                            createdCode?.let { code ->
                                Text(
                                    text = code,
                                    fontSize = 22.sp,
                                    fontWeight = FontWeight.Bold,
                                    color = MaterialTheme.colorScheme.primary,
                                )
                            }
                            TextButton(
                                onClick = { createdCode = AuthStore.createRecoveryCode(context) },
                            ) {
                                Text(stringResource(R.string.auth_recovery_code_create))
                            }
                        }
                    },
                    confirmButton = {
                        TextButton(onClick = { showRecoveryDialog = false }) {
                            Text(stringResource(R.string.auth_done))
                        }
                    },
                )
            }

            Spacer(modifier = Modifier.height(10.dp))
        }

        // ---------- Pie: desarrollador + WhatsApp ----------
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier
                .fillMaxWidth()
                .padding(start = 20.dp, end = 20.dp, bottom = 22.dp),
        ) {
            Text(
                text = stringResource(R.string.settings_developer),
                fontSize = 15.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground.copy(alpha = 0.75f),
            )
            Spacer(modifier = Modifier.height(10.dp))
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.Center,
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .background(WhatsAppGreen)
                    .clickable { openWhatsAppContact(context) }
                    .padding(horizontal = 20.dp, vertical = 12.dp),
            ) {
                Icon(
                    painter = painterResource(R.drawable.ic_whatsapp),
                    contentDescription = stringResource(R.string.settings_contact),
                    tint = Color.White,
                    modifier = Modifier.size(26.dp),
                )
                Spacer(modifier = Modifier.width(10.dp))
                Text(
                    text = WHATSAPP_NUMBER,
                    fontSize = 16.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color.White,
                )
            }
        }
    }
}

@Composable
private fun SettingsSectionLabel(text: String, icon: ImageVector) {
    val scheme = MaterialTheme.colorScheme
    Row(verticalAlignment = Alignment.CenterVertically) {
        Icon(
            imageVector = icon,
            contentDescription = null,
            tint = scheme.primary,
            modifier = Modifier.size(20.dp),
        )
        Spacer(modifier = Modifier.width(8.dp))
        Text(
            text = text,
            fontSize = 17.sp,
            fontWeight = FontWeight.Bold,
            color = scheme.onBackground,
        )
    }
}

@Composable
private fun AppearanceOption(
    label: String,
    icon: ImageVector,
    selected: Boolean,
    modifier: Modifier = Modifier,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center,
        modifier = modifier
            .height(84.dp)
            .clip(RoundedCornerShape(20.dp))
            .background(if (selected) scheme.primary.copy(alpha = 0.14f) else scheme.surface)
            .border(
                width = if (selected) 2.dp else 1.dp,
                color = if (selected) scheme.primary else scheme.outlineVariant,
                shape = RoundedCornerShape(20.dp),
            )
            .clickable(onClick = onClick)
            .padding(12.dp),
    ) {
        Icon(
            imageVector = icon,
            contentDescription = null,
            tint = if (selected) scheme.primary else scheme.onSurface.copy(alpha = 0.6f),
            modifier = Modifier.size(28.dp),
        )
        Spacer(modifier = Modifier.height(6.dp))
        Text(
            text = label,
            fontSize = 14.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
            color = scheme.onSurface,
        )
    }
}

@Composable
private fun AccentOption(
    accentOption: AppAccent,
    selected: Boolean,
    modifier: Modifier = Modifier,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Box(
        modifier = modifier
            .height(96.dp)
            .clip(RoundedCornerShape(20.dp))
            .background(scheme.surface)
            .border(
                width = if (selected) 2.dp else 1.dp,
                color = if (selected) accentOption.primary else scheme.outlineVariant,
                shape = RoundedCornerShape(20.dp),
            )
            .clickable(onClick = onClick)
            .padding(14.dp),
    ) {
        Column(
            verticalArrangement = Arrangement.spacedBy(10.dp),
            modifier = Modifier.align(Alignment.CenterStart),
        ) {
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                ColorDot(color = accentOption.primary, size = 26.dp)
                ColorDot(color = accentOption.soft, size = 20.dp)
                Box(
                    modifier = Modifier
                        .size(16.dp)
                        .clip(CircleShape)
                        .background(accentOption.lightBackground)
                        .border(1.dp, scheme.outlineVariant, CircleShape),
                )
            }
            Text(
                text = stringResource(accentOption.labelRes()),
                fontSize = 15.sp,
                fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
                color = scheme.onSurface,
            )
        }
        if (selected) {
            Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .size(24.dp)
                    .clip(CircleShape)
                    .background(accentOption.primary),
            ) {
                Icon(
                    imageVector = Icons.Rounded.Check,
                    contentDescription = null,
                    tint = Color.White,
                    modifier = Modifier.size(15.dp),
                )
            }
        }
    }
}

@Composable
private fun ColorDot(color: Color, size: androidx.compose.ui.unit.Dp) {
    Box(
        modifier = Modifier
            .size(size)
            .clip(CircleShape)
            .background(color),
    )
}

@Composable
private fun ThemePreview(accent: AppAccent, dark: Boolean) {
    val scheme = MaterialTheme.colorScheme
    val previewBg = if (dark) accent.darkBackground else accent.lightBackground
    val previewCard = if (dark) accent.darkSurface else Color.White
    val previewText = if (dark) Color.White else Color(0xFF081F45)

    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text(
            text = stringResource(R.string.settings_preview),
            fontSize = 13.sp,
            fontWeight = FontWeight.SemiBold,
            color = scheme.onBackground.copy(alpha = 0.6f),
        )
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .height(128.dp)
                .clip(RoundedCornerShape(22.dp))
                .background(previewBg)
                .border(1.dp, scheme.outlineVariant, RoundedCornerShape(22.dp))
                .padding(14.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            // Barra superior de la vista previa
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(30.dp)
                    .clip(RoundedCornerShape(12.dp))
                    .background(accent.primary)
                    .padding(horizontal = 12.dp),
                contentAlignment = Alignment.CenterStart,
            ) {
                Box(
                    modifier = Modifier
                        .width(72.dp)
                        .height(7.dp)
                        .clip(RoundedCornerShape(percent = 50))
                        .background(Color.White.copy(alpha = 0.85f)),
                )
            }
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                Box(
                    modifier = Modifier
                        .weight(1f)
                        .height(52.dp)
                        .clip(RoundedCornerShape(14.dp))
                        .background(previewCard)
                        .padding(10.dp),
                ) {
                    Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Box(
                            modifier = Modifier
                                .width(56.dp)
                                .height(7.dp)
                                .clip(RoundedCornerShape(percent = 50))
                                .background(accent.primary.copy(alpha = 0.75f)),
                        )
                        Box(
                            modifier = Modifier
                                .width(38.dp)
                                .height(7.dp)
                                .clip(RoundedCornerShape(percent = 50))
                                .background(previewText.copy(alpha = 0.35f)),
                        )
                    }
                }
                Box(
                    modifier = Modifier
                        .size(52.dp)
                        .clip(CircleShape)
                        .background(accent.soft),
                    contentAlignment = Alignment.Center,
                ) {
                    Box(
                        modifier = Modifier
                            .size(20.dp)
                            .clip(CircleShape)
                            .background(accent.primary),
                    )
                }
            }
        }
    }
}

@Composable
private fun LanguageOption(
    lang: LessonLang,
    nativeName: String,
    selected: Boolean,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(18.dp))
            .background(if (selected) scheme.primary.copy(alpha = 0.14f) else scheme.surface)
            .border(
                width = if (selected) 2.dp else 1.dp,
                color = if (selected) scheme.primary else scheme.outlineVariant,
                shape = RoundedCornerShape(18.dp),
            )
            .clickable(onClick = onClick)
            .padding(horizontal = 16.dp, vertical = 14.dp),
    ) {
        Box(
            contentAlignment = Alignment.Center,
            modifier = Modifier
                .size(40.dp)
                .clip(CircleShape)
                .background(scheme.primary.copy(alpha = 0.16f)),
        ) {
            Text(
                text = lang.chip,
                fontSize = 13.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.primary,
            )
        }
        Spacer(modifier = Modifier.width(14.dp))
        Text(
            text = nativeName,
            fontSize = 17.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
            color = scheme.onSurface,
            modifier = Modifier.weight(1f),
        )
        if (selected) {
            Icon(
                imageVector = Icons.Rounded.Check,
                contentDescription = null,
                tint = scheme.primary,
                modifier = Modifier.size(22.dp),
            )
        }
    }
}

private val IconPalette: List<Color> = listOf(
    Color(0xFFE11D48),
    Color(0xFFF97316),
    Color(0xFFD97706),
    Color(0xFF059669),
    Color(0xFF0D9488),
    Color(0xFF2563EB),
    Color(0xFF7C3AED),
    Color(0xFFDB2777),
)

@Composable
private fun IconColorSwatches(
    label: String,
    themeColor: Color,
    selected: Color?,
    onSelect: (Color?) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text(
            text = label,
            fontSize = 14.sp,
            fontWeight = FontWeight.SemiBold,
            color = scheme.onSurface.copy(alpha = 0.85f),
        )
        Row(
            horizontalArrangement = Arrangement.spacedBy(10.dp),
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(vertical = 2.dp),
        ) {
            IconSwatch(
                color = themeColor,
                selected = selected == null,
                onClick = { onSelect(null) },
            )
            IconPalette.forEach { color ->
                IconSwatch(
                    color = color,
                    selected = selected == color,
                    onClick = { onSelect(color) },
                )
            }
        }
        Text(
            text = stringResource(R.string.settings_icon_theme),
            fontSize = 11.sp,
            color = scheme.onSurface.copy(alpha = 0.55f),
        )
    }
}

@Composable
private fun IconSwatch(
    color: Color,
    selected: Boolean,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Box(
        contentAlignment = Alignment.Center,
        modifier = Modifier
            .size(42.dp)
            .clip(CircleShape)
            .background(color)
            .border(
                width = if (selected) 3.dp else 1.dp,
                color = if (selected) scheme.onBackground else scheme.outlineVariant,
                shape = CircleShape,
            )
            .clickable(onClick = onClick),
    ) {
        if (selected) {
            Icon(
                imageVector = Icons.Rounded.Check,
                contentDescription = null,
                tint = if (color.luminance() > 0.55f) Color(0xFF111827) else Color.White,
                modifier = Modifier.size(20.dp),
            )
        }
    }
}

@Composable
private fun FontFamilyOption(
    label: String,
    option: AppFont,
    selected: Boolean,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(16.dp))
            .background(if (selected) scheme.primary.copy(alpha = 0.14f) else scheme.surface)
            .border(
                width = if (selected) 2.dp else 1.dp,
                color = if (selected) scheme.primary else scheme.outlineVariant,
                shape = RoundedCornerShape(16.dp),
            )
            .clickable(onClick = onClick)
            .padding(horizontal = 16.dp, vertical = 12.dp),
    ) {
        Text(
            text = "السلام عليكم Aa",
            fontFamily = option.family,
            fontSize = 17.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
            color = scheme.onSurface,
            modifier = Modifier.weight(1f),
        )
        Text(
            text = label,
            fontSize = 13.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
            color = if (selected) scheme.primary else scheme.onSurface.copy(alpha = 0.65f),
        )
        if (selected) {
            Spacer(modifier = Modifier.width(8.dp))
            Icon(
                imageVector = Icons.Rounded.Check,
                contentDescription = null,
                tint = scheme.primary,
                modifier = Modifier.size(20.dp),
            )
        }
    }
}

@Composable
private fun FontSizeChip(
    label: String,
    percent: Int,
    selected: Boolean,
    modifier: Modifier = Modifier,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Box(
        contentAlignment = Alignment.Center,
        modifier = modifier
            .clip(RoundedCornerShape(50))
            .background(if (selected) scheme.primary else scheme.surface)
            .border(
                width = 1.dp,
                color = if (selected) scheme.primary else scheme.outlineVariant,
                shape = RoundedCornerShape(50),
            )
            .clickable(onClick = onClick)
            .padding(vertical = 9.dp, horizontal = 4.dp),
    ) {
        Text(
            text = label,
            fontSize = 13.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
            color = if (selected) Color.White else scheme.onSurface,
            maxLines = 1,
        )
    }
}
