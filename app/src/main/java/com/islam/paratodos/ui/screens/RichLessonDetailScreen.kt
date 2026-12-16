package com.islam.paratodos.ui.screens

import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.graphics.BitmapFactory
import android.speech.tts.TextToSpeech
import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.ContentCopy
import androidx.compose.material.icons.rounded.Favorite
import androidx.compose.material.icons.rounded.FavoriteBorder
import androidx.compose.material.icons.rounded.School
import androidx.compose.material.icons.rounded.VolumeUp
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.content.ContentProgressStore
import com.islam.paratodos.content.LessonCatalog
import com.islam.paratodos.ui.CardTone
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.components.IconBadge3D
import com.islam.paratodos.ui.lessons.BlockType
import com.islam.paratodos.ui.lessons.LessonBlock
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.lessons.LessonSection
import com.islam.paratodos.ui.lessons.RichLesson
import com.islam.paratodos.ui.theme.Rose
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary
import java.util.Locale

/**
 * Detalle de una lección extensa: introducción, secciones con subtítulos,
 * evidencias del Corán y de la Sunna auténtica, ejemplo, preguntas y
 * respuestas, resumen y botón para copiar la lección completa.
 *
 * Conserva el diseño de la sección: tarjetas rosa y azul, tipografía
 * serif en los títulos y acentos en rosa.
 */
@Composable
fun RichLessonDetailScreen(
    sectionIndex: Int,
    lessonNumber: Int,
    icons: List<ImageVector>,
    onBack: () -> Unit,
    onOpenLesson: (Int) -> Unit,
) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val isDark = scheme.background.luminance() < 0.5f
    val tts = rememberLessonTts()

    // التلاوة الحقيقية للآيات: تُشغَّل من الشبكة عبر QuranAudio كما في قارئ القرآن.
    val quranAudio = remember { QuranAudio(context.applicationContext) }
    var quranSurahs by remember { mutableStateOf<List<QuranSurah>>(emptyList()) }
    LaunchedEffect(Unit) {
        quranSurahs = QuranRepository.load(context.applicationContext)
    }
    DisposableEffect(Unit) {
        onDispose { quranAudio.release() }
    }

    // يشغّل تلاوة حقيقية لآية إن عُرفت، وإلا يرجع إلى النطق الآلي.
    fun speakBlock(block: LessonBlock, lang: LessonLang) {
        if (block.type == BlockType.QURAN) {
            val ref = block.reference.trim()
            val cut = ref.lastIndexOf(':')
            if (cut > 0) {
                val name = ref.substring(0, cut).trim()
                val ayahNum = ref.substring(cut + 1).trim().toIntOrNull()
                val surah = quranSurahs.firstOrNull { it.nameAr.trim() == name }
                val ayah = surah?.ayahs?.firstOrNull { it.n == ayahNum }
                if (surah != null && ayah != null && ayah.g > 0) {
                    quranAudio.play(
                        "lesson-${ayah.g}",
                        quranAudio.ayahUrl(ayah.g),
                        1,
                        quranAudio.ayahFile(surah.n, ayah.n),
                    )
                    return
                }
            }
        }
        speakWithTts(context, tts, block.text, lang)
    }

    var lang by remember { mutableStateOf(LessonStore.lessonLanguage(context)) }
    val lesson: RichLesson? = remember(lessonNumber, lang, sectionIndex) {
        LessonCatalog.load(context, lessonNumber, lang, sectionIndex)
    }

    if (lesson == null) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .background(scheme.background),
        ) {
            RichTopBar(
                lessonNumber = lessonNumber,
                lang = lang,
                isDark = isDark,
                onBack = onBack,
                onCopy = null,
            )
            Text(
                text = "…",
                modifier = Modifier.padding(24.dp),
                color = scheme.onBackground,
            )
        }
        return
    }

    val lessonIndex = lessonNumber - 1
    val available = LessonCatalog.availableCount(context, sectionIndex)
    val hasNext = lessonIndex < available - 1

    LaunchedEffect(lesson.id) {
        if (lesson.id.isNotBlank()) ContentProgressStore.markOpened(context, lesson.id)
    }

    var isFavorite by remember(lessonNumber, lesson.id) {
        mutableStateOf(
            if (lesson.id.isNotBlank()) {
                ContentProgressStore.isFavorite(context, lesson.id)
            } else {
                LessonStore.isFavorite(context, sectionIndex, lessonIndex)
            },
        )
    }
    var isCompleted by remember(lessonNumber, lesson.id) {
        mutableStateOf(
            if (lesson.id.isNotBlank()) {
                ContentProgressStore.isCompleted(context, lesson.id)
            } else {
                LessonStore.isCompleted(context, sectionIndex, lessonIndex)
            },
        )
    }

    fun copyLesson() {
        val clipboard = context.getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
        clipboard.setPrimaryClip(ClipData.newPlainText("lesson", lesson.asPlainText()))
        Toast.makeText(context, lesson.lang.copiedLabel, Toast.LENGTH_SHORT).show()
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
    ) {
        RichTopBar(
            lessonNumber = lessonNumber,
            lang = lang,
            isDark = isDark,
            onBack = onBack,
            onCopy = { copyLesson() },
        )

        CompositionLocalProvider(
            LocalLayoutDirection provides if (lesson.lang.rtl) LayoutDirection.Rtl else LayoutDirection.Ltr,
        ) {
            LazyColumn(
                modifier = Modifier.fillMaxSize(),
                contentPadding = PaddingValues(
                    start = 16.dp,
                    end = 16.dp,
                    top = 4.dp,
                    bottom = 28.dp,
                ),
                verticalArrangement = Arrangement.spacedBy(12.dp),
            ) {
                item(key = "title") {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        IconBadge3D(
                            icon = icons.getOrElse(lessonIndex) { icons.first() },
                            tone = if (lessonIndex % 2 == 0) CardTone.Pink else CardTone.Blue,
                            size = Dp(56f),
                        )
                        Spacer(modifier = Modifier.width(14.dp))
                        Column(modifier = Modifier.weight(1f)) {
                            Text(
                                text = "${lesson.lang.lessonWord} " +
                                    lessonNumber.toString().padStart(3, '0'),
                                fontSize = 11.5.sp,
                                letterSpacing = 1.sp,
                                fontWeight = FontWeight.Bold,
                                color = currentIconPrimary(),
                                textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                                modifier = Modifier.fillMaxWidth(),
                            )
                            Spacer(modifier = Modifier.height(4.dp))
                            Text(
                                text = lesson.title,
                                fontSize = 23.sp,
                                lineHeight = 29.sp,
                                fontFamily = FontFamily.Serif,
                                fontWeight = FontWeight.Bold,
                                color = scheme.onBackground,
                                textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                                modifier = Modifier.fillMaxWidth(),
                            )
                        }
                    }
                }

                item(key = "language") {
                    RichLanguageSelector(
                        selected = lang,
                        isDark = isDark,
                        onSelect = { chosen ->
                            if (chosen != lang) {
                                lang = chosen
                                LessonStore.setLessonLanguage(context, chosen)
                            }
                        },
                    )
                }

                if (lesson.intro.isNotBlank()) {
                    item(key = "intro") {
                        RichContentCard(
                            label = lesson.lang.introLabel,
                            copyText = lesson.intro,
                            lang = lesson.lang,
                            container = if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f),
                            isDark = isDark,
                        ) {
                            Text(
                                text = lesson.intro,
                                fontSize = 15.5.sp,
                                lineHeight = 25.sp,
                                color = scheme.onBackground,
                                textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                            )
                        }
                    }
                }

                lesson.sections.forEachIndexed { sectionIndexInLesson, section ->
                    item(key = "section-$sectionIndexInLesson") {
                        RichSectionBlock(
                            index = sectionIndexInLesson,
                            section = section,
                            lang = lesson.lang,
                            isDark = isDark,
                            onSpeak = { speakBlock(it, lesson.lang) },
                        )
                    }
                }

                if (lesson.example.isNotBlank()) {
                item(key = "example") {
                    RichContentCard(
                        label = lesson.lang.exampleLabel,
                        copyText = lesson.example,
                        lang = lesson.lang,
                        container = if (isDark) currentIconPrimary().copy(alpha = 0.16f) else currentIconPrimary().copy(alpha = 0.12f),
                        isDark = isDark,
                    ) {
                        Text(
                            text = lesson.example,
                            fontSize = 15.5.sp,
                            lineHeight = 25.sp,
                            color = scheme.onBackground,
                            textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                        )
                    }
                }
                }

                if (lesson.qa.isNotEmpty()) {
                    item(key = "qa") {
                        RichQaCard(lesson = lesson, isDark = isDark)
                    }
                }

                if (lesson.summary.isNotBlank()) {
                    item(key = "summary") {
                        RichContentCard(
                            label = lesson.lang.summaryLabel,
                            copyText = lesson.summary,
                            lang = lesson.lang,
                            container = if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.20f),
                            isDark = isDark,
                        ) {
                            Text(
                                text = lesson.summary,
                                fontSize = 15.5.sp,
                                lineHeight = 25.sp,
                                fontWeight = FontWeight.SemiBold,
                                color = scheme.onBackground,
                                textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                            )
                        }
                    }
                }

                item(key = "copy") {
                    OutlinedButton(
                        onClick = { copyLesson() },
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(52.dp),
                        shape = RoundedCornerShape(26.dp),
                        border = androidx.compose.foundation.BorderStroke(1.5.dp, currentIconPrimary()),
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.ContentCopy,
                            contentDescription = null,
                            modifier = Modifier.size(19.dp),
                            tint = currentIconPrimary(),
                        )
                        Spacer(modifier = Modifier.width(8.dp))
                        Text(
                            text = lesson.lang.copyLabel,
                            fontSize = 14.5.sp,
                            fontWeight = FontWeight.Bold,
                            color = currentIconPrimary(),
                        )
                    }
                }

                item(key = "actions") {
                    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalArrangement = Arrangement.spacedBy(10.dp),
                        ) {
                            OutlinedButton(
                                onClick = {
                                    isFavorite = if (lesson.id.isNotBlank()) {
                                        ContentProgressStore.toggleFavorite(context, lesson.id)
                                    } else {
                                        LessonStore.toggleFavorite(
                                            context, sectionIndex, lessonIndex,
                                        )
                                    }
                                },
                                modifier = Modifier
                                    .weight(1f)
                                    .height(50.dp),
                                shape = RoundedCornerShape(25.dp),
                                border = androidx.compose.foundation.BorderStroke(
                                    width = 1.5.dp,
                                    color = if (isFavorite) currentIconPrimary() else scheme.outline.copy(alpha = 0.5f),
                                ),
                            ) {
                                Icon(
                                    imageVector = if (isFavorite) {
                                        Icons.Rounded.Favorite
                                    } else {
                                        Icons.Rounded.FavoriteBorder
                                    },
                                    contentDescription = null,
                                    modifier = Modifier.size(19.dp),
                                    tint = if (isFavorite) currentIconPrimary() else scheme.onBackground.copy(alpha = 0.7f),
                                )
                                Spacer(modifier = Modifier.width(7.dp))
                                Text(
                                    text = stringResource(
                                        if (isFavorite) {
                                            R.string.action_remove_favorite
                                        } else {
                                            R.string.action_add_favorite
                                        },
                                    ),
                                    fontSize = 13.sp,
                                    fontWeight = FontWeight.SemiBold,
                                    color = if (isFavorite) currentIconPrimary() else scheme.onBackground.copy(alpha = 0.85f),
                                    maxLines = 1,
                                )
                            }

                            OutlinedButton(
                                onClick = {
                                    val newValue = !isCompleted
                                    if (lesson.id.isNotBlank()) {
                                        ContentProgressStore.setCompleted(
                                            context, lesson.id, newValue,
                                        )
                                    } else {
                                        LessonStore.setCompleted(
                                            context, sectionIndex, lessonIndex, newValue,
                                        )
                                    }
                                    isCompleted = newValue
                                    if (newValue) {
                                        Toast.makeText(
                                            context,
                                            context.getString(R.string.lesson_completed_toast),
                                            Toast.LENGTH_SHORT,
                                        ).show()
                                    }
                                },
                                modifier = Modifier
                                    .weight(1f)
                                    .height(50.dp),
                                shape = RoundedCornerShape(25.dp),
                                border = androidx.compose.foundation.BorderStroke(
                                    width = 1.5.dp,
                                    color = if (isCompleted) {
                                        Color(0xFF10B981)
                                    } else {
                                        scheme.outline.copy(alpha = 0.5f)
                                    },
                                ),
                            ) {
                                Icon(
                                    imageVector = Icons.Rounded.CheckCircle,
                                    contentDescription = null,
                                    modifier = Modifier.size(19.dp),
                                    tint = if (isCompleted) {
                                        Color(0xFF10B981)
                                    } else {
                                        scheme.onBackground.copy(alpha = 0.7f)
                                    },
                                )
                                Spacer(modifier = Modifier.width(7.dp))
                                Text(
                                    text = stringResource(
                                        if (isCompleted) {
                                            R.string.action_mark_pending
                                        } else {
                                            R.string.action_mark_completed
                                        },
                                    ),
                                    fontSize = 13.sp,
                                    fontWeight = FontWeight.SemiBold,
                                    color = if (isCompleted) {
                                        Color(0xFF10B981)
                                    } else {
                                        scheme.onBackground.copy(alpha = 0.85f)
                                    },
                                    maxLines = 1,
                                )
                            }
                        }

                        Button(
                            onClick = {
                                if (hasNext) {
                                    onOpenLesson(lessonIndex + 1)
                                } else {
                                    onBack()
                                }
                            },
                            modifier = Modifier
                                .fillMaxWidth()
                                .height(52.dp),
                            shape = RoundedCornerShape(26.dp),
                            colors = ButtonDefaults.buttonColors(
                                containerColor = currentIconPrimary(),
                                contentColor = Color.White,
                            ),
                            elevation = ButtonDefaults.buttonElevation(
                                defaultElevation = 6.dp,
                                pressedElevation = 2.dp,
                            ),
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.School,
                                contentDescription = null,
                                modifier = Modifier.size(20.dp),
                            )
                            Spacer(modifier = Modifier.width(9.dp))
                            Text(
                                text = stringResource(
                                    if (hasNext) {
                                        R.string.action_next_lesson
                                    } else {
                                        R.string.action_finish_section
                                    },
                                ),
                                fontSize = 15.5.sp,
                                fontWeight = FontWeight.Bold,
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun RichTopBar(
    lessonNumber: Int,
    lang: LessonLang,
    isDark: Boolean,
    onBack: () -> Unit,
    onCopy: (() -> Unit)?,
) {
    val scheme = MaterialTheme.colorScheme
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .statusBarsPadding()
            .padding(horizontal = 8.dp, vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        IconButton(onClick = onBack) {
            Icon(
                imageVector = Icons.Rounded.ArrowBack,
                contentDescription = stringResource(R.string.action_back),
                tint = scheme.onBackground,
            )
        }
        Spacer(modifier = Modifier.width(4.dp))
        Text(
            text = "${lang.lessonWord} ${lessonNumber.toString().padStart(3, '0')}",
            fontSize = 13.sp,
            letterSpacing = 1.sp,
            fontWeight = FontWeight.SemiBold,
            color = currentIconPrimary(),
        )
        Spacer(modifier = Modifier.weight(1f))
        if (onCopy != null) {
            IconButton(onClick = onCopy) {
                Icon(
                    imageVector = Icons.Rounded.ContentCopy,
                    contentDescription = lang.copyLabel,
                    tint = if (isDark) currentIconSecondary() else currentIconPrimary(),
                )
            }
        }
    }
}

@Composable
private fun RichLanguageSelector(
    selected: LessonLang,
    isDark: Boolean,
    onSelect: (LessonLang) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterHorizontally),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        LessonLang.entries.forEach { lang ->
            val active = lang == selected
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(50))
                    .background(if (active) currentIconPrimary() else Color.Transparent)
                    .border(
                        width = 1.2.dp,
                        color = if (active) currentIconPrimary() else scheme.outline.copy(alpha = 0.45f),
                        shape = RoundedCornerShape(50),
                    )
                    .clickable { onSelect(lang) }
                    .padding(horizontal = 18.dp, vertical = 7.dp),
            ) {
                Text(
                    text = lang.chip,
                    fontSize = 12.5.sp,
                    fontWeight = FontWeight.Bold,
                    color = if (active) Color.White else scheme.onBackground.copy(alpha = 0.75f),
                )
            }
        }
    }
}

@Composable
private fun RichContentCard(
    label: String,
    container: Color,
    isDark: Boolean,
    copyText: String? = null,
    lang: LessonLang? = null,
    content: @Composable () -> Unit,
) {
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .padding(16.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = label.uppercase(),
                fontSize = 11.5.sp,
                letterSpacing = 1.2.sp,
                fontWeight = FontWeight.Bold,
                color = if (isDark) currentIconSecondary() else currentIconPrimary(),
                modifier = Modifier.weight(1f),
            )
            if (copyText != null && lang != null) {
                CopyBlockButton(textToCopy = copyText, lang = lang)
            }
        }
        Spacer(modifier = Modifier.height(8.dp))
        content()
    }
}

@Composable
private fun RichSectionBlock(
    index: Int,
    section: LessonSection,
    lang: LessonLang,
    isDark: Boolean,
    onSpeak: (LessonBlock) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val labelColor = if (isDark) {
        currentIconSecondary()
    } else {
        if (index % 2 == 0) currentIconPrimary() else Color(0xFF2563EB)
    }
    val container = if (index % 2 == 0) {
        if (isDark) currentIconPrimary().copy(alpha = 0.12f) else currentIconPrimary().copy(alpha = 0.12f)
    } else {
        if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f)
    }

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .padding(16.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = "${lang.partLabel} ${(index + 1).toString().padStart(2, '0')}",
                fontSize = 11.sp,
                letterSpacing = 1.1.sp,
                fontWeight = FontWeight.Bold,
                color = labelColor,
                textAlign = if (lang.rtl) TextAlign.End else TextAlign.Start,
                modifier = Modifier.weight(1f),
            )
            CopyBlockButton(
                textToCopy = buildString {
                    append(section.heading)
                    section.blocks.forEach { block ->
                        append("\n\n")
                        if (block.text.isNotBlank()) append(block.text)
                        if (block.reference.isNotBlank()) {
                            append("\n[").append(block.reference).append("]")
                        }
                        block.items.forEach { item ->
                            append("\n\u2022 ").append(item)
                        }
                    }
                },
                lang = lang,
            )
        }
        Spacer(modifier = Modifier.height(6.dp))
        Text(
            text = section.heading,
            fontSize = 18.sp,
            lineHeight = 24.sp,
            fontFamily = FontFamily.Serif,
            fontWeight = FontWeight.Bold,
            color = scheme.onBackground,
            textAlign = if (lang.rtl) TextAlign.End else TextAlign.Start,
            modifier = Modifier.fillMaxWidth(),
        )
        Spacer(modifier = Modifier.height(10.dp))

        section.blocks.forEach { block ->
            RichBlock(
                block = block,
                lang = lang,
                isDark = isDark,
                accent = labelColor,
                onSpeak = onSpeak,
            )
            Spacer(modifier = Modifier.height(10.dp))
        }
    }
}


@Composable
private fun CopyBlockButton(textToCopy: String, lang: LessonLang) {    val context = LocalContext.current
    IconButton(
        onClick = {
            val clipboard =
                context.getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
            clipboard.setPrimaryClip(ClipData.newPlainText("lesson-block", textToCopy))
            Toast.makeText(context, lang.copiedLabel, Toast.LENGTH_SHORT).show()
        },
        modifier = Modifier.size(34.dp),
    ) {
        Icon(
            imageVector = Icons.Rounded.ContentCopy,
            contentDescription = lang.copyLabel,
            tint = currentIconPrimary().copy(alpha = 0.75f),
            modifier = Modifier.size(17.dp),
        )
    }
}

@Composable
private fun RichBlock(
    block: LessonBlock,
    lang: LessonLang,
    isDark: Boolean,
    accent: Color,
    onSpeak: (LessonBlock) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val align = if (lang.rtl) TextAlign.End else TextAlign.Start
    when (block.type) {
        BlockType.SUBHEADING -> {
            Row(verticalAlignment = Alignment.Top) {
                Text(
                    text = block.text,
                    fontSize = 15.8.sp,
                    lineHeight = 23.sp,
                    fontWeight = FontWeight.Bold,
                    color = scheme.onBackground,
                    textAlign = align,
                    modifier = Modifier.weight(1f),
                )
                CopyBlockButton(textToCopy = block.text, lang = lang)
            }
        }

        BlockType.PARAGRAPH -> {
            Row(verticalAlignment = Alignment.Top) {
                Text(
                    text = block.text,
                    fontSize = 15.2.sp,
                    lineHeight = 25.sp,
                    color = scheme.onBackground.copy(alpha = 0.92f),
                    textAlign = align,
                    modifier = Modifier.weight(1f),
                )
                CopyBlockButton(textToCopy = block.text, lang = lang)
            }
        }

        BlockType.LIST -> {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                block.items.forEach { item ->
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.Top,
                    ) {
                        Box(
                            modifier = Modifier
                                .padding(top = 8.dp)
                                .size(6.dp)
                                .background(accent, CircleShape),
                        )
                        Spacer(modifier = Modifier.width(9.dp))
                        Text(
                            text = item,
                            fontSize = 15.sp,
                            lineHeight = 23.sp,
                            color = scheme.onBackground.copy(alpha = 0.92f),
                            textAlign = align,
                            modifier = Modifier.weight(1f),
                        )
                        CopyBlockButton(textToCopy = item, lang = lang)
                    }
                }
            }
        }

        BlockType.IMAGE -> {
            val context = LocalContext.current
            val bitmap = remember(block.text) {
                runCatching {
                    context.assets.open(block.text).use { BitmapFactory.decodeStream(it) }
                }.getOrNull()
            }
            if (bitmap != null) {
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Image(
                        bitmap = bitmap.asImageBitmap(),
                        contentDescription = block.reference.ifBlank { null },
                        contentScale = ContentScale.FillWidth,
                        modifier = Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(16.dp)),
                    )
                    if (block.reference.isNotBlank()) {
                        Text(
                            text = block.reference,
                            fontSize = 12.5.sp,
                            color = scheme.onBackground.copy(alpha = 0.6f),
                            textAlign = align,
                            modifier = Modifier.fillMaxWidth(),
                        )
                    }
                }
            }
        }

        BlockType.QURAN, BlockType.HADITH -> {
            val isQuran = block.type == BlockType.QURAN
            val quoteBg = when {
                isQuran && isDark -> currentIconPrimary().copy(alpha = 0.18f)
                isQuran -> MaterialTheme.colorScheme.surface.copy(alpha = 0.85f)
                isDark -> MaterialTheme.colorScheme.surfaceVariant
                else -> MaterialTheme.colorScheme.surface.copy(alpha = 0.88f)
            }
            val badge = when {
                isQuran -> currentIconPrimary()
                else -> Color(0xFF2563EB)
            }
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(14.dp))
                    .background(quoteBg)
                    .padding(12.dp),
            ) {
                Text(
                    text = "«${block.text}»",
                    fontSize = 15.2.sp,
                    lineHeight = 25.sp,
                    fontFamily = FontFamily.Serif,
                    fontStyle = FontStyle.Italic,
                    color = scheme.onBackground,
                    textAlign = align,
                    modifier = Modifier.fillMaxWidth(),
                )
                Spacer(modifier = Modifier.height(8.dp))
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .background(badge)
                            .padding(horizontal = 9.dp, vertical = 3.dp),
                    ) {
                        Text(
                            text = if (isQuran) {
                                quranLabel(lang)
                            } else {
                                hadithLabel(lang)
                            },
                            fontSize = 10.5.sp,
                            fontWeight = FontWeight.Bold,
                            color = Color.White,
                        )
                    }
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(
                        text = block.reference,
                        fontSize = 12.5.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = scheme.onBackground.copy(alpha = 0.75f),
                        textAlign = align,
                    )
                    Spacer(modifier = Modifier.weight(1f))
                    IconButton(
                        onClick = { onSpeak(block) },
                        modifier = Modifier.size(34.dp),
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.VolumeUp,
                            contentDescription = lang.listenLabel,
                            tint = currentIconPrimary(),
                            modifier = Modifier.size(18.dp),
                        )
                    }
                    CopyBlockButton(
                        textToCopy = if (block.reference.isBlank()) {
                            block.text
                        } else {
                            block.text + "\n[" + block.reference + "]"
                        },
                        lang = lang,
                    )
                }
            }
        }
    }
}

@Composable
private fun RichQaCard(lesson: RichLesson, isDark: Boolean) {
    val scheme = MaterialTheme.colorScheme
    RichContentCard(
        label = lesson.lang.qaLabel,
        container = if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f),
        isDark = isDark,
        copyText = buildString {
            lesson.qa.forEachIndexed { qaIndex, qaItem ->
                if (qaIndex > 0) append("\n\n")
                append(lesson.lang.questionWord).append(' ').append(qaIndex + 1)
                append("\n").append(qaItem.question)
                append("\n").append(qaItem.answer)
            }
        },
        lang = lesson.lang,
    ) {
        Column(verticalArrangement = Arrangement.spacedBy(14.dp)) {
            lesson.qa.forEachIndexed { index, item ->
                Column(modifier = Modifier.fillMaxWidth()) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(
                            text = "${lesson.lang.questionWord} ${index + 1}",
                            fontSize = 11.5.sp,
                            letterSpacing = 0.8.sp,
                            fontWeight = FontWeight.Bold,
                            color = currentIconSecondary(),
                            textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                            modifier = Modifier.weight(1f),
                        )
                        CopyBlockButton(
                            textToCopy = item.question + "\n" + item.answer,
                            lang = lesson.lang,
                        )
                    }
                    Spacer(modifier = Modifier.height(3.dp))
                    Text(
                        text = item.question,
                        fontSize = 15.2.sp,
                        lineHeight = 23.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = scheme.onBackground,
                        textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                        modifier = Modifier.fillMaxWidth(),
                    )
                    Spacer(modifier = Modifier.height(4.dp))
                    Text(
                        text = item.answer,
                        fontSize = 14.8.sp,
                        lineHeight = 23.sp,
                        color = scheme.onBackground.copy(alpha = 0.86f),
                        textAlign = if (lesson.lang.rtl) TextAlign.End else TextAlign.Start,
                        modifier = Modifier.fillMaxWidth(),
                    )
                }
            }
        }
    }
}

private fun quranLabel(lang: LessonLang): String = when (lang) {
    LessonLang.ES -> "Corán"
    LessonLang.AR -> "القرآن"
}

private fun hadithLabel(lang: LessonLang): String = when (lang) {
    LessonLang.ES -> "Hadiz auténtico"
    LessonLang.AR -> "حديث صحيح"
}

/** Motor de voz compartido por la pantalla; se libera al salir. */
@Composable
private fun rememberLessonTts(): TextToSpeech? {
    val context = LocalContext.current
    var engine by remember { mutableStateOf<TextToSpeech?>(null) }
    DisposableEffect(context) {
        var created: TextToSpeech? = null
        created = TextToSpeech(context.applicationContext) { status ->
            if (status == TextToSpeech.SUCCESS) engine = created
        }
        onDispose {
            created?.stop()
            created?.shutdown()
            engine = null
        }
    }
    return engine
}

private fun speakWithTts(
    context: Context,
    engine: TextToSpeech?,
    text: String,
    lang: LessonLang,
) {
    if (engine == null) {
        Toast.makeText(context, lang.voicePreparing, Toast.LENGTH_SHORT).show()
        return
    }
    val locale = if (lang.rtl) Locale("ar") else Locale("es", "ES")
    val result = engine.setLanguage(locale)
    if (result == TextToSpeech.LANG_MISSING_DATA || result == TextToSpeech.LANG_NOT_SUPPORTED) {
        Toast.makeText(context, lang.voiceUnavailable, Toast.LENGTH_LONG).show()
        return
    }
    engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, "rich-lesson-block")
}
