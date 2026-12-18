package com.islam.paratodos.content

import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.screens.WuduKind
import com.islam.paratodos.ui.screens.wuduGuides
import com.islam.paratodos.ui.screens.wuduSteps
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

/**
 * Comprueba la ventana interactiva «Aprende el Wudu»: diez pasos con
 * imagen WebP local, texto completo en árabe y español, y las cuatro
 * guías (obligaciones, recomendadas, invalidaciones y errores).
 */
class WuduContentTest {

    @Test
    fun `hay diez pasos numerados del 1 al 10`() {
        assertEquals(10, wuduSteps.size)
        assertEquals((1..10).toList(), wuduSteps.map { it.number })
    }

    @Test
    fun `cada paso tiene imagen webp local valida`() {
        wuduSteps.forEach { step ->
            val file = File("src/main/assets/${step.asset}")
            assertTrue("falta ${step.asset}", file.isFile)
            val bytes = file.readBytes()
            assertTrue("muy pequena ${step.asset}", bytes.size > 4000)
            // Cabecera RIFF....WEBP
            assertEquals('R'.code.toByte(), bytes[0])
            assertEquals('I'.code.toByte(), bytes[1])
            assertEquals('F'.code.toByte(), bytes[2])
            assertEquals('F'.code.toByte(), bytes[3])
            assertEquals('W'.code.toByte(), bytes[8])
            assertEquals('E'.code.toByte(), bytes[9])
            assertEquals('B'.code.toByte(), bytes[10])
            assertEquals('P'.code.toByte(), bytes[11])
        }
    }

    @Test
    fun `hay imagenes webp para hombre y para mujer en cada paso`() {
        for (step in 1..10) {
            val name = "step%02d.webp".format(step)
            listOf("wudu/$name", "wudu/female/$name").forEach { asset ->
                val file = File("src/main/assets/$asset")
                assertTrue("falta $asset", file.isFile)
                val bytes = file.readBytes()
                assertTrue(bytes.size > 4000)
                assertEquals('R'.code.toByte(), bytes[0])
                assertEquals('W'.code.toByte(), bytes[8])
            }
        }
    }

    @Test
    fun `cada paso tiene titulo explicacion detalles y evidencia en ambos idiomas`() {
        wuduSteps.forEach { step ->
            LessonLang.entries.forEach { lang ->
                assertTrue("titulo ${step.number} $lang", step.title(lang).isNotBlank())
                assertTrue("explicacion ${step.number} $lang", step.explanation(lang).length > 80)
                assertTrue("detalles ${step.number} $lang", step.details(lang).size >= 2)
                assertTrue("conteo ${step.number} $lang", step.count(lang).isNotBlank())
                assertTrue("evidencia ${step.number} $lang", step.evidence(lang).isNotBlank())
            }
            // El árabe no lleva letras latinas y el español no lleva árabe.
            val arabic = step.titleAr + step.explanationAr + step.detailsAr.joinToString()
            assertFalse("latin en arabe ${step.number}", Regex("[A-Za-z]").containsMatchIn(arabic))
            val spanish = step.titleEs + step.explanationEs + step.detailsEs.joinToString()
            assertFalse(
                "arabe en espanol ${step.number}",
                Regex("[\u0600-\u06FF]").containsMatchIn(spanish),
            )
        }
    }

    @Test
    fun `el lavado tres veces es sunnah y una vez basta para la obligacion`() {
        val face = wuduSteps[4]
        assertEquals(WuduKind.FARD_ONCE, face.kind)
        assertTrue(face.countEs.contains("Una vez obligatorio"))
        assertTrue(face.countEs.contains("tres recomendado"))
        assertTrue(face.explanationEs.contains("no una condición"))
        val head = wuduSteps[6]
        assertEquals(WuduKind.FARD_ONCE, head.kind)
        assertEquals("Solo una vez", head.countEs)
        val feet = wuduSteps[8]
        assertEquals(WuduKind.FARD_ONCE, feet.kind)
    }

    @Test
    fun `hay cuatro guias con contenido en ambos idiomas`() {
        assertEquals(4, wuduGuides.size)
        wuduGuides.forEach { guide ->
            LessonLang.entries.forEach { lang ->
                assertTrue(guide.title(lang).isNotBlank())
                assertTrue(guide.items(lang).size >= 4)
            }
        }
        val obligations = wuduGuides[0]
        assertTrue(obligations.itemsEs.any { it.contains("una vez") })
        assertTrue(obligations.itemsAr.any { it.contains("مرة واحدة") })
    }
}
