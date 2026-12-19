package com.islam.paratodos.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.KeyboardArrowRight
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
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
import com.islam.paratodos.ui.homeSections
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary
import com.islam.paratodos.ui.latinDigits

/**
 * Pestaña «الدروس» / «Lecciones»: las quince ventanas educativas con su
 * contenido real y el progreso guardado, todo leído de los assets locales.
 */
@Composable
fun LessonsScreen(onOpenSection: (Int) -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    var completed by remember { mutableStateOf(ContentProgressStore.completedIds(context)) }
    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) {
                completed = ContentProgressStore.completedIds(context)
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
    }

    val windows = remember {
        homeSections.mapIndexedNotNull { index, section ->
            if (section.hidden) return@mapIndexedNotNull null
            val ids = LessonCatalog.ids(context, index)
            WindowRow(
                index = index,
                titleRes = section.titleRes,
                icon = section.icon,
                ids = ids,
            )
        }
    }
    val totalLessons = windows.sumOf { it.ids.size }

    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
        contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = 18.dp, bottom = 28.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        item(key = "header") {
            Column(modifier = Modifier.padding(horizontal = 4.dp, vertical = 6.dp)) {
                Text(
                    text = stringResource(R.string.nav_lessons),
                    fontSize = 24.sp,
                    fontWeight = FontWeight.Bold,
                    color = scheme.onBackground,
                )
                Spacer(modifier = Modifier.height(4.dp))
                Text(
                    text = stringResource(
                        R.string.lessons_windows_subtitle,
                        ContentDefaults.MAX_WINDOWS,
                        ContentDefaults.MAX_LESSONS,
                        totalLessons,
                    ),
                    fontSize = 13.sp,
                    color = scheme.onBackground.copy(alpha = 0.65f),
                )
            }
        }
        itemsIndexed(windows, key = { _, item -> item.index }) { _, item ->
            val done = item.ids.count { it in completed }
            WindowRowCard(
                item = item,
                done = done,
                onClick = { onOpenSection(item.index) },
            )
        }
    }
}

private data class WindowRow(
    val index: Int,
    val titleRes: Int,
    val icon: androidx.compose.ui.graphics.vector.ImageVector,
    val ids: List<String>,
)

@Composable
private fun WindowRowCard(item: WindowRow, done: Int, onClick: () -> Unit) {
    val scheme = MaterialTheme.colorScheme
    val total = item.ids.size
    val progress = if (total == 0) 0f else done.toFloat() / total
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(18.dp))
            .background(scheme.surfaceVariant)
            .clickable(onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(
            modifier = Modifier
                .size(42.dp)
                .background(currentIconPrimary().copy(alpha = 0.14f), CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Icon(
                imageVector = item.icon,
                contentDescription = null,
                tint = currentIconPrimary(),
                modifier = Modifier.size(22.dp),
            )
        }
        Spacer(modifier = Modifier.width(12.dp))
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = stringResource(item.titleRes),
                fontSize = 15.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
            Spacer(modifier = Modifier.height(4.dp))
            Text(
                text = if (total == 0) {
                    stringResource(R.string.lessons_window_empty)
                } else {
                    stringResource(R.string.lessons_progress, done, total).latinDigits()
                },
                fontSize = 12.sp,
                color = scheme.onBackground.copy(alpha = 0.65f),
            )
            if (total > 0) {
                Spacer(modifier = Modifier.height(6.dp))
                LinearProgressIndicator(
                    progress = { progress },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(5.dp)
                        .clip(RoundedCornerShape(5.dp)),
                    color = currentIconSecondary(),
                    trackColor = currentIconPrimary().copy(alpha = 0.18f),
                )
            }
        }
        Spacer(modifier = Modifier.width(8.dp))
        Icon(
            imageVector = Icons.Rounded.KeyboardArrowRight,
            contentDescription = null,
            tint = scheme.onBackground.copy(alpha = 0.45f),
        )
    }
}
