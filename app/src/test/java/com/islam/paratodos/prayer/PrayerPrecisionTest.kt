package com.islam.paratodos.prayer

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.time.Duration
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneId

class PrayerPrecisionTest {

    private fun minDiff(a: LocalTime, b: LocalTime): Int {
        val d = Duration.between(a, b).toMinutes().toInt()
        return when {
            d > 720 -> d - 1440
            d < -720 -> d + 1440
            else -> d
        }
    }

    private fun checkTimes(
        label: String,
        date: LocalDate,
        lat: Double,
        lng: Double,
        zone: String,
        method: PrayerMethod,
        expected: List<String>,
    ) {
        val t = PrayerTimesCalculator.compute(date, lat, lng, ZoneId.of(zone), method)
        val names = listOf("Fajr", "Dhuhr", "Asr", "Maghrib", "Isha")
        expected.forEachIndexed { i, e ->
            val exp = LocalTime.parse(e)
            val diff = minDiff(t.at(i), exp)
            assertTrue(
                "$label ${names[i]}: calculado=${t.at(i)} esperado=$exp (dif=$diff min)",
                kotlin.math.abs(diff) <= 1,
            )
        }
    }

    @Test
    fun referenciasAladhanAmericaYOrienteMedio() {
        checkTimes(
            "CDMX MWL", LocalDate.of(2026, 6, 15), 19.4326, -99.1332,
            "America/Mexico_City", PrayerMethod.MWL,
            listOf("04:35", "12:37", "15:59", "19:16", "20:34"),
        )
        checkTimes(
            "Makkah Umm al-Qura", LocalDate.of(2026, 6, 15), 21.4225, 39.8262,
            "Asia/Riyadh", PrayerMethod.MAKKAH,
            listOf("04:10", "12:21", "15:41", "19:04", "20:34"),
        )
        checkTimes(
            "New York ISNA", LocalDate.of(2026, 1, 15), 40.7128, -74.0060,
            "America/New_York", PrayerMethod.ISNA,
            listOf("05:58", "12:06", "14:33", "16:53", "18:14"),
        )
    }

    @Test
    fun referenciasAladhanEuropaAsiaAfrica() {
        checkTimes(
            "Karachi", LocalDate.of(2026, 3, 20), 24.8607, 67.0011,
            "Asia/Karachi", PrayerMethod.KARACHI,
            listOf("05:20", "12:40", "16:05", "18:43", "19:59"),
        )
        checkTimes(
            "Istanbul Diyanet", LocalDate.of(2026, 12, 21), 41.0082, 28.9784,
            "Europe/Istanbul", PrayerMethod.TURKEY,
            listOf("06:46", "13:07", "15:25", "17:46", "19:13"),
        )
        checkTimes(
            "Cairo Egyptian", LocalDate.of(2026, 9, 1), 30.0444, 31.2357,
            "Africa/Cairo", PrayerMethod.EGYPT,
            listOf("05:02", "12:55", "16:30", "19:18", "20:38"),
        )
        checkTimes(
            "Paris UOIF", LocalDate.of(2026, 6, 15), 48.8566, 2.3522,
            "Europe/Paris", PrayerMethod.FRANCE,
            listOf("04:12", "13:51", "18:08", "21:56", "23:30"),
        )
        checkTimes(
            "Tokyo MWL", LocalDate.of(2026, 1, 1), 35.6762, 139.6503,
            "Asia/Tokyo", PrayerMethod.MWL,
            listOf("05:20", "11:45", "14:20", "16:39", "18:05"),
        )
        checkTimes(
            "Tehran", LocalDate.of(2026, 6, 15), 35.6892, 51.3890,
            "Asia/Tehran", PrayerMethod.TEHRAN,
            listOf("03:02", "12:05", "15:54", "19:43", "20:42"),
        )
        // Verano en Londres: el sol no baja de 18°; se aplica la porción de noche.
        checkTimes(
            "London MWL summer", LocalDate.of(2026, 6, 21), 51.5074, -0.1278,
            "Europe/London", PrayerMethod.MWL,
            listOf("02:31", "13:02", "17:25", "21:22", "23:27"),
        )
    }

    @Test
    fun makkahIshaIntervaloDe90Minutos() {
        val t = PrayerTimesCalculator.compute(
            LocalDate.of(2026, 6, 15), 21.4225, 39.8262,
            ZoneId.of("Asia/Riyadh"), PrayerMethod.MAKKAH,
        )
        val maghribSec = t.maghrib.toSecondOfDay()
        val ishaSec = t.isha.toSecondOfDay()
        val diffMin = ((ishaSec - maghribSec + 86400) % 86400) / 60.0
        // Puede haber 1 min de redondeo entre ambos cálculos: 89..91.
        assertTrue("Diferencia Maghrib→Isha: $diffMin min", diffMin in 89.0..91.0)
    }

    @Test
    fun datosDePaisesYCiudadesValidos() {
        assertTrue("Países: ${prayerCountries.size}", prayerCountries.size >= 140)
        assertTrue("Ciudades: ${allPrayerCities.size}", allPrayerCities.size >= 280)
        assertEquals(67, latinAmericaCities.size)
        assertEquals(latinAmericaCities, allPrayerCities.take(67))
        val codes = mutableSetOf<String>()
        prayerCountries.forEach { co ->
            assertTrue("Código duplicado o inválido: ${co.code}", co.code.length == 2 && codes.add(co.code))
            assertTrue("País sin ciudades: ${co.code}", co.cities.isNotEmpty())
            co.cities.forEach { c ->
                assertNotNull("Zona inválida ${c.timeZone}", runCatching { ZoneId.of(c.timeZone) }.getOrNull())
                assertTrue("Latitud inválida: $c", c.latitude in -90.0..90.0)
                assertTrue("Longitud inválida: $c", c.longitude in -180.0..180.0)
                assertEquals(co.code, c.countryCode)
                assertEquals(co.defaultMethod, c.method)
                assertTrue(c.nameEs.isNotBlank() && c.nameAr.isNotBlank())
            }
        }
    }

    @Test
    fun precisionAlSegundoEnDiferenciaDeMediodia() {
        // El mediodía solar de CDMX el 15-jun-2026 es 12:37:07 hora local; el
        // cálculo conserva los segundos (no se trunca a minutos) para programar
        // el aviso de forma exacta.
        val t = PrayerTimesCalculator.compute(
            LocalDate.of(2026, 6, 15), 19.4326, -99.1332,
            ZoneId.of("America/Mexico_City"), PrayerMethod.MWL,
        )
        val expected = LocalTime.of(12, 37, 7).toSecondOfDay()
        val diffSec = kotlin.math.abs(t.dhuhr.toSecondOfDay() - expected)
        assertTrue("Dhuhr CDMX: ${t.dhuhr}", diffSec <= 2)
        assertTrue("Se conservan los segundos: ${t.dhuhr}", t.fajr.second != 0 || t.asr.second != 0 || t.isha.second != 0)
    }
}
