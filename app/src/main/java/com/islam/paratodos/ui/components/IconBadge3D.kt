package com.islam.paratodos.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.lerp
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.ui.CardTone
import com.islam.paratodos.ui.theme.LocalIconColors
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary

/**
 * Insignia de icono con aspecto tridimensional:
 * degradado, sombra proyectada y brillo superior.
 */
@Composable
fun IconBadge3D(
    icon: ImageVector,
    tone: CardTone,
    modifier: Modifier = Modifier,
    size: Dp = Dp(48f),
) {
    val shape = RoundedCornerShape(size * 0.28f)
    val secondaryOverride = LocalIconColors.current.secondary
    val top = when (tone) {
        CardTone.Pink -> currentIconSecondary()
        CardTone.Blue -> if (secondaryOverride != Color.Unspecified) {
            lerp(Color.White, secondaryOverride, 0.45f)
        } else {
            Color(0xFF93C5FD)
        }
    }
    val bottom = when (tone) {
        CardTone.Pink -> currentIconPrimary()
        CardTone.Blue -> if (secondaryOverride != Color.Unspecified) {
            secondaryOverride
        } else {
            Color(0xFF2563EB)
        }
    }

    Box(
        modifier = modifier
            .size(size)
            .shadow(elevation = size * 0.16f, shape = shape)
            .background(Brush.verticalGradient(listOf(top, bottom)), shape),
        contentAlignment = Alignment.Center,
    ) {
        // Brillo superior que da el efecto 3D.
        Box(
            modifier = Modifier
                .align(Alignment.TopCenter)
                .fillMaxWidth()
                .height(size * 0.44f)
                .background(
                    Brush.verticalGradient(
                        listOf(Color.White.copy(alpha = 0.45f), Color.White.copy(alpha = 0f)),
                    ),
                    shape,
                ),
        )
        Icon(
            imageVector = icon,
            contentDescription = null,
            modifier = Modifier.size(size * 0.56f),
            tint = Color.White,
        )
    }
}

/**
 * Insignia tridimensional con el número de la lección en lugar de un icono.
 * Conserva el mismo degradado, sombra y brillo que [IconBadge3D].
 */
@Composable
fun NumberBadge3D(
    number: Int,
    tone: CardTone,
    modifier: Modifier = Modifier,
    size: Dp = Dp(48f),
) {
    val shape = RoundedCornerShape(size * 0.28f)
    val secondaryOverride = LocalIconColors.current.secondary
    val top = when (tone) {
        CardTone.Pink -> currentIconSecondary()
        CardTone.Blue -> if (secondaryOverride != Color.Unspecified) {
            lerp(Color.White, secondaryOverride, 0.45f)
        } else {
            Color(0xFF93C5FD)
        }
    }
    val bottom = when (tone) {
        CardTone.Pink -> currentIconPrimary()
        CardTone.Blue -> if (secondaryOverride != Color.Unspecified) {
            secondaryOverride
        } else {
            Color(0xFF2563EB)
        }
    }

    Box(
        modifier = modifier
            .size(size)
            .shadow(elevation = size * 0.16f, shape = shape)
            .background(Brush.verticalGradient(listOf(top, bottom)), shape),
        contentAlignment = Alignment.Center,
    ) {
        Box(
            modifier = Modifier
                .align(Alignment.TopCenter)
                .fillMaxWidth()
                .height(size * 0.44f)
                .background(
                    Brush.verticalGradient(
                        listOf(Color.White.copy(alpha = 0.45f), Color.White.copy(alpha = 0f)),
                    ),
                    shape,
                ),
        )
        Text(
            text = number.toString().padStart(3, '0'),
            color = Color.White,
            fontWeight = FontWeight.ExtraBold,
            fontSize = (size.value * 0.40f).sp,
            letterSpacing = (-0.8).sp,
            maxLines = 1,
        )
    }
}
