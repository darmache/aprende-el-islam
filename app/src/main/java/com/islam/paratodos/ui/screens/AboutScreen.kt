package com.islam.paratodos.ui.screens

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.widget.Toast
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
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Info
import androidx.compose.material.icons.rounded.MenuBook
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.lessons.LessonLang

private val WhatsAppGreen = Color(0xFF25D366)

private const val SUPPORT_EMAIL = "micaminoalislammx@gmail.com"
private const val PRIVACY_POLICY_URL =
    "https://telegra.ph/Política-de-privacidad--Islam-Para-Todos-12-21-2"

/**
 * Abre un enlace externo sin cerrar nunca la app: el contexto local es un
 * ContextWrapper localizado (no una Activity), así que sin
 * FLAG_ACTIVITY_NEW_TASK Android lanzaría AndroidRuntimeException y la app
 * se cerraría al pulsar (mismo fallo que ya tenía el botón de WhatsApp).
 * Si no hay app que lo abra, se avisa con un Toast en vez de cerrar.
 */
private fun openExternal(context: Context, intent: Intent) {
    intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
    try {
        context.startActivity(intent)
    } catch (_: Exception) {
        Toast.makeText(context, R.string.about_open_failed, Toast.LENGTH_LONG).show()
    }
}

/**
 * Pantalla «Acerca de»: presentación de la aplicación, su misión,
 * lo que ofrece, sus fuentes y su objetivo.
 */
@Composable
fun AboutScreen(onBack: () -> Unit) {
    val scheme = MaterialTheme.colorScheme
    val context = LocalContext.current
    val isDark = scheme.background.luminance() < 0.5f
    val lang = remember { LessonStore.lessonLanguage(context) }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background)
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 20.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Spacer(modifier = Modifier.height(10.dp))

        Row(verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = onBack) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back),
                    tint = scheme.onBackground,
                    modifier = Modifier.size(26.dp),
                )
            }
            Spacer(modifier = Modifier.width(4.dp))
            Text(
                text = stringResource(R.string.drawer_about),
                fontSize = 26.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = scheme.onBackground,
            )
        }

        Box(
            contentAlignment = Alignment.Center,
            modifier = Modifier
                .align(Alignment.CenterHorizontally)
                .size(84.dp)
                .clip(CircleShape)
                .background(scheme.primary.copy(alpha = 0.14f)),
        ) {
            Icon(
                imageVector = Icons.Rounded.Info,
                contentDescription = null,
                tint = scheme.primary,
                modifier = Modifier.size(42.dp),
            )
        }

        Text(
            text = stringResource(R.string.about_intro),
            fontSize = 16.5.sp,
            lineHeight = 27.sp,
            color = scheme.onBackground.copy(alpha = 0.88f),
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )

        AboutCard(title = stringResource(R.string.about_mission_title)) {
            Text(
                text = stringResource(R.string.about_mission),
                fontSize = 15.5.sp,
                lineHeight = 25.sp,
                color = scheme.onSurface.copy(alpha = 0.88f),
            )
        }

        AboutCard(title = stringResource(R.string.about_features_title)) {
            val features = listOf(
                R.string.about_feature_1,
                R.string.about_feature_2,
                R.string.about_feature_3,
                R.string.about_feature_4,
                R.string.about_feature_5,
                R.string.about_feature_6,
                R.string.about_feature_7,
                R.string.about_feature_8,
            )
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                features.forEach { featureRes ->
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Box(
                            contentAlignment = Alignment.Center,
                            modifier = Modifier
                                .size(24.dp)
                                .clip(CircleShape)
                                .background(scheme.primary.copy(alpha = 0.16f)),
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Check,
                                contentDescription = null,
                                tint = scheme.primary,
                                modifier = Modifier.size(14.dp),
                            )
                        }
                        Spacer(modifier = Modifier.width(10.dp))
                        Text(
                            text = stringResource(featureRes),
                            fontSize = 15.5.sp,
                            lineHeight = 23.sp,
                            color = scheme.onSurface.copy(alpha = 0.9f),
                        )
                    }
                }
            }
        }

        AboutCard(
            title = stringResource(R.string.about_sources_title),
            icon = Icons.Rounded.MenuBook,
        ) {
            Text(
                text = stringResource(R.string.about_sources),
                fontSize = 15.5.sp,
                lineHeight = 25.sp,
                color = scheme.onSurface.copy(alpha = 0.88f),
            )
        }

        AboutCard(title = stringResource(R.string.about_goal_title)) {
            Text(
                text = stringResource(R.string.about_goal),
                fontSize = 15.5.sp,
                lineHeight = 25.sp,
                color = scheme.onSurface.copy(alpha = 0.88f),
            )
        }

        Text(
            text = stringResource(R.string.about_closing),
            fontSize = 16.sp,
            lineHeight = 27.sp,
            fontWeight = FontWeight.SemiBold,
            fontFamily = FontFamily.Serif,
            color = scheme.primary,
            textAlign = TextAlign.Center,
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 10.dp),
        )

        DedicationCard(lang = lang, isDark = isDark)

        Spacer(modifier = Modifier.height(6.dp))

        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier
                .fillMaxWidth()
                .padding(bottom = 26.dp),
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
                    text = "+213770339835",
                    fontSize = 16.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color.White,
                )
            }
            Spacer(modifier = Modifier.height(12.dp))
            TextButton(
                onClick = {
                    openExternal(context, Intent(Intent.ACTION_VIEW, Uri.parse(PRIVACY_POLICY_URL)))
                },
            ) {
                Text(stringResource(R.string.about_privacy_policy))
            }
            TextButton(
                onClick = {
                    openExternal(
                        context,
                        Intent(Intent.ACTION_SENDTO, Uri.parse("mailto:$SUPPORT_EMAIL")),
                    )
                },
            ) {
                Text(stringResource(R.string.about_support_email))
            }
        }
    }
}

@Composable
private fun AboutCard(
    title: String,
    icon: ImageVector? = null,
    content: @Composable () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Column(
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(scheme.surface)
            .border(1.dp, scheme.outlineVariant, RoundedCornerShape(20.dp))
            .padding(18.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            if (icon != null) {
                Icon(
                    imageVector = icon,
                    contentDescription = null,
                    tint = scheme.primary,
                    modifier = Modifier.size(20.dp),
                )
                Spacer(modifier = Modifier.width(8.dp))
            }
            Text(
                text = title,
                fontSize = 17.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.onSurface,
            )
        }
        content()
    }
}

/**
 * Tarjeta de elegancia con marco dorado y zoclo estilo islámico.
 * Muestra el texto del édedicace en el idioma seleccionado,
 * con dirección de escritura automática (RTL árabe, LTR español)
 * y soporte para los dos temas de color.
 */
@Composable
private fun DedicationCard(lang: LessonLang, isDark: Boolean) {
    val scheme = MaterialTheme.colorScheme
    val context = LocalContext.current
    val gold = Color(0xFFD4A017)
    val goldDark = Color(0xFFB8860B)
    val frame = if (isDark) goldDark else gold

    // Fuerza el idioma de los recursos según la elección del usuario (AR/ES),
    // independientemente del idioma del sistema.
    val dedicatedContext = context.createConfigurationContext(
        android.content.res.Configuration().apply {
            setLocale(if (lang == LessonLang.AR) java.util.Locale("ar") else java.util.Locale("es"))
        },
    )

    val res = dedicatedContext.resources
    val title = res.getString(R.string.about_dedication_title)
    val basmala = res.getString(R.string.about_dedication_basmala)
    val subtitle = res.getString(R.string.about_dedication_subtitle)
    val names = res.getString(R.string.about_dedication_names)
    val body = res.getString(R.string.about_dedication_body, names)

    val align = if (lang.rtl) TextAlign.End else TextAlign.Start

    Box(
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 4.dp, vertical = 2.dp)
            .clip(RoundedCornerShape(26.dp)),
        contentAlignment = Alignment.Center,
    ) {
        // Marco dorado exterior
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(26.dp))
                .background(frame)
                .padding(3.dp),
        ) {
            // Fondo interior suave
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(if (isDark) scheme.surfaceVariant else Color.White)
                    .clip(RoundedCornerShape(22.dp))
                    .padding(20.dp),
            ) {
                // Adorno superior (línea dorada con centro)
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.Center,
                ) {
                    Spacer(modifier = Modifier.weight(1f))
                    Box(
                        modifier = Modifier
                            .size(10.dp)
                            .clip(CircleShape)
                            .background(frame),
                    )
                    Spacer(modifier = Modifier.weight(1f))
                }
                Spacer(modifier = Modifier.height(12.dp))

                // Basmala (en árabe o español, centrado y destacada)
                Text(
                    text = basmala,
                    fontSize = 16.sp,
                    fontWeight = FontWeight.SemiBold,
                    fontFamily = FontFamily.Serif,
                    color = frame,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.fillMaxWidth(),
                )
                Spacer(modifier = Modifier.height(8.dp))

                // Subtítulo: «إهداء» / «Dedicatoria»
                Text(
                    text = subtitle,
                    fontSize = 20.sp,
                    fontWeight = FontWeight.Bold,
                    fontFamily = FontFamily.Serif,
                    color = scheme.onSurface,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.fillMaxWidth(),
                )
                Spacer(modifier = Modifier.height(16.dp))

                // Nombres destacados
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(16.dp))
                        .background(if (isDark) frame.copy(alpha = 0.18f) else frame.copy(alpha = 0.12f))
                        .padding(horizontal = 16.dp, vertical = 12.dp),
                ) {
                    Text(
                        text = names,
                        fontSize = 15.5.sp,
                        fontWeight = FontWeight.Bold,
                        fontFamily = FontFamily.Serif,
                        color = frame,
                        textAlign = align,
                        modifier = Modifier.fillMaxWidth(),
                    )
                }
                Spacer(modifier = Modifier.height(16.dp))

                // Cuerpo del édedicace
                Text(
                    text = body,
                    fontSize = 14.5.sp,
                    lineHeight = 25.sp,
                    color = scheme.onSurface.copy(alpha = 0.9f),
                    textAlign = align,
                    modifier = Modifier.fillMaxWidth(),
                )

                Spacer(modifier = Modifier.height(12.dp))

                // Adorno inferior
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.Center,
                ) {
                    Spacer(modifier = Modifier.weight(1f))
                    Box(
                        modifier = Modifier
                            .size(10.dp)
                            .clip(CircleShape)
                            .background(frame),
                    )
                    Spacer(modifier = Modifier.weight(1f))
                }
            }
        }
    }
}
