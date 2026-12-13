package com.islam.paratodos.ui.components

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.PathParser
import androidx.compose.ui.unit.dp

/**
 * Iconos islámicos propios, dibujados como vectores para no depender de
 * recursos externos ni de la conexión.
 *
 * — Se evita cualquier símbolo de yoga o meditación para representar la oración.
 * — El icono de la oración muestra a una persona en suyud (postración).
 */
object IslamicIcons {

    /** Persona en postración (suyud), con línea de suelo. */
    val Sujud: ImageVector by lazy {
        val stroke = SolidColor(Color.Black)
        ImageVector.Builder(
            name = "Sujud",
            defaultWidth = 24.dp,
            defaultHeight = 24.dp,
            viewportWidth = 24f,
            viewportHeight = 24f,
        ).apply {
            fun strokePath(data: String) {
                addPath(
                    pathData = PathParser().parsePathString(data).toNodes(),
                    stroke = stroke,
                    strokeLineWidth = 1.7f,
                    strokeLineCap = StrokeCap.Round,
                    strokeLineJoin = StrokeJoin.Round,
                )
            }

            strokePath("M2.75 21.25 H21.25")
            strokePath("M6.25 19.5 A1.75 1.75 0 1 0 2.75 19.5 A1.75 1.75 0 1 0 6.25 19.5 Z")
            strokePath("M9 16.5 L9.5 21.25")
            strokePath("M9 16.5 C11 13.25 13.5 11.25 17 11 L15.75 21.25")
            strokePath("M20.5 21.25 V18.5")
        }.build()
    }
}
