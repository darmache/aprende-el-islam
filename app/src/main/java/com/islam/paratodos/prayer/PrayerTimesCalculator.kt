package com.islam.paratodos.prayer

import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneId
import kotlin.math.acos
import kotlin.math.atan
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.sin
import kotlin.math.tan

/** Métodos de cálculo de horarios usados en América Latina. */
enum class PrayerMethod(val fajrAngle: Double, val ishaAngle: Double) {
    /** Liga Mundial Islámica (18° / 17°), habitual en México y Sudamérica. */
    MWL(18.0, 17.0),

    /** Sociedad Islámica de América del Norte (15° / 15°). */
    ISNA(15.0, 15.0),
}

object PrayerMath {
    private const val KAABA_LAT = 21.4225
    private const val KAABA_LNG = 39.8262

    /** Rumbo inicial (grados desde el norte verdadero, sentido horario) hacia la Kaaba. */
    fun qiblaAngle(latitude: Double, longitude: Double): Double {
        val phi = Math.toRadians(latitude)
        val phiK = Math.toRadians(KAABA_LAT)
        val deltaLambda = Math.toRadians(KAABA_LNG - longitude)
        val y = sin(deltaLambda)
        val x = cos(phi) * tan(phiK) - sin(phi) * cos(deltaLambda)
        val deg = Math.toDegrees(atan2(y, x))
        return (deg + 360.0) % 360.0
    }
}

data class PrayerTimes(
    val fajr: LocalTime,
    val dhuhr: LocalTime,
    val asr: LocalTime,
    val maghrib: LocalTime,
    val isha: LocalTime,
) {
    fun at(index: Int): LocalTime = when (index) {
        0 -> fajr
        1 -> dhuhr
        2 -> asr
        3 -> maghrib
        else -> isha
    }
}

object PrayerTimesCalculator {
    private const val SUNSET_ALT = -0.8333

    /**
     * Horarios aproximados (precisión de pocos minutos) por fórmulas solares:
     * declinación y ecuación del tiempo según el día del año, ángulo horario
     * para cada altura solar. Asr con factor 1 (escuela shafií, mayoritaria
     * en América Latina) salvo que se pase otro factor.
     */
    fun compute(
        date: LocalDate,
        latitude: Double,
        longitude: Double,
        zone: ZoneId,
        method: PrayerMethod = PrayerMethod.MWL,
        asrFactor: Double = 1.0,
    ): PrayerTimes {
        val n = date.dayOfYear.toDouble()
        val decl = Math.toRadians(-23.44 * cos(Math.toRadians(360.0 / 365.0 * (n + 10.0))))
        val b = Math.toRadians(360.0 / 365.0 * (n - 81.0))
        val eotMinutes = 9.87 * sin(2 * b) - 7.53 * cos(b) - 1.5 * sin(b)
        val offsetHours = zone.rules.getOffset(date.atTime(12, 0)).totalSeconds / 3600.0
        val noon = 12.0 - eotMinutes / 60.0 - longitude / 15.0 + offsetHours

        val latRad = Math.toRadians(latitude)
        fun hourAngle(altDeg: Double): Double {
            val altRad = Math.toRadians(altDeg)
            val cosH = (sin(altRad) - sin(latRad) * sin(decl)) / (cos(latRad) * cos(decl))
            return Math.toDegrees(acos(cosH.coerceIn(-1.0, 1.0))) / 15.0
        }

        val asrAlt = Math.toDegrees(
            atan(1.0 / (asrFactor + tan(kotlin.math.abs(latRad - decl)))),
        )
        val sunrise = noon - hourAngle(SUNSET_ALT)
        val sunset = noon + hourAngle(SUNSET_ALT)

        fun t(hours: Double): LocalTime {
            val wrapped = ((hours % 24.0) + 24.0) % 24.0
            val totalMinutes = (wrapped * 60.0).toInt()
            return LocalTime.of(totalMinutes / 60, totalMinutes % 60)
        }

        return PrayerTimes(
            fajr = t(noon - hourAngle(-method.fajrAngle)),
            dhuhr = t(noon),
            asr = t(noon + hourAngle(asrAlt)),
            maghrib = t(sunset),
            isha = t(noon + hourAngle(-method.ishaAngle)),
        ).also {
            // sunrise no se muestra, pero queda referenciado para claridad.
            check(sunrise < sunset)
        }
    }
}
