package com.islam.paratodos.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import kotlin.math.cos
import kotlin.math.sin
import com.islam.paratodos.ui.theme.currentIconPrimary

/*
 * Decoración islámica dibujada con Canvas:
 * luna creciente, logo, arco de mihrab, patrón geométrico y ornamento.
 * Todo vectorial y sin recursos externos: funciona sin conexión.
 */

/** Ruta de una luna creciente (círculo exterior menos círculo interior desplazado). */
private fun crescentPath(cx: Float, cy: Float, radius: Float): Path {
    val innerR = radius * 1.2143f
    val offset = radius * 0.689f
    return Path().apply {
        moveTo(cx, cy - radius)
        // Arco exterior: semicírculo izquierdo, de la punta superior a la inferior.
        arcTo(
            Rect(cx - radius, cy - radius, cx + radius, cy + radius),
            startAngleDegrees = -90f,
            sweepAngleDegrees = -180f,
            forceMoveTo = true,
        )
        // Arco interior: regresa cortando el disco por la derecha.
        arcTo(
            Rect(cx + offset - innerR, cy - innerR, cx + offset + innerR, cy + innerR),
            startAngleDegrees = 124.54f,
            sweepAngleDegrees = 110.92f,
            forceMoveTo = false,
        )
        close()
    }
}

/** Estrella de cinco puntas. */
private fun starPath(cx: Float, cy: Float, outer: Float): Path {
    val inner = outer * 0.382f
    val path = Path()
    for (i in 0 until 10) {
        val angle = Math.toRadians((-90 + i * 36).toDouble())
        val r = if (i % 2 == 0) outer else inner
        val x = cx + (r * cos(angle)).toFloat()
        val y = cy + (r * sin(angle)).toFloat()
        if (i == 0) path.moveTo(x, y) else path.lineTo(x, y)
    }
    path.close()
    return path
}

/** Estrella de ocho puntas (cuadrado + cuadrado rotado 45°). */
private fun DrawScope.drawOctagram(cx: Float, cy: Float, r: Float, color: Color, stroke: Float) {
    val a = r * 0.7071f
    val square = Path().apply { addRect(Rect(cx - a, cy - a, cx + a, cy + a)) }
    drawPath(square, color, style = Stroke(width = stroke))
    val diamond = Path().apply {
        moveTo(cx, cy - r)
        lineTo(cx + r, cy)
        lineTo(cx, cy + r)
        lineTo(cx - r, cy)
        close()
    }
    drawPath(diamond, color, style = Stroke(width = stroke))
}

/** Luna creciente con estrella. */
@Composable
fun CrescentMoon(
    modifier: Modifier = Modifier,
    color: Color = Color.White,
    withStar: Boolean = true,
) {
    Canvas(modifier = modifier) {
        val side = size.minDimension
        val r = side * 0.30f
        val cx = size.width / 2f - side * 0.06f
        val cy = size.height / 2f
        drawPath(crescentPath(cx, cy, r), color)
        if (withStar) {
            drawPath(starPath(cx + r * 0.75f, cy, r * 0.32f), color)
        }
    }
}

/**
 * Logo de la aplicación: luna creciente con estrella
 * rodeada de un anillo decorativo abierto.
 */
@Composable
fun IslamicLogo(
    modifier: Modifier = Modifier,
    color: Color = Color.White,
    ringColor: Color = color.copy(alpha = 0.45f),
) {
    Canvas(modifier = modifier) {
        val side = size.minDimension
        val r = side * 0.27f
        val cx = size.width / 2f - side * 0.05f
        val cy = size.height / 2f
        val ringR = side * 0.44f
        val stroke = side * 0.022f

        // Anillo decorativo (dos arcos abiertos).
        val ringRect = Rect(cx - ringR, cy - ringR, cx + ringR, cy + ringR)
        drawArc(
            color = ringColor,
            startAngle = -152f,
            sweepAngle = 96f,
            useCenter = false,
            topLeft = Offset(ringRect.left, ringRect.top),
            size = Size(ringRect.width, ringRect.height),
            style = Stroke(width = stroke, cap = StrokeCap.Round),
        )
        drawArc(
            color = ringColor,
            startAngle = 28f,
            sweepAngle = 96f,
            useCenter = false,
            topLeft = Offset(ringRect.left, ringRect.top),
            size = Size(ringRect.width, ringRect.height),
            style = Stroke(width = stroke, cap = StrokeCap.Round),
        )

        drawPath(crescentPath(cx, cy, r), color)
        drawPath(starPath(cx + r * 0.75f, cy, r * 0.32f), color)
    }
}

/**
 * Arco de mihrab (arco apuntado) que enmarca la parte superior
 * de la pantalla, con la luna en su interior.
 */
@Composable
fun MihrabArch(
    modifier: Modifier = Modifier,
    color: Color = Color.Unspecified,
    moonColor: Color = Color.White,
) {
    val effectiveColor = if (color == Color.Unspecified) {
        currentIconPrimary()
    } else {
        color
    }
    Canvas(modifier = modifier) {
        val w = size.width
        val h = size.height
        if (w <= 0f || h <= 0f) return@Canvas

        val x0 = w * 0.075f
        val x1 = w - x0
        val cx = w / 2f
        val yApex = h * 0.10f
        val ySpring = h * 0.62f
        fun arch(lateralInset: Float, apex: Float, spring: Float, bottom: Float): Path {
            val left = x0 + lateralInset
            val right = x1 - lateralInset
            val mid = (left + right) / 2f
            val rise2 = spring - apex
            return Path().apply {
                moveTo(left, bottom)
                lineTo(left, spring)
                cubicTo(
                    left,
                    spring - rise2 * 0.74f,
                    mid - (right - left) * 0.11f,
                    apex + rise2 * 0.30f,
                    mid,
                    apex,
                )
                cubicTo(
                    mid + (right - left) * 0.11f,
                    apex + rise2 * 0.30f,
                    right,
                    spring - rise2 * 0.74f,
                    right,
                    spring,
                )
                lineTo(right, bottom)
            }
        }

        // Arco principal.
        drawPath(
            arch(0f, yApex, ySpring, h),
            effectiveColor,
            style = Stroke(width = w * 0.012f, cap = StrokeCap.Round, join = StrokeJoin.Round),
        )
        // Arco interior más fino.
        drawPath(
            arch(w * 0.028f, yApex + h * 0.028f, ySpring - h * 0.01f, h),
            effectiveColor.copy(alpha = 0.55f),
            style = Stroke(width = w * 0.005f, cap = StrokeCap.Round, join = StrokeJoin.Round),
        )
        // Pequeño rombo en la punta del arco.
        val d = w * 0.016f
        val diamond = Path().apply {
            moveTo(cx, yApex - d * 2.6f)
            lineTo(cx + d, yApex - d * 1.6f)
            lineTo(cx, yApex - d * 0.6f)
            lineTo(cx - d, yApex - d * 1.6f)
            close()
        }
        drawPath(diamond, effectiveColor)

        // Luna creciente dentro del arco.
        val r = w * 0.055f
        val moonY = yApex + h * 0.115f
        drawPath(crescentPath(cx - r * 0.1f, moonY, r), moonColor)
        drawPath(starPath(cx - r * 0.1f + r * 0.75f, moonY, r * 0.32f), moonColor)
    }
}

/**
 * Patrón geométrico islámico (estrellas de ocho puntas)
 * que se desvanece hacia abajo.
 */
@Composable
fun GeometricPattern(
    modifier: Modifier = Modifier,
    color: Color = Color.Unspecified,
    alpha: Float = 0.20f,
    cell: Dp = 68.dp,
) {
    val effectiveColor = if (color == Color.Unspecified) {
        currentIconPrimary()
    } else {
        color
    }
    Canvas(modifier = modifier.clipToBounds()) {
        val cellPx = cell.toPx()
        if (cellPx <= 0f || size.width <= 0f || size.height <= 0f) return@Canvas
        val stroke = cellPx * 0.022f
        val cols = (size.width / cellPx).toInt() + 2
        val rows = (size.height / cellPx).toInt() + 2
        for (row in 0 until rows) {
            val rowY = row * cellPx - cellPx / 2f
            val fade = (1f - rowY / size.height).coerceIn(0f, 1f)
            val a = alpha * fade * fade
            if (a <= 0.01f) continue
            val c = effectiveColor.copy(alpha = a)
            val shift = if (row % 2 == 1) cellPx / 2f else 0f
            for (col in 0 until cols) {
                val colX = col * cellPx - cellPx / 2f + shift
                drawOctagram(colX, rowY, cellPx * 0.42f, c, stroke)
            }
        }
    }
}

/** Ornamento: línea — rombos — línea. */
@Composable
fun OrnamentDivider(
    modifier: Modifier = Modifier,
    color: Color = Color.White,
) {
    Canvas(modifier = modifier) {
        val w = size.width
        val h = size.height
        if (w <= 0f || h <= 0f) return@Canvas
        val cy = h / 2f
        val stroke = (h * 0.055f).coerceAtLeast(1f)
        val gap = h * 1.15f

        drawLine(
            color = color.copy(alpha = 0.85f),
            start = Offset(0f, cy),
            end = Offset(w / 2f - gap, cy),
            strokeWidth = stroke,
            cap = StrokeCap.Round,
        )
        drawLine(
            color = color.copy(alpha = 0.85f),
            start = Offset(w / 2f + gap, cy),
            end = Offset(w, cy),
            strokeWidth = stroke,
            cap = StrokeCap.Round,
        )

        val xs = floatArrayOf(w / 2f - gap * 0.42f, w / 2f, w / 2f + gap * 0.42f)
        xs.forEachIndexed { index, x ->
            val d = if (index == 1) h * 0.30f else h * 0.20f
            val diamond = Path().apply {
                moveTo(x, cy - d)
                lineTo(x + d, cy)
                lineTo(x, cy + d)
                lineTo(x - d, cy)
                close()
            }
            drawPath(diamond, color)
        }
    }
}
