package com.islam.paratodos.ui.screens

import android.content.Context
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Check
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
import java.time.LocalTime

private data class DhikrItem(val ar: String, val es: String, val target: Int)

private val morningAdhkar = listOf(
    DhikrItem(
        "بِسْمِ اللهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ فِي الْأَرْضِ وَلَا فِي السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ",
        "Con el nombre de Dios, con cuyo nombre nada en la tierra ni en el cielo daña; Él es el que todo lo oye y todo lo sabe.",
        3,
    ),
    DhikrItem(
        "رَضِيتُ بِاللهِ رَبًّا، وَبِالْإِسْلَامِ دِينًا، وَبِمُحَمَّدٍ ﷺ نَبِيًّا",
        "Acepto a Dios como Señor, al Islam como religión y a Muhammad ﷺ como Profeta.",
        3,
    ),
    DhikrItem(
        "اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ النُّشُورُ",
        "Oh Dios, por Ti amanecimos y anochecimos, por Ti vivimos y morimos, y hacia Ti es el retorno.",
        1,
    ),
    DhikrItem(
        "اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَهَ إِلَّا أَنْتَ، خَلَقْتَنِي وَأَنَا عَبْدُكَ، وَأَنَا عَلَى عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوءُ لَكَ بِذَنْبِي فَاغْفِرْ لِي، فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ",
        "Oh Dios, Tú eres mi Señor, no hay dios sino Tú; me creaste y yo soy tu siervo; estoy en Tu pacto y Tu promesa cuanto puedo; me refugio en Ti del mal que hice; reconozco Tu bendición sobre mí y mi pecado: perdóname, pues nadie perdona los pecados sino Tú.",
        1,
    ),
    DhikrItem(
        "حَسْبِيَ اللهُ لَا إِلَهَ إِلَّا هُوَ، عَلَيْهِ تَوَكَّلْتُ وَهُوَ رَبُّ الْعَرْشِ الْعَظِيمِ",
        "Dios me basta; no hay dios sino Él; en Él confío y Él es el Señor del Trono grandioso.",
        7,
    ),
    DhikrItem("سُبْحَانَ اللهِ وَبِحَمْدِهِ", "Gloria a Dios y alabanza a Él.", 100),
    DhikrItem(
        "لَا إِلَهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ",
        "No hay dios sino Dios, único, sin asociado; Suyo es el dominio y la alabanza, y Él es poderoso sobre todo.",
        100,
    ),
    DhikrItem("أَسْتَغْفِرُ اللهَ", "Pido perdón a Dios.", 100),
    DhikrItem(
        "اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبِيِّنَا مُحَمَّدٍ ﷺ",
        "Oh Dios, bendice y concede la paz a nuestro Profeta Muhammad ﷺ.",
        10,
    ),
)

private val eveningAdhkar = listOf(
    morningAdhkar[0],
    morningAdhkar[1],
    DhikrItem(
        "اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيرُ",
        "Oh Dios, por Ti anochecimos y amanecimos, por Ti vivimos y morimos, y hacia Ti es el destino.",
        1,
    ),
    morningAdhkar[3],
    morningAdhkar[4],
    DhikrItem(
        "أَعُوذُ بِكَلِمَاتِ اللهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ",
        "Me refugio en las palabras perfectas de Dios del mal de lo que Él creó.",
        3,
    ),
    morningAdhkar[5],
    morningAdhkar[6],
    morningAdhkar[8],
)

private val postPrayerAdhkar = listOf(
    DhikrItem("أَسْتَغْفِرُ اللهَ", "Pido perdón a Dios.", 3),
    DhikrItem(
        "اللَّهُمَّ أَنْتَ السَّلَامُ، وَمِنْكَ السَّلَامُ، تَبَارَكْتَ يَا ذَا الْجَلَالِ وَالْإِكْرَامِ",
        "Oh Dios, Tú eres la Paz y de Ti viene la paz; bendito seas, Oh de Majestad y Honor.",
        1,
    ),
    DhikrItem("سُبْحَانَ اللهِ", "Gloria a Dios.", 33),
    DhikrItem("الْحَمْدُ لِلَّهِ", "La alabanza es para Dios.", 33),
    DhikrItem("اللهُ أَكْبَرُ", "Dios es el más grande.", 33),
    DhikrItem(
        "لَا إِلَهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ",
        "No hay dios sino Dios, único, sin asociado; Suyo es el dominio y la alabanza, y Él es poderoso sobre todo.",
        1,
    ),
    DhikrItem(
        "اللَّهُمَّ لَا مَانِعَ لِمَا أَعْطَيْتَ، وَلَا مُعْطِيَ لِمَا مَنَعْتَ، وَلَا يَنْفَعُ ذَا الْجَدِّ مِنْكَ الْجَدُّ",
        "Oh Dios, nada impide lo que Tú das ni nadie da lo que Tú impides, y el esfuerzo del diligente no aprovecha sin Ti.",
        1,
    ),
)

/** Pantalla de recuerdos: mañana, tarde y tras la oración, con conteo por ítem. */
@Composable
fun AdhkarScreen(langAr: Boolean, onBack: () -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val prefs = remember { context.getSharedPreferences("adhkar_v1", Context.MODE_PRIVATE) }
    val categories = listOf(morningAdhkar, eveningAdhkar, postPrayerAdhkar)
    val categoryLabels = listOf(R.string.adhkar_morning, R.string.adhkar_evening, R.string.adhkar_postprayer)
    var category by remember {
        mutableIntStateOf(if (LocalTime.now().hour in 5..15) 0 else 1)
    }
    var counts by remember {
        mutableStateOf(
            categories.map { list ->
                list.indices.map { prefs.getInt("c${categories.indexOf(list)}_$it", 0) }.toMutableList()
            },
        )
    }

    fun save() {
        val editor = prefs.edit()
        counts.forEachIndexed { ci, list ->
            list.forEachIndexed { ii, v -> editor.putInt("c${ci}_$ii", v) }
        }
        editor.apply()
    }

    // Sin scroll propio: esta pantalla vive dentro del Column verticalScroll
    // de PrayerScreen; anidar otro scroll medía con altura infinita y crasheaba.
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .background(scheme.background)
            .padding(horizontal = 18.dp),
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
                text = stringResource(R.string.adhkar_title),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.onBackground,
            )
        }

        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            categoryLabels.forEachIndexed { idx, res ->
                val selected = idx == category
                Box(
                    modifier = Modifier
                        .weight(1f)
                        .clip(RoundedCornerShape(percent = 50))
                        .background(if (selected) scheme.primary else scheme.surfaceVariant)
                        .clickable { category = idx }
                        .padding(vertical = 9.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = stringResource(res),
                        fontSize = 13.5.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = if (selected) scheme.onPrimary else scheme.onSurface,
                    )
                }
            }
        }

        Spacer(modifier = Modifier.size(12.dp))
        Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            categories[category].forEachIndexed { idx, item ->
                val done = counts[category][idx] >= item.target
                Column(
                    verticalArrangement = Arrangement.spacedBy(4.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(16.dp))
                        .background(if (done) scheme.primaryContainer else scheme.surface)
                        .border(1.dp, scheme.outlineVariant, RoundedCornerShape(16.dp))
                        .clickable {
                            if (!done) {
                                val next = counts.map { it.toMutableList() }
                                next[category][idx] = (next[category][idx] + 1).coerceAtMost(item.target)
                                counts = next
                                save()
                            }
                        }
                        .padding(14.dp),
                ) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(
                            text = if (langAr) item.ar else item.es,
                            fontSize = 16.sp,
                            lineHeight = 26.sp,
                            color = scheme.onSurface,
                            modifier = Modifier.weight(1f),
                        )
                        if (done) {
                            Icon(
                                imageVector = Icons.Rounded.Check,
                                contentDescription = null,
                                tint = scheme.primary,
                                modifier = Modifier.size(22.dp),
                            )
                        }
                    }
                    Text(
                        text = if (langAr) item.es else item.ar,
                        fontSize = 12.5.sp,
                        color = scheme.onSurfaceVariant,
                    )
                    Text(
                        text = "${counts[category][idx]} / ${item.target}",
                        fontSize = 13.sp,
                        fontWeight = FontWeight.Bold,
                        color = if (done) scheme.primary else scheme.onSurfaceVariant,
                    )
                }
            }
        }

        TextButton(
            onClick = {
                counts = counts.mapIndexed { ci, list ->
                    if (ci == category) MutableList(list.size) { 0 } else list
                }
                save()
            },
        ) {
            Text(stringResource(R.string.adhkar_reset))
        }
        Spacer(modifier = Modifier.size(18.dp))
    }
}
