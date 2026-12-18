package com.islam.paratodos.ui.screens

import android.content.ContentValues
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.media.MediaPlayer
import android.os.Build
import android.os.Environment
import android.provider.MediaStore
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import android.widget.Toast
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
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
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowLeft
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowRight
import androidx.compose.material.icons.rounded.Bedtime
import androidx.compose.material.icons.rounded.ContentCopy
import androidx.compose.material.icons.rounded.Download
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.NightsStay
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Stop
import androidx.compose.material.icons.rounded.WbSunny
import androidx.compose.material.icons.rounded.WbTwilight
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalClipboardManager
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.lessons.LessonLang
import java.io.File
import java.util.Locale

/** Azul noche y dorado: paleta propia de la ventana de la oración. */
private val PrayerBg = Color(0xFF0A0F1E)
private val PrayerCard = Color(0xFF141C30)
private val PrayerGold = Color(0xFFD4AF37)
private val PrayerGoldSoft = Color(0xFFC9A227)
private val PrayerCream = Color(0xFFF3EEDD)

/** Degradado y icono de cada una de las cinco oraciones, según su hora. */
private fun prayerGradient(slug: String): List<Color> = when (slug) {
    "fajr" -> listOf(Color(0xFF22314F), Color(0xFF8A6D2B))
    "dhuhr" -> listOf(Color(0xFF1D3557), Color(0xFF2F6B8A))
    "asr" -> listOf(Color(0xFF3A2B1E), Color(0xFF8A5A2B))
    "maghrib" -> listOf(Color(0xFF35203F), Color(0xFF8A4B2B))
    else -> listOf(Color(0xFF0E1630), Color(0xFF26365E))
}

private fun prayerIcon(slug: String): ImageVector = when (slug) {
    "fajr" -> Icons.Rounded.WbTwilight
    "dhuhr" -> Icons.Rounded.WbSunny
    "asr" -> Icons.Rounded.LightMode
    "maghrib" -> Icons.Rounded.NightsStay
    else -> Icons.Rounded.Bedtime
}

/** Instrucción propia de cada tipo de paso, en ambos idiomas. */
private fun stepInstruction(kind: String, rakah: Int, langAr: Boolean): String = when (kind) {
    "niyyah" -> if (langAr) {
        "استقبل القبلة، واستحضر في قلبك أنك تصلي هذه الركعات لله وحده، ولا يلزم نطق النية باللسان."
    } else {
        "Ponte frente a la qibla y recuerda en tu corazón que rezas estas rak'as para Dios solo; no hace falta decir la intención con la lengua."
    }

    "takbir" -> if (langAr) {
        "ارفع يديك حتى تحاذي أذنيك أو كتفيك، وقل: الله أكبر، ثم ضع يدك اليمنى على اليسرى على صدرك أو أسفل منه، وانظر إلى موضع سجودك."
    } else {
        "Levanta las manos hasta las orejas o los hombros y di: Dios es el más grande. Después coloca la mano derecha sobre la izquierda en el pecho o bajo él, y mira el lugar de tu postración."
    }

    "qiyam" -> if (langAr) {
        if (rakah <= 1) {
            "اقرأ دعاء الاستفتاح ثم سورة الفاتحة، وزد عليها سورة قصيرة أو آيات في هذه الركعة الأولى."
        } else {
            "اقرأ سورة الفاتحة في هذه الركعة، ويكفي عند الجمهور قراءتها وحدها في الركعات التي بعد الأولى."
        }
    } else {
        if (rakah <= 1) {
            "Recita la súplica de apertura y después la sura Al-Fatiha, y añade una sura corta o algunos versículos en esta primera rak'a."
        } else {
            "Recita la sura Al-Fatiha en esta rak'a; para la mayoría de los sabios basta ella sola en las rak'as posteriores a la primera."
        }
    }

    "ruku" -> if (langAr) {
        "قل الله أكبر مائلًا إلى الركوع، وانحنِ حتى تطمئن يداك على ركبتيك ويستوي ظهرك، وقل ثلاثًا: سبحان ربي العظيم."
    } else {
        "Di Dios es el más grande al inclinarse, y pliega el cuerpo hasta apoyar las manos en las rodillas con la espalda recta, diciendo tres veces: Gloria a mi Señor, el Inmenso."
    }

    "qawmah" -> if (langAr) {
        "ارفع رأسك قائلًا: سمع الله لمن حمده، فإذا استويت قائمًا قلت: ربنا ولك الحمد. ولا تنتقل إلى السجود حتى تطمئن واقفًا."
    } else {
        "Levanta la cabeza diciendo: Dios escucha a quien le alaba; y ya erguido, di: Señor nuestro, tuya es la alabanza. No pases a la postración hasta estar en calma de pie."
    }

    "sujood", "sujood2" -> if (langAr) {
        "اسجد على جبهتك وأنفك وكفيك وركبتيك وأطراف قدميك، وقل ثلاثًا: سبحان ربي الأعلى. ولا ترفع رأسك حتى تطمئن ساجدًا."
    } else {
        "Postra la frente y la nariz, las palmas, las rodillas y las puntas de los pies, diciendo tres veces: Gloria a mi Señor, el Altísimo. No levantes la cabeza hasta estar en calma postrado."
    }

    "jalsa" -> if (langAr) {
        "اجلس مطمئنًا بين السجدتين وقل: رب اغفر لي. وعند كثير من العلماء تفرش قدمك اليسرى وتجلس عليها في هذا الجلوس."
    } else {
        "Siéntate en calma entre las dos postraciones diciendo: Señor, perdóname. Según muchos sabios, siéntate sobre el pie izquierdo en esta sesión."
    }

    "tashahhud1" -> if (langAr) {
        "اجلس للتشهد الأول واقرأ التحيات فقط، ثم قم إلى الركعة التالية قائلًا: الله أكبر، دون صلاة على النبي ﷺ في هذا الجلوس عند الجمهور."
    } else {
        "Siéntate para el primer tashahhud y recita solo at-Tahiyyat; luego levántate para la siguiente rak'a diciendo Dios es el más grande, sin la oración sobre el Profeta ﷺ en esta sesión según la mayoría."
    }

    "tashahhud2" -> if (langAr) {
        "اجلس للتشهد الأخير، اقرأ التحيات ثم الصلاة على النبي ﷺ، وادعُ الله بما شئت من خيري الدنيا والآخرة قبل التسليم."
    } else {
        "Siéntate para el tashahhud final, recita at-Tahiyyat y después la oración sobre el Profeta ﷺ, y suplica a Dios lo que quieras del bien de este mundo y del otro antes del saludo."
    }

    "salam-right" -> if (langAr) {
        "التفت بوجهك إلى يمينك وقل: السلام عليكم ورحمة الله. وبهذا التسليم تتم الصلاة عند كثير من العلماء."
    } else {
        "Gira el rostro a la derecha y di: La paz y la misericordia de Dios sobre vosotros. Con este saludo la oración queda completa según muchos sabios."
    }

    "salam-left" -> if (langAr) {
        "ثم التفت بوجهك إلى يسارك وقل: السلام عليكم ورحمة الله، وبهذا تتم الصلاة كاملة."
    } else {
        "Después gira el rostro a la izquierda y di lo mismo: La paz y la misericordia de Dios sobre vosotros. Así la oración queda completa."
    }

    else -> ""
}

/** Texto breve tradicional que se recita en cada paso (en árabe). */
private fun stepRecitation(kind: String, rakah: Int): String = when (kind) {
    "takbir" -> "اللّهُ أَكْبَرُ"
    "qiyam" -> if (rakah <= 1) "الفاتحة + سورة قصيرة" else "الفاتحة"
    "ruku" -> "سُبْحَانَ رَبِّيَ الْعَظِيمِ ×3"
    "qawmah" -> "سَمِعَ اللهُ لِمَنْ حَمِدَهُ — رَبَّنَا وَلَكَ الْحَمْدُ"
    "sujood", "sujood2" -> "سُبْحَانَ رَبِّيَ الْأَعْلَى ×3"
    "jalsa" -> "رَبِّ اغْفِرْ لِي"
    "tashahhud1" -> "التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ وَالطَّيِّبَاتُ، السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللهِ وَبَرَكَاتُهُ، السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللهِ الصَّالِحِينَ، أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ"
    "tashahhud2" -> "التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ وَالطَّيِّبَاتُ، السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللهِ وَبَرَكَاتُهُ، السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللهِ الصَّالِحِينَ، أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ، اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّدٍ كَمَا صَلَّيْتَ عَلَى إِبْرَاهِيمَ وَعَلَى آلِ إِبْرَاهِيمَ إِنَّكَ حَمِيدٌ مَجِيدٌ، اللَّهُمَّ بَارِكْ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّدٍ كَمَا بَارَكْتَ عَلَى إِبْرَاهِيمَ وَعَلَى آلِ إِبْرَاهِيمَ إِنَّكَ حَمِيدٌ مَجِيدٌ"
    "salam-right", "salam-left" -> "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللهِ"
    else -> ""
}

/**
 * Ventana «Aprende la oración»: cinco casillas para las cinco oraciones
 * diarias. Cada una abre el detalle completo de sus unidades (sunnah
 * previa, fard, sunnah posterior, nafl y witr) paso a paso por rak'a,
 * con botón de escucha. Todo el contenido vive en los assets locales.
 */
@Composable
fun PrayerScreen(
    initialLang: LessonLang,
    onBack: () -> Unit,
) {
    val context = LocalContext.current
    var lang by remember { mutableStateOf(initialLang) }
    val langAr = lang == LessonLang.AR
    var prayerIndex by remember { mutableStateOf(-1) }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(PrayerBg)
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 18.dp),
    ) {
        Spacer(modifier = Modifier.height(4.dp))

        // Barra superior común.
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .statusBarsPadding()
                .padding(vertical = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            IconButton(
                onClick = {
                    if (prayerIndex >= 0) prayerIndex = -1 else onBack()
                },
            ) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back),
                    tint = PrayerCream,
                    modifier = Modifier.size(26.dp),
                )
            }
            Text(
                text = stringResource(R.string.section_prayer),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = PrayerCream,
                modifier = Modifier.weight(1f),
                maxLines = 1,
            )
            Row(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .border(1.dp, PrayerGold.copy(alpha = 0.7f), RoundedCornerShape(percent = 50))
                    .padding(3.dp),
                horizontalArrangement = Arrangement.spacedBy(2.dp),
            ) {
                listOf(LessonLang.ES, LessonLang.AR).forEach { option ->
                    val selected = lang == option
                    Box(
                        modifier = Modifier
                            .clip(RoundedCornerShape(percent = 50))
                            .background(if (selected) PrayerGold else Color.Transparent)
                            .clickable { lang = option }
                            .padding(horizontal = 12.dp, vertical = 6.dp),
                        contentAlignment = Alignment.Center,
                    ) {
                        Text(
                            text = if (option == LessonLang.AR) "عربي" else "ES",
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Bold,
                            color = if (selected) Color(0xFF1A1405) else PrayerGold,
                        )
                    }
                }
            }
        }

        if (prayerIndex < 0) {
            PrayerHub(
                langAr = langAr,
                onOpen = { prayerIndex = it },
            )
        } else {
            PrayerDetail(
                prayer = prayersInfo[prayerIndex],
                langAr = langAr,
                lang = lang,
                context = context,
                onPrev = {
                    prayerIndex = (prayerIndex - 1 + prayersInfo.size) % prayersInfo.size
                },
                onNext = {
                    prayerIndex = (prayerIndex + 1) % prayersInfo.size
                },
            )
        }

        Spacer(modifier = Modifier.height(6.dp))
        Text(
            text = stringResource(R.string.prayer_source_note),
            fontSize = 11.5.sp,
            lineHeight = 17.sp,
            color = PrayerGold.copy(alpha = 0.75f),
            textAlign = TextAlign.Center,
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 12.dp),
        )
        Spacer(modifier = Modifier.height(18.dp))
    }
}

@Composable
private fun PrayerHub(
    langAr: Boolean,
    onOpen: (Int) -> Unit,
) {
    // Cabecera.
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(24.dp))
            .background(
                Brush.verticalGradient(listOf(Color(0xFF1A2440), Color(0xFF10182E))),
            )
            .border(1.dp, PrayerGold.copy(alpha = 0.65f), RoundedCornerShape(24.dp))
            .padding(horizontal = 18.dp, vertical = 18.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(
            text = if (langAr) "الصلوات الخمس" else "Las cinco oraciones",
            fontSize = 25.sp,
            fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Serif,
            color = PrayerGold,
            textAlign = TextAlign.Center,
        )
        Spacer(modifier = Modifier.height(6.dp))
        Text(
            text = stringResource(R.string.prayer_hub_subtitle),
            fontSize = 15.sp,
            lineHeight = 23.sp,
            color = PrayerCream.copy(alpha = 0.9f),
            textAlign = TextAlign.Center,
        )
        Spacer(modifier = Modifier.height(10.dp))
        Text(
            text = if (langAr) {
                "قال ﷺ: خمس صلوات كتبهن الله على العباد (رواه أبو داود والنسائي)"
            } else {
                "Dijo el Profeta ﷺ: Cinco oraciones escribió Dios para los siervos (Abu Dawud y Nasai)"
            },
            fontSize = 13.sp,
            lineHeight = 20.sp,
            fontStyle = androidx.compose.ui.text.font.FontStyle.Italic,
            color = PrayerGold.copy(alpha = 0.95f),
            textAlign = TextAlign.Center,
        )
    }

    Spacer(modifier = Modifier.height(16.dp))

    // Las cinco casillas de las oraciones.
    prayersInfo.forEachIndexed { index, prayer ->
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(24.dp))
                .background(
                    Brush.horizontalGradient(prayerGradient(prayer.slug)),
                )
                .border(1.dp, PrayerGold.copy(alpha = 0.6f), RoundedCornerShape(24.dp))
                .clickable { onOpen(index) }
                .padding(horizontal = 16.dp, vertical = 16.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(
                modifier = Modifier
                    .size(56.dp)
                    .clip(CircleShape)
                    .background(Color.Black.copy(alpha = 0.28f))
                    .border(1.dp, PrayerGold, CircleShape),
                contentAlignment = Alignment.Center,
            ) {
                Icon(
                    imageVector = prayerIcon(prayer.slug),
                    contentDescription = null,
                    tint = PrayerGold,
                    modifier = Modifier.size(30.dp),
                )
            }
            Spacer(modifier = Modifier.width(14.dp))
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = prayer.name(langAr),
                    fontSize = 22.sp,
                    fontWeight = FontWeight.Bold,
                    fontFamily = FontFamily.Serif,
                    color = PrayerCream,
                )
                Text(
                    text = if (langAr) prayer.nameEs else prayer.nameAr,
                    fontSize = 13.sp,
                    color = PrayerGold,
                )
                Spacer(modifier = Modifier.height(6.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Box(
                        modifier = Modifier
                            .clip(RoundedCornerShape(percent = 50))
                            .background(PrayerGold)
                            .padding(horizontal = 10.dp, vertical = 4.dp),
                    ) {
                        Text(
                            text = stringResource(R.string.prayer_fard_count, prayer.fardRakahs),
                            fontSize = 12.sp,
                            fontWeight = FontWeight.Bold,
                            color = Color(0xFF1A1405),
                        )
                    }
                    Box(
                        modifier = Modifier
                            .clip(RoundedCornerShape(percent = 50))
                            .background(Color.Black.copy(alpha = 0.3f))
                            .padding(horizontal = 10.dp, vertical = 4.dp),
                    ) {
                        Text(
                            text = prayer.time(langAr),
                            fontSize = 12.sp,
                            color = PrayerCream.copy(alpha = 0.92f),
                            maxLines = 1,
                        )
                    }
                }
            }
            Icon(
                imageVector = if (langAr) {
                    Icons.AutoMirrored.Rounded.KeyboardArrowLeft
                } else {
                    Icons.AutoMirrored.Rounded.KeyboardArrowRight
                },
                contentDescription = null,
                tint = PrayerGold,
                modifier = Modifier.size(28.dp),
            )
        }
        Spacer(modifier = Modifier.height(12.dp))
    }

    // Cómo se reza una rak'a (resumen común a las cinco).
    Spacer(modifier = Modifier.height(6.dp))
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(22.dp))
            .background(PrayerCard)
            .border(1.dp, PrayerGold.copy(alpha = 0.5f), RoundedCornerShape(22.dp))
            .padding(18.dp),
    ) {
        Text(
            text = stringResource(R.string.prayer_how_title),
            fontSize = 19.sp,
            fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Serif,
            color = PrayerGold,
            modifier = Modifier.fillMaxWidth(),
            textAlign = TextAlign.Center,
        )
        Spacer(modifier = Modifier.height(12.dp))
        val commonSteps = if (langAr) {
            listOf(
                "النية في القلب ثم تكبيرة الإحرام",
                "قراءة الفاتحة، وسورة بعدها في أول ركعتين",
                "الركوع ثم القومة منه مع الطمأنينة",
                "السجود مرتين والجلوس بينهما مطمئنًا",
                "التشهد الأول بعد ركعتين إن زادت الركعات عن ثنتين",
                "التشهد الأخير ثم التسليم يمينًا ويسارًا",
            )
        } else {
            listOf(
                "La intención en el corazón y el takbir inicial",
                "Al-Fatiha y una sura después en las dos primeras rak'as",
                "La inclinación y levantarse de ella con calma",
                "Dos postraciones y sentarse entre ellas con calma",
                "El primer tashahhud tras dos rak'as si hay más rak'as",
                "El tashahhud final y el saludo a derecha e izquierda",
            )
        }
        commonSteps.forEachIndexed { stepIndex, label ->
            Row(verticalAlignment = Alignment.Top) {
                Box(
                    modifier = Modifier
                        .size(26.dp)
                        .clip(CircleShape)
                        .background(PrayerGold),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = (stepIndex + 1).toString(),
                        fontSize = 13.sp,
                        fontWeight = FontWeight.Bold,
                        color = Color(0xFF1A1405),
                    )
                }
                Spacer(modifier = Modifier.width(10.dp))
                Text(
                    text = label,
                    fontSize = 15.sp,
                    lineHeight = 23.sp,
                    color = PrayerCream.copy(alpha = 0.92f),
                    modifier = Modifier.weight(1f),
                )
            }
            Spacer(modifier = Modifier.height(9.dp))
        }
    }
}

@Composable
private fun PrayerDetail(
    prayer: PrayerInfo,
    langAr: Boolean,
    lang: LessonLang,
    context: Context,
    onPrev: () -> Unit,
    onNext: () -> Unit,
) {
    var unitId by remember(prayer.slug) {
        mutableStateOf(
            prayer.units.firstOrNull { it.labelEs.contains("obligatorias") }?.id
                ?: prayer.units.first().id,
        )
    }
    val unit = prayer.units.firstOrNull { it.id == unitId } ?: prayer.units.first()
    var mediaPlayer by remember { mutableStateOf<MediaPlayer?>(null) }
    var playingKey by remember { mutableStateOf<String?>(null) }
    var playingAyah by remember { mutableStateOf(-1) }

    // Voz para escuchar el detalle de la oración seleccionada.
    var speaking by remember { mutableStateOf(false) }
    val ttsState = remember { mutableStateOf<TextToSpeech?>(null) }
    DisposableEffect(context) {
        var created: TextToSpeech? = null
        created = TextToSpeech(context.applicationContext) { status ->
            if (status == TextToSpeech.SUCCESS) ttsState.value = created
        }
        created?.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
            override fun onStart(utteranceId: String?) { speaking = true }
            override fun onDone(utteranceId: String?) { speaking = false; playingKey = null }
            @Deprecated("Compatibilidad antigua")
            override fun onError(utteranceId: String?) { speaking = false; playingKey = null }
        })
        onDispose {
            created?.stop()
            created?.shutdown()
            ttsState.value = null
            speaking = false
            mediaPlayer?.release()
            mediaPlayer = null
        }
    }

    fun speak() {
        val engine = ttsState.value
        if (speaking) {
            engine?.stop()
            speaking = false
            return
        }
        if (engine == null) {
            Toast.makeText(context, context.getString(R.string.prayer_voice_preparing), Toast.LENGTH_SHORT).show()
            return
        }
        val locale = if (langAr) Locale("ar") else Locale("es", "ES")
        val result = engine.setLanguage(locale)
        if (result == TextToSpeech.LANG_MISSING_DATA || result == TextToSpeech.LANG_NOT_SUPPORTED) {
            Toast.makeText(context, context.getString(R.string.prayer_voice_unavailable), Toast.LENGTH_LONG).show()
            return
        }
        val text = buildString {
            append(prayer.name(langAr))
            append(". ")
            append(prayer.time(langAr))
            append(". ")
            append(prayer.description(langAr))
            append(". ")
            append(if (langAr) unit.labelAr else unit.labelEs)
            append(". ")
            unit.steps.forEach { step ->
                append(stepInstruction(step.kind, step.rakah, langAr))
                append(" ")
            }
            if (prayer.note(langAr).isNotBlank()) append(prayer.note(langAr))
        }
        engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, "prayer-${prayer.slug}-$unitId")
    }


    fun assetCacheFile(asset: String): File {
        val file = File(context.cacheDir, asset.substringAfterLast('/'))
        if (!file.exists()) {
            context.assets.open(asset).use { input ->
                file.outputStream().use { out -> input.copyTo(out) }
            }
        }
        return file
    }

    fun stopAudio() {
        try { mediaPlayer?.stop() } catch (_: Exception) {}
        mediaPlayer?.release()
        mediaPlayer = null
        playingKey = null
        playingAyah = -1
        ttsState.value?.stop()
        speaking = false
    }

    fun playQueue(assets: List<String>, key: String, ayahStart: Int = -1) {
        if (playingKey == key) {
            stopAudio()
            return
        }
        stopAudio()
        if (assets.isEmpty()) return
        playingKey = key
        fun playAt(position: Int) {
            if (position >= assets.size) {
                stopAudio()
                return
            }
            try {
                val player = MediaPlayer()
                player.setDataSource(assetCacheFile(assets[position]).absolutePath)
                player.setOnCompletionListener {
                    player.release()
                    if (mediaPlayer == player) mediaPlayer = null
                    playAt(position + 1)
                }
                player.setOnErrorListener { _, _, _ -> stopAudio(); true }
                player.prepare()
                player.start()
                mediaPlayer = player
                playingKey = key
                if (ayahStart >= 0) playingAyah = ayahStart + position
            } catch (_: Exception) {
                stopAudio()
            }
        }
        playAt(0)
    }

    fun stepAudioAssets(step: PrayerStep): List<String> = when (step.kind) {
        "qiyam" -> if (step.rakah <= 1) {
            listOf("prayer/audio/fatiha_full.mp3", "prayer/audio/ikhlas.mp3")
        } else {
            listOf("prayer/audio/fatiha_full.mp3")
        }
        "tashahhud2" -> listOf("prayer/audio/closing.mp3")
        else -> emptyList()
    }

    fun onPlayStep(step: PrayerStep, stepNumber: Int) {
        val key = "step-$stepNumber"
        if (playingKey == key) {
            stopAudio()
            return
        }
        val assets = stepAudioAssets(step)
        if (assets.isNotEmpty()) {
            playQueue(assets, key)
            return
        }
        stopAudio()
        val engine = ttsState.value
        if (engine == null) {
            Toast.makeText(context, context.getString(R.string.prayer_voice_preparing), Toast.LENGTH_SHORT).show()
            return
        }
        if (engine.setLanguage(Locale("ar")) == TextToSpeech.LANG_NOT_SUPPORTED) {
            Toast.makeText(context, context.getString(R.string.prayer_voice_unavailable), Toast.LENGTH_LONG).show()
            return
        }
        playingKey = key
        engine.speak(
            stepRecitation(step.kind, step.rakah),
            TextToSpeech.QUEUE_FLUSH,
            null,
            "prayer-step-$stepNumber",
        )
    }

    androidx.compose.runtime.LaunchedEffect(unit.id, prayer.slug) {
        stopAudio()
    }

    // Ficha principal de la oración.
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(26.dp))
            .background(Brush.horizontalGradient(prayerGradient(prayer.slug)))
            .border(1.dp, PrayerGold, RoundedCornerShape(26.dp))
            .padding(horizontal = 20.dp, vertical = 22.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Icon(
            imageVector = prayerIcon(prayer.slug),
            contentDescription = null,
            tint = PrayerGold,
            modifier = Modifier.size(44.dp),
        )
        Spacer(modifier = Modifier.height(8.dp))
        Text(
            text = prayer.name(langAr),
            fontSize = 34.sp,
            fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Serif,
            color = PrayerCream,
            textAlign = TextAlign.Center,
        )
        Text(
            text = if (langAr) prayer.nameEs else prayer.nameAr,
            fontSize = 16.sp,
            fontFamily = FontFamily.Serif,
            color = PrayerGold,
            textAlign = TextAlign.Center,
        )
        Spacer(modifier = Modifier.height(12.dp))
        Row(
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .background(PrayerGold)
                    .padding(horizontal = 12.dp, vertical = 6.dp),
            ) {
                Text(
                    text = stringResource(R.string.prayer_fard_count, prayer.fardRakahs),
                    fontSize = 13.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color(0xFF1A1405),
                )
            }
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .background(Color.Black.copy(alpha = 0.32f))
                    .padding(horizontal = 12.dp, vertical = 6.dp),
            ) {
                Text(
                    text = loudLabel(prayer.slug, langAr),
                    fontSize = 13.sp,
                    fontWeight = FontWeight.Bold,
                    color = PrayerCream,
                )
            }
        }
        Spacer(modifier = Modifier.height(10.dp))
        Text(
            text = prayer.time(langAr),
            fontSize = 14.5.sp,
            lineHeight = 22.sp,
            color = PrayerCream.copy(alpha = 0.95f),
            textAlign = TextAlign.Center,
        )
    }

    Spacer(modifier = Modifier.height(14.dp))

    // Descripción y nota especial.
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(22.dp))
            .background(PrayerCard)
            .border(1.dp, PrayerGold.copy(alpha = 0.5f), RoundedCornerShape(22.dp))
            .padding(18.dp),
    ) {
        Text(
            text = prayer.description(langAr),
            fontSize = 16.sp,
            lineHeight = 26.sp,
            color = PrayerCream.copy(alpha = 0.95f),
            textAlign = if (langAr) TextAlign.End else TextAlign.Start,
            modifier = Modifier.fillMaxWidth(),
        )
        if (prayer.note(langAr).isNotBlank()) {
            Spacer(modifier = Modifier.height(12.dp))
            Row(verticalAlignment = Alignment.Top) {
                Text(
                    text = "◆",
                    fontSize = 12.sp,
                    color = PrayerGold,
                    modifier = Modifier.padding(top = 5.dp),
                )
                Spacer(modifier = Modifier.width(8.dp))
                Text(
                    text = prayer.note(langAr),
                    fontSize = 14.5.sp,
                    lineHeight = 23.sp,
                    color = PrayerGold.copy(alpha = 0.95f),
                    modifier = Modifier.weight(1f),
                )
            }
        }
    }

    Spacer(modifier = Modifier.height(16.dp))

    FatihaCard(
        context = context,
        playingAyah = playingAyah,
        isPlaying = playingKey?.startsWith("fatiha-") == true,
        onPlayAll = {
            playQueue((1..7).map { "prayer/audio/fatiha$it.mp3" }, "fatiha-all", ayahStart = 0)
        },
        onPlayAyah = { index ->
            playQueue((index + 1..7).map { "prayer/audio/fatiha$it.mp3" }, "fatiha-$index", ayahStart = index)
        },
    )

    Spacer(modifier = Modifier.height(16.dp))

    // Selector de unidades de esta oración.
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .horizontalScroll(rememberScrollState()),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        prayer.units.forEach { option ->
            val selected = option.id == unit.id
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .background(if (selected) PrayerGold else PrayerCard)
                    .border(
                        1.dp,
                        if (selected) PrayerGold else PrayerGold.copy(alpha = 0.55f),
                        RoundedCornerShape(percent = 50),
                    )
                    .clickable {
                        ttsState.value?.stop()
                        speaking = false
                        unitId = option.id
                    }
                    .padding(horizontal = 14.dp, vertical = 9.dp),
            ) {
                Text(
                    text = if (langAr) option.labelAr else option.labelEs,
                    fontSize = 13.5.sp,
                    fontWeight = FontWeight.Bold,
                    color = if (selected) Color(0xFF1A1405) else PrayerCream,
                )
            }
        }
    }

    Spacer(modifier = Modifier.height(14.dp))

    // Escuchar el detalle completo.
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(percent = 50))
            .background(PrayerGold)
            .clickable { speak() }
            .padding(horizontal = 20.dp, vertical = 13.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        Icon(
            imageVector = if (speaking) Icons.Rounded.Stop else Icons.Rounded.PlayArrow,
            contentDescription = null,
            tint = Color(0xFF1A1405),
            modifier = Modifier.size(24.dp),
        )
        Spacer(modifier = Modifier.width(10.dp))
        Text(
            text = stringResource(if (speaking) R.string.prayer_stop else R.string.prayer_listen),
            fontSize = 16.sp,
            fontWeight = FontWeight.Bold,
            color = Color(0xFF1A1405),
        )
    }

    Spacer(modifier = Modifier.height(16.dp))

    // Recorrido paso a paso de la unidad, agrupado por rak'a.
    var lastRakah = -1
    unit.steps.forEachIndexed { stepIndex, step ->
        if (step.rakah != lastRakah) {
            lastRakah = step.rakah
            Spacer(modifier = Modifier.height(6.dp))
            Text(
                text = if (step.rakah == 0) {
                    stringResource(R.string.prayer_before_start)
                } else {
                    stringResource(R.string.prayer_rakah_n, step.rakah)
                },
                fontSize = 16.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = PrayerGold,
                textAlign = if (langAr) TextAlign.End else TextAlign.Start,
                modifier = Modifier.fillMaxWidth(),
            )
            Spacer(modifier = Modifier.height(8.dp))
        }
        PrayerStepRow(
            step = step,
            stepNumber = stepIndex + 1,
            langAr = langAr,
            prayerSlug = prayer.slug,
            isPlaying = playingKey == "step-${stepIndex + 1}",
            onPlayRecitation = { s, num -> onPlayStep(s, num) },
        )
        Spacer(modifier = Modifier.height(10.dp))
    }

    Spacer(modifier = Modifier.height(6.dp))

    // Oración anterior y siguiente.
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Row(
            modifier = Modifier
                .weight(1f)
                .clip(RoundedCornerShape(percent = 50))
                .background(PrayerCard)
                .border(1.dp, PrayerGold.copy(alpha = 0.8f), RoundedCornerShape(percent = 50))
                .clickable { onPrev() }
                .padding(horizontal = 16.dp, vertical = 13.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
        ) {
            Icon(
                imageVector = if (langAr) {
                    Icons.AutoMirrored.Rounded.KeyboardArrowRight
                } else {
                    Icons.AutoMirrored.Rounded.KeyboardArrowLeft
                },
                contentDescription = null,
                tint = PrayerGold,
                modifier = Modifier.size(22.dp),
            )
            Spacer(modifier = Modifier.width(6.dp))
            Text(
                text = stringResource(R.string.wudu_previous),
                fontSize = 15.sp,
                fontWeight = FontWeight.Bold,
                color = PrayerCream,
            )
        }
        Row(
            modifier = Modifier
                .weight(1f)
                .clip(RoundedCornerShape(percent = 50))
                .background(PrayerGoldSoft)
                .clickable { onNext() }
                .padding(horizontal = 16.dp, vertical = 13.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
        ) {
            Text(
                text = stringResource(R.string.wudu_next),
                fontSize = 15.sp,
                fontWeight = FontWeight.Bold,
                color = Color(0xFF1A1405),
            )
            Spacer(modifier = Modifier.width(6.dp))
            Icon(
                imageVector = if (langAr) {
                    Icons.AutoMirrored.Rounded.KeyboardArrowLeft
                } else {
                    Icons.AutoMirrored.Rounded.KeyboardArrowRight
                },
                contentDescription = null,
                tint = Color(0xFF1A1405),
                modifier = Modifier.size(22.dp),
            )
        }
    }

    Spacer(modifier = Modifier.height(6.dp))
    Row(
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.fillMaxWidth(),
    ) {
        Icon(
            imageVector = Icons.Rounded.CheckCircle,
            contentDescription = null,
            tint = PrayerGoldSoft,
            modifier = Modifier.size(18.dp),
        )
        Spacer(modifier = Modifier.width(6.dp))
        Text(
            text = "﴿حَافِظُوا عَلَى الصَّلَوَاتِ وَالصَّلَاةِ الْوُسْطَىٰ﴾".let {
                if (langAr) it else "«Guardad las oraciones» (La Vaca 2:238)"
            },
            fontSize = 13.sp,
            color = PrayerCream.copy(alpha = 0.75f),
            textAlign = TextAlign.Center,
        )
    }
}

@Composable
private fun PrayerStepRow(
    step: PrayerStep,
    stepNumber: Int,
    langAr: Boolean,
    prayerSlug: String,
    isPlaying: Boolean,
    onPlayRecitation: (PrayerStep, Int) -> Unit,
) {
    val context = LocalContext.current
    val clipboard = LocalClipboardManager.current
    val bitmap = remember(step.image) {
        try {
            context.assets.open(step.image).use { BitmapFactory.decodeStream(it) }
        } catch (_: Exception) {
            null
        }
    }
    val instruction = stepInstruction(step.kind, step.rakah, langAr)
    val recitation = stepRecitation(step.kind, step.rakah)

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(18.dp))
            .background(PrayerCard)
            .border(1.dp, PrayerGold.copy(alpha = 0.4f), RoundedCornerShape(18.dp)),
    ) {
        if (bitmap != null) {
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(Color.White),
            ) {
                Image(
                    bitmap = bitmap.asImageBitmap(),
                    contentDescription = if (langAr) step.titleAr else step.titleEs,
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(240.dp),
                    contentScale = ContentScale.Fit,
                )
            }
        }
        Column(modifier = Modifier.padding(14.dp)) {
            Row(verticalAlignment = Alignment.Top) {
                Box(
                    modifier = Modifier
                        .size(34.dp)
                        .clip(CircleShape)
                        .background(PrayerGold),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = stepNumber.toString(),
                        fontSize = 14.sp,
                        fontWeight = FontWeight.Bold,
                        color = Color(0xFF1A1405),
                    )
                }
                Spacer(modifier = Modifier.width(12.dp))
                Column(modifier = Modifier.weight(1f)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(
                            text = if (langAr) step.titleAr else step.titleEs,
                            fontSize = 16.5.sp,
                            fontWeight = FontWeight.Bold,
                            color = PrayerCream,
                            modifier = Modifier.weight(1f),
                        )
                        Box(
                            modifier = Modifier
                                .clip(RoundedCornerShape(percent = 50))
                                .background(PrayerGold.copy(alpha = 0.16f))
                                .border(1.dp, PrayerGold.copy(alpha = 0.7f), RoundedCornerShape(percent = 50))
                                .padding(horizontal = 9.dp, vertical = 3.dp),
                        ) {
                            Text(
                                text = if (langAr) step.positionAr else step.positionEs,
                                fontSize = 11.5.sp,
                                fontWeight = FontWeight.Bold,
                                color = PrayerGold,
                            )
                        }
                    }
                    Text(
                        text = if (langAr) step.titleEs else step.titleAr,
                        fontSize = 12.5.sp,
                        color = PrayerGold.copy(alpha = 0.85f),
                    )
                    Spacer(modifier = Modifier.height(6.dp))
                    Text(
                        text = instruction,
                        fontSize = 15.sp,
                        lineHeight = 24.sp,
                        color = PrayerCream.copy(alpha = 0.92f),
                        textAlign = if (langAr) TextAlign.End else TextAlign.Start,
                        modifier = Modifier.fillMaxWidth(),
                    )
                    if (recitation.isNotBlank()) {
                        Spacer(modifier = Modifier.height(8.dp))
                        Text(
                            text = recitation,
                            fontSize = 15.sp,
                            lineHeight = 26.sp,
                            fontFamily = FontFamily.Serif,
                            color = PrayerGold,
                            textAlign = TextAlign.End,
                            modifier = Modifier
                                .fillMaxWidth()
                                .clip(RoundedCornerShape(12.dp))
                                .background(PrayerGold.copy(alpha = 0.1f))
                                .padding(horizontal = 12.dp, vertical = 8.dp),
                        )
                    }
                    Spacer(modifier = Modifier.height(10.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Row(
                            modifier = Modifier
                                .clip(RoundedCornerShape(percent = 50))
                                .background(PrayerGold)
                                .clickable { onPlayRecitation(step, stepNumber) }
                                .padding(horizontal = 12.dp, vertical = 8.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Icon(
                                imageVector = if (isPlaying) Icons.Rounded.Stop else Icons.Rounded.PlayArrow,
                                contentDescription = stringResource(
                                    if (isPlaying) R.string.prayer_stop else R.string.prayer_hear,
                                ),
                                tint = Color(0xFF1A1405),
                                modifier = Modifier.size(18.dp),
                            )
                            Spacer(modifier = Modifier.width(5.dp))
                            Text(
                                text = stringResource(
                                    if (isPlaying) R.string.prayer_stop else R.string.prayer_hear,
                                ),
                                fontSize = 12.5.sp,
                                fontWeight = FontWeight.Bold,
                                color = Color(0xFF1A1405),
                            )
                        }
                        Row(
                            modifier = Modifier
                                .clip(RoundedCornerShape(percent = 50))
                                .border(1.dp, PrayerGold.copy(alpha = 0.7f), RoundedCornerShape(percent = 50))
                                .clickable {
                                    val text = buildString {
                                        append(if (langAr) step.titleAr else step.titleEs)
                                        append("\n")
                                        append(instruction)
                                        if (recitation.isNotBlank()) {
                                            append("\n")
                                            append(recitation)
                                        }
                                    }
                                    clipboard.setText(AnnotatedString(text))
                                    Toast.makeText(
                                        context,
                                        context.getString(R.string.prayer_copied),
                                        Toast.LENGTH_SHORT,
                                    ).show()
                                }
                                .padding(horizontal = 12.dp, vertical = 8.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.ContentCopy,
                                contentDescription = stringResource(R.string.prayer_copy_short),
                                tint = PrayerGold,
                                modifier = Modifier.size(17.dp),
                            )
                            Spacer(modifier = Modifier.width(5.dp))
                            Text(
                                text = stringResource(R.string.prayer_copy_short),
                                fontSize = 12.5.sp,
                                fontWeight = FontWeight.Bold,
                                color = PrayerCream,
                            )
                        }
                        Row(
                            modifier = Modifier
                                .clip(RoundedCornerShape(percent = 50))
                                .border(1.dp, PrayerGold.copy(alpha = 0.7f), RoundedCornerShape(percent = 50))
                                .clickable {
                                    val current = bitmap
                                    val saved = current != null && saveBitmapToGallery(
                                        context,
                                        current,
                                        "salah-$prayerSlug-step$stepNumber.png",
                                    )
                                    Toast.makeText(
                                        context,
                                        context.getString(
                                            if (saved) R.string.prayer_image_saved else R.string.prayer_image_save_failed,
                                        ),
                                        Toast.LENGTH_SHORT,
                                    ).show()
                                }
                                .padding(horizontal = 12.dp, vertical = 8.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Download,
                                contentDescription = stringResource(R.string.prayer_save_short),
                                tint = PrayerGold,
                                modifier = Modifier.size(17.dp),
                            )
                            Spacer(modifier = Modifier.width(5.dp))
                            Text(
                                text = stringResource(R.string.prayer_save_short),
                                fontSize = 12.5.sp,
                                fontWeight = FontWeight.Bold,
                                color = PrayerCream,
                            )
                        }
                    }
                }
            }
        }
    }
}

/** Guarda la ilustración del paso en la galería del dispositivo (sin conexión). */
private fun saveBitmapToGallery(context: Context, bitmap: Bitmap, name: String): Boolean {
    return try {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            val values = ContentValues().apply {
                put(MediaStore.Images.Media.DISPLAY_NAME, name)
                put(MediaStore.Images.Media.MIME_TYPE, "image/png")
                put(
                    MediaStore.Images.Media.RELATIVE_PATH,
                    Environment.DIRECTORY_PICTURES + "/IslamParaTodos",
                )
            }
            val uri = context.contentResolver.insert(
                MediaStore.Images.Media.EXTERNAL_CONTENT_URI,
                values,
            ) ?: return false
            context.contentResolver.openOutputStream(uri)?.use { out ->
                bitmap.compress(Bitmap.CompressFormat.PNG, 100, out)
            } ?: return false
            true
        } else {
            val dir = context.getExternalFilesDir(Environment.DIRECTORY_PICTURES) ?: return false
            dir.mkdirs()
            File(dir, name).outputStream().use { out ->
                bitmap.compress(Bitmap.CompressFormat.PNG, 100, out)
            }
        }
    } catch (_: Exception) {
        false
    }
}

/**
 * Tarjeta de la sura Al-Fatiha: texto árabe, pronunciación en
 * transliteración y traducción al español, con recitación real
 * versículo a versículo (voz de Mishary Rashid Alafasy).
 */
@Composable
private fun FatihaCard(
    context: Context,
    playingAyah: Int,
    isPlaying: Boolean,
    onPlayAll: () -> Unit,
    onPlayAyah: (Int) -> Unit,
) {
    var ayahs by remember { mutableStateOf<List<QuranAyah>>(emptyList()) }
    LaunchedEffect(Unit) {
        try {
            ayahs = QuranRepository.load(context.applicationContext)
                .firstOrNull { it.n == 1 }?.ayahs.orEmpty()
        } catch (_: Exception) {
            ayahs = emptyList()
        }
    }

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(22.dp))
            .background(PrayerCard)
            .border(1.dp, PrayerGold, RoundedCornerShape(22.dp))
            .padding(16.dp),
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text(
                text = stringResource(R.string.prayer_fatiha_title),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = PrayerGold,
                modifier = Modifier.weight(1f),
            )
            Row(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .background(PrayerGold)
                    .clickable { onPlayAll() }
                    .padding(horizontal = 12.dp, vertical = 8.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Icon(
                    imageVector = if (isPlaying) Icons.Rounded.Stop else Icons.Rounded.PlayArrow,
                    contentDescription = null,
                    tint = Color(0xFF1A1405),
                    modifier = Modifier.size(18.dp),
                )
                Spacer(modifier = Modifier.width(5.dp))
                Text(
                    text = stringResource(
                        if (isPlaying) R.string.prayer_stop else R.string.prayer_fatiha_play,
                    ),
                    fontSize = 12.5.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color(0xFF1A1405),
                )
            }
        }
        Spacer(modifier = Modifier.height(10.dp))
        ayahs.forEachIndexed { index, ayah ->
            val active = index == playingAyah
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(14.dp))
                    .background(if (active) PrayerGold.copy(alpha = 0.18f) else Color.Transparent)
                    .clickable { onPlayAyah(index) }
                    .padding(horizontal = 10.dp, vertical = 8.dp),
            ) {
                Row(verticalAlignment = Alignment.Top) {
                    Box(
                        modifier = Modifier
                            .size(26.dp)
                            .clip(CircleShape)
                            .background(if (active) PrayerGold else PrayerGold.copy(alpha = 0.25f)),
                        contentAlignment = Alignment.Center,
                    ) {
                        Text(
                            text = ayah.n.toString(),
                            fontSize = 12.sp,
                            fontWeight = FontWeight.Bold,
                            color = if (active) Color(0xFF1A1405) else PrayerGold,
                        )
                    }
                    Spacer(modifier = Modifier.width(10.dp))
                    Text(
                        text = ayah.ar,
                        fontSize = 20.sp,
                        lineHeight = 32.sp,
                        fontFamily = FontFamily.Serif,
                        color = PrayerCream,
                        textAlign = TextAlign.End,
                        modifier = Modifier.weight(1f),
                    )
                }
                Spacer(modifier = Modifier.height(4.dp))
                Text(
                    text = ayah.tr,
                    fontSize = 13.5.sp,
                    lineHeight = 20.sp,
                    color = PrayerCream.copy(alpha = 0.88f),
                    modifier = Modifier.fillMaxWidth(),
                )
                Text(
                    text = ayah.es,
                    fontSize = 13.5.sp,
                    lineHeight = 20.sp,
                    color = PrayerGold.copy(alpha = 0.9f),
                    modifier = Modifier.fillMaxWidth(),
                )
            }
            Spacer(modifier = Modifier.height(4.dp))
        }
    }
}

@Composable
private fun loudLabel(slug: String, langAr: Boolean): String = when (slug) {
    "fajr" -> stringResource(R.string.prayer_loud)
    "dhuhr", "asr" -> stringResource(R.string.prayer_silent)
    else -> stringResource(R.string.prayer_loud_first2)
}
