package com.islam.paratodos.ui.screens

import androidx.compose.animation.animateColorAsState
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
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.GridItemSpan
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.itemsIndexed
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.DarkMode
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.Menu
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.CardTone
import com.islam.paratodos.ui.SectionDef
import com.islam.paratodos.ui.components.IslamicLogo
import com.islam.paratodos.ui.homeSections
import com.islam.paratodos.ui.theme.Navy
import com.islam.paratodos.ui.theme.Rose
import com.islam.paratodos.prayer.HomeClockSettings
import com.islam.paratodos.prayer.PrayerSettings
import com.islam.paratodos.prayer.PrayerTimesCalculator
import kotlinx.coroutines.delay
import java.time.Duration
import java.time.Instant
import java.time.LocalDateTime
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.util.Locale
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary

/**
 * Interfaz principal: barra superior con menú, logo, nombre de la app
 * y cambio de tema; imagen de la Kaaba; rejilla de ocho secciones.
 */
@Composable
fun HomeScreen(
    darkMode: Boolean,
    onToggleDark: () -> Unit,
    onOpenMenu: () -> Unit,
    onSectionSelected: (Int) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
    ) {
        HomeTopBar(
            darkMode = darkMode,
            onToggleDark = onToggleDark,
            onOpenMenu = onOpenMenu,
        )

        LazyVerticalGrid(
            columns = GridCells.Fixed(2),
            modifier = Modifier
                .weight(1f)
                .fillMaxWidth(),
            contentPadding = PaddingValues(
                start = 16.dp,
                end = 16.dp,
                top = 6.dp,
                bottom = 24.dp,
            ),
            horizontalArrangement = Arrangement.spacedBy(14.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            item(span = { GridItemSpan(maxLineSpan) }) {
                KaabaHeader()
            }
            val visible = homeSections.withIndex().filter { !it.value.hidden }
            itemsIndexed(
                visible,
                span = { pos, _ ->
                    if (visible.size % 2 == 1 && pos == visible.lastIndex) {
                        GridItemSpan(maxLineSpan)
                    } else {
                        GridItemSpan(1)
                    }
                },
            ) { _, (index, section) ->
                SectionCard(
                    section = section,
                    darkMode = darkMode,
                    onClick = { onSectionSelected(index) },
                )
            }
        }
    }
}

@Composable
private fun HomeTopBar(
    darkMode: Boolean,
    onToggleDark: () -> Unit,
    onOpenMenu: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme

    Row(
        modifier = Modifier
            .fillMaxWidth()
            .statusBarsPadding()
            .padding(horizontal = 8.dp, vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        IconButton(onClick = onOpenMenu) {
            Icon(
                imageVector = Icons.Rounded.Menu,
                contentDescription = stringResource(R.string.home_menu),
                tint = scheme.onBackground,
            )
        }

        Row(
            modifier = Modifier.weight(1f),
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically,
        ) {
            IslamicLogo(
                modifier = Modifier.size(34.dp),
                color = currentIconPrimary(),
                ringColor = currentIconPrimary().copy(alpha = 0.55f),
            )
            Spacer(modifier = Modifier.width(8.dp))
            Text(
                text = stringResource(R.string.app_name),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                letterSpacing = 0.3.sp,
                color = scheme.onBackground,
            )
        }

        IconButton(onClick = onToggleDark) {
            Icon(
                imageVector = if (darkMode) Icons.Rounded.LightMode else Icons.Rounded.DarkMode,
                contentDescription = stringResource(R.string.home_toggle_theme),
                tint = scheme.onBackground,
            )
        }
    }
}

/** Imagen de la Kaaba con reloj digital regresivo hacia la próxima oración. */
@Composable
private fun KaabaHeader() {
    val context = LocalContext.current
    var nowMillis by remember { mutableLongStateOf(System.currentTimeMillis()) }
    LaunchedEffect(Unit) {
        while (true) {
            delay(1_000)
            nowMillis = System.currentTimeMillis()
        }
    }
    val loc = PrayerSettings.location(context)
    val zone = remember(loc.zoneId) {
        runCatching { ZoneId.of(loc.zoneId) }.getOrDefault(ZoneId.systemDefault())
    }
    val now = LocalDateTime.ofInstant(Instant.ofEpochMilli(nowMillis), zone)
    val todayTimes = PrayerTimesCalculator.compute(
        now.toLocalDate(), loc.latitude, loc.longitude, zone, PrayerSettings.method(context),
    )
    val nextIdx = (0..4).firstOrNull { todayTimes.at(it).isAfter(now.toLocalTime()) }
    val nextDateTime = if (nextIdx != null) {
        todayTimes.at(nextIdx).atDate(now.toLocalDate())
    } else {
        val tomorrow = now.toLocalDate().plusDays(1)
        PrayerTimesCalculator.compute(
            tomorrow, loc.latitude, loc.longitude, zone, PrayerSettings.method(context),
        ).fajr.atDate(tomorrow)
    }
    val shownIdx = nextIdx ?: 0
    val remaining = Duration.between(now, nextDateTime).seconds.coerceAtLeast(0)
    val countdown = "%02d:%02d:%02d".format(remaining / 3600, (remaining % 3600) / 60, remaining % 60)
    val prayerName = stringResource(
        listOf(
            R.string.prayer_name_fajr, R.string.prayer_name_dhuhr, R.string.prayer_name_asr,
            R.string.prayer_name_maghrib, R.string.prayer_name_isha,
        )[shownIdx],
    )
    val locale = runCatching { context.resources.configuration.locales.get(0) ?: Locale.getDefault() }
        .getOrDefault(Locale.getDefault())
    val nextTimeText = nextDateTime.toLocalTime()
        .format(DateTimeFormatter.ofPattern("h:mm a", locale))

    val clockPalette = listOf(
        Color(0xFFFFD700), Color(0xFF34D399), Color(0xFF22D3EE),
        Color(0xFFF472B6), Color(0xFFFFFFFF), Color(0xFFFFB020),
    )
    var clockColorIdx by remember { mutableIntStateOf(0) }
    LaunchedEffect(Unit) {
        while (true) {
            delay(4_000)
            clockColorIdx = (clockColorIdx + 1) % clockPalette.size
        }
    }
    val clockColor by animateColorAsState(
        targetValue = clockPalette[clockColorIdx],
        animationSpec = tween(durationMillis = 1_600),
        label = "clockColor",
    )
    val clockBorderColor by animateColorAsState(
        targetValue = clockPalette[(clockColorIdx + 1) % clockPalette.size],
        animationSpec = tween(durationMillis = 1_600),
        label = "clockBorderColor",
    )
    val minuteClockColor by animateColorAsState(
        targetValue = clockPalette[(clockColorIdx + 1) % clockPalette.size],
        animationSpec = tween(durationMillis = 1_600),
        label = "clockMinuteColor",
    )
    val secondClockColor by animateColorAsState(
        targetValue = clockPalette[(clockColorIdx + 3) % clockPalette.size],
        animationSpec = tween(durationMillis = 1_600),
        label = "clockSecondColor",
    )
    val colonClockColor by animateColorAsState(
        targetValue = clockPalette[(clockColorIdx + 2) % clockPalette.size],
        animationSpec = tween(durationMillis = 1_600),
        label = "clockColonColor",
    )

    val theme = HomeClockSettings.theme(context)
    val position = HomeClockSettings.position(context)
    val bgPalettes = listOf(
        Color(0xFF06362E) to Color(0xFF0B5C4A),
        Color(0xFF101E4B) to Color(0xFF1E3A8A),
        Color(0xFF052E22) to Color(0xFF065F46),
        Color(0xFF3B0F2A) to Color(0xFF7C2D52),
        Color(0xFF2A1A08) to Color(0xFF6B4A12),
        Color(0xFF043B4E) to Color(0xFF0E7490),
    )
    var bgIdx by remember { mutableIntStateOf(0) }
    LaunchedEffect(Unit) {
        while (true) {
            delay(8_000)
            bgIdx = (bgIdx + 1) % bgPalettes.size
        }
    }
    val bgColor1 by animateColorAsState(
        targetValue = bgPalettes[bgIdx].first,
        animationSpec = tween(durationMillis = 2_000),
        label = "clockBg1",
    )
    val bgColor2 by animateColorAsState(
        targetValue = bgPalettes[bgIdx].second,
        animationSpec = tween(durationMillis = 2_000),
        label = "clockBg2",
    )
    val staticBg = when (theme) {
        3 -> Color(0xFF052E22) to Color(0xFF065F46)
        4 -> Color(0xFF101E4B) to Color(0xFF1E3A8A)
        else -> Color(0xFF3B0F2A) to Color(0xFF7C2D52)
    }

    Box(
        modifier = Modifier
            .fillMaxWidth()
            .height(190.dp)
            .clip(RoundedCornerShape(20.dp))
            .background(Color(0xFF0B3D2E))
            .border(
                2.dp,
                Brush.linearGradient(listOf(clockBorderColor, Color(0xFFC9A227), clockColor)),
                RoundedCornerShape(20.dp),
            ),
    ) {
        when (theme) {
            1 -> Image(
                painter = painterResource(R.drawable.clock_header_bg),
                contentDescription = null,
                modifier = Modifier.fillMaxSize(),
                contentScale = ContentScale.Crop,
            )
            2 -> Image(
                painter = painterResource(R.drawable.kaaba_header),
                contentDescription = null,
                modifier = Modifier.fillMaxSize(),
                contentScale = ContentScale.Crop,
            )
            else -> {
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(
                            Brush.verticalGradient(
                                if (theme == 0) listOf(bgColor1, bgColor2)
                                else listOf(staticBg.first, staticBg.second),
                            ),
                        ),
                )
                Canvas(modifier = Modifier.fillMaxSize()) {
                    val step = 44.dp.toPx()
                    var gx = step / 2f
                    while (gx < size.width) {
                        var gy = step / 2f
                        while (gy < size.height) {
                            drawCircle(
                                Color.White.copy(alpha = 0.07f), step * 0.36f, Offset(gx, gy),
                                style = Stroke(1.2.dp.toPx()),
                            )
                            drawCircle(Color(0xFFFFD700).copy(alpha = 0.10f), step * 0.10f, Offset(gx, gy))
                            gy += step
                        }
                        gx += step
                    }
                }
            }
        }

        when (position) {
            0 -> Box(
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(12.dp)
                    .size(168.dp)
                    .clip(CircleShape)
                    .background(Color.Black.copy(alpha = 0.55f))
                    .border(
                        3.dp,
                        Brush.linearGradient(listOf(clockBorderColor, Color(0xFFC9A227), clockColor)),
                        CircleShape,
                    ),
                contentAlignment = Alignment.Center,
            ) {
                Column(
                    horizontalAlignment = Alignment.CenterHorizontally,
                    modifier = Modifier.padding(horizontal = 12.dp),
                ) {
                    Text(
                        text = prayerName,
                        fontSize = 16.sp,
                        fontWeight = FontWeight.Bold,
                        color = Color(0xFFF3D27A),
                        maxLines = 1,
                    )
                    Text(
                        text = nextTimeText,
                        fontSize = 12.sp,
                        color = Color.White.copy(alpha = 0.85f),
                    )
                    Spacer(modifier = Modifier.height(4.dp))
                    DotMatrixCountdown(
                        text = countdown,
                        hourColor = clockColor,
                        minuteColor = minuteClockColor,
                        secondColor = secondClockColor,
                        colonColor = colonClockColor,
                    )
                }
            }
            1 -> Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                modifier = Modifier
                    .align(Alignment.Center)
                    .clip(RoundedCornerShape(18.dp))
                    .background(Color.Black.copy(alpha = 0.55f))
                    .padding(horizontal = 22.dp, vertical = 12.dp),
            ) {
                Text(
                    text = stringResource(R.string.prayer_times_next) + " · " + prayerName + " · " + nextTimeText,
                    fontSize = 15.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = Color(0xFFF3D27A),
                    maxLines = 1,
                )
                Spacer(modifier = Modifier.height(4.dp))
                DotMatrixCountdown(
                    text = countdown,
                    hourColor = clockColor,
                    minuteColor = minuteClockColor,
                    secondColor = secondClockColor,
                    colonColor = colonClockColor,
                )
            }
            else -> Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                modifier = Modifier
                    .align(Alignment.BottomCenter)
                    .fillMaxWidth()
                    .padding(10.dp)
                    .clip(RoundedCornerShape(18.dp))
                    .background(Color.Black.copy(alpha = 0.55f))
                    .padding(horizontal = 18.dp, vertical = 10.dp),
            ) {
                Text(
                    text = stringResource(R.string.prayer_times_next) + " · " + prayerName + " · " + nextTimeText,
                    fontSize = 15.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = Color(0xFFF3D27A),
                    maxLines = 1,
                )
                Spacer(modifier = Modifier.height(4.dp))
                DotMatrixCountdown(
                    text = countdown,
                    hourColor = clockColor,
                    minuteColor = minuteClockColor,
                    secondColor = secondClockColor,
                    colonColor = colonClockColor,
                )
            }
        }
    }
}

private val digitPatterns = mapOf(
    '0' to listOf("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1' to listOf("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2' to listOf("01110", "10001", "00001", "00010", "00100", "01000", "11111"),
    '3' to listOf("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4' to listOf("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5' to listOf("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6' to listOf("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7' to listOf("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8' to listOf("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9' to listOf("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
)

/** Reloj digital de puntos LED (estilo panel luminoso) para la cuenta regresiva. */
@Composable
private fun DotMatrixCountdown(
    text: String,
    hourColor: Color,
    minuteColor: Color,
    secondColor: Color,
    colonColor: Color,
) {
    val totalCols = 39f
    BoxWithConstraints(modifier = Modifier.fillMaxWidth()) {
        val unitDp = maxWidth / totalCols
        Canvas(
            modifier = Modifier
                .fillMaxWidth()
                .height(unitDp * 7f + 6.dp),
        ) {
            val unit = size.width / totalCols
            val topPad = (size.height - unit * 7f) / 2f
            var gx = unit * 0.25f
            while (gx < size.width) {
                var gy = unit * 0.25f
                while (gy < size.height) {
                    drawCircle(Color.White.copy(alpha = 0.055f), unit * 0.16f, Offset(gx, gy))
                    gy += unit * 0.5f
                }
                gx += unit * 0.5f
            }
            fun dot(col: Int, row: Int, color: Color) {
                val cx = unit * (col + 0.5f)
                val cy = topPad + unit * (row + 0.5f)
                drawCircle(color.copy(alpha = 0.30f), unit * 0.52f, Offset(cx, cy))
                drawCircle(color, unit * 0.34f, Offset(cx, cy))
            }
            var col = 0
            var digitOrdinal = 0
            text.forEach { ch ->
                if (ch == ':') {
                    dot(col, 1, colonColor)
                    dot(col, 5, colonColor)
                    col += 3
                } else {
                    val pattern = digitPatterns[ch]
                    val color = when (digitOrdinal / 2) {
                        0 -> hourColor
                        1 -> minuteColor
                        else -> secondColor
                    }
                    if (pattern != null) {
                        pattern.forEachIndexed { row, line ->
                            line.forEachIndexed { c, pixel ->
                                if (pixel == '1') dot(col + c, row, color)
                            }
                        }
                    }
                    digitOrdinal++
                    col += 6
                }
            }
        }
    }
}

/** Tarjeta de sección con efecto de pulsación suave. */
@Composable
private fun SectionCard(
    section: SectionDef,
    darkMode: Boolean,
    onClick: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(
        targetValue = if (pressed) 0.965f else 1f,
        animationSpec = tween(durationMillis = 150, easing = FastOutSlowInEasing),
        label = "sectionCardScale",
    )

    val container = when (section.tone) {
        CardTone.Pink -> if (darkMode) currentIconPrimary().copy(alpha = 0.18f) else currentIconPrimary().copy(alpha = 0.12f)
        CardTone.Blue -> if (darkMode) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f)
    }
    val iconColor = when (section.tone) {
        CardTone.Pink -> currentIconPrimary()
        CardTone.Blue -> currentIconSecondary()
    }

    Box(
        modifier = Modifier
            .fillMaxWidth()
            .graphicsLayer {
                scaleX = scale
                scaleY = scale
            }
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .clickable(
                interactionSource = interaction,
                indication = null,
                onClick = onClick,
            )
            .padding(horizontal = 10.dp, vertical = 18.dp),
        contentAlignment = Alignment.Center,
    ) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Icon(
                imageVector = section.icon,
                contentDescription = null,
                modifier = Modifier.size(34.dp),
                tint = iconColor,
            )
            Spacer(modifier = Modifier.height(10.dp))
            Text(
                text = stringResource(section.titleRes),
                textAlign = TextAlign.Center,
                fontSize = 15.sp,
                lineHeight = 20.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground,
            )
        }
    }
}
