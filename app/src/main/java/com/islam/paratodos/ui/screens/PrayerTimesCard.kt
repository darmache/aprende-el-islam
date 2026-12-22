package com.islam.paratodos.ui.screens

import android.Manifest
import android.content.Context
import android.content.pm.PackageManager
import android.graphics.Paint
import android.hardware.GeomagneticField
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.location.LocationManager
import android.media.MediaPlayer
import android.os.Build
import android.os.VibrationEffect
import android.os.Vibrator
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Stop
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.ContextCompat
import com.islam.paratodos.R
import com.islam.paratodos.prayer.HomeClockSettings
import com.islam.paratodos.prayer.PrayerAlarms
import com.islam.paratodos.prayer.PrayerMath
import com.islam.paratodos.prayer.PrayerMethod
import com.islam.paratodos.prayer.PrayerSettings
import com.islam.paratodos.prayer.PrayerTimesCalculator
import com.islam.paratodos.prayer.ResolvedPrayerLocation
import com.islam.paratodos.prayer.latinAmericaCities
import kotlinx.coroutines.delay
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.temporal.ChronoField
import java.time.LocalDateTime
import java.time.ZoneId
import java.time.chrono.ChronoLocalDate
import java.time.chrono.HijrahChronology
import java.time.format.DateTimeFormatter
import java.util.Locale
import kotlin.math.cos
import kotlin.math.sin

private val prayerNameRes = listOf(
    R.string.prayer_name_fajr,
    R.string.prayer_name_dhuhr,
    R.string.prayer_name_asr,
    R.string.prayer_name_maghrib,
    R.string.prayer_name_isha,
)

private fun lastKnownLocation(context: Context): Pair<Double, Double>? {
    val lm = context.getSystemService(LocationManager::class.java) ?: return null
    val providers = listOf(LocationManager.GPS_PROVIDER, LocationManager.NETWORK_PROVIDER)
    return providers.mapNotNull { provider ->
        runCatching { lm.getLastKnownLocation(provider) }.getOrNull()
    }.maxByOrNull { it.time }?.let { it.latitude to it.longitude }
}

/** Tarjeta de horarios de oración para América Latina con avisos y Qibla. */
@Composable
fun PrayerTimesCard(langAr: Boolean) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    var cityIndex by remember { mutableStateOf(PrayerSettings.cityIndex(context)) }
    var gpsLoc by remember {
        mutableStateOf(
            if (PrayerSettings.cityIndex(context) < 0) PrayerSettings.location(context) else null,
        )
    }
    var method by remember { mutableStateOf(PrayerSettings.method(context)) }
    var enabled by remember { mutableStateOf(PrayerSettings.notificationsEnabled(context)) }
    var homeTheme by remember { mutableIntStateOf(HomeClockSettings.theme(context)) }
    var homePos by remember { mutableIntStateOf(HomeClockSettings.position(context)) }
    var showCities by remember { mutableStateOf(false) }
    var nowMillis by remember { mutableLongStateOf(System.currentTimeMillis()) }
    val logPrefs = remember { context.getSharedPreferences("prayer_log_v1", Context.MODE_PRIVATE) }
    var logTick by remember { mutableIntStateOf(0) }
    var adhanPlayer by remember { mutableStateOf<MediaPlayer?>(null) }
    var adhanPlaying by remember { mutableStateOf(false) }
    DisposableEffect(Unit) {
        onDispose {
            adhanPlayer?.release()
            adhanPlayer = null
        }
    }
    val locationDeniedMsg = stringResource(R.string.prayer_location_denied)

    LaunchedEffect(Unit) {
        while (true) {
            delay(1_000)
            nowMillis = System.currentTimeMillis()
        }
    }

    fun persist() {
        val gps = gpsLoc
        if (cityIndex < 0 && gps != null) {
            PrayerSettings.saveGps(context, gps.latitude, gps.longitude, gps.zoneId, method, enabled)
        } else {
            PrayerSettings.save(context, cityIndex.coerceAtLeast(0), method, enabled)
        }
        if (enabled) PrayerAlarms.schedule(context) else PrayerAlarms.cancelAll(context)
        com.islam.paratodos.prayer.PrayerWidgetProvider.updateAll(context)
    }

    fun useGpsPosition() {
        val found = lastKnownLocation(context)
        if (found == null) {
            Toast.makeText(context, locationDeniedMsg, Toast.LENGTH_LONG).show()
            return
        }
        gpsLoc = ResolvedPrayerLocation(found.first, found.second, ZoneId.systemDefault().id)
        cityIndex = -1
        persist()
    }

    val permissionLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission(),
    ) { granted ->
        enabled = granted
        persist()
    }
    val locationLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission(),
    ) { granted ->
        if (granted) useGpsPosition()
        else Toast.makeText(context, locationDeniedMsg, Toast.LENGTH_LONG).show()
    }

    val isGps = cityIndex < 0 && gpsLoc != null
    val resolved = if (isGps) gpsLoc!! else PrayerSettings.location(context).let {
        val c = latinAmericaCities[cityIndex.coerceAtLeast(0)]
        ResolvedPrayerLocation(c.latitude, c.longitude, c.timeZone)
    }
    val zone = remember(resolved.zoneId) {
        runCatching { ZoneId.of(resolved.zoneId) }.getOrDefault(ZoneId.systemDefault())
    }
    val nowInCity = remember(nowMillis, zone) {
        LocalDateTime.ofInstant(Instant.ofEpochMilli(nowMillis), zone)
    }
    val times = remember(resolved, method, nowInCity.toLocalDate()) {
        PrayerTimesCalculator.compute(
            nowInCity.toLocalDate(), resolved.latitude, resolved.longitude, zone, method,
        )
    }
    val nextIndex = remember(times, nowInCity) {
        val t = nowInCity.toLocalTime()
        (0..4).firstOrNull { times.at(it).isAfter(t) }
    }
    val nextDateTime = remember(times, nowInCity, nextIndex, resolved, method, zone) {
        if (nextIndex != null) {
            times.at(nextIndex).atDate(nowInCity.toLocalDate())
        } else {
            val tomorrow = nowInCity.toLocalDate().plusDays(1)
            PrayerTimesCalculator.compute(tomorrow, resolved.latitude, resolved.longitude, zone, method)
                .fajr.atDate(tomorrow)
        }
    }
    val countdownText = remember(nowInCity, nextDateTime) {
        val d = Duration.between(nowInCity, nextDateTime)
        val total = d.seconds.coerceAtLeast(0)
        "%02d:%02d:%02d".format(total / 3600, (total % 3600) / 60, total % 60)
    }
    val todayDate: LocalDate = nowInCity.toLocalDate()
    val doneToday = remember(logTick, todayDate) {
        (0..4).map { logPrefs.getBoolean("d_${todayDate}_$it", false) }
    }
    val streak = remember(logTick, todayDate) {
        fun fullDay(d: LocalDate): Boolean =
            (0..4).all { logPrefs.getBoolean("d_${d}_$it", false) }
        var s = 0
        var d = if (fullDay(todayDate)) todayDate else todayDate.minusDays(1)
        while (s < 365 && fullDay(d)) {
            s++
            d = d.minusDays(1)
        }
        s
    }
    val ramadanDays = remember(todayDate) {
        runCatching {
            val hijriToday = HijrahChronology.INSTANCE.date(todayDate)
            val hy = hijriToday.get(ChronoField.YEAR)
            var start = HijrahChronology.INSTANCE.date(hy, 9, 1).toEpochDay()
            if (start < todayDate.toEpochDay()) {
                start = HijrahChronology.INSTANCE.date(hy + 1, 9, 1).toEpochDay()
            }
            (start - todayDate.toEpochDay()).toInt()
        }.getOrNull() ?: -1
    }
    val whiteDaysIn = remember(todayDate) {
        runCatching {
            val hijriToday = HijrahChronology.INSTANCE.date(todayDate)
            val hy = hijriToday.get(ChronoField.YEAR)
            val hm = hijriToday.get(ChronoField.MONTH_OF_YEAR)
            val months = listOf(hy to hm, if (hm == 12) (hy + 1) to 1 else hy to (hm + 1))
            val candidates = months.flatMap { (y, m) ->
                listOf(13, 14, 15).map { HijrahChronology.INSTANCE.date(y, m, it).toEpochDay() }
            }
            candidates.filter { it >= todayDate.toEpochDay() }.minOrNull()
                ?.let { (it - todayDate.toEpochDay()).toInt() } ?: -1
        }.getOrNull() ?: -1
    }
    val hijriText = remember(nowInCity.toLocalDate(), langAr) {
        runCatching {
            val hijri = HijrahChronology.INSTANCE.date(nowInCity.toLocalDate())
            DateTimeFormatter.ofPattern("d MMMM yyyy", if (langAr) Locale("ar") else Locale("es"))
                .withChronology(HijrahChronology.INSTANCE)
                .format(hijri)
        }.getOrNull()
    }
    val timeFormat = remember(langAr) {
        DateTimeFormatter.ofPattern("h:mm a", if (langAr) Locale("ar") else Locale("es"))
    }

    Column(
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier
            .clip(RoundedCornerShape(20.dp))
            .background(scheme.surface)
            .border(1.dp, scheme.outlineVariant, RoundedCornerShape(20.dp))
            .padding(16.dp),
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween,
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text(
                text = stringResource(R.string.prayer_times_title),
                fontSize = 17.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.onSurface,
            )
            hijriText?.let {
                Text(text = it, fontSize = 13.sp, color = scheme.onSurfaceVariant)
            }
        }

        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(12.dp))
                .background(scheme.surfaceVariant)
                .clickable { showCities = true }
                .padding(horizontal = 12.dp, vertical = 10.dp),
        ) {
            Column {
                Text(
                    text = stringResource(R.string.prayer_times_city),
                    fontSize = 12.sp,
                    color = scheme.onSurfaceVariant,
                )
                Text(
                    text = if (isGps) {
                        stringResource(R.string.prayer_location_current) +
                            " · " + "%.2f, %.2f".format(resolved.latitude, resolved.longitude)
                    } else {
                        val c = latinAmericaCities[cityIndex.coerceAtLeast(0)]
                        if (langAr) "${c.nameAr} · ${c.countryAr}" else "${c.nameEs} · ${c.countryEs}"
                    },
                    fontSize = 15.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = scheme.onSurface,
                )
            }
            Text(text = "▾", fontSize = 16.sp, color = scheme.onSurface)
        }

        Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
            prayerNameRes.forEachIndexed { idx, res ->
                val isNext = idx == (nextIndex ?: 0) && nextIndex != null || (nextIndex == null && idx == 0 && false)
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween,
                    modifier = Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(10.dp))
                        .background(if (isNext) scheme.primaryContainer else scheme.surface)
                        .clickable {
                            val key = "d_${todayDate}_$idx"
                            val editor = logPrefs.edit()
                            if (logPrefs.getBoolean(key, false)) editor.remove(key)
                            else editor.putBoolean(key, true)
                            editor.apply()
                            logTick++
                        }
                        .padding(horizontal = 12.dp, vertical = 7.dp),
                ) {
                    Text(
                        text = stringResource(res) +
                            if (isNext) " · " + stringResource(R.string.prayer_times_next) else "",
                        fontSize = 14.5.sp,
                        fontWeight = if (isNext) FontWeight.Bold else FontWeight.Normal,
                        color = if (isNext) scheme.onPrimaryContainer else scheme.onSurface,
                    )
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        if (doneToday.getOrElse(idx) { false }) {
                            Text(
                                text = "✓ ",
                                fontSize = 15.sp,
                                fontWeight = FontWeight.Bold,
                                color = scheme.primary,
                            )
                        }
                        Text(
                            text = times.at(idx).format(timeFormat),
                            fontSize = 14.5.sp,
                            fontWeight = if (isNext) FontWeight.Bold else FontWeight.Normal,
                            color = if (isNext) scheme.onPrimaryContainer else scheme.onSurface,
                        )
                    }
                }
            }
        }

        Text(
            text = stringResource(R.string.prayer_countdown, countdownText),
            fontSize = 14.sp,
            fontWeight = FontWeight.SemiBold,
            color = scheme.primary,
        )
        if (streak >= 2) {
            Text(
                text = stringResource(R.string.prayer_log_streak, streak),
                fontSize = 13.sp,
                color = scheme.onSurfaceVariant,
            )
        }
        if (ramadanDays in 1..90) {
            Text(
                text = stringResource(R.string.ramadan_countdown, ramadanDays),
                fontSize = 13.sp,
                color = scheme.onSurfaceVariant,
            )
        }
        if (whiteDaysIn in 0..31) {
            Text(
                text = stringResource(R.string.white_days_next, whiteDaysIn),
                fontSize = 13.sp,
                color = scheme.onSurfaceVariant,
            )
        }

        Text(
            text = stringResource(R.string.prayer_times_method),
            fontSize = 12.sp,
            color = scheme.onSurfaceVariant,
        )
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            listOf(PrayerMethod.MWL, PrayerMethod.ISNA).forEach { option ->
                val selected = option == method
                Box(
                    modifier = Modifier
                        .weight(1f)
                        .clip(RoundedCornerShape(percent = 50))
                        .background(if (selected) scheme.primary else scheme.surfaceVariant)
                        .clickable { method = option; persist() }
                        .padding(vertical = 8.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = stringResource(
                            if (option == PrayerMethod.MWL) R.string.prayer_method_mwl
                            else R.string.prayer_method_isna,
                        ),
                        fontSize = 13.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = if (selected) scheme.onPrimary else scheme.onSurface,
                    )
                }
            }
        }

        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween,
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text(
                text = stringResource(R.string.prayer_times_notifications),
                fontSize = 14.5.sp,
                color = scheme.onSurface,
                modifier = Modifier.weight(1f),
            )
            Switch(
                checked = enabled,
                onCheckedChange = { want ->
                    if (want && Build.VERSION.SDK_INT >= 33 &&
                        ContextCompat.checkSelfPermission(
                            context, Manifest.permission.POST_NOTIFICATIONS,
                        ) != PackageManager.PERMISSION_GRANTED
                    ) {
                        permissionLauncher.launch(Manifest.permission.POST_NOTIFICATIONS)
                    } else {
                        enabled = want
                        persist()
                    }
                },
            )
        }

        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(percent = 50))
                .background(scheme.primaryContainer)
                .clickable {
                    if (adhanPlaying) {
                        adhanPlayer?.stop()
                        adhanPlayer?.release()
                        adhanPlayer = null
                        adhanPlaying = false
                    } else {
                        val player = adhanPlayer ?: MediaPlayer.create(context, R.raw.adhan).also { p ->
                            p.setOnCompletionListener {
                                adhanPlaying = false
                                p.release()
                                adhanPlayer = null
                            }
                        }
                        adhanPlayer = player
                        player.start()
                        adhanPlaying = true
                    }
                }
                .padding(vertical = 10.dp),
        ) {
            Icon(
                imageVector = if (adhanPlaying) Icons.Rounded.Stop else Icons.Rounded.PlayArrow,
                contentDescription = null,
                tint = scheme.onPrimaryContainer,
            )
            Text(
                text = stringResource(
                    if (adhanPlaying) R.string.prayer_adhan_stop else R.string.prayer_adhan_play,
                ),
                fontSize = 14.5.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onPrimaryContainer,
                modifier = Modifier.padding(start = 8.dp),
            )
        }

        Text(
            text = stringResource(R.string.prayer_qibla_title),
            fontSize = 15.sp,
            fontWeight = FontWeight.Bold,
            color = scheme.onSurface,
        )
        Box(modifier = Modifier.fillMaxWidth(), contentAlignment = Alignment.Center) {
            QiblaCompass(
                latitude = resolved.latitude,
                longitude = resolved.longitude,
                kaabaLabel = stringResource(R.string.prayer_qibla_kaaba),
                angleLabel = stringResource(
                    R.string.prayer_qibla_angle, PrayerMath.qiblaAngle(resolved.latitude, resolved.longitude),
                ),
            )
        }

        Text(
            text = stringResource(R.string.home_clock_title),
            fontSize = 15.sp,
            fontWeight = FontWeight.Bold,
            color = scheme.onSurface,
        )
        Row(
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            modifier = Modifier.horizontalScroll(rememberScrollState()),
        ) {
            val themeLabels = listOf(
                R.string.home_clock_theme_auto,
                R.string.home_clock_theme_badge,
                R.string.home_clock_theme_kaaba,
                R.string.home_clock_theme_emerald,
                R.string.home_clock_theme_navy,
                R.string.home_clock_theme_burgundy,
            )
            themeLabels.forEachIndexed { idx, res ->
                val selected = idx == homeTheme
                Box(
                    modifier = Modifier
                        .clip(RoundedCornerShape(percent = 50))
                        .background(if (selected) scheme.primary else scheme.surfaceVariant)
                        .clickable {
                            homeTheme = idx
                            HomeClockSettings.save(context, homeTheme, homePos)
                        }
                        .padding(horizontal = 14.dp, vertical = 8.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = stringResource(res),
                        fontSize = 12.5.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = if (selected) scheme.onPrimary else scheme.onSurface,
                        maxLines = 1,
                    )
                }
            }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            val positionLabels = listOf(
                R.string.home_clock_pos_corner,
                R.string.home_clock_pos_center,
                R.string.home_clock_pos_bottom,
            )
            positionLabels.forEachIndexed { idx, res ->
                val selected = idx == homePos
                Box(
                    modifier = Modifier
                        .weight(1f)
                        .clip(RoundedCornerShape(percent = 50))
                        .background(if (selected) scheme.primary else scheme.surfaceVariant)
                        .clickable {
                            homePos = idx
                            HomeClockSettings.save(context, homeTheme, homePos)
                        }
                        .padding(vertical = 8.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = stringResource(res),
                        fontSize = 12.5.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = if (selected) scheme.onPrimary else scheme.onSurface,
                        maxLines = 1,
                    )
                }
            }
        }
    }

    if (showCities) {
        AlertDialog(
            onDismissRequest = { showCities = false },
            title = { Text(stringResource(R.string.prayer_times_city)) },
            text = {
                LazyColumn(modifier = Modifier.heightIn(max = 420.dp)) {
                    item {
                        val selectedGps = cityIndex < 0
                        Text(
                            text = stringResource(R.string.prayer_location_current),
                            fontSize = 15.sp,
                            color = if (selectedGps) scheme.primary else scheme.onSurface,
                            fontWeight = if (selectedGps) FontWeight.Bold else FontWeight.Normal,
                            modifier = Modifier
                                .fillMaxWidth()
                                .clickable {
                                    showCities = false
                                    if (ContextCompat.checkSelfPermission(
                                            context, Manifest.permission.ACCESS_FINE_LOCATION,
                                        ) == PackageManager.PERMISSION_GRANTED ||
                                        ContextCompat.checkSelfPermission(
                                            context, Manifest.permission.ACCESS_COARSE_LOCATION,
                                        ) == PackageManager.PERMISSION_GRANTED
                                    ) {
                                        useGpsPosition()
                                    } else {
                                        locationLauncher.launch(Manifest.permission.ACCESS_FINE_LOCATION)
                                    }
                                }
                                .padding(vertical = 10.dp, horizontal = 4.dp),
                        )
                    }
                    itemsIndexed(latinAmericaCities) { idx, c ->
                        Text(
                            text = if (langAr) "${c.nameAr} · ${c.countryAr}" else "${c.nameEs} · ${c.countryEs}",
                            fontSize = 15.sp,
                            color = if (idx == cityIndex) scheme.primary else scheme.onSurface,
                            fontWeight = if (idx == cityIndex) FontWeight.Bold else FontWeight.Normal,
                            modifier = Modifier
                                .fillMaxWidth()
                                .clickable {
                                    cityIndex = idx
                                    showCities = false
                                    persist()
                                }
                                .padding(vertical = 10.dp, horizontal = 4.dp),
                        )
                    }
                }
            },
            confirmButton = {
                TextButton(onClick = { showCities = false }) {
                    Text(stringResource(R.string.action_back))
                }
            },
        )
    }
}

@Composable
private fun QiblaCompass(
    latitude: Double,
    longitude: Double,
    kaabaLabel: String,
    angleLabel: String,
) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val qibla = remember(latitude, longitude) { PrayerMath.qiblaAngle(latitude, longitude) }
    var azimuth by remember { mutableFloatStateOf(0f) }
    val angularDiff = kotlin.math.abs(((qibla - azimuth + 540f) % 360f) - 180f)
    val aligned = angularDiff <= 3f
    var wasAligned by remember { mutableStateOf(false) }
    LaunchedEffect(aligned) {
        if (aligned && !wasAligned) {
            runCatching {
                context.getSystemService(Vibrator::class.java)?.vibrate(
                    VibrationEffect.createOneShot(160, VibrationEffect.DEFAULT_AMPLITUDE),
                )
            }
        }
        wasAligned = aligned
    }

    DisposableEffect(latitude, longitude) {
        val sensorManager = context.getSystemService(SensorManager::class.java)
        val sensor = sensorManager?.getDefaultSensor(Sensor.TYPE_ROTATION_VECTOR)
        val listener = object : SensorEventListener {
            private var last = Float.NaN
            override fun onSensorChanged(event: SensorEvent) {
                val matrix = FloatArray(9)
                SensorManager.getRotationMatrixFromVector(matrix, event.values)
                val orientation = FloatArray(3)
                SensorManager.getOrientation(matrix, orientation)
                val declination = GeomagneticField(
                    latitude.toFloat(), longitude.toFloat(), 0f, System.currentTimeMillis(),
                ).declination
                var az = Math.toDegrees(orientation[0].toDouble()).toFloat() + declination
                az = (az % 360f + 360f) % 360f
                if (last.isNaN() || kotlin.math.abs(az - last) > 0.5f) {
                    last = az
                    azimuth = az
                }
            }
            override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) = Unit
        }
        if (sensor != null) {
            sensorManager?.registerListener(listener, sensor, SensorManager.SENSOR_DELAY_GAME)
        }
        onDispose { sensorManager?.unregisterListener(listener) }
    }

    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(6.dp),
    ) {
        Canvas(modifier = Modifier.size(170.dp)) {
            val center = Offset(size.width / 2, size.height / 2)
            val radius = minOf(size.width, size.height) / 2 - 12.dp.toPx()
            drawCircle(
                color = scheme.outline,
                radius = radius,
                center = center,
                style = Stroke(width = 2.dp.toPx()),
            )
            // Puntero fijo superior (norte hacia donde mira el teléfono).
            val pointer = Path().apply {
                moveTo(center.x, center.y - radius - 14.dp.toPx())
                lineTo(center.x - 8.dp.toPx(), center.y - radius + 2.dp.toPx())
                lineTo(center.x + 8.dp.toPx(), center.y - radius + 2.dp.toPx())
                close()
            }
            drawPath(pointer, scheme.primary)
            withTransform({ rotate(-azimuth, center) }) {
                for (a in 0 until 360 step 30) {
                    val rad = Math.toRadians(a.toDouble())
                    val inner = radius - 9.dp.toPx()
                    val p1 = Offset(
                        center.x + inner * sin(rad).toFloat(),
                        center.y - inner * cos(rad).toFloat(),
                    )
                    val p2 = Offset(
                        center.x + radius * sin(rad).toFloat(),
                        center.y - radius * cos(rad).toFloat(),
                    )
                    drawLine(scheme.onSurfaceVariant, p1, p2, strokeWidth = 1.5.dp.toPx())
                }
                val qr = Math.toRadians(qibla)
                val qPos = Offset(
                    center.x + (radius - 20.dp.toPx()) * sin(qr).toFloat(),
                    center.y - (radius - 20.dp.toPx()) * cos(qr).toFloat(),
                )
                val markerColor = if (aligned) Color(0xFF22C55E) else Color(0xFFB91C1C)
                if (aligned) {
                    drawCircle(markerColor.copy(alpha = 0.35f), radius = 15.dp.toPx(), center = qPos)
                }
                drawCircle(markerColor, radius = 9.dp.toPx(), center = qPos)
                drawCircle(Color.White, radius = 3.dp.toPx(), center = qPos)
            }
            // Etiqueta de la Kaaba en posición de pantalla (sin rotar).
            val screenRad = Math.toRadians((qibla - azimuth).toDouble())
            val labelPos = Offset(
                center.x + (radius - 38.dp.toPx()) * sin(screenRad).toFloat(),
                center.y - (radius - 38.dp.toPx()) * cos(screenRad).toFloat(),
            )
            drawContext.canvas.nativeCanvas.drawText(
                kaabaLabel,
                labelPos.x,
                labelPos.y + 10.dp.toPx(),
                Paint().apply {
                    isAntiAlias = true
                    textAlign = Paint.Align.CENTER
                    textSize = 13.dp.toPx()
                    color = scheme.onSurface.toArgb()
                    isFakeBoldText = true
                },
            )
        }
        Text(
            text = angleLabel,
            fontSize = 14.sp,
            fontWeight = FontWeight.SemiBold,
            color = if (aligned) Color(0xFF22C55E) else scheme.onSurface,
        )
    }
}
