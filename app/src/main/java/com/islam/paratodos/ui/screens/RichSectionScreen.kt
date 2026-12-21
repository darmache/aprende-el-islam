package com.islam.paratodos.ui.screens

import androidx.annotation.DrawableRes
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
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
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.KeyboardArrowRight
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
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
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import com.islam.paratodos.R
import com.islam.paratodos.content.ContentDefaults
import com.islam.paratodos.content.ContentProgressStore
import com.islam.paratodos.content.LessonCatalog
import com.islam.paratodos.ui.CardTone
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.components.NumberBadge3D
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.lessons.LessonTitle
import com.islam.paratodos.ui.theme.Rose
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary
import com.islam.paratodos.ui.latinDigits

/**
 * Listado de la sección «¿Qué es el Islam?» con las 150 lecciones
 * extensas. Mantiene el diseño de tarjetas rosa/azul y añade un
 * selector de idioma (español o árabe) para el contenido.
 */
@Composable
fun RichSectionScreen(
    sectionIndex: Int,
    title: String,
    @DrawableRes headerImage: Int,
    icons: List<ImageVector>,
    onBack: () -> Unit,
    onOpenLesson: (Int) -> Unit,
    onOpenQuranReader: () -> Unit = {},
) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val isDark = scheme.background.luminance() < 0.5f

    var lang by remember { mutableStateOf(LessonStore.lessonLanguage(context)) }
    var showZakat by remember { mutableStateOf(false) }
    val titles: List<LessonTitle> = remember(lang, sectionIndex) {
        LessonCatalog.titles(context, lang, sectionIndex)
    }
    val newIds = remember(sectionIndex) { LessonCatalog.ids(context, sectionIndex).toSet() }

    var completedIds by remember {
        mutableStateOf(LessonStore.completed(context, sectionIndex))
    }
    var contentCompleted by remember {
        mutableStateOf(ContentProgressStore.completedIds(context))
    }
    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) {
                completedIds = LessonStore.completed(context, sectionIndex)
                contentCompleted = ContentProgressStore.completedIds(context)
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
    }

    // Retira el progreso de lecciones que ya no existen en esta ventana.
    LaunchedEffect(sectionIndex) {
        if (newIds.isNotEmpty()) LessonCatalog.pruneProgress(context, sectionIndex)
    }

    val total = titles.size
    val done = titles.count { item ->
        if (item.id.isNotBlank()) {
            item.id in contentCompleted
        } else {
            LessonStore.lessonId(sectionIndex, item.number - 1) in completedIds
        }
    }
    val progress = if (total == 0) 0f else done.toFloat() / total

    // Si la sección se ha vaciado, se borran los favoritos y el progreso que
    // apuntaban a las lecciones retiradas (no pueden volver a mostrarse).
    LaunchedEffect(total) {
        if (total == 0) {
            LessonStore.clearSectionProgress(context, sectionIndex)
            completedIds = emptySet()
        }
    }

    if (showZakat) {
        ZakatCalculatorScreen(langAr = lang == com.islam.paratodos.ui.lessons.LessonLang.AR, onBack = { showZakat = false })
        return
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
    ) {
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
                text = title,
                fontWeight = FontWeight.Bold,
                fontSize = 17.sp,
                color = scheme.onBackground,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
        }

        LazyColumn(
            modifier = Modifier.fillMaxSize(),
            contentPadding = PaddingValues(
                start = 16.dp,
                end = 16.dp,
                top = 6.dp,
                bottom = 28.dp,
            ),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item(key = "header") {
                RichHeaderImage(headerImage = headerImage)
            }
            item(key = "language") {
                LanguageSelector(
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
            item(key = "progress") {
                RichProgressCard(
                    progress = progress,
                    done = done,
                    available = total,
                    isDark = isDark,
                )
            }
            if (total == 0) {
                item(key = "empty-lessons") {
                    Text(
                        text = "قريبًا، سيتم إضافة دروس جديدة",
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(vertical = 24.dp),
                        fontSize = 16.sp,
                        fontWeight = FontWeight.Normal,
                        color = MaterialTheme.colorScheme.onBackground.copy(alpha = 0.7f),
                        textAlign = TextAlign.Center,
                    )
                }
            }
            if (sectionIndex == 5) {
                item(key = "quran-reader") {
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(20.dp))
                            .background(currentIconPrimary())
                            .clickable { onOpenQuranReader() }
                            .padding(16.dp),
                    ) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text(
                                "📖",
                                fontSize = 22.sp,
                            )
                            Spacer(modifier = Modifier.width(12.dp))
                            Column(Modifier.weight(1f)) {
                                Text(
                                    "Abrir el mushaf completo",
                                    fontSize = 16.sp,
                                    fontWeight = FontWeight.Bold,
                                    color = Color.White,
                                )
                                Spacer(modifier = Modifier.height(2.dp))
                                Text(
                                    "المصحف الكامل · audio por verso y por sura, traducción y pronunciación",
                                    fontSize = 12.sp,
                                    color = Color.White.copy(alpha = 0.85f),
                                )
                            }
                            Text("›", fontSize = 22.sp, color = Color.White)
                        }
                    }
                }
            }
            if (sectionIndex == 19) {
                item(key = "zakat-calc") {
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(20.dp))
                            .background(currentIconPrimary())
                            .clickable { showZakat = true }
                            .padding(16.dp),
                    ) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Text(
                                    text = stringResource(R.string.zakat_open),
                                    fontSize = 16.sp,
                                    fontWeight = FontWeight.Bold,
                                    color = Color.White,
                                )
                            }
                            Text("›", fontSize = 22.sp, color = Color.White)
                        }
                    }
                }
            }
            items(titles, key = { it.number }) { item ->
                RichLessonRow(
                    index = item.number - 1,
                    title = item.title,
                    lang = lang,
                    completed = if (item.id.isNotBlank()) {
                        item.id in contentCompleted
                    } else {
                        LessonStore.lessonId(sectionIndex, item.number - 1) in completedIds
                    },
                    isDark = isDark,
                    onClick = { onOpenLesson(item.number - 1) },
                )
            }
        }
    }
}

@Composable
private fun RichHeaderImage(@DrawableRes headerImage: Int) {
    Box(
        modifier = Modifier
            .fillMaxWidth()
            .height(160.dp)
            .clip(RoundedCornerShape(20.dp)),
    ) {
        Image(
            painter = painterResource(headerImage),
            contentDescription = null,
            modifier = Modifier.fillMaxSize(),
            contentScale = ContentScale.Crop,
        )
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(
                    Brush.verticalGradient(
                        listOf(Color.Transparent, Color.Black.copy(alpha = 0.30f)),
                    ),
                ),
        )
    }
}

@Composable
private fun LanguageSelector(
    selected: LessonLang,
    isDark: Boolean,
    onSelect: (LessonLang) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(
            text = stringResource(R.string.lesson_language),
            fontSize = 12.5.sp,
            fontWeight = FontWeight.SemiBold,
            color = scheme.onBackground.copy(alpha = 0.70f),
        )
        Spacer(modifier = Modifier.width(2.dp))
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
                    .padding(horizontal = 16.dp, vertical = 7.dp),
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
private fun RichProgressCard(
    progress: Float,
    done: Int,
    available: Int,
    isDark: Boolean,
) {
    val scheme = MaterialTheme.colorScheme
    val container = if (isDark) currentIconPrimary().copy(alpha = 0.16f) else currentIconPrimary().copy(alpha = 0.12f)

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .padding(16.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = stringResource(R.string.section_progress),
                fontWeight = FontWeight.Bold,
                fontSize = 15.sp,
                color = scheme.onBackground,
            )
            Spacer(modifier = Modifier.weight(1f))
            Text(
                text = "${(progress * 100).toInt()}%".latinDigits(),
                fontWeight = FontWeight.Bold,
                fontSize = 15.sp,
                color = currentIconPrimary(),
            )
        }
        Spacer(modifier = Modifier.height(10.dp))
        LinearProgressIndicator(
            progress = { progress },
            modifier = Modifier
                .fillMaxWidth()
                .height(8.dp)
                .clip(RoundedCornerShape(8.dp)),
            color = currentIconPrimary(),
            trackColor = currentIconPrimary().copy(alpha = 0.20f),
        )
        Spacer(modifier = Modifier.height(8.dp))
        Text(
            text = stringResource(R.string.lessons_progress, done, available).latinDigits(),
            fontSize = 13.sp,
            color = scheme.onBackground.copy(alpha = 0.72f),
        )
        if (available > 0) {
            Spacer(modifier = Modifier.height(3.dp))
            Text(
                text = stringResource(R.string.lessons_plan, available, ContentDefaults.MAX_LESSONS_PER_WINDOW).latinDigits(),
                fontSize = 12.sp,
                color = scheme.onBackground.copy(alpha = 0.60f),
            )
        }
    }
}

@Composable
private fun RichLessonRow(
    index: Int,
    title: String,
    lang: LessonLang,
    completed: Boolean,
    isDark: Boolean,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val tone = if (index % 2 == 0) CardTone.Pink else CardTone.Blue
    val container = when (tone) {
        CardTone.Pink -> if (isDark) currentIconPrimary().copy(alpha = 0.16f) else currentIconPrimary().copy(alpha = 0.12f)
        CardTone.Blue -> if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f)
    }

    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(
        targetValue = if (pressed) 0.97f else 1f,
        animationSpec = tween(durationMillis = 150, easing = FastOutSlowInEasing),
        label = "richLessonRowScale",
    )

    Row(
        modifier = Modifier
            .fillMaxWidth()
            .graphicsLayer {
                scaleX = scale
                scaleY = scale
            }
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .clickable(interactionSource = interaction, indication = null, onClick = onClick)
            .padding(14.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        NumberBadge3D(
            number = index + 1,
            tone = tone,
            size = androidx.compose.ui.unit.Dp(46f),
        )
        Spacer(modifier = Modifier.width(12.dp))
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = "${lang.lessonWord} ${(index + 1).toString().padStart(3, '0')}",
                fontSize = 11.sp,
                fontWeight = FontWeight.SemiBold,
                letterSpacing = 0.6.sp,
                color = if (isDark) currentIconSecondary() else currentIconPrimary(),
                textAlign = if (lang.rtl) TextAlign.End else TextAlign.Start,
                modifier = Modifier.fillMaxWidth(),
            )
            Spacer(modifier = Modifier.height(3.dp))
            Text(
                text = title,
                fontSize = 15.sp,
                lineHeight = 20.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground,
                textAlign = if (lang.rtl) TextAlign.End else TextAlign.Start,
                modifier = Modifier.fillMaxWidth(),
            )
        }
        Spacer(modifier = Modifier.width(8.dp))
        if (completed) {
            Icon(
                imageVector = Icons.Rounded.CheckCircle,
                contentDescription = stringResource(R.string.action_completed),
                modifier = Modifier.size(22.dp),
                tint = Color(0xFF10B981),
            )
        } else {
            Icon(
                imageVector = Icons.Rounded.KeyboardArrowRight,
                contentDescription = null,
                modifier = Modifier.size(24.dp),
                tint = scheme.onBackground.copy(alpha = 0.45f),
            )
        }
    }
}
