package com.islam.paratodos.prayer

import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.media.AudioAttributes
import android.net.Uri
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import com.islam.paratodos.MainActivity
import com.islam.paratodos.R
import java.time.LocalDate
import java.time.ZoneId

private const val PREFS = "prayer_times_v1"
private const val CHANNEL_ID = "prayer_times_v2"
private const val BASE_CODE = 7200
private const val DAYS_AHEAD = 7

data class ResolvedPrayerLocation(
    val latitude: Double,
    val longitude: Double,
    val zoneId: String,
)

object PrayerSettings {
    private fun prefs(context: Context) =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    fun cityIndex(context: Context): Int {
        val raw = prefs(context).getInt("city", 0)
        return if (raw < 0) -1 else raw.coerceAtMost(latinAmericaCities.lastIndex)
    }

    fun city(context: Context): PrayerCity =
        latinAmericaCities[cityIndex(context).coerceAtLeast(0)]

    /** Ubicación resuelta: ciudad elegida o posición GPS guardada (índice −1). */
    fun location(context: Context): ResolvedPrayerLocation {
        val p = prefs(context)
        return if (cityIndex(context) < 0) {
            val lat = p.getFloat("gps_lat", 0f).toDouble()
            val lng = p.getFloat("gps_lng", 0f).toDouble()
            val zone = p.getString("gps_zone", null) ?: ZoneId.systemDefault().id
            if (lat == 0.0 && lng == 0.0) {
                val c = latinAmericaCities[0]
                ResolvedPrayerLocation(c.latitude, c.longitude, c.timeZone)
            } else {
                ResolvedPrayerLocation(lat, lng, zone)
            }
        } else {
            val c = latinAmericaCities[cityIndex(context)]
            ResolvedPrayerLocation(c.latitude, c.longitude, c.timeZone)
        }
    }

    fun saveGps(
        context: Context,
        latitude: Double,
        longitude: Double,
        zoneId: String,
        method: PrayerMethod,
        notifications: Boolean,
    ) {
        prefs(context).edit()
            .putInt("city", -1)
            .putFloat("gps_lat", latitude.toFloat())
            .putFloat("gps_lng", longitude.toFloat())
            .putString("gps_zone", zoneId)
            .putString("method", method.name)
            .putBoolean("notifications", notifications)
            .apply()
    }

    fun method(context: Context): PrayerMethod =
        runCatching { PrayerMethod.valueOf(prefs(context).getString("method", "MWL") ?: "MWL") }
            .getOrDefault(PrayerMethod.MWL)

    fun notificationsEnabled(context: Context): Boolean =
        prefs(context).getBoolean("notifications", false)

    fun save(
        context: Context,
        cityIndex: Int,
        method: PrayerMethod,
        notifications: Boolean,
    ) {
        prefs(context).edit()
            .putInt("city", cityIndex)
            .putString("method", method.name)
            .putBoolean("notifications", notifications)
            .apply()
    }
}

object PrayerAlarms {
    fun ensureChannel(context: Context) {
        val nm = context.getSystemService(NotificationManager::class.java) ?: return
        val channel = NotificationChannel(
            CHANNEL_ID,
            context.getString(R.string.prayer_notif_channel),
            NotificationManager.IMPORTANCE_HIGH,
        )
        // Adhan incluido en la app (res/raw/adhan.mp3, grabación de llamada a la oración).
        val adhanUri = Uri.parse("android.resource://${context.packageName}/${R.raw.adhan}")
        channel.setSound(
            adhanUri,
            AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_NOTIFICATION)
                .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC)
                .build(),
        )
        nm.createNotificationChannel(channel)
    }

    /** Programa los próximos 7 días con alarmas exactas del sistema (setAlarmClock). */
    fun schedule(context: Context) {
        if (!PrayerSettings.notificationsEnabled(context)) return
        try {
            scheduleInternal(context)
        } catch (_: Exception) {
            // Un fallo al programar avisos jamás debe cerrar la app.
        }
    }

    private fun scheduleInternal(context: Context) {
        ensureChannel(context)
        val am = context.getSystemService(AlarmManager::class.java) ?: return
        val loc = PrayerSettings.location(context)
        val zone = ZoneId.of(loc.zoneId)
        val method = PrayerSettings.method(context)
        val nowMillis = System.currentTimeMillis()
        val today = LocalDate.now(zone)
        for (offset in 0 until DAYS_AHEAD) {
            val date = today.plusDays(offset.toLong())
            val times = PrayerTimesCalculator.compute(date, loc.latitude, loc.longitude, zone, method)
            val keys = listOf("fajr", "dhuhr", "asr", "maghrib", "isha")
            for (idx in 0..4) {
                val trigger = times.at(idx).atDate(date).atZone(zone).toInstant().toEpochMilli()
                if (trigger <= nowMillis + 30_000) continue
                val code = BASE_CODE + offset * 5 + idx
                val opIntent = Intent(context, PrayerAlarmReceiver::class.java)
                    .putExtra("prayer", keys[idx])
                val operation = PendingIntent.getBroadcast(
                    context, code, opIntent,
                    PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
                )
                val showIntent = Intent(context, MainActivity::class.java)
                    .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                val show = PendingIntent.getActivity(
                    context, code + 50_000, showIntent,
                    PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
                )
                am.setAlarmClock(AlarmManager.AlarmClockInfo(trigger, show), operation)
            }
        }
        PrayerWidgetProvider.updateAll(context)
    }

    fun cancelAll(context: Context) {
        val am = context.getSystemService(AlarmManager::class.java) ?: return
        for (offset in 0 until DAYS_AHEAD) {
            for (idx in 0..4) {
                val code = BASE_CODE + offset * 5 + idx
                val intent = Intent(context, PrayerAlarmReceiver::class.java)
                val operation = PendingIntent.getBroadcast(
                    context, code, intent,
                    PendingIntent.FLAG_NO_CREATE or PendingIntent.FLAG_IMMUTABLE,
                )
                if (operation != null) {
                    am.cancel(operation)
                    operation.cancel()
                }
            }
        }
    }
}

class PrayerAlarmReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent?) {
        val key = intent?.getStringExtra("prayer") ?: "fajr"
        if (PrayerSettings.notificationsEnabled(context)) {
            PrayerAlarms.ensureChannel(context)
            val nameRes = when (key) {
                "fajr" -> R.string.prayer_name_fajr
                "dhuhr" -> R.string.prayer_name_dhuhr
                "asr" -> R.string.prayer_name_asr
                "maghrib" -> R.string.prayer_name_maghrib
                else -> R.string.prayer_name_isha
            }
            val notification = NotificationCompat.Builder(context, CHANNEL_ID)
                .setSmallIcon(android.R.drawable.ic_lock_idle_alarm)
                .setContentTitle(context.getString(R.string.app_name))
                .setContentText(context.getString(R.string.prayer_notif_body, context.getString(nameRes)))
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setCategory(NotificationCompat.CATEGORY_ALARM)
                .setAutoCancel(true)
                .build()
            runCatching { NotificationManagerCompat.from(context).notify(key.hashCode(), notification) }
        }
        // Mantener la cadena de avisos renovada.
        PrayerAlarms.schedule(context)
    }
}

class PrayerBootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent?) {
        if (intent?.action == Intent.ACTION_BOOT_COMPLETED) {
            PrayerAlarms.schedule(context)
        }
    }
}
