package com.islam.paratodos.prayer

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import com.islam.paratodos.MainActivity
import com.islam.paratodos.R
import java.time.LocalDateTime
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.util.Locale

/** Widget de pantalla de inicio: próxima oración, su hora y la ciudad elegida. */
class PrayerWidgetProvider : AppWidgetProvider() {
    override fun onUpdate(context: Context, manager: AppWidgetManager, ids: IntArray) {
        ids.forEach { updateWidget(context, manager, it) }
    }

    companion object {
        fun updateAll(context: Context) {
            runCatching {
                val manager = AppWidgetManager.getInstance(context)
                val ids = manager.getAppWidgetIds(
                    ComponentName(context, PrayerWidgetProvider::class.java),
                )
                ids.forEach { updateWidget(context, manager, it) }
            }
        }

        private fun updateWidget(context: Context, manager: AppWidgetManager, widgetId: Int) {
            val loc = PrayerSettings.location(context)
            val zone = runCatching { ZoneId.of(loc.zoneId) }.getOrDefault(ZoneId.systemDefault())
            val now = LocalDateTime.now(zone)
            val today = PrayerTimesCalculator.compute(
                now.toLocalDate(), loc.latitude, loc.longitude, zone, PrayerSettings.method(context),
            )
            val nextIdx = (0..4).firstOrNull { today.at(it).isAfter(now.toLocalTime()) }
            val nameRes = listOf(
                R.string.prayer_name_fajr, R.string.prayer_name_dhuhr, R.string.prayer_name_asr,
                R.string.prayer_name_maghrib, R.string.prayer_name_isha,
            )
            val (idx, time) = if (nextIdx != null) {
                nextIdx to today.at(nextIdx)
            } else {
                val tomorrow = now.toLocalDate().plusDays(1)
                val t = PrayerTimesCalculator.compute(
                    tomorrow, loc.latitude, loc.longitude, zone, PrayerSettings.method(context),
                )
                0 to t.fajr
            }
            val locale = runCatching {
                context.resources.configuration.locales.get(0) ?: Locale.getDefault()
            }.getOrDefault(Locale.getDefault())
            val isAr = locale.language.startsWith("ar")
            val cityText = if (PrayerSettings.cityIndex(context) < 0) {
                context.getString(R.string.prayer_location_current)
            } else {
                val c = allPrayerCities[PrayerSettings.cityIndex(context).coerceAtLeast(0)]
                val flag = prayerCountryOf(c)?.flag.orEmpty()
                if (isAr) "$flag ${c.nameAr} · ${c.countryAr}" else "$flag ${c.nameEs} · ${c.countryEs}"
            }
            val views = RemoteViews(context.packageName, R.layout.widget_prayer)
            views.setTextViewText(R.id.widget_next_label, context.getString(R.string.prayer_times_next))
            views.setTextViewText(R.id.widget_next_name, context.getString(nameRes[idx]))
            views.setTextViewText(
                R.id.widget_next_time,
                time.format(DateTimeFormatter.ofPattern("h:mm a", locale)),
            )
            views.setTextViewText(R.id.widget_city, cityText)
            val openIntent = Intent(context, MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            val pending = PendingIntent.getActivity(
                context, widgetId, openIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
            )
            views.setOnClickPendingIntent(R.id.widget_next_name, pending)
            manager.updateAppWidget(widgetId, views)
        }
    }
}
