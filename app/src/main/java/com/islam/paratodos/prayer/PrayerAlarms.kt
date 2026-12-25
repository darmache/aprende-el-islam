package com.islam.paratodos.prayer

import android.app.AlarmManager
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.media.AudioAttributes
import android.media.AudioManager
import android.media.MediaPlayer
import android.os.Build
import android.os.IBinder
import android.os.PowerManager
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import com.islam.paratodos.MainActivity
import com.islam.paratodos.R
import java.time.LocalDate
import java.time.ZoneId

private const val PREFS = "prayer_times_v1"
private const val CHANNEL_ID = "prayer_times_v3"
private const val LEGACY_CHANNEL_ID = "prayer_times_v2"
private const val BASE_CODE = 7200
private const val DAYS_AHEAD = 7

data class ResolvedPrayerLocation(
    val latitude: Double,
    val longitude: Double,
    val zoneId: String,
)

/** Audios de adhan incluidos en la app. Todos se reproducen sin conexión. */
data class AdhanSound(
    val id: String,
    val nameAr: String,
    val nameEs: String,
    val credit: String,
    val resId: Int,
)

val adhanSounds: List<AdhanSound> = listOf(
    AdhanSound(
        id = "default",
        nameAr = "الأذان الأساسي",
        nameEs = "Adhan predeterminado",
        credit = "",
        resId = R.raw.adhan,
    ),
    AdhanSound(
        id = "beautiful",
        nameAr = "أذان جميل",
        nameEs = "Adhan hermoso",
        credit = "Adam-synagda · CC0",
        resId = R.raw.adhan_beautiful,
    ),
    AdhanSound(
        id = "sabah",
        nameAr = "أذان صباح فخري",
        nameEs = "Adhan por Sabah Fakhri",
        credit = "Sabah Fakhri · dominio público",
        resId = R.raw.adhan_sabah_fakhry,
    ),
    AdhanSound(
        id = "aaqib",
        nameAr = "أذان عاقب عزيز",
        nameEs = "Adhan por Aaqib Azeez",
        credit = "Aaqib Azeez · CC0",
        resId = R.raw.adhan_aaqib_azeez,
    ),
    AdhanSound(
        id = "short",
        nameAr = "أذان قصير",
        nameEs = "Adhan breve",
        credit = "Aishatu98 · CC0",
        resId = R.raw.adhan_short,
    ),
    AdhanSound(
        id = "makkah_fajr",
        nameAr = "أذان فجر الحرم المكي",
        nameEs = "Adhan Fajr de La Meca",
        credit = "Archive.org · CC0",
        resId = R.raw.adhan_makkah_fajr,
    ),
    AdhanSound(
        id = "doha_fajr",
        nameAr = "أذان فجر الدوحة",
        nameEs = "Adhan Fajr de Doha",
        credit = "Doha, Qatar · dominio público",
        resId = R.raw.adhan_doha_fajr,
    ),
    AdhanSound(
        id = "doha_maghrib",
        nameAr = "أذان مغرب الدوحة",
        nameEs = "Adhan Maghrib de Doha",
        credit = "Doha, Qatar · dominio público",
        resId = R.raw.adhan_doha_maghrib,
    ),
    AdhanSound(
        id = "adlan",
        nameAr = "أذان بصوت عدلان الفرقاني",
        nameEs = "Adhan por Adlan Al-Farqani",
        credit = "Adlan Al-Farqani · dominio público",
        resId = R.raw.adhan_adlan,
    ),
    AdhanSound(
        id = "egypt_harak",
        nameAr = "أذان مصر بصوت عبد الناصر حرّاك",
        nameEs = "Adhan de Egipto por Abdulnasser Harak",
        credit = "Abdulnasser Harak · dominio público",
        resId = R.raw.adhan_egypt_harak,
    ),
    AdhanSound(
        id = "fouad_fajr",
        nameAr = "أذان فجر بصوت فؤاد",
        nameEs = "Adhan Fajr por Fouad",
        credit = "Fouad Adan · dominio público",
        resId = R.raw.adhan_fouad,
    ),
    AdhanSound(
        id = "moazzam_isha",
        nameAr = "أذان عشاء بصوت معظم ميرزا",
        nameEs = "Adhan Isha por Moazzam Mirza",
        credit = "Moazzam Mirza · dominio público",
        resId = R.raw.adhan_moazzam_isha,
    ),
    AdhanSound(
        id = "klcc",
        nameAr = "أذان ظهر كوالالمبور",
        nameEs = "Adhan de Kuala Lumpur (KLCC)",
        credit = "Mezquita KLCC · CC0",
        resId = R.raw.adhan_klcc,
    ),
    AdhanSound(
        id = "suraihi",
        nameAr = "الأذان الحزين بصوت عبد المجيد السريحي",
        nameEs = "Adhan emotivo por Abdulmajid Al-Suraihi",
        credit = "Abdulmajid Al-Suraihi · dominio público",
        resId = R.raw.adhan_suraihi,
    ),
    AdhanSound(
        id = "sari",
        nameAr = "أذان جزائري بصوت سيد أحمد سري",
        nameEs = "Adhan argelino por Sayyid Ahmad Sari",
        credit = "Sayyid Ahmad Sari · dominio público",
        resId = R.raw.adhan_sari,
    ),
)

fun findAdhanSound(id: String): AdhanSound =
    adhanSounds.firstOrNull { it.id == id } ?: adhanSounds.first()

object PrayerSettings {
    private fun prefs(context: Context) =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    fun cityIndex(context: Context): Int {
        val raw = prefs(context).getInt("city", 0)
        return if (raw < 0) -1 else raw.coerceAtMost(allPrayerCities.lastIndex)
    }

    fun city(context: Context): PrayerCity =
        allPrayerCities[cityIndex(context).coerceAtLeast(0)]

    /** Ubicación resuelta: ciudad elegida o posición GPS guardada (índice −1). */
    fun location(context: Context): ResolvedPrayerLocation {
        val p = prefs(context)
        return if (cityIndex(context) < 0) {
            val lat = p.getFloat("gps_lat", 0f).toDouble()
            val lng = p.getFloat("gps_lng", 0f).toDouble()
            val zone = p.getString("gps_zone", null) ?: ZoneId.systemDefault().id
            if (lat == 0.0 && lng == 0.0) {
                val c = allPrayerCities[0]
                ResolvedPrayerLocation(c.latitude, c.longitude, c.timeZone)
            } else {
                ResolvedPrayerLocation(lat, lng, zone)
            }
        } else {
            val c = allPrayerCities[cityIndex(context)]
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

    fun method(context: Context): PrayerMethod {
        val saved = prefs(context).getString("method", null)
        return runCatching { PrayerMethod.valueOf(saved ?: "MWL") }.getOrDefault(PrayerMethod.MWL)
    }

    fun notificationsEnabled(context: Context): Boolean =
        prefs(context).getBoolean("notifications", false)

    fun adhanSoundId(context: Context): String =
        findAdhanSound(prefs(context).getString("adhan_sound", "default") ?: "default").id

    fun saveAdhanSound(context: Context, id: String) {
        prefs(context).edit().putString("adhan_sound", findAdhanSound(id).id).apply()
    }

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

/** Reproductor del adhan (respaldo y uso en el servicio en primer plano). */
object AdhanPlayer {
    private var player: MediaPlayer? = null
    private var onFinished: (() -> Unit)? = null

    @Synchronized
    fun play(
        context: Context,
        soundId: String = PrayerSettings.adhanSoundId(context),
        onCompletion: (() -> Unit)? = null,
    ) {
        stop()
        onFinished = onCompletion
        val appContext = context.applicationContext
        val sound = findAdhanSound(soundId)
        val mp = MediaPlayer()
        try {
            mp.setAudioAttributes(
                AudioAttributes.Builder()
                    .setUsage(AudioAttributes.USAGE_ALARM)
                    .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC)
                    .setLegacyStreamType(AudioManager.STREAM_ALARM)
                    .build(),
            )
            mp.setWakeMode(appContext, PowerManager.PARTIAL_WAKE_LOCK)
            // URI de recurso: funciona aunque el APK comprima el audio.
            mp.setDataSource(
                appContext,
                android.net.Uri.parse("android.resource://${appContext.packageName}/${sound.resId}"),
            )
            mp.setOnCompletionListener { finish() }
            mp.setOnErrorListener { _, _, _ ->
                finish()
                true
            }
            mp.prepare()
            player = mp
            mp.start()
        } catch (_: Exception) {
            runCatching { mp.release() }
            player = null
            onFinished = null
        }
    }

    @Synchronized
    private fun finish() {
        val callback = onFinished
        onFinished = null
        stop()
        callback?.invoke()
    }

    @Synchronized
    fun stop() {
        player?.let { p ->
            runCatching { if (p.isPlaying) p.stop() }
            runCatching { p.release() }
        }
        player = null
    }

    @Synchronized
    fun isPlaying(): Boolean =
        player?.let { runCatching { it.isPlaying }.getOrDefault(false) } ?: false
}

private fun adhanNotificationId(key: String): Int = 7400 + when (key) {
    "fajr" -> 1
    "dhuhr" -> 2
    "asr" -> 3
    "maghrib" -> 4
    else -> 5
}

private fun buildAdhanNotification(context: Context, key: String): Notification {
    val nameRes = prayerNameRes(key)
    val openIntent = Intent(context, MainActivity::class.java)
        .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
    val contentIntent = PendingIntent.getActivity(
        context, 0, openIntent,
        PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
    )
    val sound = findAdhanSound(PrayerSettings.adhanSoundId(context))
    val body = context.getString(R.string.prayer_notif_body, context.getString(nameRes))
    return NotificationCompat.Builder(context, CHANNEL_ID)
        .setSmallIcon(android.R.drawable.ic_lock_idle_alarm)
        .setContentTitle(context.getString(R.string.app_name))
        .setContentText(body)
        .setStyle(
            NotificationCompat.BigTextStyle().bigText(
                body + "\n" + context.getString(R.string.prayer_notif_adhan_sound, sound.nameEs),
            ),
        )
        .setPriority(NotificationCompat.PRIORITY_HIGH)
        .setCategory(NotificationCompat.CATEGORY_ALARM)
        .setContentIntent(contentIntent)
        .setAutoCancel(true)
        .setSound(null)
        .setVibrate(null)
        .build()
}

private fun showAdhanNotification(context: Context, key: String) {
    runCatching {
        NotificationManagerCompat.from(context)
            .notify(adhanNotificationId(key), buildAdhanNotification(context, key))
    }
}

private fun prayerNameRes(key: String): Int = when (key) {
    "fajr" -> R.string.prayer_name_fajr
    "dhuhr" -> R.string.prayer_name_dhuhr
    "asr" -> R.string.prayer_name_asr
    "maghrib" -> R.string.prayer_name_maghrib
    else -> R.string.prayer_name_isha
}

private fun vibrateForAdhan(context: Context) {
    runCatching {
        val pattern = longArrayOf(0, 700, 350, 700, 350, 1000)
        val vibrator = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            context.getSystemService(VibratorManager::class.java)?.defaultVibrator
        } else {
            @Suppress("DEPRECATION")
            context.getSystemService(Vibrator::class.java)
        }
        vibrator?.vibrate(VibrationEffect.createWaveform(pattern, -1))
    }
}

/**
 * Servicio en primer plano que reproduce el adhan completo a la hora exacta,
 * aunque la pantalla esté apagada o la app en segundo plano.
 */
class AdhanService : Service() {
    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val key = intent?.getStringExtra("prayer") ?: "fajr"
        PrayerAlarms.ensureChannel(this)
        val notification = buildAdhanNotification(this, key)
        val id = adhanNotificationId(key)
        val started = runCatching {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                startForeground(id, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK)
            } else {
                startForeground(id, notification)
            }
        }.isSuccess
        if (!started) {
            // Si el sistema bloquea el primer plano, reproducimos igualmente.
            AdhanPlayer.play(this) { stopSelf() }
            return START_NOT_STICKY
        }
        vibrateForAdhan(this)
        AdhanPlayer.play(this) {
            // Dejamos el aviso visible para que el usuario pueda tocarlo o descartarlo.
            runCatching { stopForeground(STOP_FOREGROUND_DETACH) }
            stopSelf()
        }
        return START_NOT_STICKY
    }

    override fun onDestroy() {
        AdhanPlayer.stop()
        super.onDestroy()
    }
}

object PrayerAlarms {
    /** En Android 12+ las alarmas exactas requieren permiso especial del usuario. */
    fun canScheduleExact(context: Context): Boolean {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S) return true
        val am = context.getSystemService(AlarmManager::class.java) ?: return false
        return am.canScheduleExactAlarms()
    }

    fun ensureChannel(context: Context) {
        val nm = context.getSystemService(NotificationManager::class.java) ?: return
        // El canal de notificación es silencioso: el audio completo del adhan lo
        // reproduce AdhanService con uso de ALARMA, para que suene entero y a tiempo.
        val channel = NotificationChannel(
            CHANNEL_ID,
            context.getString(R.string.prayer_notif_channel),
            NotificationManager.IMPORTANCE_HIGH,
        ).apply {
            setSound(null, null)
            enableVibration(false)
            lockscreenVisibility = Notification.VISIBILITY_PUBLIC
        }
        nm.createNotificationChannel(channel)
        runCatching { nm.deleteNotificationChannel(LEGACY_CHANNEL_ID) }
    }

    /** Programa los próximos 7 días con alarmas exactas del sistema. */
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
        val zone = runCatching { ZoneId.of(loc.zoneId) }.getOrDefault(ZoneId.systemDefault())
        val method = PrayerSettings.method(context)
        val nowMillis = System.currentTimeMillis()
        val today = LocalDate.now(zone)
        val exact = canScheduleExact(context)
        for (offset in 0 until DAYS_AHEAD) {
            val date = today.plusDays(offset.toLong())
            val times = PrayerTimesCalculator.compute(date, loc.latitude, loc.longitude, zone, method)
            val keys = listOf("fajr", "dhuhr", "asr", "maghrib", "isha")
            for (idx in 0..4) {
                val trigger = times.at(idx).atDate(date).atZone(zone).toInstant().toEpochMilli()
                if (trigger <= nowMillis + 500) continue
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
                if (exact) {
                    am.setAlarmClock(AlarmManager.AlarmClockInfo(trigger, show), operation)
                } else {
                    // Respaldo aproximado si el usuario aún no permite alarmas exactas.
                    am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, trigger, operation)
                }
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
            val serviceIntent = Intent(context, AdhanService::class.java)
                .putExtra("prayer", key)
            val started = runCatching {
                ContextCompat.startForegroundService(context, serviceIntent)
            }.isSuccess
            if (!started) {
                showAdhanNotification(context, key)
                vibrateForAdhan(context)
                AdhanPlayer.play(context)
            }
        }
        // Mantener la cadena de avisos renovada.
        PrayerAlarms.schedule(context)
    }
}

class PrayerBootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent?) {
        when (intent?.action) {
            Intent.ACTION_BOOT_COMPLETED,
            Intent.ACTION_MY_PACKAGE_REPLACED,
            Intent.ACTION_TIME_CHANGED,
            Intent.ACTION_TIMEZONE_CHANGED,
            -> PrayerAlarms.schedule(context)
        }
    }
}
