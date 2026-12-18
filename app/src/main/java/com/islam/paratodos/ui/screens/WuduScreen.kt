package com.islam.paratodos.ui.screens

import android.content.Context
import android.graphics.BitmapFactory
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import android.widget.Toast
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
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
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowLeft
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowRight
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.ErrorOutline
import androidx.compose.material.icons.rounded.Favorite
import androidx.compose.material.icons.rounded.Gavel
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Woman
import androidx.compose.material.icons.rounded.Stop
import androidx.compose.material.icons.rounded.Warning
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme

import androidx.compose.material3.LinearProgressIndicator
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
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.theme.currentIconPrimary

import java.util.Locale

/** Colores de la ventana: siguen el tema de la app (claro/oscuro y color elegido). */
@Composable
private fun wuduBg(): Color = MaterialTheme.colorScheme.background

@Composable
private fun wuduCard(): Color = MaterialTheme.colorScheme.surface

@Composable
private fun wuduGold(): Color = currentIconPrimary()

@Composable
private fun wuduGoldSoft(): Color = MaterialTheme.colorScheme.secondary

@Composable
private fun wuduCream(): Color = MaterialTheme.colorScheme.onBackground

enum class WuduKind(val ar: String, val es: String) {
    INTENTION("نيّة في القلب", "Intención en el corazón"),
    SUNNAH("سنة مستحبة", "Recomendado (sunnah)"),
    FARD_ONCE(
        "فرض — مرة واحدة تكفي",
        "Obligatorio: una vez basta",
    ),
}

/** Un paso de la ablución, con su imagen local en WebP y su texto en dos idiomas. */
data class WuduStep(
    val number: Int,
    val asset: String,
    val kind: WuduKind,
    val titleAr: String,
    val titleEs: String,
    val countAr: String,
    val countEs: String,
    val explanationAr: String,
    val explanationEs: String,
    val detailsAr: List<String>,
    val detailsEs: List<String>,
    val evidenceAr: String,
    val evidenceEs: String,
) {
    fun title(lang: LessonLang) = if (lang == LessonLang.AR) titleAr else titleEs
    fun explanation(lang: LessonLang) =
        if (lang == LessonLang.AR) explanationAr else explanationEs
    fun details(lang: LessonLang) =
        if (lang == LessonLang.AR) detailsAr else detailsEs
    fun count(lang: LessonLang) = if (lang == LessonLang.AR) countAr else countEs
    fun evidence(lang: LessonLang) = if (lang == LessonLang.AR) evidenceAr else evidenceEs
    fun kindLabel(lang: LessonLang) = if (lang == LessonLang.AR) kind.ar else kind.es
    fun otherTitle(lang: LessonLang) =
        if (lang == LessonLang.AR) titleEs else titleAr
}

/** Guía breve: obligaciones, prácticas recomendadas, invalidaciones y errores. */
data class WuduGuide(
    val icon: ImageVector,
    val titleAr: String,
    val titleEs: String,
    val itemsAr: List<String>,
    val itemsEs: List<String>,
) {
    fun title(lang: LessonLang) = if (lang == LessonLang.AR) titleAr else titleEs
    fun items(lang: LessonLang) = if (lang == LessonLang.AR) itemsAr else itemsEs
}

/**
 * Contenido revisado según el Corán y la Sunnah auténtica.
 * La regla que ordena todo el capítulo: lavar cada miembro una sola vez
 * cumple la obligación; repetirlo tres veces es una práctica recomendada
 * (sunnah) para la mayoría de los sabios, no una condición de validez.
 */
val wuduSteps: List<WuduStep> = listOf(
    WuduStep(
        number = 1,
        asset = "wudu/step01.webp",
        kind = WuduKind.INTENTION,
        titleAr = "النية والتسمية",
        titleEs = "La intención y el nombre de Dios",
        countAr = "مرة واحدة في القلب",
        countEs = "Una vez, en el corazón",
        explanationAr = "قبل أن تلمس الماء، اعقد نيتك في قلبك: أنك تتوضأ لعبادة الله وطاعته، ولا حاجة إلى نطق النية باللسان. ثم سمِّ الله قائلًا: بسم الله، فالتسمية في أول الوضوء سنة مستحبة عند كثير من العلماء، ومن نسيها جاهلًا أو ناسيًا لم يبطل وضوؤه عند الجمهور.",
        explanationEs = "Antes de tocar el agua, decide en tu corazón que haces la ablución como obediencia a Dios; no hace falta decir la intención en voz alta. Después pronuncia el nombre de Dios diciendo: En el nombre de Dios. Esta invocación al comienzo es una práctica recomendada para muchos sabios, y quien la olvida sin saberlo no invalida su ablución según la mayoría.",
        detailsAr = listOf(
            "النية محلها القلب، فلا تقلها بلسانك ولا تشدد على نفسك.",
            "ابدأ بالتسمية: بسم الله الرحمن الرحيم.",
            "من نسي التسمية فليكمل وضوءه، ووضوءه صحيح عند الجمهور.",
        ),
        detailsEs = listOf(
            "La intención está en el corazón: no la digas con la lengua ni te exijas de más.",
            "Comienza diciendo: En el nombre de Dios, el Compasivo, el Misericordioso.",
            "Si la olvidas, continúa tu ablución: es válida según la mayoría.",
        ),
        evidenceAr = "اتفق العلماء على أن النية شرط لصحة العمل عند الجمهور، وموضعها القلب.",
        evidenceEs = "Los sabios coinciden en que la intención es condición del acto según la mayoría, y su lugar es el corazón.",
    ),
    WuduStep(
        number = 2,
        asset = "wudu/step02.webp",
        kind = WuduKind.SUNNAH,
        titleAr = "غسل الكفين",
        titleEs = "Lavar las manos",
        countAr = "ثلاث مرات · سنة",
        countEs = "Tres veces · recomendado",
        explanationAr = "اغسل كفيك ثلاث مرات قبل الوضوء، وابدأ باليد اليمنى ثم اليسرى، وخلل بين الأصابع حتى يصل الماء إلى كل موضع. هذا الغسل سنة مستحبة وليس من أعمال الوضوء المفروضة في الآية، لكنه يعلّم اليد النظافة قبل أن تنقل الماء إلى الوجه.",
        explanationEs = "Lava las dos manos tres veces antes de la ablución, empezando por la derecha y después la izquierda, y pasa el agua entre los dedos para que llegue a todos los rincones. Este lavado es una práctica recomendada y no forma parte de los actos obligatorios del versículo, pero enseña a la mano la limpieza antes de llevar el agua al rostro.",
        detailsAr = listOf(
            "ثلاث مرات، يمينًا ثم يسارًا.",
            "خلِّل بين الأصابع واغسل ظاهر الكف وباطنه.",
        ),
        detailsEs = listOf(
            "Tres veces: primero la derecha, después la izquierda.",
            "Pasa el agua entre los dedos y lava el dorso y la palma.",
        ),
        evidenceAr = "روى عثمان بن عفان رضي الله عنه أنه فرغ على يديه ثلاث مرات (متفق عليه).",
        evidenceEs = "Uzmán ibn Affán narró que derramó agua sobre sus manos tres veces (acordado por Bujari y Muslim).",
    ),
    WuduStep(
        number = 3,
        asset = "wudu/step03.webp",
        kind = WuduKind.SUNNAH,
        titleAr = "المضمضة",
        titleEs = "Enjuagar la boca",
        countAr = "ثلاث مرات · سنة",
        countEs = "Tres veces · recomendado",
        explanationAr = "خذ الماء بيدك اليمنى واجعله في فمك، ثم أدِره فيه جيدًا ولفظه، وكرر ذلك ثلاث مرات. المضمضة سنة عند جمهور العلماء، وبعض الفقهاء يعدّها واجبة، فاحرص عليها ولا تتركها، ولا تسرف في الماء حتى لا يصل إلى حلقك.",
        explanationEs = "Toma agua con la mano derecha, ponla en tu boca, muévela bien dentro y escúpela; repite esto tres veces. El enjuague de la boca es una práctica recomendada según la mayoría de los sabios, y algunos juristas lo consideran obligatorio: preocúpate por hacerlo siempre y sin desperdiciar agua, sin que llegue a la garganta.",
        detailsAr = listOf(
            "ثلاث مرات بغرفة ماء جديدة لكل مرة عند كثير من العلماء.",
            "لا تبالغ في إدخال الماء إلى الحلق، خاصة وأنت صائم.",
            "من المضمضة إخراج الماء ولفظه بدل ابتلاعه.",
        ),
        detailsEs = listOf(
            "Tres veces, con agua nueva en cada una según muchos sabios.",
            "No exageres llevando el agua a la garganta, sobre todo si ayunas.",
            "Enjuagar incluye mover el agua dentro y escupirla.",
        ),
        evidenceAr = "في صفة وضوء النبي ﷺ: «ثم مضمض واستنثر» (رواه مسلم).",
        evidenceEs = "En la descripción de la ablución del Profeta ﷺ: «Después enjuagó la boca y aspiró agua por la nariz» (Muslim).",
    ),
    WuduStep(
        number = 4,
        asset = "wudu/step04.webp",
        kind = WuduKind.SUNNAH,
        titleAr = "الاستنشاق والاستنثار",
        titleEs = "Aspirar agua por la nariz y soplarla",
        countAr = "ثلاث مرات · سنة",
        countEs = "Tres veces · recomendado",
        explanationAr = "خذ الماء بيدك اليمنى واستنشقه برفق إلى داخل الأنف، ثم انثره وأخرجه باليد اليسرى، وكرر ذلك ثلاث مرات. يكون الأخذ باليمنى والإخراج باليسرى اقتداءً بهدي النبي ﷺ، وانتبه إلى الرفق حتى لا يؤذيك الماء.",
        explanationEs = "Toma agua con la mano derecha, aspírala suavemente hacia el interior de la nariz y expúlsala con la mano izquierda; repite esto tres veces. Se toma con la derecha y se expulsa con la izquierda siguiendo la guía del Profeta ﷺ; hazlo con suavidad para que el agua no te haga daño.",
        detailsAr = listOf(
            "استنشق برفق، ولا تبالغ وأنت صائم خوفًا من وصول الماء إلى الحلق.",
            "انثر الماء باليد اليسرى بعد كل مرة.",
        ),
        detailsEs = listOf(
            "Aspira con suavidad y no exageres si ayunas, para que el agua no llegue a la garganta.",
            "Expulsa el agua con la mano izquierda después de cada vez.",
        ),
        evidenceAr = "كان النبي ﷺ يستنشق وينثر، ويأخذ الماء بيمينه وينثر بشماله (رواه أبو داود).",
        evidenceEs = "El Profeta ﷺ aspiraba agua por la nariz y la expulsaba; tomaba el agua con la derecha y la expulsaba con la izquierda (Abu Dawud).",
    ),
    WuduStep(
        number = 5,
        asset = "wudu/step05.webp",
        kind = WuduKind.FARD_ONCE,
        titleAr = "غسل الوجه",
        titleEs = "Lavar el rostro",
        countAr = "مرة واحدة فرض · ثلاث سنة",
        countEs = "Una vez obligatorio · tres recomendado",
        explanationAr = "اغسل وجهك مرة واحدة على الأقل، وحدّه من منابت الشعر إلى الذقن، ومن الأذن إلى الأذن، وأوصل الماء إلى لحيتك الظاهرة وما تحتها إن خفّت. الوجه أول أعمال الآية المفروضة، وتكرار الغسل ثلاثًا سنة مستحبة وليس شرطًا لصحته كما يظن كثير من الناس.",
        explanationEs = "Lava el rostro al menos una vez, desde el nacimiento del cabello hasta la barbilla y de una oreja a la otra, y lleva el agua a la barba visible y a lo que hay debajo si es ligera. El rostro es el primer acto obligatorio del versículo, y repetirlo tres veces es una práctica recomendada, no una condición para que la ablución sea válida, como mucha gente cree.",
        detailsAr = listOf(
            "مرة واحدة تكفي للفرض، والثلاث سنة.",
            "اغسل الجبهة والخدين والأنف والذقن كاملًا.",
            "أوصل الماء إلى ما ظهر من اللحية، وخلّلها إن كانت كثيفة.",
        ),
        detailsEs = listOf(
            "Una vez basta para la obligación; tres veces es la práctica recomendada.",
            "Lava por completo la frente, las mejillas, la nariz y la barbilla.",
            "Lleva el agua a la barba aparente y pásala entre ella si es espesa.",
        ),
        evidenceAr = "قال تعالى: «فاغسلوا وجوهكم» (المائدة 6)، وغسل النبي ﷺ وجهه ثلاثًا (رواه مسلم).",
        evidenceEs = "Dijo Dios: «Lavaos el rostro» (La Mesa 5:6), y el Profeta ﷺ lavó su rostro tres veces (Muslim).",
    ),
    WuduStep(
        number = 6,
        asset = "wudu/step06.webp",
        kind = WuduKind.FARD_ONCE,
        titleAr = "غسل الذراعين إلى المرفقين",
        titleEs = "Lavar los brazos hasta los codos",
        countAr = "مرة واحدة فرض · ثلاث سنة",
        countEs = "Una vez obligatorio · tres recomendado",
        explanationAr = "اسكب الماء على ذراعك الأيمن واغسله من أطراف الأصابع إلى المرفق وما فوقه قليلًا، ثم اليسار مثل ذلك. مرة واحدة تؤدي الفرض، وثلاث مرات هي السنة، وابدأ باليمين قبل اليسار اتباعًا للسنة، واحرص على إدخال الماء في ثنيات المرفق.",
        explanationEs = "Vierte el agua sobre el brazo derecho y lávalo desde las puntas de los dedos hasta el codo y un poco por encima, y haz lo mismo con el izquierdo. Una vez cumple la obligación y tres veces es la práctica recomendada; empieza por el derecho siguiendo la tradición y procura que el agua entre en los pliegues del codo.",
        detailsAr = listOf(
            "ابدأ بالذراع اليمنى، فالترتيب يمينًا قبل يسار سنة.",
            "أدخل المرفقين كاملين في الغسل، فهما من حدّ الفرض.",
            "مرّر الماء على العضد والساعد معًا دون ترك موضع جاف.",
        ),
        detailsEs = listOf(
            "Empieza por el brazo derecho: el orden derecha antes que izquierda es tradición.",
            "Incluye los codos por completo en el lavado, porque forman parte del límite obligatorio.",
            "Pasa el agua por el antebrazo y el brazo sin dejar ningún punto seco.",
        ),
        evidenceAr = "قال تعالى: «وأيديكم إلى المرافق» (المائدة 6)، وغسل النبي ﷺ ذراعه اليمنى ثلاثًا ثم اليسرى ثلاثًا (رواه مسلم).",
        evidenceEs = "Dijo Dios: «las manos y los brazos hasta los codos» (La Mesa 5:6), y el Profeta ﷺ lavó su brazo derecho tres veces y luego el izquierdo tres veces (Muslim).",
    ),
    WuduStep(
        number = 7,
        asset = "wudu/step07.webp",
        kind = WuduKind.FARD_ONCE,
        titleAr = "مسح الرأس",
        titleEs = "Pasar las manos mojadas por la cabeza",
        countAr = "مرة واحدة فقط",
        countEs = "Solo una vez",
        explanationAr = "بلل يديك بالماء وامسح بهما رأسك مرة واحدة: ابدأ من مقدمة الرأس إلى مؤخرته، ثم ردهما إلى حيث بدأت. المسح يكون بالماء المتبقي على يديك، ولا يُشرع تكراره ثلاثًا كالغسل، فإن مسحت مرة واحدة فقد أدّيت الفرض كاملًا.",
        explanationEs = "Moja tus manos con agua y pásalas por la cabeza una sola vez: comienza desde el frente hasta la parte trasera y devuélvelas al punto de inicio. El paso de las manos mojadas se hace con la humedad que queda en tus manos y no se prescribe repetirlo tres veces como el lavado: con una vez cumples por completo la obligación.",
        detailsAr = listOf(
            "مرة واحدة فقط، ولا تكرر المسح كالغسل.",
            "ابدأ من الجبهة إلى قفاك، ثم أعد يديك إلى الأمام.",
            "امسح على الشعر الظاهر وعلى العمامة عند من يجيز ذلك.",
        ),
        detailsEs = listOf(
            "Solo una vez: no repitas el paso de las manos como en el lavado.",
            "Empieza en la frente, llega a la nuca y devuelve las manos hacia adelante.",
            "Pasa las manos sobre el cabello visible y sobre el turbante según quien lo permite.",
        ),
        evidenceAr = "قال تعالى: «وامسحوا برؤوسكم» (المائدة 6)، وفي صفة وضوئه ﷺ أنه مسح رأسه مرة واحدة وردّ يديه (رواه البخاري ومسلم).",
        evidenceEs = "Dijo Dios: «y pasaos las manos mojadas por la cabeza» (La Mesa 5:6), y en su ablución el Profeta ﷺ pasó las manos una vez y las devolvió (Bujari y Muslim).",
    ),
    WuduStep(
        number = 8,
        asset = "wudu/step08.webp",
        kind = WuduKind.SUNNAH,
        titleAr = "مسح الأذنين",
        titleEs = "Pasar las manos por las orejas",
        countAr = "مرة واحدة · سنة",
        countEs = "Una vez · recomendado",
        explanationAr = "بعد مسح الرأس، امسح أذنيك مرة واحدة: أدخل سبابتيك في صماخ الأذن، وامسح بظاهر إبهاميك ظاهر الأذن. الأذنان من الرأس عند كثير من العلماء، ومسحهما سنة تابعة لمسح الرأس، فافعلهما دون ماء جديد إن شئت بالماء المتبقي على يديك.",
        explanationEs = "Después de pasar las manos por la cabeza, pásalas por las orejas una sola vez: introduce los dedos índices en el conducto auditivo y, con el dorso de los pulgares, pasa sobre la parte exterior de la oreja. Las orejas forman parte de la cabeza según muchos sabios, y pasar las manos por ellas es una práctica recomendada que sigue al paso por la cabeza; hazlo con la humedad de tus manos si quieres, sin agua nueva.",
        detailsAr = listOf(
            "مرة واحدة مع مسح الرأس، لا بعده منفصلًا.",
            "السبابة داخل الأذن والإبهام خارجها.",
        ),
        detailsEs = listOf(
            "Una vez, junto con el paso por la cabeza, no aparte después.",
            "Índice dentro de la oreja y pulgar por fuera.",
        ),
        evidenceAr = "روي عن عبد الله بن عباس رضي الله عنهما أنه مسح أذنيه بباطن سبابتيه وظاهر إبهاميه (رواه أبو داود والترمذي).",
        evidenceEs = "Se narró de Abd Alá ibn Abás que pasó las manos por sus orejas con el interior de los índices y el exterior de los pulgares (Abu Dawud y Tirmidi).",
    ),
    WuduStep(
        number = 9,
        asset = "wudu/step09.webp",
        kind = WuduKind.FARD_ONCE,
        titleAr = "غسل القدمين إلى الكعبين",
        titleEs = "Lavar los pies hasta los tobillos",
        countAr = "مرة واحدة فرض · ثلاث سنة",
        countEs = "Una vez obligatorio · tres recomendado",
        explanationAr = "اغسل قدمك اليمنى من الأصابع إلى الكعبين وما فوقهما قليلًا، ثم اليسرى مثل ذلك، وخلِّل بين الأصابع بعود أو بإصبعك الأصغر. مرة واحدة تؤدي الفرض، وثلاث مرات سنة، واحرص على الكعبين وتحت القدم فإن ترك موضع جاف يبطل الوضوء.",
        explanationEs = "Lava el pie derecho desde los dedos hasta los tobillos y un poco por encima, y haz lo mismo con el izquierdo; pasa el agua entre los dedos con un palillo o con el dedo meñique. Una vez cumple la obligación y tres veces es la práctica recomendada; preocúpate por los tobillos y la planta, porque dejar un punto seco invalida la ablución.",
        detailsAr = listOf(
            "ابدأ بالقدم اليمنى، والكعبان داخلان في حدّ الفرض.",
            "خلِّل بين الأصابع، واغسل ظهر القدم وباطنها.",
        ),
        detailsEs = listOf(
            "Empieza por el pie derecho, y los tobillos entran en el límite obligatorio.",
            "Pasa el agua entre los dedos y lava el empeine y la planta del pie.",
        ),
        evidenceAr = "قال تعالى: «وأرجلكم إلى الكعبين» (المائدة 6)، وغسل النبي ﷺ قدميه ثلاثًا (رواه مسلم).",
        evidenceEs = "Dijo Dios: «y los pies hasta los tobillos» (La Mesa 5:6), y el Profeta ﷺ lavó sus pies tres veces (Muslim).",
    ),
    WuduStep(
        number = 10,
        asset = "wudu/step10.webp",
        kind = WuduKind.SUNNAH,
        titleAr = "الدعاء بعد الوضوء",
        titleEs = "La súplica después de la ablución",
        countAr = "مرة واحدة بعد الوضوء",
        countEs = "Una vez, al terminar",
        explanationAr = "إذا فرغت من وضوئك فقل: أشهد أن لا إله إلا الله وحده لا شريك له، وأشهد أن محمدًا عبده ورسوله. من قالها عقب الوضوء فُتحت له أبواب الجنة الثمانية يدخل من أيها شاء، كما أخبر النبي ﷺ. وبعدها تدعو بما شئت من خير الدنيا والآخرة.",
        explanationEs = "Cuando termines la ablución, di: Atestiguo que no hay dios sino Dios, único, sin asociado, y atestiguo que Muhammad es Su siervo y Su mensajero. Quien lo dice después de la ablución, se le abren las ocho puertas del Paraíso y entra por la que quiera, como informó el Profeta ﷺ. Después puedes suplicar lo que desees del bien de este mundo y del otro.",
        detailsAr = listOf(
            "قل الشهادتين عقب الوضوء مباشرة.",
            "ادعُ الله بعدها بما تحب من خير الدنيا والآخرة.",
            "لا يشرع مسح الوجه باليدين بعد الوضوء كعادة عند الناس.",
        ),
        detailsEs = listOf(
            "Di el doble testimonio inmediatamente después de la ablución.",
            "Suplica a Dios después lo que ames del bien de este mundo y del otro.",
            "No es tradición pasarse las manos por el rostro después de la ablución.",
        ),
        evidenceAr = "قال النبي ﷺ: «من توضأ فأحسن الوضوء ثم قال: أشهد أن لا إله إلا الله وحده لا شريك له، وأشهد أن محمدًا عبده ورسوله، فتحت له أبواب الجنة الثمانية يدخل من أيها شاء» (رواه مسلم).",
        evidenceEs = "Dijo el Profeta ﷺ: «Quien hace la ablución y la hace bien, y después dice: Atestiguo que no hay dios sino Dios, único, sin asociado, y atestiguo que Muhammad es Su siervo y Su mensajero, se le abren las ocho puertas del Paraíso y entra por la que quiera» (Muslim).",
    ),
)

/** Las cuatro guías que completan el capítulo. */
val wuduGuides: List<WuduGuide> = listOf(
    WuduGuide(
        icon = Icons.Rounded.Gavel,
        titleAr = "فرائض الوضوء",
        titleEs = "Obligaciones de la ablución",
        itemsAr = listOf(
            "غسل الوجه مرة واحدة: من منابت الشعر إلى الذقن ومن الأذن إلى الأذن.",
            "غسل اليدين إلى المرفقين مرة واحدة، والمرفقان داخلان في الفرض.",
            "مسح الرأس مرة واحدة بالماء.",
            "غسل الرجلين إلى الكعبين مرة واحدة، والكعبان داخلان في الفرض.",
            "النية في القلب قبل البدء، شرط عند جمهور العلماء.",
            "قال تعالى في آية الوضوء: «فاغسلوا وجوهكم وأيديكم إلى المرافق وامسحوا برؤوسكم وأرجلكم إلى الكعبين».",
        ),
        itemsEs = listOf(
            "Lavar el rostro una vez: desde el nacimiento del cabello hasta la barbilla y de una oreja a la otra.",
            "Lavar las manos hasta los codos una vez, y los codos entran en la obligación.",
            "Pasar las manos mojadas por la cabeza una sola vez.",
            "Lavar los pies hasta los tobillos una vez, y los tobillos entran en la obligación.",
            "La intención en el corazón antes de empezar, condición según la mayoría de los sabios.",
            "Dijo Dios en el versículo de la ablución: «Lavaos el rostro, las manos y los brazos hasta los codos, pasaos las manos mojadas por la cabeza y lavaos los pies hasta los tobillos».",
        ),
    ),
    WuduGuide(
        icon = Icons.Rounded.Favorite,
        titleAr = "سنن الوضوء ومستحباته",
        titleEs = "Prácticas recomendadas de la ablución",
        itemsAr = listOf(
            "التسمية في أول الوضوء: بسم الله الرحمن الرحيم.",
            "غسل الكفين ثلاثًا قبل الوضوء.",
            "المضمضة والاستنشاق ثلاثًا.",
            "تكرار غسل الأعضاء ثلاثًا؛ مرة واحدة تكفي للفرض، والثلاث سنة.",
            "البدء باليمين قبل اليسار، وتخليل الأصابع وأصابع القدمين.",
            "مسح الأذنين مع الرأس، والدعاء بالشهادتين بعده.",
            "استعمال السواك، وعدم الإسراف في الماء ولو كنت على نهر جارٍ.",
        ),
        itemsEs = listOf(
            "Decir el nombre de Dios al comienzo: En el nombre de Dios, el Compasivo, el Misericordioso.",
            "Lavar las manos tres veces antes de la ablución.",
            "Enjuagar la boca y aspirar agua por la nariz tres veces.",
            "Repetir el lavado de los miembros tres veces: una basta para la obligación y tres es la tradición.",
            "Empezar por la derecha antes que la izquierda y pasar el agua entre los dedos de las manos y de los pies.",
            "Pasar las manos por las orejas junto con la cabeza y decir el doble testimonio al terminar.",
            "Usar el siwak y no desperdiciar agua, aunque estés junto a un río caudaloso.",
        ),
    ),
    WuduGuide(
        icon = Icons.Rounded.Warning,
        titleAr = "نواقض الوضوء",
        titleEs = "Lo que invalida la ablución",
        itemsAr = listOf(
            "خروج البول أو الغائط أو الريح من الفرجين.",
            "النوم الثقيل الذي يزول معه الشعور والتحكم.",
            "زوال العقل بالإغماء أو الجنون أو السكر.",
            "الجنابة وما يوجب الغسل الأكبر يبطل الوضوء الأصغر.",
            "في المسألة ومس المرأة وأكل لحم الجزور خلاف بين العلماء، فالأخذ بالأحوط أحسن لمن قدر.",
            "إذا انتقض وضوؤك فأعد الوضوء كاملًا قبل الصلاة.",
        ),
        itemsEs = listOf(
            "La salida de orina, heces o ventosidad por las dos vías.",
            "El sueño profundo en el que se pierde la consciencia y el control.",
            "La pérdida de la razón por desmayo, locura o embriaguez.",
            "La impureza mayor que obliga al baño ritual invalida la ablución menor.",
            "Sobre tocar las partes privadas, tocar a la mujer y comer carne de camello hay diferencias entre los sabios: lo más prudente es lo mejor para quien puede.",
            "Si se invalida tu ablución, repítela completa antes de la oración.",
        ),
    ),
    WuduGuide(
        icon = Icons.Rounded.ErrorOutline,
        titleAr = "أخطاء شائعة في الوضوء",
        titleEs = "Errores frecuentes en la ablución",
        itemsAr = listOf(
            "الظن أن الثلاث واجبة، فمرة واحدة تكفي للفرض ولا تبطل صلاتك بترك التكرار.",
            "ترك المرفقين أو الكعبين أو موضع صغير جاف على العضو.",
            "وجود حائل على الجلد أو الأظافر يمنع وصول الماء، كطلاء الأظافر.",
            "الإسراف في الماء وإطالة الوضوء بلا داعٍ.",
            "مسح الرقبة واعتقاده واجبًا، وهو ليس من فرائض الوضوء.",
            "الجهر بالنية باللسان واعتقاده شرطًا، ومحل النية القلب.",
            "ترك تخليل أصابع اليدين والقدمين فيبقى ما بينها جافًا.",
            "العجلة حتى يبقى موضع لم يصله الماء.",
        ),
        itemsEs = listOf(
            "Creer que tres veces es obligatorio: una vez basta para la obligación y tu oración no se invalida por no repetir.",
            "Dejar los codos o los tobillos, o un punto pequeño seco en el miembro.",
            "Que haya una barrera sobre la piel o las uñas que impida que llegue el agua, como el esmalte.",
            "Desperdiciar el agua y alargar la ablución sin necesidad.",
            "Pasar las manos por el cuello creyéndolo obligatorio: no forma parte de las obligaciones de la ablución.",
            "Decir la intención en voz alta creyéndola condición: el lugar de la intención es el corazón.",
            "No pasar el agua entre los dedos de las manos y de los pies y dejar esa zona seca.",
            "La prisa hasta que queda un punto al que no llega el agua.",
        ),
    ),
)

private const val WUDU_PREFS = "islam_para_todos_wudu"
private const val KEY_WUDU_STEP = "wudu_step"
private const val KEY_WUDU_FEMALE = "wudu_female"

/**
 * Ventana «Aprende el Wudu»: diez pasos ilustrados en negro y dorado,
 * con explicación en árabe y español, botón de escucha, navegación
 * anterior y siguiente, indicador de progreso y guías completas.
 * Todo el contenido y las imágenes viven en los assets locales:
 * funciona sin conexión.
 */
@Composable
fun WuduScreen(
    initialLang: LessonLang,
    onBack: () -> Unit,
) {
    val context = LocalContext.current
    val prefs = remember { context.getSharedPreferences(WUDU_PREFS, Context.MODE_PRIVATE) }
    var lang by remember { mutableStateOf(initialLang) }
    var index by remember {
        mutableStateOf(
            prefs.getInt(KEY_WUDU_STEP, 0).coerceIn(0, wuduSteps.lastIndex),
        )
    }
    var expandedGuide by remember { mutableStateOf(-1) }
    val step = wuduSteps[index]
    val progress = (index + 1).toFloat() / wuduSteps.size
    val animatedProgress by animateFloatAsState(
        targetValue = progress,
        animationSpec = tween(420),
        label = "wuduProgress",
    )

    // Voz para escuchar la explicación del paso.
    var ttsReady by remember { mutableStateOf(false) }
    var speaking by remember { mutableStateOf(false) }
    val ttsState = remember {
        mutableStateOf<TextToSpeech?>(null)
    }
    DisposableEffect(context) {
        var created: TextToSpeech? = null
        created = TextToSpeech(context.applicationContext) { status ->
            if (status == TextToSpeech.SUCCESS) {
                ttsState.value = created
                ttsReady = true
            }
        }
        created?.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
            override fun onStart(utteranceId: String?) { speaking = true }
            override fun onDone(utteranceId: String?) { speaking = false }
            @Deprecated("Compatibilidad antigua")
            override fun onError(utteranceId: String?) { speaking = false }
        })
        onDispose {
            created?.stop()
            created?.shutdown()
            ttsState.value = null
            ttsReady = false
            speaking = false
        }
    }

    fun speak() {
        val engine = ttsState.value
        if (speaking) {
            engine?.stop()
            speaking = false
            return
        }
        if (engine == null || !ttsReady) {
            Toast.makeText(context, context.getString(R.string.wudu_voice_preparing), Toast.LENGTH_SHORT).show()
            return
        }
        val locale = if (lang == LessonLang.AR) Locale("ar") else Locale("es", "ES")
        val result = engine.setLanguage(locale)
        if (result == TextToSpeech.LANG_MISSING_DATA || result == TextToSpeech.LANG_NOT_SUPPORTED) {
            Toast.makeText(context, context.getString(R.string.wudu_voice_unavailable), Toast.LENGTH_LONG).show()
            return
        }
        val text = buildString {
            append(step.title(lang))
            append(". ")
            append(step.explanation(lang))
            append(". ")
            step.details(lang).forEach { append(it); append(". ") }
            append(" ")
            append(step.evidence(lang))
        }
        engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, "wudu-step-${step.number}")
    }

    fun goTo(newIndex: Int) {
        val target = newIndex.coerceIn(0, wuduSteps.lastIndex)
        if (target != index) {
            ttsState.value?.stop()
            speaking = false
            index = target
            prefs.edit().putInt(KEY_WUDU_STEP, target).apply()
        }
    }

    var female by remember {
        mutableStateOf(prefs.getBoolean(KEY_WUDU_FEMALE, false))
    }
    val imagePath = if (female) {
        "wudu/female/" + step.asset.substringAfterLast('/')
    } else {
        step.asset
    }
    val bitmap = remember(imagePath) {
        try {
            context.assets.open(imagePath).use { BitmapFactory.decodeStream(it) }
        } catch (_: Exception) {
            null
        }
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(wuduBg())
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 18.dp),
    ) {
        Spacer(modifier = Modifier.height(4.dp))

        // Barra superior: volver, título y selector de idioma.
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
                    tint = wuduCream(),
                    modifier = Modifier.size(26.dp),
                )
            }
            Text(
                text = stringResource(R.string.section_wudu),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = wuduCream(),
                modifier = Modifier.weight(1f),
                maxLines = 1,
            )
            Row(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .border(1.dp, wuduGold().copy(alpha = 0.7f), RoundedCornerShape(percent = 50))
                    .padding(3.dp),
                horizontalArrangement = Arrangement.spacedBy(2.dp),
            ) {
                listOf(LessonLang.ES, LessonLang.AR).forEach { option ->
                    val selected = lang == option
                    Box(
                        modifier = Modifier
                            .clip(RoundedCornerShape(percent = 50))
                            .background(if (selected) wuduGold() else Color.Transparent)
                            .clickable { lang = option }
                            .padding(horizontal = 12.dp, vertical = 6.dp),
                        contentAlignment = Alignment.Center,
                    ) {
                        Text(
                            text = if (option == LessonLang.AR) "عربي" else "ES",
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Bold,
                            color = if (selected) MaterialTheme.colorScheme.onPrimary else wuduGold(),
                        )
                    }
                }
            }
        }

        // Selector de ilustraciones: para el hombre o para la mujer.
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(bottom = 14.dp),
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            listOf(false to R.string.prayer_male, true to R.string.prayer_female).forEach { (isFemale, labelRes) ->
                val selected = female == isFemale
                Row(
                    modifier = Modifier
                        .weight(1f)
                        .clip(RoundedCornerShape(percent = 50))
                        .background(if (selected) wuduGold() else wuduCard())
                        .border(
                            1.dp,
                            if (selected) wuduGold() else wuduGold().copy(alpha = 0.55f),
                            RoundedCornerShape(percent = 50),
                        )
                        .clickable {
                            female = isFemale
                            prefs.edit().putBoolean(KEY_WUDU_FEMALE, isFemale).apply()
                        }
                        .padding(horizontal = 14.dp, vertical = 10.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.Center,
                ) {
                    Icon(
                        imageVector = if (isFemale) Icons.Rounded.Woman else Icons.Rounded.Person,
                        contentDescription = null,
                        tint = if (selected) MaterialTheme.colorScheme.onPrimary else wuduGold(),
                        modifier = Modifier.size(20.dp),
                    )
                    Spacer(modifier = Modifier.width(7.dp))
                    Text(
                        text = stringResource(labelRes),
                        fontSize = 14.sp,
                        fontWeight = FontWeight.Bold,
                        color = if (selected) MaterialTheme.colorScheme.onPrimary else wuduCream(),
                    )
                }
            }
        }

        // Cabecera con arco dorado y progreso.
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(24.dp))
                .background(
                    Brush.verticalGradient(
                        listOf(MaterialTheme.colorScheme.surfaceVariant, MaterialTheme.colorScheme.surface),
                    ),
                )
                .border(1.dp, wuduGold().copy(alpha = 0.65f), RoundedCornerShape(24.dp))
                .padding(horizontal = 18.dp, vertical = 16.dp),
        ) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Text(
                    text = if (lang == LessonLang.AR) "تعليم الوضوء" else "Aprende el Wudu",
                    fontSize = 24.sp,
                    fontWeight = FontWeight.Bold,
                    fontFamily = FontFamily.Serif,
                    color = wuduGold(),
                    textAlign = TextAlign.Center,
                )
                Spacer(modifier = Modifier.height(4.dp))
                Text(
                    text = stringResource(R.string.wudu_step_of, index + 1, wuduSteps.size),
                    fontSize = 14.sp,
                    color = wuduCream().copy(alpha = 0.85f),
                    textAlign = TextAlign.Center,
                )
                Spacer(modifier = Modifier.height(10.dp))
                LinearProgressIndicator(
                    progress = { animatedProgress },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(8.dp)
                        .clip(RoundedCornerShape(percent = 50)),
                    color = wuduGold(),
                    trackColor = wuduGold().copy(alpha = 0.22f),
                )
                Spacer(modifier = Modifier.height(10.dp))
                Row(
                    horizontalArrangement = Arrangement.Center,
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    wuduSteps.forEachIndexed { dotIndex, dotStep ->
                        val active = dotIndex == index
                        Box(
                            modifier = Modifier
                                .size(if (active) 30.dp else 24.dp)
                                .clip(CircleShape)
                                .background(if (active) wuduGold() else Color.Transparent)
                                .border(
                                    1.dp,
                                    if (active) wuduGold() else wuduGold().copy(alpha = 0.55f),
                                    CircleShape,
                                )
                                .clickable { goTo(dotIndex) },
                            contentAlignment = Alignment.Center,
                        ) {
                            Text(
                                text = dotStep.number.toString(),
                                fontSize = if (active) 13.sp else 11.sp,
                                fontWeight = FontWeight.Bold,
                                color = if (active) MaterialTheme.colorScheme.onPrimary else wuduGold(),
                            )
                        }
                        if (dotIndex < wuduSteps.lastIndex) {
                            Spacer(modifier = Modifier.width(4.dp))
                        }
                    }
                }
            }
        }

        Spacer(modifier = Modifier.height(16.dp))

        // Imagen educativa del paso (WebP local, sin conexión).
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(24.dp))
                .background(wuduCard())
                .border(1.dp, wuduGold().copy(alpha = 0.7f), RoundedCornerShape(24.dp)),
        ) {
            if (bitmap != null) {
                Image(
                    bitmap = bitmap.asImageBitmap(),
                    contentDescription = step.title(lang),
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(300.dp),
                    contentScale = ContentScale.Crop,
                )
            }
            Box(
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(12.dp)
                    .clip(RoundedCornerShape(percent = 50))
                    .background(wuduGold())
                    .padding(horizontal = 12.dp, vertical = 6.dp),
            ) {
                Text(
                    text = step.kindLabel(lang),
                    fontSize = 12.sp,
                    fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.onPrimary,
                )
            }
        }

        Spacer(modifier = Modifier.height(16.dp))

        // Título del paso en ambos idiomas y número de veces.
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text(
                text = step.title(lang),
                fontSize = 23.sp,
                lineHeight = 30.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = wuduCream(),
                textAlign = TextAlign.Center,
                modifier = Modifier.fillMaxWidth(),
            )
            Spacer(modifier = Modifier.height(3.dp))
            Text(
                text = step.otherTitle(lang),
                fontSize = 15.sp,
                fontFamily = FontFamily.Serif,
                color = wuduGold(),
                textAlign = TextAlign.Center,
                modifier = Modifier.fillMaxWidth(),
            )
            Spacer(modifier = Modifier.height(10.dp))
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(percent = 50))
                    .border(1.dp, wuduGold(), RoundedCornerShape(percent = 50))
                    .padding(horizontal = 16.dp, vertical = 7.dp),
            ) {
                Text(
                    text = step.count(lang),
                    fontSize = 14.sp,
                    fontWeight = FontWeight.Bold,
                    color = wuduGold(),
                )
            }
        }

        Spacer(modifier = Modifier.height(14.dp))

        // Explicación sencilla, detalles prácticos y evidencia.
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(22.dp))
                .background(wuduCard())
                .border(1.dp, wuduGold().copy(alpha = 0.45f), RoundedCornerShape(22.dp))
                .padding(18.dp),
        ) {
            Text(
                text = step.explanation(lang),
                fontSize = 16.5.sp,
                lineHeight = 27.sp,
                color = wuduCream().copy(alpha = 0.95f),
                textAlign = if (lang.rtl) TextAlign.End else TextAlign.Start,
                modifier = Modifier.fillMaxWidth(),
            )
            Spacer(modifier = Modifier.height(12.dp))
            step.details(lang).forEach { detail ->
                Row(verticalAlignment = Alignment.Top) {
                    Text(
                        text = "◆",
                        fontSize = 12.sp,
                        color = wuduGold(),
                        modifier = Modifier.padding(top = 5.dp),
                    )
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(
                        text = detail,
                        fontSize = 15.sp,
                        lineHeight = 24.sp,
                        color = wuduCream().copy(alpha = 0.88f),
                        modifier = Modifier.weight(1f),
                    )
                }
                Spacer(modifier = Modifier.height(6.dp))
            }
            Spacer(modifier = Modifier.height(4.dp))
            Text(
                text = step.evidence(lang),
                fontSize = 13.5.sp,
                lineHeight = 21.sp,
                fontStyle = androidx.compose.ui.text.font.FontStyle.Italic,
                color = wuduGold().copy(alpha = 0.95f),
                textAlign = if (lang.rtl) TextAlign.End else TextAlign.Start,
                modifier = Modifier.fillMaxWidth(),
            )
        }

        Spacer(modifier = Modifier.height(14.dp))

        // Escuchar la explicación.
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(percent = 50))
                .background(wuduGold())
                .clickable { speak() }
                .padding(horizontal = 20.dp, vertical = 14.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
        ) {
            Icon(
                imageVector = if (speaking) Icons.Rounded.Stop else Icons.Rounded.PlayArrow,
                contentDescription = null,
                tint = MaterialTheme.colorScheme.onPrimary,
                modifier = Modifier.size(24.dp),
            )
            Spacer(modifier = Modifier.width(10.dp))
            Text(
                text = stringResource(
                    if (speaking) R.string.wudu_stop else R.string.wudu_listen,
                ),
                fontSize = 16.sp,
                fontWeight = FontWeight.Bold,
                color = MaterialTheme.colorScheme.onPrimary,
            )
        }

        Spacer(modifier = Modifier.height(12.dp))

        // Anterior y siguiente.
        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            val prevEnabled = index > 0
            Row(
                modifier = Modifier
                    .weight(1f)
                    .clip(RoundedCornerShape(percent = 50))
                    .background(if (prevEnabled) wuduCard() else wuduCard().copy(alpha = 0.45f))
                    .border(
                        1.dp,
                        wuduGold().copy(alpha = if (prevEnabled) 0.8f else 0.3f),
                        RoundedCornerShape(percent = 50),
                    )
                    .clickable(enabled = prevEnabled) { goTo(index - 1) }
                    .padding(horizontal = 16.dp, vertical = 13.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.Center,
            ) {
                Icon(
                    imageVector = if (lang.rtl) {
                        Icons.AutoMirrored.Rounded.KeyboardArrowRight
                    } else {
                        Icons.AutoMirrored.Rounded.KeyboardArrowLeft
                    },
                    contentDescription = null,
                    tint = if (prevEnabled) wuduGold() else wuduGold().copy(alpha = 0.4f),
                    modifier = Modifier.size(22.dp),
                )
                Spacer(modifier = Modifier.width(6.dp))
                Text(
                    text = stringResource(R.string.wudu_previous),
                    fontSize = 15.sp,
                    fontWeight = FontWeight.Bold,
                    color = if (prevEnabled) wuduCream() else wuduCream().copy(alpha = 0.45f),
                )
            }
            val nextEnabled = index < wuduSteps.lastIndex
            Row(
                modifier = Modifier
                    .weight(1f)
                    .clip(RoundedCornerShape(percent = 50))
                    .background(if (nextEnabled) wuduGoldSoft() else wuduCard().copy(alpha = 0.45f))
                    .border(
                        1.dp,
                        wuduGold().copy(alpha = if (nextEnabled) 1f else 0.3f),
                        RoundedCornerShape(percent = 50),
                    )
                    .clickable(enabled = nextEnabled) { goTo(index + 1) }
                    .padding(horizontal = 16.dp, vertical = 13.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.Center,
            ) {
                Text(
                    text = stringResource(R.string.wudu_next),
                    fontSize = 15.sp,
                    fontWeight = FontWeight.Bold,
                    color = if (nextEnabled) MaterialTheme.colorScheme.onSecondary else wuduCream().copy(alpha = 0.45f),
                )
                Spacer(modifier = Modifier.width(6.dp))
                Icon(
                    imageVector = if (lang.rtl) {
                        Icons.AutoMirrored.Rounded.KeyboardArrowLeft
                    } else {
                        Icons.AutoMirrored.Rounded.KeyboardArrowRight
                    },
                    contentDescription = null,
                    tint = if (nextEnabled) MaterialTheme.colorScheme.onSecondary else wuduGold().copy(alpha = 0.4f),
                    modifier = Modifier.size(22.dp),
                )
            }
        }

        Spacer(modifier = Modifier.height(24.dp))

        // Nota clave: una vez basta, tres es sunnah.
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(20.dp))
                .background(wuduGold().copy(alpha = 0.14f))
                .border(1.dp, wuduGold().copy(alpha = 0.6f), RoundedCornerShape(20.dp))
                .padding(16.dp),
            verticalAlignment = Alignment.Top,
        ) {
            Icon(
                imageVector = Icons.Rounded.CheckCircle,
                contentDescription = null,
                tint = wuduGold(),
                modifier = Modifier.size(26.dp),
            )
            Spacer(modifier = Modifier.width(10.dp))
            Text(
                text = stringResource(R.string.wudu_once_note),
                fontSize = 15.sp,
                lineHeight = 24.sp,
                color = wuduCream().copy(alpha = 0.95f),
                modifier = Modifier.weight(1f),
            )
        }

        Spacer(modifier = Modifier.height(26.dp))

        // Guías complementarias.
        Text(
            text = stringResource(R.string.wudu_guides_title),
            fontSize = 21.sp,
            fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Serif,
            color = wuduGold(),
            modifier = Modifier.fillMaxWidth(),
            textAlign = TextAlign.Center,
        )
        Spacer(modifier = Modifier.height(14.dp))

        wuduGuides.forEachIndexed { guideIndex, guide ->
            val expanded = expandedGuide == guideIndex
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(20.dp))
                    .background(wuduCard())
                    .border(1.dp, wuduGold().copy(alpha = 0.5f), RoundedCornerShape(20.dp))
                    .clickable {
                        expandedGuide = if (expanded) -1 else guideIndex
                    }
                    .padding(16.dp),
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        modifier = Modifier
                            .size(44.dp)
                            .clip(CircleShape)
                            .background(wuduGold().copy(alpha = 0.18f))
                            .border(1.dp, wuduGold().copy(alpha = 0.7f), CircleShape),
                        contentAlignment = Alignment.Center,
                    ) {
                        Icon(
                            imageVector = guide.icon,
                            contentDescription = null,
                            tint = wuduGold(),
                            modifier = Modifier.size(24.dp),
                        )
                    }
                    Spacer(modifier = Modifier.width(12.dp))
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = guide.title(lang),
                            fontSize = 17.sp,
                            fontWeight = FontWeight.Bold,
                            color = wuduCream(),
                        )
                        Text(
                            text = if (lang == LessonLang.AR) guide.titleEs else guide.titleAr,
                            fontSize = 13.sp,
                            color = wuduGold().copy(alpha = 0.9f),
                        )
                    }
                    Icon(
                        imageVector = if (lang.rtl) {
                            if (expanded) Icons.AutoMirrored.Rounded.KeyboardArrowLeft else Icons.AutoMirrored.Rounded.KeyboardArrowRight
                        } else {
                            if (expanded) Icons.AutoMirrored.Rounded.KeyboardArrowLeft else Icons.AutoMirrored.Rounded.KeyboardArrowRight
                        },
                        contentDescription = null,
                        tint = wuduGold(),
                        modifier = Modifier.size(26.dp),
                    )
                }
                if (expanded) {
                    Spacer(modifier = Modifier.height(12.dp))
                    guide.items(lang).forEach { item ->
                        Row(verticalAlignment = Alignment.Top) {
                            Text(
                                text = "◆",
                                fontSize = 11.sp,
                                color = wuduGold(),
                                modifier = Modifier.padding(top = 5.dp),
                            )
                            Spacer(modifier = Modifier.width(8.dp))
                            Text(
                                text = item,
                                fontSize = 15.sp,
                                lineHeight = 24.sp,
                                color = wuduCream().copy(alpha = 0.92f),
                                modifier = Modifier.weight(1f),
                            )
                        }
                        Spacer(modifier = Modifier.height(7.dp))
                    }
                }
            }
            Spacer(modifier = Modifier.height(12.dp))
        }

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(bottom = 6.dp),
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(
                imageVector = Icons.Rounded.Lightbulb,
                contentDescription = null,
                tint = wuduGoldSoft(),
                modifier = Modifier.size(18.dp),
            )
            Spacer(modifier = Modifier.width(6.dp))
            Text(
                text = stringResource(R.string.wudu_sources_note),
                fontSize = 12.5.sp,
                color = wuduCream().copy(alpha = 0.65f),
                textAlign = TextAlign.Center,
            )
        }
        Spacer(modifier = Modifier.height(8.dp))
        Text(
            text = stringResource(R.string.wudu_photos_note),
            fontSize = 11.5.sp,
            lineHeight = 17.sp,
            color = wuduGold().copy(alpha = 0.75f),
            textAlign = TextAlign.Center,
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 12.dp),
        )
        Spacer(modifier = Modifier.height(18.dp))
    }
}
