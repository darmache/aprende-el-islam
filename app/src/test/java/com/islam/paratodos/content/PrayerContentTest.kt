package com.islam.paratodos.content

import com.islam.paratodos.ui.screens.prayersInfo
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

/**
 * Comprueba la ventana «Aprende la oración»: las cinco oraciones con
 * sus unidades (sunnah previa, fard, sunnah posterior, nafl y witr) y
 * el detalle paso a paso de cada rak'a en ambos idiomas.
 */
class PrayerContentTest {

    private val arabicScript = Regex("[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
    private val latinLetters = Regex("[A-Za-z]")

    @Test
    fun `hay cinco oraciones en orden diario`() {
        assertEquals(
            listOf("fajr", "dhuhr", "asr", "maghrib", "isha"),
            prayersInfo.map { it.slug },
        )
        assertEquals(
            listOf(2, 4, 4, 3, 4),
            prayersInfo.map { it.fardRakahs },
        )
    }

    @Test
    fun `cada oracion tiene sus unidades con pasos detallados`() {
        assertEquals(listOf(2, 4, 2, 3, 5), prayersInfo.map { it.units.size })
        prayersInfo.forEach { prayer ->
            assertTrue(prayer.nameAr.isNotBlank())
            assertTrue(prayer.nameEs.isNotBlank())
            assertTrue(prayer.timeAr.isNotBlank())
            assertTrue(prayer.descriptionAr.length > 80)
            assertTrue(prayer.descriptionEs.length > 80)
            prayer.units.forEach { unit ->
                assertTrue(unit.labelAr.isNotBlank())
                assertTrue(unit.labelEs.isNotBlank())
                assertTrue(unit.rakahs >= 2)
                assertTrue(unit.steps.size >= 17)
                unit.steps.forEach { step ->
                    assertTrue(step.titleAr.isNotBlank())
                    assertTrue(step.titleEs.isNotBlank())
                    assertTrue(step.positionAr.isNotBlank())
                    assertTrue(step.rakah in 0..unit.rakahs)
                }
            }
        }
    }

    @Test
    fun `la secuencia de pasos empieza con la intencion y termina con el saludo`() {
        prayersInfo.forEach { prayer ->
            prayer.units.forEach { unit ->
                assertEquals("niyyah", unit.steps.first().kind)
                assertEquals(0, unit.steps.first().rakah)
                assertEquals("salam-left", unit.steps.last().kind)
            }
        }
    }

    @Test
    fun `el arabe no lleva latin y el espanol no lleva escritura arabe`() {
        prayersInfo.forEach { prayer ->
            val arabicText = prayer.nameAr + prayer.timeAr + prayer.descriptionAr +
                prayer.noteAr + prayer.units.joinToString { it.labelAr }
            assertFalse(latinLetters.containsMatchIn(arabicText))
            val spanishText = prayer.nameEs + prayer.timeEs + prayer.descriptionEs +
                prayer.noteEs + prayer.units.joinToString { it.labelEs }
            assertFalse(arabicScript.containsMatchIn(spanishText))
        }
    }

    @Test
    fun `cada paso tiene su ilustracion webp local`() {
        val assets = prayersInfo.flatMap { it.units }
            .flatMap { it.steps }
            .map { it.image }
            .toSet()
        assertEquals(11, assets.size)
        assets.forEach { asset ->
            assertTrue(asset.startsWith("prayer/pos"))
            val file = File("src/main/assets/$asset")
            assertTrue("falta $asset", file.isFile)
            val bytes = file.readBytes()
            assertTrue(bytes.size > 4000)
            assertEquals('R'.code.toByte(), bytes[0])
            assertEquals('W'.code.toByte(), bytes[8])
        }
        // Ningun paso queda sin imagen.
        prayersInfo.forEach { prayer ->
            prayer.units.forEach { unit ->
                assertTrue(unit.steps.all { it.image.isNotBlank() })
            }
        }
    }

    @Test
    fun `el witr forma parte de la isha con tres rak'as`() {
        val isha = prayersInfo.last()
        val witr = isha.units.first { it.id == 16 }
        assertEquals(3, witr.rakahs)
        assertEquals(24, witr.steps.size)
    }
}
