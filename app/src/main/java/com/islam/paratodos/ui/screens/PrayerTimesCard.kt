package com.islam.paratodos.ui.screens

import android.Manifest
import android.content.pm.PackageManager
import android.os.Build
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.ContextCompat
import com.islam.paratodos.R
import com.islam.paratodos.prayer.PrayerAlarms
import com.islam.paratodos.prayer.PrayerMethod
import com.islam.paratodos.prayer.PrayerSettings
import com.islam.paratodos.prayer.PrayerTimesCalculator
import com.islam.paratodos.prayer.latinAmericaCities
import kotlinx.coroutines.delay
import java.time.LocalDateTime
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.util.Locale

private val prayerNameRes = listOf(
    R.string.prayer_name_fajr,
    R.string.prayer_name_dhuhr,
    R.string.prayer_name_asr,
    R.string.prayer_name_maghrib,
    R.string.prayer_name_isha,
)

/** Tarjeta de horarios de oración para América Latina con avisos opcionales. */
@Composable
fun PrayerTimesCard(langAr: Boolean) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    var cityIndex by remember { mutableStateOf(PrayerSettings.cityIndex(context)) }
    var method by remember { mutableStateOf(PrayerSettings.method(context)) }
    var enabled by remember { mutableStateOf(PrayerSettings.notificationsEnabled(context)) }
    var showCities by remember { mutableStateOf(false) }
    var nowMillis by remember { mutableLongStateOf(System.currentTimeMillis()) }

    LaunchedEffect(Unit) {
        while (true) {
            delay(30_000)
            nowMillis = System.currentTimeMillis()
        }
    }

    fun persist() {
        PrayerSettings.save(context, cityIndex, method, enabled)
        if (enabled) PrayerAlarms.schedule(context) else PrayerAlarms.cancelAll(context)
    }

    val permissionLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission(),
    ) { granted ->
        enabled = granted
        persist()
    }

    val city = latinAmericaCities[cityIndex]
    val zone = remember(city.timeZone) {
        runCatching { ZoneId.of(city.timeZone) }.getOrDefault(ZoneId.systemDefault())
    }
    val nowInCity = remember(nowMillis, zone) { LocalDateTime.ofInstant(
        java.time.Instant.ofEpochMilli(nowMillis), zone) }
    val times = remember(cityIndex, method, nowInCity.toLocalDate()) {
        PrayerTimesCalculator.compute(nowInCity.toLocalDate(), city.latitude, city.longitude, zone, method)
    }
    val nextIndex = remember(times, nowInCity) {
        val t = nowInCity.toLocalTime()
        (0..4).firstOrNull { times.at(it).isAfter(t) } ?: 0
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
        Text(
            text = stringResource(R.string.prayer_times_title),
            fontSize = 17.sp,
            fontWeight = FontWeight.Bold,
            color = scheme.onSurface,
        )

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
                    text = if (langAr) "${city.nameAr} · ${city.countryAr}" else "${city.nameEs} · ${city.countryEs}",
                    fontSize = 15.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = scheme.onSurface,
                )
            }
            Text(text = "▾", fontSize = 16.sp, color = scheme.onSurface)
        }

        Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
            prayerNameRes.forEachIndexed { idx, res ->
                val isNext = idx == nextIndex
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween,
                    modifier = Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(10.dp))
                        .background(if (isNext) scheme.primaryContainer else scheme.surface)
                        .padding(horizontal = 12.dp, vertical = 7.dp),
                ) {
                    Text(
                        text = stringResource(res) +
                            if (isNext) " · " + stringResource(R.string.prayer_times_next) else "",
                        fontSize = 14.5.sp,
                        fontWeight = if (isNext) FontWeight.Bold else FontWeight.Normal,
                        color = if (isNext) scheme.onPrimaryContainer else scheme.onSurface,
                    )
                    Text(
                        text = times.at(idx).format(timeFormat),
                        fontSize = 14.5.sp,
                        fontWeight = if (isNext) FontWeight.Bold else FontWeight.Normal,
                        color = if (isNext) scheme.onPrimaryContainer else scheme.onSurface,
                    )
                }
            }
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
    }

    if (showCities) {
        AlertDialog(
            onDismissRequest = { showCities = false },
            title = { Text(stringResource(R.string.prayer_times_city)) },
            text = {
                LazyColumn(modifier = Modifier.heightIn(max = 420.dp)) {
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

