package com.islam.paratodos.ui.screens

import android.Manifest
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Paint
import android.hardware.GeomagneticField
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.location.LocationManager
import android.media.MediaPlayer
import android.net.Uri
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.os.VibrationEffect
import android.os.Vibrator
import android.provider.Settings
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
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Stop
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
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
import com.islam.paratodos.prayer.PrayerAlarms
import com.islam.paratodos.prayer.PrayerMath
import com.islam.paratodos.prayer.PrayerMethod
import com.islam.paratodos.prayer.PrayerSettings
import com.islam.paratodos.prayer.PrayerTimesCalculator
import com.islam.paratodos.prayer.ResolvedPrayerLocation
import com.islam.paratodos.prayer.adhanSounds
import com.islam.paratodos.prayer.allPrayerCities
import com.islam.paratodos.prayer.findAdhanSound
import com.islam.paratodos.prayer.prayerCountries
import com.islam.paratodos.prayer.prayerCountryOf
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

/** Pide una posición reciente (con respaldo en la última conocida y tiempo límite). */
private fun requestFreshLocation(context: Context, onResult: (Pair<Double, Double>?) -> Unit) {
    val lm = context.getSystemService(LocationManager::class.java)
    val last = lastKnownLocation(context)
    if (lm == null) {
        onResult(null)
        return
    }
    if (Build.VERSION.SDK_INT >= 30) {
        val provider = when {
            lm.isProviderEnabled(LocationManager.GPS_PROVIDER) -> LocationManager.GPS_PROVIDER
            lm.isProviderEnabled(LocationManager.NETWORK_PROVIDER) -> LocationManager.NETWORK_PROVIDER
            else -> null
        }
        if (provider != null) {
            var delivered = false
            val handler = Handler(Looper.getMainLooper())
            val timeout = Runnable {
                if (!delivered) {
                    delivered = true
                    onResult(last)
                }
            }
            handler.postDelayed(timeout, 6_000)
            val ok = runCatching {
                lm.getCurrentLocation(provider, null, context.mainExecutor) { loc ->
                    if (!delivered) {
                        delivered = true
                        handler.removeCallbacks(timeout)
                        onResult(loc?.let { it.latitude to it.longitude } ?: last)
                    }
                }
            }.isSuccess
            if (ok) return
            handler.removeCallbacks(timeout)
        }
    }
    onResult(last)
}

private fun normalizeSearch(text: String): String {
    val decomposed = java.text.Normalizer.normalize(text, java.text.Normalizer.Form.NFD)
    return decomposed.replace(Regex("\\p{Mn}+"), "").lowercase(Locale.getDefault())
}

private fun prayerMethodNameRes(method: PrayerMethod): Int = when (method) {
    PrayerMethod.MWL -> R.string.prayer_method_mwl
    PrayerMethod.ISNA -> R.string.prayer_method_isna
    PrayerMethod.EGYPT -> R.string.prayer_method_egypt
    PrayerMethod.MAKKAH -> R.string.prayer_method_makkah
    PrayerMethod.KARACHI -> R.string.prayer_method_karachi
    PrayerMethod.TEHRAN -> R.string.prayer_method_tehran
    PrayerMethod.GULF -> R.string.prayer_method_gulf
    PrayerMethod.KUWAIT -> R.string.prayer_method_kuwait
    PrayerMethod.QATAR -> R.string.prayer_method_qatar
    PrayerMethod.SINGAPORE -> R.string.prayer_method_singapore
    PrayerMethod.FRANCE -> R.string.prayer_method_france
    PrayerMethod.TURKEY -> R.string.prayer_method_turkey
    PrayerMethod.RUSSIA -> R.string.prayer_method_russia
    PrayerMethod.DUBAI -> R.string.prayer_method_dubai
    PrayerMethod.MOROCCO -> R.string.prayer_method_morocco
    PrayerMethod.ALGERIA -> R.string.prayer_method_algeria
    PrayerMethod.TUNISIA -> R.string.prayer_method_tunisia
}

private fun openExactAlarmSettings(context: Context) {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
        val intent = Intent(
            Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM,
            Uri.parse("package:${context.packageName}"),
        ).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        runCatching { context.startActivity(intent) }.onFailure { openAppSettings(context) }
    } else {
        openAppSettings(context)
    }
}

private fun openAppSettings(context: Context) {
    runCatching {
        context.startActivity(
            Intent(
                Settings.ACTION_APPLICATION_DETAILS_SETTINGS,
                Uri.parse("package:${context.packageName}"),
            ).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
        )
    }
}

/** Tarjeta de horarios de oración para todo el mundo con avisos, adhan y Qibla. */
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
    var adhanSoundId by remember { mutableStateOf(PrayerSettings.adhanSoundId(context)) }
    var showCountryPicker by remember { mutableStateOf(false) }
    var showMethodPicker by remember { mutableStateOf(false) }
    var showAdhanPicker by remember { mutableStateOf(false) }
    var selectedCountryCode by remember { mutableStateOf<String?>(null) }
    var searchQuery by remember { mutableStateOf("") }
    var exactOk by remember { mutableStateOf(PrayerAlarms.canScheduleExact(context)) }
    var nowMillis by remember { mutableLongStateOf(System.currentTimeMillis()) }
    val logPrefs = remember { context.getSharedPreferences("prayer_log_v1", Context.MODE_PRIVATE) }
    var logTick by remember { mutableIntStateOf(0) }
    var previewPlayer by remember { mutableStateOf<MediaPlayer?>(null) }
    var previewRes by remember { mutableIntStateOf(0) }
    fun stopPreview() {
        previewPlayer?.let { p ->
            runCatching { if (p.isPlaying) p.stop() }
            runCatching { p.release() }
        }
        previewPlayer = null
        previewRes = 0
    }
    fun playPreview(resId: Int) {
        stopPreview()
        val p = runCatching { MediaPlayer.create(context, resId) }.getOrNull() ?: return
        p.setOnCompletionListener { stopPreview() }
        p.setOnErrorListener { _, _, _ ->
            stopPreview()
            true
        }
        p.start()
        previewPlayer = p
        previewRes = resId
    }
    DisposableEffect(Unit) {
        onDispose { stopPreview() }
    }
    val locationDeniedMsg = stringResource(R.string.prayer_location_denied)

    // Actualiza el reloj en el instante exacto de cada segundo y vigila el permiso de alarmas exactas.
    LaunchedEffect(Unit) {
        while (true) {
            val now = System.currentTimeMillis()
            nowMillis = now
            val canExact = PrayerAlarms.canScheduleExact(context)
            if (canExact != exactOk) {
                exactOk = canExact
                if (enabled) PrayerAlarms.schedule(context)
            }
            delay((1_000L - (now % 1_000L)).coerceAtLeast(16L))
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

    fun closePicker() {
        showCountryPicker = false
        selectedCountryCode = null
        searchQuery = ""
    }

    fun useGpsPosition() {
        requestFreshLocation(context) { found ->
            if (found == null) {
                Toast.makeText(context, locationDeniedMsg, Toast.LENGTH_LONG).show()
            } else {
                gpsLoc = ResolvedPrayerLocation(found.first, found.second, ZoneId.systemDefault().id)
                cityIndex = -1
                persist()
            }
        }
    }

    fun chooseCity(index: Int) {
        cityIndex = index
        gpsLoc = null
        // Cada país aplica su método de cálculo habitual; el usuario puede cambiarlo después.
        method = allPrayerCities[index].method
        closePicker()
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
    val selectedCityIndex = cityIndex.coerceAtLeast(0)
    val selectedCity = allPrayerCities[selectedCityIndex]
    val resolved = if (isGps) {
        gpsLoc!!
    } else {
        ResolvedPrayerLocation(selectedCity.latitude, selectedCity.longitude, selectedCity.timeZone)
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
    val countdownText = remember(nowMillis, nextDateTime, zone) {
        val targetMillis = nextDateTime.atZone(zone).toInstant().toEpochMilli()
        val total = ((targetMillis - nowMillis + 999L) / 1000L).coerceAtLeast(0L)
        "%02d:%02d:%02d".format(total / 3600, (total % 3600) / 60, total % 60)
    }
    val selectedSound = remember(adhanSoundId) { findAdhanSound(adhanSoundId) }
    val soundPlaying = previewRes == selectedSound.resId
    val selectedCountryFlag = prayerCountryOf(selectedCity)?.flag.orEmpty()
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
                .clickable { showCountryPicker = true }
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
                    } else if (langAr) {
                        "$selectedCountryFlag ${selectedCity.nameAr} · ${selectedCity.countryAr}"
                    } else {
                        "$selectedCountryFlag ${selectedCity.nameEs} · ${selectedCity.countryEs}"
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

        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(12.dp))
                .background(scheme.surfaceVariant)
                .clickable { showMethodPicker = true }
                .padding(horizontal = 12.dp, vertical = 10.dp),
        ) {
            Column {
                Text(
                    text = stringResource(R.string.prayer_times_method),
                    fontSize = 12.sp,
                    color = scheme.onSurfaceVariant,
                )
                Text(
                    text = stringResource(prayerMethodNameRes(method)),
                    fontSize = 15.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = scheme.onSurface,
                )
            }
            Text(text = "▾", fontSize = 16.sp, color = scheme.onSurface)
        }
        Text(
            text = stringResource(R.string.prayer_times_precise_note),
            fontSize = 11.5.sp,
            color = scheme.onSurfaceVariant,
        )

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

        if (enabled) {
            if (!exactOk) {
                Text(
                    text = stringResource(R.string.prayer_exact_alarm_needed),
                    fontSize = 12.5.sp,
                    color = scheme.error,
                )
                TextButton(onClick = { openExactAlarmSettings(context) }) {
                    Text(stringResource(R.string.prayer_allow_exact_alarms))
                }
            }
            Text(
                text = stringResource(R.string.prayer_battery_hint),
                fontSize = 11.5.sp,
                color = scheme.onSurfaceVariant,
            )
            TextButton(
                onClick = { openAppSettings(context) },
                contentPadding = androidx.compose.foundation.layout.PaddingValues(0.dp),
            ) {
                Text(
                    text = stringResource(R.string.prayer_open_app_settings),
                    fontSize = 12.5.sp,
                )
            }
        }

        // Selector de sonido del adhan.
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(12.dp))
                .background(scheme.surfaceVariant)
                .clickable { showAdhanPicker = true }
                .padding(horizontal = 12.dp, vertical = 10.dp),
        ) {
            Column {
                Text(
                    text = stringResource(R.string.prayer_adhan_sound),
                    fontSize = 12.sp,
                    color = scheme.onSurfaceVariant,
                )
                Text(
                    text = if (langAr) selectedSound.nameAr else selectedSound.nameEs,
                    fontSize = 15.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = scheme.onSurface,
                )
            }
            Text(text = "▾", fontSize = 16.sp, color = scheme.onSurface)
        }

        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(percent = 50))
                .background(scheme.primaryContainer)
                .clickable {
                    if (soundPlaying) stopPreview() else playPreview(selectedSound.resId)
                }
                .padding(vertical = 10.dp),
        ) {
            Icon(
                imageVector = if (soundPlaying) Icons.Rounded.Stop else Icons.Rounded.PlayArrow,
                contentDescription = null,
                tint = scheme.onPrimaryContainer,
            )
            Text(
                text = stringResource(
                    if (soundPlaying) R.string.prayer_adhan_stop else R.string.prayer_adhan_play,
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

    }

    if (showCountryPicker) {
        val query = searchQuery.trim()
        val searchResults = remember(query) {
            if (query.isEmpty()) {
                emptyList()
            } else {
                val q = normalizeSearch(query)
                allPrayerCities.filter { c ->
                    normalizeSearch(c.nameEs).contains(q) ||
                        c.nameAr.contains(query) ||
                        normalizeSearch(c.countryEs).contains(q) ||
                        c.countryAr.contains(query)
                }
            }
        }
        val pickerCountry = prayerCountries.firstOrNull { it.code == selectedCountryCode }
        AlertDialog(
            onDismissRequest = { closePicker() },
            title = {
                Text(
                    if (query.isEmpty() && pickerCountry != null) {
                        "${pickerCountry.flag} " + if (langAr) pickerCountry.nameAr else pickerCountry.nameEs
                    } else {
                        stringResource(R.string.prayer_times_city)
                    },
                )
            },
            text = {
                Column(modifier = Modifier.heightIn(max = 460.dp)) {
                    OutlinedTextField(
                        value = searchQuery,
                        onValueChange = { searchQuery = it },
                        singleLine = true,
                        placeholder = {
                            Text(stringResource(R.string.prayer_times_search), fontSize = 14.sp)
                        },
                        modifier = Modifier.fillMaxWidth(),
                    )
                    Spacer(modifier = Modifier.height(8.dp))
                    when {
                        query.isNotEmpty() -> {
                            LazyColumn(modifier = Modifier.heightIn(max = 360.dp)) {
                                if (searchResults.isEmpty()) {
                                    item {
                                        Text(
                                            text = stringResource(R.string.prayer_times_no_results),
                                            fontSize = 14.sp,
                                            color = scheme.onSurfaceVariant,
                                            modifier = Modifier.padding(vertical = 12.dp),
                                        )
                                    }
                                }
                                itemsIndexed(
                                    searchResults,
                                    key = { idx, c -> "${c.timeZone}-${c.nameEs}-$idx" },
                                ) { _, c ->
                                    val idx = allPrayerCities.indexOf(c)
                                    PickerRow(
                                        text = "${prayerCountryOf(c)?.flag.orEmpty()} " +
                                            if (langAr) "${c.nameAr} · ${c.countryAr}"
                                            else "${c.nameEs} · ${c.countryEs}",
                                        selected = idx == cityIndex,
                                        accent = scheme.primary,
                                        normal = scheme.onSurface,
                                        onClick = { chooseCity(idx) },
                                    )
                                }
                            }
                        }
                        pickerCountry == null -> {
                            LazyColumn(modifier = Modifier.heightIn(max = 360.dp)) {
                                item {
                                    val selectedGps = cityIndex < 0
                                    PickerRow(
                                        text = stringResource(R.string.prayer_location_current),
                                        selected = selectedGps,
                                        accent = scheme.primary,
                                        normal = scheme.onSurface,
                                        onClick = {
                                            closePicker()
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
                                        },
                                    )
                                }
                                itemsIndexed(prayerCountries, key = { _, co -> co.code }) { _, co ->
                                    PickerRow(
                                        text = "${co.flag} " + if (langAr) co.nameAr else co.nameEs,
                                        secondary = stringResource(
                                            R.string.prayer_times_cities_count, co.cities.size,
                                        ),
                                        selected = selectedCountryCode == co.code,
                                        accent = scheme.primary,
                                        normal = scheme.onSurface,
                                        onClick = { selectedCountryCode = co.code },
                                    )
                                }
                            }
                        }
                        else -> {
                            LazyColumn(modifier = Modifier.heightIn(max = 360.dp)) {
                                item {
                                    Text(
                                        text = stringResource(R.string.prayer_times_back_countries),
                                        fontSize = 14.sp,
                                        fontWeight = FontWeight.SemiBold,
                                        color = scheme.primary,
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .clickable { selectedCountryCode = null }
                                            .padding(vertical = 8.dp, horizontal = 4.dp),
                                    )
                                }
                                itemsIndexed(
                                    pickerCountry.cities,
                                    key = { idx, c -> "${c.nameEs}-$idx" },
                                ) { _, c ->
                                    val idx = allPrayerCities.indexOf(c)
                                    PickerRow(
                                        text = if (langAr) c.nameAr else c.nameEs,
                                        selected = idx == cityIndex,
                                        accent = scheme.primary,
                                        normal = scheme.onSurface,
                                        onClick = { chooseCity(idx) },
                                    )
                                }
                            }
                        }
                    }
                }
            },
            confirmButton = {
                TextButton(onClick = { closePicker() }) {
                    Text(stringResource(R.string.action_back))
                }
            },
        )
    }

    if (showMethodPicker) {
        AlertDialog(
            onDismissRequest = { showMethodPicker = false },
            title = { Text(stringResource(R.string.prayer_times_method)) },
            text = {
                LazyColumn(modifier = Modifier.heightIn(max = 420.dp)) {
                    items(PrayerMethod.values().toList()) { option ->
                        PickerRow(
                            text = stringResource(prayerMethodNameRes(option)),
                            selected = option == method,
                            accent = scheme.primary,
                            normal = scheme.onSurface,
                            onClick = {
                                method = option
                                showMethodPicker = false
                                persist()
                            },
                        )
                    }
                }
            },
            confirmButton = {
                TextButton(onClick = { showMethodPicker = false }) {
                    Text(stringResource(R.string.action_back))
                }
            },
        )
    }

    if (showAdhanPicker) {
        AlertDialog(
            onDismissRequest = { showAdhanPicker = false },
            title = { Text(stringResource(R.string.prayer_adhan_sound)) },
            text = {
                LazyColumn(modifier = Modifier.heightIn(max = 420.dp)) {
                    itemsIndexed(adhanSounds, key = { _, s -> s.id }) { _, s ->
                        PickerRow(
                            text = if (langAr) s.nameAr else s.nameEs,
                            secondary = s.credit,
                            selected = s.id == adhanSoundId,
                            accent = scheme.primary,
                            normal = scheme.onSurface,
                            onClick = {
                                adhanSoundId = s.id
                                PrayerSettings.saveAdhanSound(context, s.id)
                                showAdhanPicker = false
                                playPreview(s.resId)
                            },
                        )
                    }
                }
            },
            confirmButton = {
                TextButton(onClick = { showAdhanPicker = false }) {
                    Text(stringResource(R.string.action_back))
                }
            },
        )
    }
}

@Composable
private fun PickerRow(
    text: String,
    selected: Boolean,
    accent: Color,
    normal: Color,
    onClick: () -> Unit,
    secondary: String? = null,
) {
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clickable(onClick = onClick)
            .padding(vertical = 9.dp, horizontal = 4.dp),
    ) {
        Text(
            text = text,
            fontSize = 15.sp,
            color = if (selected) accent else normal,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Normal,
        )
        if (!secondary.isNullOrBlank()) {
            Text(
                text = secondary,
                fontSize = 12.sp,
                color = normal.copy(alpha = 0.65f),
            )
        }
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
