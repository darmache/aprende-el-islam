package com.islam.paratodos.ui.screens

import androidx.annotation.DrawableRes
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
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
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.CardTone
import com.islam.paratodos.ui.LessonDef
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.components.IconBadge3D
import com.islam.paratodos.ui.theme.Rose
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary

/**
 * Sección «¿Qué es el Islam?»: imagen islámica, indicador de progreso
 * y las diez lecciones en tarjetas rosa y azul claro.
 */
@Composable
fun SectionScreen(
    sectionIndex: Int,
    title: String,
    @DrawableRes headerImage: Int,
    lessons: List<LessonDef>,
    icons: List<ImageVector>,
    onBack: () -> Unit,
    onOpenLesson: (Int) -> Unit,
) {
    LessonsListScreen(
        sectionIndex = sectionIndex,
        title = title,
        headerImage = headerImage,
        lessonTitles = lessons.map { it.title },
        icons = icons,
        onBack = onBack,
        onOpenLesson = onOpenLesson,
    )
}

/**
 * Listado reutilizable de lecciones de una sección: cabecera con imagen,
 * tarjeta de progreso y filas alternas rosa/azul. Lo usan tanto las
 * secciones clásicas como la sección de lecciones extensas.
 */
@Composable
fun LessonsListScreen(
    sectionIndex: Int,
    title: String,
    @DrawableRes headerImage: Int,
    lessonTitles: List<String>,
    icons: List<ImageVector>,
    onBack: () -> Unit,
    onOpenLesson: (Int) -> Unit,
    headerContent: (@Composable () -> Unit)? = null,
) {
    val context = androidx.compose.ui.platform.LocalContext.current
    val scheme = MaterialTheme.colorScheme
    var completedIds by remember {
        mutableStateOf(LessonStore.completed(context, sectionIndex))
    }

    val total = lessonTitles.size
    val validIds = lessonTitles.indices.map { i -> LessonStore.lessonId(sectionIndex, i) }.toSet()
    val done = completedIds.count { it in validIds }
    val progress = if (total == 0) 0f else done.toFloat() / total

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
    ) {
        // Barra superior con el botón de regreso a la interfaz principal.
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
                SectionHeaderImage(headerImage = headerImage)
            }
            headerContent?.let { extra ->
                item(key = "headerExtra") { extra() }
            }
            item(key = "progress") {
                ProgressCard(progress = progress, done = done, total = total)
            }
            items(total, key = { it }) { index ->
                LessonRow(
                    index = index,
                    title = lessonTitles[index],
                    icon = icons.getOrElse(index % icons.size) { icons.first() },
                    completed = LessonStore.lessonId(sectionIndex, index) in completedIds,
                    onClick = { onOpenLesson(index) },
                )
            }
        }
    }
}

@Composable
private fun SectionHeaderImage(@DrawableRes headerImage: Int) {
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
private fun ProgressCard(progress: Float, done: Int, total: Int) {
    val scheme = MaterialTheme.colorScheme
    val isDark = scheme.background.luminance() < 0.5f
    val container = if (isDark) currentIconPrimary().copy(alpha = 0.16f) else currentIconPrimary().copy(alpha = 0.12f)

    Box(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .padding(16.dp),
    ) {
        Column {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = stringResource(R.string.section_progress),
                    fontWeight = FontWeight.Bold,
                    fontSize = 15.sp,
                    color = scheme.onBackground,
                )
                Spacer(modifier = Modifier.weight(1f))
                Text(
                    text = "${(progress * 100).toInt()}%",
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
                text = stringResource(R.string.lessons_progress, done, total),
                fontSize = 13.sp,
                color = scheme.onBackground.copy(alpha = 0.72f),
            )
        }
    }
}

@Composable
private fun LessonRow(
    index: Int,
    title: String,
    icon: ImageVector,
    completed: Boolean,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val isDark = scheme.background.luminance() < 0.5f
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
        label = "lessonRowScale",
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
        IconBadge3D(
            icon = icon,
            tone = tone,
            size = androidx.compose.ui.unit.Dp(46f),
        )
        Spacer(modifier = Modifier.width(12.dp))
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = stringResource(R.string.lesson_number, index + 1),
                fontSize = 11.sp,
                fontWeight = FontWeight.SemiBold,
                letterSpacing = 0.6.sp,
                color = if (isDark) currentIconSecondary() else currentIconPrimary(),
            )
            Spacer(modifier = Modifier.height(3.dp))
            Text(
                text = title,
                fontSize = 15.sp,
                lineHeight = 20.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground,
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
