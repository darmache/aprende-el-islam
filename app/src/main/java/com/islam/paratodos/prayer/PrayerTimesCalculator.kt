package com.islam.paratodos.prayer

import java.time.Instant
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneId
import java.time.ZoneOffset
import kotlin.math.abs
import kotlin.math.acos
import kotlin.math.asin
import kotlin.math.atan
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.floor
import kotlin.math.pow
import kotlin.math.round
import kotlin.math.roundToLong
import kotlin.math.sin
import kotlin.math.tan

/**
 * Métodos de cálculo de horarios de oración reconocidos internacionalmente.
 *
 * @param fajrAngle ángulo de depresión del sol para Fajr (grados bajo el horizonte).
 * @param ishaAngle ángulo de depresión del sol para Isha (grados bajo el horizonte).
 * @param ishaIntervalMinutes si es > 0, Isha se calcula como intervalo fijo tras Maghrib.
 * @param maghribAngle si no es null, Maghrib se calcula por ángulo en vez de puesta de sol.
 * @param dhuhrMinutes minutos añadidos al mediodía solar (por defecto 0).
 */
enum class PrayerMethod(
    val key: String,
    val fajrAngle: Double,
    val ishaAngle: Double,
    val ishaIntervalMinutes: Int = 0,
    val maghribAngle: Double? = null,
    val dhuhrMinutes: Int = 0,
    val asrMinutes: Int = 0,
    val maghribMinutes: Int = 0,
) {
    /** Liga Mundial Islámica (18° / 17°). */
    MWL("mwl", 18.0, 17.0),

    /** Sociedad Islámica de América del Norte (15° / 15°). */
    ISNA("isna", 15.0, 15.0),

    /** Autoridad General de Topografía de Egipto (19.5° / 17.5°). */
    EGYPT("egypt", 19.5, 17.5),

    /** Umm al-Qura, La Meca (18.5° / 90 min tras Maghrib). */
    MAKKAH("makkah", 18.5, 0.0, ishaIntervalMinutes = 90),

    /** Universidad de Ciencias Islámicas, Karachi (18° / 18°). */
    KARACHI("karachi", 18.0, 18.0),

    /** Instituto de Geofísica de Teherán (17.7° / 14°, Maghrib 4.5°). */
    TEHRAN("tehran", 17.7, 14.0, maghribAngle = 4.5),

    /** Región del Golfo (19.5° / 90 min tras Maghrib). */
    GULF("gulf", 19.5, 0.0, ishaIntervalMinutes = 90),

    /** Kuwait (18° / 17.5°). */
    KUWAIT("kuwait", 18.0, 17.5),

    /** Catar (18° / 90 min tras Maghrib). */
    QATAR("qatar", 18.0, 0.0, ishaIntervalMinutes = 90),

    /** Singapur / Sudeste Asiático (20° / 18°). */
    SINGAPORE("singapore", 20.0, 18.0),

    /** Unión de Organizaciones Islámicas de Francia (12° / 12°). */
    FRANCE("france", 12.0, 12.0),

    /** Diyanet, Turquía (18° / 17° con ajuste temkin: Dhuhr +5, Asr +4, Maghrib +7). */
    TURKEY("turkey", 18.0, 17.0, dhuhrMinutes = 5, asrMinutes = 4, maghribMinutes = 7),

    /** Administración Espiritual de Rusia (16° / 15°). */
    RUSSIA("russia", 16.0, 15.0),

    /** Dubái (18.2° / 18.2°, Dhuhr +3 y Maghrib +3). */
    DUBAI("dubai", 18.2, 18.2, dhuhrMinutes = 3, maghribMinutes = 3),

    /** Ministerio de Asuntos Islámicos de Marruecos (19° / 17°, Dhuhr +5 y Maghrib +5). */
    MOROCCO("morocco", 19.0, 17.0, dhuhrMinutes = 5, maghribMinutes = 5),

    /** Ministerio de Asuntos Religiosos de Argelia (18° / 17°). */
    ALGERIA("algeria", 18.0, 17.0),

    /** Túnez (18° / 18°). */
    TUNISIA("tunisia", 18.0, 18.0),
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

/** Posición solar de alta precisión (algoritmo de Meeus / NOAA). */
internal data class SolarPosition(
    val declinationRad: Double,
    val equationOfTimeMinutes: Double,
)

internal object SolarEphemeris {
    fun position(utcEpochSeconds: Double): SolarPosition {
        val jd = utcEpochSeconds / 86400.0 + 2440587.5
        val t = (jd - 2451545.0) / 36525.0
        val l0 = norm360(280.46646 + t * (36000.76983 + t * 0.0003032))
        val m = 357.52911 + t * (35999.05029 - 0.0001537 * t)
        val mRad = Math.toRadians(m)
        val e = 0.016708634 - t * (0.000042037 + 0.0000001267 * t)
        val c = sin(mRad) * (1.914602 - t * (0.004817 + 0.000014 * t)) +
            sin(2.0 * mRad) * (0.019993 - 0.000101 * t) +
            sin(3.0 * mRad) * 0.000289
        val trueLong = l0 + c
        val omega = 125.04 - 1934.136 * t
        val lambda = Math.toRadians(trueLong - 0.00569 - 0.00478 * sin(Math.toRadians(omega)))
        val eps0 = 23.0 + (26.0 + (21.448 - t * (46.815 + t * (0.00059 - t * 0.001813))) / 60.0) / 60.0
        val eps = Math.toRadians(eps0 + 0.00256 * cos(Math.toRadians(omega)))
        val declination = asin(sin(eps) * sin(lambda))
        val y = tan(eps / 2.0).pow(2)
        val l0Rad = Math.toRadians(l0)
        val eot = 4.0 * Math.toDegrees(
            y * sin(2.0 * l0Rad) -
                2.0 * e * sin(mRad) +
                4.0 * e * y * sin(mRad) * cos(2.0 * l0Rad) -
                0.5 * y * y * sin(4.0 * l0Rad) -
                1.25 * e * e * sin(2.0 * mRad),
        )
        return SolarPosition(declination, eot)
    }

    fun norm360(deg: Double): Double {
        val v = deg % 360.0
        return if (v < 0) v + 360.0 else v
    }
}

object PrayerTimesCalculator {
    /** Altura solar aparente de la puesta/ salida del sol (refracción + semidiámetro). */
    private const val SUNSET_ALT = -0.8333
    private const val DAY_SECONDS = 86400.0

    /**
     * Calcula los horarios con precisión de segundos usando la posición solar
     * real (declinación y ecuación del tiempo) en el instante de cada oración,
     * iterando hasta converger. El resultado se redondea al segundo más cercano.
     *
     * Si el sol no alcanza el ángulo requerido (verano en latitudes altas),
     * se usa la regla estándar de "porción de la noche" (angle-based).
     */
    fun compute(
        date: LocalDate,
        latitude: Double,
        longitude: Double,
        zone: ZoneId,
        method: PrayerMethod = PrayerMethod.MWL,
        asrFactor: Double = 1.0,
    ): PrayerTimes {
        val noon = solarNoonEpochSeconds(date, longitude, zone)
        val latRad = Math.toRadians(latitude)

        val sunrise = eventEpochSeconds(noon, latitude, longitude, SUNSET_ALT, afterNoon = false)
        val sunset = eventEpochSeconds(noon, latitude, longitude, SUNSET_ALT, afterNoon = true)
        // En casos polares extremos (sol que no sale o no se pone) usamos una
        // aproximación de 6 horas desde el mediodía para no romper el cálculo.
        val sunriseSafe = sunrise ?: (noon - 6.0 * 3600.0)
        val sunsetSafe = sunset ?: (noon + 6.0 * 3600.0)

        // Noche real = desde la puesta de sol hasta la salida del día siguiente.
        val tomorrowNoon = solarNoonEpochSeconds(date.plusDays(1), longitude, zone)
        val tomorrowSunrise = eventEpochSeconds(
            tomorrowNoon, latitude, longitude, SUNSET_ALT, afterNoon = false,
        ) ?: (sunriseSafe + DAY_SECONDS)
        val nightSeconds = (tomorrowSunrise - sunsetSafe).coerceAtLeast(3600.0)
        val safeFajr = sunriseSafe - nightSeconds * method.fajrAngle / 60.0
        val safeIsha = sunsetSafe + nightSeconds * method.ishaAngle / 60.0

        // Igual que la biblioteca Adhan (Aladhan): en latitudes altas se acota
        // Fajr/Isha con la "porción de noche" basada en el ángulo del método.
        val angleFajr = eventEpochSeconds(
            noon, latitude, longitude, -method.fajrAngle, afterNoon = false,
        )
        val fajr = if (
            angleFajr == null || safeFajr > angleFajr || sunriseSafe - angleFajr < 300.0
        ) {
            safeFajr
        } else {
            angleFajr
        }

        val isha = if (method.ishaIntervalMinutes > 0) {
            // El intervalo de 90 min de Umm al-Qura se cuenta desde la puesta de sol.
            sunsetSafe + method.ishaIntervalMinutes * 60.0
        } else {
            val angleIsha = eventEpochSeconds(
                noon, latitude, longitude, -method.ishaAngle, afterNoon = true,
            )
            if (
                angleIsha == null || safeIsha < angleIsha || angleIsha - sunsetSafe < 300.0
            ) {
                safeIsha
            } else {
                angleIsha
            }
        }

        val maghribRaw = if (method.maghribAngle != null) {
            val angleMaghrib = eventEpochSeconds(
                noon, latitude, longitude, -method.maghribAngle, afterNoon = true,
            )
            if (angleMaghrib != null && angleMaghrib > sunsetSafe && angleMaghrib < isha) {
                angleMaghrib
            } else {
                sunsetSafe
            }
        } else {
            sunsetSafe
        }
        val maghrib = maghribRaw + method.maghribMinutes * 60.0

        val asr = asrEpochSeconds(noon, latitude, longitude, latRad, asrFactor) +
            method.asrMinutes * 60.0

        return PrayerTimes(
            fajr = toLocalTime(fajr, zone),
            dhuhr = toLocalTime(noon + method.dhuhrMinutes * 60.0, zone),
            asr = toLocalTime(asr, zone),
            maghrib = toLocalTime(maghrib, zone),
            isha = toLocalTime(isha, zone),
        )
    }

    /**
     * Mediodía solar (tránsito) en segundos epoch UTC para una fecha local.
     * Se itera porque la ecuación del tiempo se evalúa en el instante real.
     */
    private fun solarNoonEpochSeconds(
        date: LocalDate,
        longitude: Double,
        zone: ZoneId,
    ): Double {
        var guess = date.atTime(12, 0).atZone(zone).toInstant().toEpochMilli() / 1000.0
        repeat(4) {
            val pos = SolarEphemeris.position(guess)
            val utcHours = 12.0 - pos.equationOfTimeMinutes / 60.0 - longitude / 15.0
            val utcDate = Instant.ofEpochMilli((guess * 1000.0).roundToLong())
                .atZone(ZoneOffset.UTC).toLocalDate()
            guess = utcDate.atStartOfDay(ZoneOffset.UTC).toInstant().epochSecond + utcHours * 3600.0
        }
        return guess
    }

    /**
     * Instante (segundos epoch UTC) en que el sol alcanza [altitudeDeg] antes o
     * después del mediodía, resolviendo el ángulo horario con la declinación
     * evaluada en ese mismo instante. Devuelve null si el sol nunca alcanza
     * esa altura ese día.
     */
    private fun eventEpochSeconds(
        noon: Double,
        latitude: Double,
        longitude: Double,
        altitudeDeg: Double,
        afterNoon: Boolean,
    ): Double? {
        val latRad = Math.toRadians(latitude)
        val sinAlt = sin(Math.toRadians(altitudeDeg))
        var t = noon + (if (afterNoon) 1.0 else -1.0) * 3.0 * 3600.0
        repeat(4) {
            val pos = SolarEphemeris.position(t)
            val cosH = (sinAlt - sin(latRad) * sin(pos.declinationRad)) /
                (cos(latRad) * cos(pos.declinationRad))
            if (cosH < -1.0 || cosH > 1.0) return null
            val haHours = Math.toDegrees(acos(cosH)) / 15.0
            t = noon + (if (afterNoon) 1.0 else -1.0) * haHours * 3600.0
        }
        // Verificación final: si por inestabilidad numérica no converge, descartar.
        val pos = SolarEphemeris.position(t)
        val cosH = (sinAlt - sin(latRad) * sin(pos.declinationRad)) /
            (cos(latRad) * cos(pos.declinationRad))
        if (cosH < -1.0 || cosH > 1.0) return null
        return t
    }

    /** Asr: sombra = factor × sombra del mediodía + sombra del objeto. */
    private fun asrEpochSeconds(
        noon: Double,
        latitude: Double,
        longitude: Double,
        latRad: Double,
        asrFactor: Double,
    ): Double {
        var t = noon + 3.0 * 3600.0
        repeat(4) {
            val pos = SolarEphemeris.position(t)
            val asrAltDeg = Math.toDegrees(
                atan(1.0 / (asrFactor + abs(tan(latRad - pos.declinationRad)))),
            )
            val cosH = (sin(Math.toRadians(asrAltDeg)) - sin(latRad) * sin(pos.declinationRad)) /
                (cos(latRad) * cos(pos.declinationRad))
            val haHours = Math.toDegrees(acos(cosH.coerceIn(-1.0, 1.0))) / 15.0
            t = noon + haHours * 3600.0
        }
        return t
    }

    private fun toLocalTime(epochSeconds: Double, zone: ZoneId): LocalTime {
        val roundedSecond = round(epochSeconds).toLong()
        return Instant.ofEpochSecond(roundedSecond).atZone(zone).toLocalTime().withNano(0)
    }
}
