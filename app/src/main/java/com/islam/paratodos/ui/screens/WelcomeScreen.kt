package com.islam.paratodos.ui.screens

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.components.GeometricPattern
import com.islam.paratodos.ui.components.IslamicLogo
import com.islam.paratodos.ui.components.MihrabArch
import com.islam.paratodos.ui.components.OrnamentDivider
import com.islam.paratodos.ui.theme.Navy
import com.islam.paratodos.ui.theme.Rose
import com.islam.paratodos.ui.theme.White
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowForward
import com.islam.paratodos.ui.theme.currentIconPrimary

/**
 * Pantalla de bienvenida: fondo de mezquita al atardecer, decoración
 * geométrica, logo de luna creciente, título, subtítulo y botón "Comenzar".
 */
@Composable
fun WelcomeScreen(onStart: () -> Unit) {
    val progress = remember { Animatable(0f) }
    LaunchedEffect(Unit) {
        progress.animateTo(1f, tween(durationMillis = 1200, easing = FastOutSlowInEasing))
    }

    /** Aparición suave con desplazamiento vertical. */
    fun Modifier.riseIn(start: Float, end: Float): Modifier = graphicsLayer {
        val p = ((progress.value - start) / (end - start)).coerceIn(0f, 1f)
        alpha = p
        translationY = (1f - p) * 34f * density
    }

    /** Aparición suave sin desplazamiento. */
    fun Modifier.fadeIn(start: Float, end: Float): Modifier = graphicsLayer {
        val p = ((progress.value - start) / (end - start)).coerceIn(0f, 1f)
        alpha = p
    }

    val titleText = stringResource(R.string.welcome_title_part1)
    val titleText2 = stringResource(R.string.welcome_title_part2)
    val subtitleText = stringResource(R.string.welcome_subtitle)
    val startLabel = stringResource(R.string.action_start)

    BoxWithConstraints(
        modifier = Modifier
            .fillMaxSize()
            .background(Navy),
    ) {
        val screenH = maxHeight
        val compact = screenH < 680.dp

        val titleSp = (
            maxWidth.value * 0.115f * (if (compact) 0.86f else 1f)
            ).coerceIn(30f, 46f).sp
        val subtitleSp = (
            maxWidth.value * 0.046f * (if (compact) 0.9f else 1f)
            ).coerceIn(14f, 19f).sp

        // 1. Fondo: mezquita al atardecer (almacenada localmente, sin conexión).
        Image(
            painter = painterResource(R.drawable.welcome_bg),
            contentDescription = null,
            modifier = Modifier.fillMaxSize(),
            contentScale = ContentScale.Crop,
        )

        // 2. Velos en degradado para legibilidad del texto.
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(
                    Brush.verticalGradient(
                        0.00f to Navy.copy(alpha = 0.62f),
                        0.22f to Navy.copy(alpha = 0.08f),
                        0.48f to Navy.copy(alpha = 0.34f),
                        0.74f to Navy.copy(alpha = 0.80f),
                        1.00f to Navy.copy(alpha = 0.97f),
                    ),
                ),
        )

        // 3. Patrón geométrico islámico en la parte superior.
        GeometricPattern(
            modifier = Modifier
                .align(Alignment.TopCenter)
                .fillMaxWidth()
                .height(screenH * 0.34f)
                .fadeIn(0.05f, 0.5f),
            color = currentIconPrimary(),
            alpha = 0.30f,
            cell = 60.dp,
        )

        // 4. Arco de mihrab con la luna creciente en su interior.
        MihrabArch(
            modifier = Modifier
                .align(Alignment.TopCenter)
                .fillMaxWidth()
                .height(screenH * if (compact) 0.35f else 0.40f)
                .fadeIn(0f, 0.45f),
            color = currentIconPrimary(),
            moonColor = White,
        )

        // 5. Contenido centrado.
        Column(
            modifier = Modifier
                .fillMaxSize()
                .statusBarsPadding()
                .navigationBarsPadding()
                .padding(horizontal = 24.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Spacer(modifier = Modifier.weight(1f))

            IslamicLogo(
                modifier = Modifier
                    .size(if (compact) 90.dp else 104.dp)
                    .riseIn(0.12f, 0.55f),
                color = White,
                ringColor = currentIconPrimary().copy(alpha = 0.8f),
            )

            Spacer(modifier = Modifier.height(if (compact) 10.dp else 14.dp))

            val annotatedTitle = buildAnnotatedString {
                withStyle(SpanStyle(color = White)) { append(titleText) }
                append("\n")
                withStyle(SpanStyle(color = currentIconPrimary())) { append(titleText2) }
            }
            Text(
                text = annotatedTitle,
                textAlign = TextAlign.Center,
                fontSize = titleSp,
                lineHeight = (titleSp.value * 1.06f).sp,
                fontFamily = FontFamily.Serif,
                fontWeight = FontWeight.Bold,
                letterSpacing = 0.5.sp,
                modifier = Modifier.riseIn(0.22f, 0.64f),
            )

            Spacer(modifier = Modifier.height(if (compact) 8.dp else 12.dp))

            OrnamentDivider(
                modifier = Modifier
                    .fillMaxWidth(if (compact) 0.70f else 0.76f)
                    .height(20.dp)
                    .riseIn(0.34f, 0.72f),
                color = White,
            )

            Spacer(modifier = Modifier.height(if (compact) 10.dp else 14.dp))

            Text(
                text = subtitleText,
                textAlign = TextAlign.Center,
                color = White.copy(alpha = 0.94f),
                fontSize = subtitleSp,
                lineHeight = (subtitleSp.value * 1.42f).sp,
                fontWeight = FontWeight.Medium,
                modifier = Modifier
                    .fillMaxWidth(0.92f)
                    .riseIn(0.44f, 0.80f),
            )

            Spacer(modifier = Modifier.weight(0.16f))

            StartButton(
                label = startLabel,
                onClick = onStart,
                modifier = Modifier
                    .fillMaxWidth(if (compact) 0.88f else 0.84f)
                    .riseIn(0.58f, 1f),
            )

            Spacer(modifier = Modifier.weight(0.11f))
        }
    }
}

@Composable
private fun StartButton(
    label: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    icon: ImageVector = Icons.Rounded.ArrowForward,
) {
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(
        targetValue = if (pressed) 0.965f else 1f,
        animationSpec = tween(durationMillis = 140, easing = FastOutSlowInEasing),
        label = "startButtonScale",
    )

    Button(
        onClick = onClick,
        interactionSource = interaction,
        modifier = modifier
            .height(60.dp)
            .graphicsLayer {
                scaleX = scale
                scaleY = scale
            },
        shape = RoundedCornerShape(percent = 50),
        colors = ButtonDefaults.buttonColors(
            containerColor = currentIconPrimary(),
            contentColor = White,
        ),
        border = BorderStroke(width = 1.dp, color = White.copy(alpha = 0.45f)),
        elevation = ButtonDefaults.buttonElevation(
            defaultElevation = 10.dp,
            pressedElevation = 4.dp,
            focusedElevation = 12.dp,
            hoveredElevation = 12.dp,
        ),
        contentPadding = androidx.compose.foundation.layout.PaddingValues(
            horizontal = 28.dp,
            vertical = 12.dp,
        ),
    ) {
        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Text(
                text = label,
                fontSize = 20.sp,
                fontWeight = FontWeight.Bold,
                letterSpacing = 0.6.sp,
            )
            Spacer(modifier = Modifier.width(10.dp))
            Icon(
                imageVector = icon,
                contentDescription = null,
                modifier = Modifier.size(24.dp),
                tint = White,
            )
        }
    }
}
