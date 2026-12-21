package com.islam.paratodos.ui.screens

import android.content.Context
import android.os.VibrationEffect
import android.os.Vibrator
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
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
import com.islam.paratodos.R

private data class Dhikr(val ar: String, val es: String)

private val dhikrs = listOf(
    Dhikr("سُبْحَانَ الله", "Subhan Allah"),
    Dhikr("الْحَمْدُ لِلَّه", "Alhamdulillah"),
    Dhikr("اللهُ أَكْبَر", "Allahu Akbar"),
    Dhikr("لَا إِلَهَ إِلَّا الله", "La ilaha illa Allah"),
    Dhikr("أَسْتَغْفِرُ الله", "Astaghfirullah"),
    Dhikr("اللَّهُمَّ صَلِّ عَلَى مُحَمَّد", "Allahumma salli ala Muhammad"),
    Dhikr("لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِالله", "La hawla wa la quwwata illa Billah"),
    Dhikr("سُبْحَانَ الله وَبِحَمْدِهِ", "Subhan Allah wa bihamdihi"),
)

private const val TASBIH_PREFS = "tasbih_v1"

/** Pantalla del rosario (contador de dhikr) con vibración al completar la meta. */
@Composable
fun TasbihScreen(langAr: Boolean, onBack: () -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val prefs = remember { context.getSharedPreferences(TASBIH_PREFS, Context.MODE_PRIVATE) }
    var dhikrIndex by remember { mutableIntStateOf(prefs.getInt("dhikr", 0).coerceIn(0, dhikrs.lastIndex)) }
    var target by remember { mutableIntStateOf(prefs.getInt("target", 33)) }
    var count by remember { mutableIntStateOf(prefs.getInt("count", 0)) }
    var cycles by remember { mutableIntStateOf(prefs.getInt("cycles", 0)) }

    fun save() {
        prefs.edit()
            .putInt("dhikr", dhikrIndex)
            .putInt("target", target)
            .putInt("count", count)
            .putInt("cycles", cycles)
            .apply()
    }

    fun tap() {
        count++
        if (count >= target) {
            cycles++
            count = 0
            runCatching {
                val vibrator = context.getSystemService(Vibrator::class.java)
                vibrator?.vibrate(VibrationEffect.createOneShot(200, VibrationEffect.DEFAULT_AMPLITUDE))
            }
        }
        save()
    }

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .background(scheme.background)
            .padding(horizontal = 18.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .statusBarsPadding()
                .padding(vertical = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            IconButton(onClick = onBack) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back),
                    tint = scheme.onBackground,
                    modifier = Modifier.size(26.dp),
                )
            }
            Text(
                text = stringResource(R.string.tasbih_title),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.onBackground,
            )
        }

        Spacer(modifier = Modifier.size(8.dp))
        Text(
            text = if (langAr) dhikrs[dhikrIndex].ar else dhikrs[dhikrIndex].es,
            fontSize = 26.sp,
            fontWeight = FontWeight.Bold,
            color = scheme.onBackground,
        )
        Text(
            text = if (langAr) dhikrs[dhikrIndex].es else dhikrs[dhikrIndex].ar,
            fontSize = 14.sp,
            color = scheme.onSurfaceVariant,
        )

        Spacer(modifier = Modifier.size(18.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            listOf(33, 99, 100).forEach { option ->
                val selected = option == target
                Box(
                    modifier = Modifier
                        .clip(RoundedCornerShape(percent = 50))
                        .background(if (selected) scheme.primary else scheme.surfaceVariant)
                        .clickable {
                            target = option
                            count = 0
                            save()
                        }
                        .padding(horizontal = 18.dp, vertical = 8.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = option.toString(),
                        fontSize = 14.sp,
                        fontWeight = FontWeight.Bold,
                        color = if (selected) scheme.onPrimary else scheme.onSurface,
                    )
                }
            }
        }

        Spacer(modifier = Modifier.size(24.dp))
        Box(contentAlignment = Alignment.Center) {
            CircularProgressIndicator(
                progress = { if (target == 0) 0f else count.toFloat() / target },
                modifier = Modifier.size(230.dp),
                strokeWidth = 10.dp,
            )
            Box(
                modifier = Modifier
                    .size(190.dp)
                    .clip(CircleShape)
                    .background(scheme.surfaceVariant)
                    .clickable { tap() },
                contentAlignment = Alignment.Center,
            ) {
                Column(horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(
                        text = count.toString(),
                        fontSize = 52.sp,
                        fontWeight = FontWeight.Bold,
                        color = scheme.onSurface,
                    )
                    Text(
                        text = "/ $target",
                        fontSize = 16.sp,
                        color = scheme.onSurfaceVariant,
                    )
                }
            }
        }

        Spacer(modifier = Modifier.size(16.dp))
        Text(
            text = stringResource(R.string.tasbih_cycles) + ": $cycles",
            fontSize = 15.sp,
            color = scheme.onSurfaceVariant,
        )

        Spacer(modifier = Modifier.size(10.dp))
        Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
            dhikrs.forEachIndexed { idx, dhikr ->
                val selected = idx == dhikrIndex
                Text(
                    text = if (langAr) dhikr.ar else dhikr.es,
                    fontSize = 15.sp,
                    fontWeight = if (selected) FontWeight.Bold else FontWeight.Normal,
                    color = if (selected) scheme.primary else scheme.onSurface,
                    modifier = Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(10.dp))
                        .background(if (selected) scheme.primaryContainer else scheme.surface)
                        .clickable {
                            dhikrIndex = idx
                            count = 0
                            save()
                        }
                        .padding(horizontal = 14.dp, vertical = 9.dp),
                )
            }
        }

        Spacer(modifier = Modifier.size(8.dp))
        TextButton(
            onClick = {
                count = 0
                cycles = 0
                save()
            },
        ) {
            Text(stringResource(R.string.tasbih_reset))
        }
    }
}
