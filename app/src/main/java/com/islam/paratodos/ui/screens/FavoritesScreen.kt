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
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Favorite
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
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
import com.islam.paratodos.content.ContentProgressStore
import com.islam.paratodos.content.LessonCatalog
import com.islam.paratodos.content.SavedLesson
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.latinDigits

/**
 * Pestaña «المفضلة» / «Favoritos»: las lecciones marcadas con el corazón.
 * El estado se guarda por el id único de la lección y se lee sin conexión.
 */
@Composable
fun FavoritesScreen(onOpenLesson: (sectionIndex: Int, lessonIndex: Int) -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val lang = remember { LessonStore.lessonLanguage(context) }
    var favorites by remember { mutableStateOf(LessonCatalog.favorites(context, lang)) }

    fun reload() {
        favorites = LessonCatalog.favorites(context, lang)
    }

    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) reload()
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
    }

    if (favorites.isEmpty()) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .background(scheme.background)
                .padding(28.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center,
        ) {
            Box(
                modifier = Modifier
                    .size(84.dp)
                    .background(currentIconPrimary().copy(alpha = 0.14f), CircleShape),
                contentAlignment = Alignment.Center,
            ) {
                Icon(
                    imageVector = Icons.Rounded.Favorite,
                    contentDescription = null,
                    tint = currentIconPrimary(),
                    modifier = Modifier.size(38.dp),
                )
            }
            Spacer(modifier = Modifier.height(16.dp))
            Text(
                text = stringResource(R.string.favorites_empty),
                fontSize = 15.sp,
                color = scheme.onBackground.copy(alpha = 0.7f),
            )
        }
        return
    }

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
                    text = stringResource(R.string.nav_favorites),
                    fontSize = 24.sp,
                    fontWeight = FontWeight.Bold,
                    color = scheme.onBackground,
                )
                Spacer(modifier = Modifier.height(4.dp))
                Text(
                    text = stringResource(R.string.favorites_count, favorites.size).latinDigits(),
                    fontSize = 13.sp,
                    color = scheme.onBackground.copy(alpha = 0.65f),
                )
            }
        }
        items(favorites, key = { it.id }) { item ->
            FavoriteRow(
                item = item,
                onClick = {
                    item.sectionIndex?.let { section ->
                        onOpenLesson(section, item.position - 1)
                    }
                },
                onRemove = {
                    ContentProgressStore.toggleFavorite(context, item.id)
                    reload()
                },
            )
        }
    }
}

@Composable
private fun FavoriteRow(item: SavedLesson, onClick: () -> Unit, onRemove: () -> Unit) {
    val scheme = MaterialTheme.colorScheme
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(18.dp))
            .background(scheme.surfaceVariant)
            .clickable(onClick = onClick)
            .padding(start = 14.dp, end = 4.dp, top = 12.dp, bottom = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = item.windowTitle,
                fontSize = 11.5.sp,
                fontWeight = FontWeight.SemiBold,
                color = currentIconPrimary(),
            )
            Spacer(modifier = Modifier.height(3.dp))
            Text(
                text = item.title,
                fontSize = 15.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.onBackground,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
            Spacer(modifier = Modifier.height(3.dp))
            Text(
                text = stringResource(R.string.favorite_lesson_number, item.number).latinDigits(),
                fontSize = 12.sp,
                color = scheme.onBackground.copy(alpha = 0.65f),
            )
        }
        IconButton(onClick = onRemove) {
            Icon(
                imageVector = Icons.Rounded.Favorite,
                contentDescription = stringResource(R.string.favorites_remove),
                tint = currentIconPrimary(),
            )
        }
    }
}
