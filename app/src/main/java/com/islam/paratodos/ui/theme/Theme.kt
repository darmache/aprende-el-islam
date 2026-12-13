package com.islam.paratodos.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.unit.Density
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

/**
 * Temas de color disponibles en Ajustes.
 * Cada tema define su color primario, su tono suave y los fondos claro/oscuro.
 */
enum class AppAccent(
    val primary: Color,
    val soft: Color,
    val lightBackground: Color,
    val darkBackground: Color,
    val darkSurface: Color,
) {
    ROSE(
        primary = Rose,
        soft = RoseSoft,
        lightBackground = White,
        darkBackground = Navy,
        darkSurface = NavySoft,
    ),
    EMERALD(
        primary = Color(0xFF059669),
        soft = Color(0xFF6EE7B7),
        lightBackground = Color(0xFFF0FAF5),
        darkBackground = Color(0xFF05231A),
        darkSurface = Color(0xFF0A3A2B),
    ),
    AZURE(
        primary = Color(0xFF2563EB),
        soft = Color(0xFF93C5FD),
        lightBackground = Color(0xFFF2F6FF),
        darkBackground = Color(0xFF081A3D),
        darkSurface = Color(0xFF122C63),
    ),
    VIOLET(
        primary = Color(0xFF7C3AED),
        soft = Color(0xFFC4B5FD),
        lightBackground = Color(0xFFF7F3FF),
        darkBackground = Color(0xFF180D33),
        darkSurface = Color(0xFF2A1A54),
    ),
    GOLD(
        primary = Color(0xFFD97706),
        soft = Color(0xFFFCD34D),
        lightBackground = Color(0xFFFFFAF0),
        darkBackground = Color(0xFF241703),
        darkSurface = Color(0xFF3F2C07),
    ),
}

/**
 * Colores de iconos elegidos por el usuario en Ajustes.
 * Un valor [Color.Unspecified] significa «seguir el color del tema».
 */
data class IconColors(
    val primary: Color = Color.Unspecified,
    val secondary: Color = Color.Unspecified,
)

val LocalIconColors = staticCompositionLocalOf { IconColors() }

/** Color de los iconos principales: elegido por el usuario o el primario del tema. */
@Composable
fun currentIconPrimary(): Color {
    val chosen = LocalIconColors.current.primary
    return if (chosen == Color.Unspecified) {
        MaterialTheme.colorScheme.primary
    } else {
        chosen
    }
}

/** Color de los iconos secundarios: elegido o el tono suave del tema (marino en claro). */
@Composable
fun currentIconSecondary(): Color {
    val chosen = LocalIconColors.current.secondary
    if (chosen != Color.Unspecified) return chosen
    val scheme = MaterialTheme.colorScheme
    return if (scheme.background.luminance() < 0.5f) {
        scheme.secondary
    } else {
        scheme.onBackground
    }
}

private fun accentScheme(accent: AppAccent, dark: Boolean) = if (dark) {
    darkColorScheme(
        primary = accent.primary,
        onPrimary = White,
        primaryContainer = accent.primary,
        onPrimaryContainer = White,
        secondary = accent.soft,
        onSecondary = accent.darkBackground,
        background = accent.darkBackground,
        onBackground = White,
        surface = accent.darkSurface,
        onSurface = White,
        surfaceVariant = accent.darkSurface,
        onSurfaceVariant = White,
        outline = accent.primary.copy(alpha = 0.65f),
        outlineVariant = White.copy(alpha = 0.22f),
        error = Color(0xFFF87171),
        onError = White,
    )
} else {
    lightColorScheme(
        primary = accent.primary,
        onPrimary = White,
        primaryContainer = accent.primary,
        onPrimaryContainer = White,
        secondary = accent.soft,
        onSecondary = Navy,
        background = accent.lightBackground,
        onBackground = Navy,
        surface = White,
        onSurface = Navy,
        surfaceVariant = accent.lightBackground,
        onSurfaceVariant = Navy,
        outline = Navy.copy(alpha = 0.40f),
        outlineVariant = Navy.copy(alpha = 0.12f),
        error = Color(0xFFDC2626),
        onError = White,
    )
}

/** خط الواجهة المختار من الإعدادات. */
enum class AppFont(val family: FontFamily) {
    SANS(FontFamily.SansSerif),
    SERIF(FontFamily.Serif),
    MONO(FontFamily.Monospace),
}

private fun islamTypography(family: FontFamily) = Typography(
    headlineLarge = TextStyle(
        fontFamily = family,
        fontWeight = FontWeight.Bold,
        fontSize = 44.sp,
        lineHeight = 50.sp,
    ),
    headlineMedium = TextStyle(
        fontFamily = family,
        fontWeight = FontWeight.Bold,
        fontSize = 30.sp,
        lineHeight = 36.sp,
    ),
    titleLarge = TextStyle(
        fontFamily = family,
        fontWeight = FontWeight.SemiBold,
        fontSize = 20.sp,
        lineHeight = 26.sp,
    ),
    bodyLarge = TextStyle(
        fontFamily = family,
        fontSize = 18.sp,
        lineHeight = 26.sp,
    ),
    bodyMedium = TextStyle(
        fontFamily = family,
        fontSize = 15.sp,
        lineHeight = 22.sp,
    ),
    labelLarge = TextStyle(
        fontFamily = family,
        fontWeight = FontWeight.Bold,
        fontSize = 18.sp,
        letterSpacing = 0.4.sp,
    ),
)

@Composable
fun IslamParaTodosTheme(
    accent: AppAccent = AppAccent.ROSE,
    darkTheme: Boolean = isSystemInDarkTheme(),
    iconColors: IconColors = IconColors(),
    font: AppFont = AppFont.SANS,
    fontScale: Float = 1f,
    content: @Composable () -> Unit,
) {
    val density = LocalDensity.current
    CompositionLocalProvider(
        LocalIconColors provides iconColors,
        LocalDensity provides Density(density.density, fontScale),
    ) {
        MaterialTheme(
            colorScheme = accentScheme(accent, darkTheme),
            typography = islamTypography(font.family),
            content = content,
        )
    }
}
