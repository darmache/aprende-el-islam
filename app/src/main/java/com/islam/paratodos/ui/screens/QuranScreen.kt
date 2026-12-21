package com.islam.paratodos.ui.screens

import android.content.Context
import android.media.MediaPlayer
import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.border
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
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Download
import androidx.compose.material.icons.rounded.Pause
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Repeat
import androidx.compose.material.icons.rounded.Stop
import androidx.compose.material3.CircularProgressIndicator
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
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import com.islam.paratodos.R
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.ui.theme.Rose
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import com.islam.paratodos.ui.theme.currentIconPrimary

data class QuranAyah(val n: Int, val g: Int = 0, val ar: String, val tr: String, val es: String)
data class QuranSurah(
    val n: Int,
    val nameAr: String,
    val nameEn: String,
    val rev: String,
    val ayahs: List<QuranAyah>,
)

object QuranRepository {
    @Volatile private var cache: List<QuranSurah>? = null

    suspend fun load(context: Context): List<QuranSurah> {
        cache?.let { return it }
        return withContext(Dispatchers.IO) {
            cache?.let { return@withContext it }
            val raw = context.assets.open("quran/quran.json").bufferedReader().use { it.readText() }
            val root = JSONObject(raw)
            val arr = root.getJSONArray("surahs")
            val list = ArrayList<QuranSurah>(arr.length())
            for (i in 0 until arr.length()) {
                val s = arr.getJSONObject(i)
                val aa = s.getJSONArray("ayahs")
                val ayahs = ArrayList<QuranAyah>(aa.length())
                for (j in 0 until aa.length()) {
                    val a = aa.getJSONObject(j)
                    ayahs.add(
                        QuranAyah(
                            n = a.optInt("n", j + 1),
                            g = a.optInt("g", 0),
                            ar = a.optString("ar"),
                            tr = a.optString("tr"),
                            es = a.optString("es"),
                        )
                    )
                }
                list.add(
                    QuranSurah(
                        n = s.optInt("n", i + 1),
                        nameAr = s.optString("name_ar"),
                        nameEn = s.optString("name_en"),
                        rev = s.optString("rev"),
                        ayahs = ayahs,
                    )
                )
            }
            cache = list
            list
        }
    }
}

class QuranAudio(private val context: Context) {
    private var player: MediaPlayer? = null
    private var remaining = 1
    var currentKey: String? = null
    var onState: ((String?) -> Unit)? = null
    private val scope = kotlinx.coroutines.CoroutineScope(Dispatchers.IO)

    fun ayahUrl(globalAyah: Int): String =
        "https://cdn.islamic.network/quran/audio/128/ar.alafasy/$globalAyah.mp3"

    fun surahUrl(surah: Int): String =
        "https://cdn.islamic.network/quran/audio-surah/128/ar.alafasy/$surah.mp3"

    private fun downloadTo(url: String, dest: File) {
        if (dest.exists() && dest.length() > 0) return
        dest.parentFile?.mkdirs()
        val conn = (URL(url).openConnection() as HttpURLConnection).apply {
            connectTimeout = 30000
            readTimeout = 60000
            instanceFollowRedirects = true
        }
        try {
            conn.inputStream.use { input ->
                dest.outputStream().use { output -> input.copyTo(output) }
            }
        } finally {
            conn.disconnect()
        }
    }

    fun ayahFile(surah: Int, ayah: Int): File =
        File(File(context.cacheDir, "quran_audio"), "%03d%03d.mp3".format(surah, ayah))

    fun play(key: String, url: String, repeats: Int, localFile: File? = null) {
        stopInternal()
        currentKey = key
        remaining = repeats.coerceAtLeast(1)
        onState?.invoke(key)
        scope.launch {
            try {
                val file = if (localFile != null) { downloadTo(url, localFile); localFile } else ayahFileFromUrl(url)
                withContext(Dispatchers.Main) { startFile(file) }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    onState?.invoke(null)
                    Toast.makeText(context, "Sin conexión para el audio", Toast.LENGTH_SHORT).show()
                }
            }
        }
    }

    private fun ayahFileFromUrl(url: String): File {
        val name = url.substringAfterLast('/').substringBefore('?')
        val f = File(File(context.cacheDir, "quran_audio"), name)
        downloadTo(url, f)
        return f
    }

    private fun startFile(file: File) {
        try {
            val mp = MediaPlayer()
            mp.setDataSource(file.absolutePath)
            mp.setOnCompletionListener {
                if (remaining > 1) {
                    remaining--
                    it.seekTo(0)
                    it.start()
                } else {
                    stopInternal()
                }
            }
            mp.setOnErrorListener { _, _, _ ->
                stopInternal()
                Toast.makeText(context, "Error al reproducir el audio", Toast.LENGTH_SHORT).show()
                true
            }
            mp.prepare()
            mp.start()
            player = mp
        } catch (e: Exception) {
            stopInternal()
            Toast.makeText(context, "Error al reproducir el audio", Toast.LENGTH_SHORT).show()
        }
    }

    fun stop() = stopInternal()

    private fun stopInternal() {
        try { player?.stop() } catch (_: Exception) {}
        try { player?.release() } catch (_: Exception) {}
        player = null
        currentKey = null
        onState?.invoke(null)
    }

    fun release() {
        stopInternal()
        onState = null
    }

    suspend fun downloadAyah(surah: Int, ayah: Int, globalAyah: Int): File = withContext(Dispatchers.IO) {
        val f = ayahFile(surah, ayah)
        downloadTo(ayahUrl(globalAyah), f)
        f
    }

    suspend fun downloadSurah(surah: Int): File = withContext(Dispatchers.IO) {
        val dir = File(context.getExternalFilesDir(null), "Quran")
        dir.mkdirs()
        val f = File(dir, "surah-%03d.mp3".format(surah))
        downloadTo(surahUrl(surah), f)
        f
    }
}

@Composable
private fun SmallSwitch(checked: Boolean, onCheckedChange: (Boolean) -> Unit) {
    Box(
        Modifier.size(width = 34.dp, height = 20.dp).clip(RoundedCornerShape(50))
            .background(if (checked) currentIconPrimary() else MaterialTheme.colorScheme.outline.copy(alpha = 0.45f))
            .clickable { onCheckedChange(!checked) }.padding(2.dp),
        contentAlignment = if (checked) Alignment.CenterEnd else Alignment.CenterStart,
    ) {
        Box(Modifier.size(16.dp).clip(RoundedCornerShape(50)).background(Color.White))
    }
}

@Composable
fun QuranReaderScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val scope = rememberCoroutineScope()
    var surahs by remember { mutableStateOf<List<QuranSurah>>(emptyList()) }
    var selected by remember { mutableStateOf(0) }
    var showTr by remember { mutableStateOf(true) }
    var transMode by remember { mutableStateOf("es") }
    var repeatAyah by remember { mutableStateOf(1) }
    var repeatSurah by remember { mutableStateOf(false) }
    var memorizeMode by remember { mutableStateOf(false) }
    var revealed by remember(selected) { mutableStateOf(emptySet<Int>()) }
    var playingKey by remember { mutableStateOf<String?>(null) }
    var downloading by remember { mutableStateOf<String?>(null) }
    val audio = remember { QuranAudio(context.applicationContext) }

    LaunchedEffect(Unit) {
        audio.onState = { playingKey = it }
        surahs = QuranRepository.load(context)
    }
    DisposableEffect(Unit) { onDispose { audio.release() } }

    val surah = surahs.getOrNull(selected)
    if (surah == null) {
        Box(Modifier.fillMaxSize().background(scheme.background), contentAlignment = Alignment.Center) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                CircularProgressIndicator(color = currentIconPrimary())
                Spacer(Modifier.height(12.dp))
                Text("Cargando el Corán…", color = scheme.onBackground)
            }
        }
        return
    }

    fun ayahKey(a: Int) = "a${selected + 1}_$a"
    val surahKey = "s${selected + 1}"

    Column(Modifier.fillMaxSize().background(scheme.background)) {
        Row(
            Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 4.dp, vertical = 1.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            IconButton(onClick = { audio.stop(); onBack() }, modifier = Modifier.size(32.dp)) {
                Icon(Icons.Rounded.ArrowBack, contentDescription = "Volver", tint = scheme.onBackground, modifier = Modifier.size(19.dp))
            }
            Text(
                "المصحف الكامل · El Corán completo",
                fontWeight = FontWeight.Bold, fontSize = 13.sp, color = scheme.onBackground,
                maxLines = 1, modifier = Modifier.weight(1f),
            )
            if (playingKey != null) {
                IconButton(onClick = { audio.stop() }, modifier = Modifier.size(32.dp)) {
                    Icon(Icons.Rounded.Stop, contentDescription = "Detener", tint = currentIconPrimary(), modifier = Modifier.size(18.dp))
                }
            }
        }

        LazyRow(
            Modifier.fillMaxWidth().padding(horizontal = 8.dp, vertical = 1.dp),
            horizontalArrangement = Arrangement.spacedBy(5.dp),
        ) {
            itemsIndexed(surahs) { idx, s ->
                val active = idx == selected
                Box(
                    Modifier.clip(RoundedCornerShape(50))
                        .background(if (active) currentIconPrimary() else scheme.surface)
                        .border(1.2.dp, if (active) currentIconPrimary() else scheme.outline.copy(alpha = 0.45f), RoundedCornerShape(50))
                        .clickable { audio.stop(); selected = idx }
                        .padding(horizontal = 7.dp, vertical = 3.dp),
                ) {
                    Text(
                        "${s.n}. ${s.nameEn.ifBlank { s.nameAr }}",
                        color = if (active) Color.White else scheme.onBackground,
                        fontSize = 11.sp,
                        fontWeight = FontWeight.SemiBold,
                        maxLines = 1,
                    )
                }
            }
        }

        Column(
            Modifier.fillMaxWidth().padding(horizontal = 10.dp, vertical = 1.dp)
                .clip(RoundedCornerShape(10.dp)).background(scheme.surface).padding(horizontal = 6.dp, vertical = 4.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(5.dp)) {
                Text("Traducción:", fontSize = 11.sp, fontWeight = FontWeight.Bold, color = scheme.onBackground)
                listOf("es" to "Español", "none" to "—").forEach { (code, label) ->
                    val active = transMode == code
                    Box(
                        Modifier.clip(RoundedCornerShape(50))
                            .background(if (active) currentIconPrimary() else Color.Transparent)
                            .border(1.dp, if (active) currentIconPrimary() else scheme.outline.copy(alpha = 0.4f), RoundedCornerShape(50))
                            .clickable { transMode = code }
                            .padding(horizontal = 7.dp, vertical = 2.dp),
                    ) {
                        Text(label, fontSize = 11.sp, color = if (active) Color.White else scheme.onBackground, maxLines = 1)
                    }
                }
            }
            Spacer(Modifier.height(2.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("Pronunciación (transliteración latina)", fontSize = 11.sp, color = scheme.onBackground, modifier = Modifier.weight(1f), maxLines = 1)
                SmallSwitch(checked = showTr, onCheckedChange = { showTr = it })
            }
            Spacer(Modifier.height(1.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(stringResource(R.string.quran_memorize_mode), fontSize = 11.sp, color = scheme.onBackground, modifier = Modifier.weight(1f), maxLines = 1)
                SmallSwitch(checked = memorizeMode, onCheckedChange = { memorizeMode = it })
            }
            if (memorizeMode) {
                Text(stringResource(R.string.quran_memorize_hint), fontSize = 10.5.sp, color = currentIconPrimary())
            }
            Spacer(Modifier.height(1.dp))
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                Icon(Icons.Rounded.Repeat, contentDescription = null, tint = currentIconPrimary(), modifier = Modifier.size(14.dp))
                Text("Repetir verso:", fontSize = 11.sp, color = scheme.onBackground)
                listOf(1, 3, 5, 10).forEach { r ->
                    val active = repeatAyah == r
                    Box(
                        Modifier.clip(RoundedCornerShape(50))
                            .background(if (active) currentIconPrimary() else Color.Transparent)
                            .border(1.dp, if (active) currentIconPrimary() else scheme.outline.copy(alpha = 0.4f), RoundedCornerShape(50))
                            .clickable { repeatAyah = r }
                            .padding(horizontal = 6.dp, vertical = 2.dp),
                    ) {
                        Text("×$r", fontSize = 11.sp, color = if (active) Color.White else scheme.onBackground)
                    }
                }
            }
        }

        Column(Modifier.fillMaxWidth().padding(horizontal = 10.dp, vertical = 1.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Row(
                Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(6.dp),
            ) {
                Text("سُورَةُ ${surah.nameAr}", fontSize = 20.sp, fontWeight = FontWeight.Bold, color = scheme.onBackground, textAlign = TextAlign.Center, maxLines = 1, modifier = Modifier.weight(1f))
                Text("${surah.nameEn} · ${surah.rev} · ${surah.ayahs.size} versículos", fontSize = 11.sp, color = scheme.onBackground.copy(alpha = 0.65f), maxLines = 1)
            }
            if (surah.n != 1 && surah.n != 9) {
                Text("بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ", fontSize = 24.sp, fontWeight = FontWeight.Medium, color = scheme.onBackground, textAlign = TextAlign.Center, modifier = Modifier.padding(top = 2.dp))
            }
            Row(Modifier.fillMaxWidth().padding(top = 2.dp), horizontalArrangement = Arrangement.spacedBy(6.dp), verticalAlignment = Alignment.CenterVertically) {
                val playingSurah = playingKey == surahKey
                Box(
                    Modifier.weight(1f).clip(RoundedCornerShape(50)).background(currentIconPrimary())
                        .clickable {
                            if (playingSurah) audio.stop()
                            else audio.play(surahKey, audio.surahUrl(surah.n), if (repeatSurah) 3 else 1)
                        }
                        .padding(horizontal = 10.dp, vertical = 4.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.Center) {
                        Icon(if (playingSurah) Icons.Rounded.Pause else Icons.Rounded.PlayArrow, contentDescription = null, tint = Color.White, modifier = Modifier.size(15.dp))
                        Spacer(Modifier.width(4.dp))
                        Text(if (playingSurah) "Detener" else "Escuchar sura completa", color = Color.White, fontWeight = FontWeight.Bold, fontSize = 12.sp, maxLines = 1)
                    }
                }
                Box(
                    Modifier.clip(RoundedCornerShape(50))
                        .border(1.2.dp, currentIconPrimary(), RoundedCornerShape(50))
                        .clickable(enabled = downloading == null) {
                            downloading = surahKey
                            scope.launch {
                                try {
                                    val f = audio.downloadSurah(surah.n)
                                    Toast.makeText(context, "Descargado: ${f.absolutePath}", Toast.LENGTH_LONG).show()
                                } catch (e: Exception) {
                                    Toast.makeText(context, "Error al descargar (se necesita conexión)", Toast.LENGTH_SHORT).show()
                                } finally { downloading = null }
                            }
                        }
                        .padding(horizontal = 9.dp, vertical = 4.dp),
                ) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        if (downloading == surahKey) {
                            CircularProgressIndicator(Modifier.size(14.dp), color = currentIconPrimary(), strokeWidth = 2.dp)
                        } else {
                            Icon(Icons.Rounded.Download, contentDescription = null, tint = currentIconPrimary(), modifier = Modifier.size(14.dp))
                        }
                        Spacer(Modifier.width(4.dp))
                        Text("MP3 sura", color = currentIconPrimary(), fontWeight = FontWeight.Bold, fontSize = 12.sp, maxLines = 1)
                    }
                }
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(3.dp)) {
                    Icon(Icons.Rounded.Repeat, contentDescription = null, tint = if (repeatSurah) currentIconPrimary() else scheme.onBackground.copy(alpha = 0.5f), modifier = Modifier.size(14.dp))
                    Text("×3", fontSize = 11.sp, color = scheme.onBackground)
                    SmallSwitch(checked = repeatSurah, onCheckedChange = { repeatSurah = it })
                }
            }
            if (downloading == surahKey) {
                Spacer(Modifier.height(3.dp))
                LinearProgressIndicator(Modifier.fillMaxWidth(), color = currentIconPrimary())
            }
        }

        LazyColumn(
            Modifier.fillMaxSize(),
            contentPadding = PaddingValues(horizontal = 10.dp, vertical = 6.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            items(surah.ayahs, key = { it.n }) { ayah ->
                val key = ayahKey(ayah.n)
                val isPlaying = playingKey == key
                val hiddenByMemorize = memorizeMode && ayah.n !in revealed
                Column(
                    Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp))
                        .clickable(enabled = memorizeMode) {
                            revealed = if (ayah.n in revealed) revealed - ayah.n else revealed + ayah.n
                        }
                        .background(if (isPlaying) currentIconPrimary().copy(alpha = 0.14f) else scheme.surface)
                        .border(1.dp, if (isPlaying) currentIconPrimary() else scheme.outline.copy(alpha = 0.25f), RoundedCornerShape(16.dp))
                        .padding(10.dp),
                ) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("﴿${ayah.n}﴾", fontSize = 12.sp, fontWeight = FontWeight.Bold, color = currentIconPrimary())
                        Spacer(Modifier.weight(1f))
                        IconButton(onClick = {
                            if (isPlaying) audio.stop()
                            else audio.play(key, audio.ayahUrl(ayah.g), repeatAyah, audio.ayahFile(surah.n, ayah.n))
                        }, modifier = Modifier.size(30.dp)) {
                            Icon(if (isPlaying) Icons.Rounded.Pause else Icons.Rounded.PlayArrow, contentDescription = "Reproducir verso", tint = currentIconPrimary(), modifier = Modifier.size(19.dp))
                        }
                        IconButton(onClick = {
                            downloading = key
                            scope.launch {
                                try {
                                    audio.downloadAyah(surah.n, ayah.n, ayah.g)
                                    Toast.makeText(context, "Verso descargado ✓", Toast.LENGTH_SHORT).show()
                                } catch (e: Exception) {
                                    Toast.makeText(context, "Error al descargar (se necesita conexión)", Toast.LENGTH_SHORT).show()
                                } finally { downloading = null }
                            }
                        }, modifier = Modifier.size(30.dp)) {
                            if (downloading == key) CircularProgressIndicator(Modifier.size(16.dp), color = currentIconPrimary(), strokeWidth = 2.dp)
                            else Icon(Icons.Rounded.Download, contentDescription = "Descargar MP3 del verso", tint = scheme.onBackground.copy(alpha = 0.7f), modifier = Modifier.size(18.dp))
                        }
                    }
                    androidx.compose.runtime.CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) {
                        Text(
                            ayah.ar,
                            fontSize = 32.sp,
                            lineHeight = 54.sp,
                            color = if (hiddenByMemorize) scheme.onBackground.copy(alpha = 0.06f) else scheme.onBackground,
                            textAlign = TextAlign.End,
                            modifier = Modifier.fillMaxWidth().padding(top = 4.dp),
                        )
                    }
                    if (showTr && ayah.tr.isNotBlank() && !hiddenByMemorize) {
                        Text(
                            ayah.tr,
                            fontSize = 14.sp,
                            fontStyle = FontStyle.Italic,
                            color = scheme.onBackground.copy(alpha = 0.65f),
                            modifier = Modifier.fillMaxWidth().padding(top = 6.dp),
                        )
                    }
                    val trans = when (transMode) {
                        "es" -> ayah.es
                        else -> ""
                    }
                    if (trans.isNotBlank() && !hiddenByMemorize) {
                        Text(trans, fontSize = 15.sp, color = scheme.onBackground.copy(alpha = 0.85f), modifier = Modifier.fillMaxWidth().padding(top = 5.dp))
                    }
                }
            }
        }
    }
}
