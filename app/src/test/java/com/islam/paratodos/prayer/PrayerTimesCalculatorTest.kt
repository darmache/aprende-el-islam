package com.islam.paratodos.prayer

import org.junit.Assert.assertTrue
import org.junit.Test
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneId

class PrayerTimesCalculatorTest {
    @Test
    fun ordenYMediodiaCiudadDeMexico() {
        val t = PrayerTimesCalculator.compute(
            LocalDate.of(2026, 6, 15), 19.4326, -99.1332,
            ZoneId.of("America/Mexico_City"), PrayerMethod.MWL,
        )
        assertTrue("fayr<dhuhr", t.fajr.isBefore(t.dhuhr))
        assertTrue("dhuhr<asr", t.dhuhr.isBefore(t.asr))
        assertTrue("asr<magreb", t.asr.isBefore(t.maghrib))
        assertTrue("magreb<isha", t.maghrib.isBefore(t.isha))
        // Mediodía solar en CDMX ≈ 12:37 (longitud −99.13 en zona −6).
        assertTrue(
            "dhuhr fuera de rango: ${t.dhuhr}",
            t.dhuhr.isAfter(LocalTime.of(12, 20)) && t.dhuhr.isBefore(LocalTime.of(12, 55)),
        )
        assertTrue("fayr temprano: ${t.fajr}", t.fajr.isBefore(LocalTime.of(7, 0)))
    }

    @Test
    fun mediodiaBogotaCercanoAMediodia() {
        val t = PrayerTimesCalculator.compute(
            LocalDate.of(2026, 3, 20), 4.7109, -74.0721,
            ZoneId.of("America/Bogota"), PrayerMethod.MWL,
        )
        assertTrue(
            "dhuhr Bogotá fuera de rango: ${t.dhuhr}",
            t.dhuhr.isAfter(LocalTime.of(11, 40)) && t.dhuhr.isBefore(LocalTime.of(12, 20)),
        )
        assertTrue(t.fajr.isBefore(t.dhuhr) && t.dhuhr.isBefore(t.isha))
    }

    @Test
    fun hemisferioSurInvierno() {
        // Santiago en junio: día corto, magreb temprano.
        val t = PrayerTimesCalculator.compute(
            LocalDate.of(2026, 6, 15), -33.4489, -70.6693,
            ZoneId.of("America/Santiago"), PrayerMethod.MWL,
        )
        assertTrue("fajr<dhuhr", t.fajr.isBefore(t.dhuhr))
        assertTrue("asr<magreb", t.asr.isBefore(t.maghrib))
        assertTrue("isha de noche: ${t.isha}", t.isha.hour in 18..22)
    }
}
