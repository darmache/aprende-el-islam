package com.islam.paratodos.ui

import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Architecture
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.Balance
import androidx.compose.material.icons.rounded.LibraryBooks
import androidx.compose.material.icons.rounded.EmojiPeople
import androidx.compose.material.icons.rounded.Psychology
import androidx.compose.material.icons.rounded.Shield
import androidx.compose.material.icons.rounded.Stars
import androidx.compose.material.icons.rounded.TrackChanges
import androidx.compose.material.icons.rounded.WorkspacePremium
import androidx.compose.ui.graphics.vector.ImageVector

/**
 * Contenido de las lecciones de la sección «La creencia».
 * Español, con evidencia del Corán (número de sura y aleya) y de
 * hadices auténticos (Sahih al-Bukhari / Sahih Muslim). Sin hadices
 * débiles ni citas inventadas.
 */

val beliefLessons: List<LessonDef> = listOf(
    LessonDef(
        title = "¿Qué es la creencia islámica?",
        explanation = "La creencia islámica es la certeza con que el musulmán acepta todo lo " +
            "que Allah ha comunicado: Su unidad, los ángeles, los libros, los profetas, el Día " +
            "del Juicio y el decreto divino. No se queda en palabras vacías: se acepta con el " +
            "corazón, se confiesa con la lengua y se confirma con las obras.",
        evidence = Evidence(
            ref = "Corán 4:136",
            text = "«¡Oh, creyentes! Creed en Allah, creed en Su mensajero, en el libro que Él " +
                "le reveló y en el libro que Él reveló anteriormente. Quien no crea en Allah, " +
                "en Sus ángeles, en Sus libros, en Sus mensajeros y en el Día del Juicio se " +
                "habrá extraviado lejos.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:177",
            text = "«La piedad no consiste en que volváis vuestros rostros hacia el este o " +
                "hacia el oeste; la piedad es creer en Allah, en el Día del Juicio, en los " +
                "ángeles, en los libros y en los profetas...»",
            source = "Corán",
        ),
        example = "Antes de rezar, haz una pausa y pregúntate por qué lo haces. Que tus " +
            "actos nazcan de la certeza en lo que Allah ha revelado, no solo de la costumbre " +
            "familiar o social.",
        summary = "La creencia es aceptar con el corazón todo lo que Allah ha comunicado y " +
            "confirmarlo con las obras.",
    ),
    LessonDef(
        title = "¿Qué es el Imán?",
        explanation = "Imán significa «creer». Es la fe que entra en el corazón, se confiesa " +
            "con la lengua y crece con las obras. Su mayor grado es la certeza, y se fortalece " +
            "con la obediencia y se debilita con el pecado, por eso el creyente pide a Allah " +
            "que mantenga firme su fe.",
        evidence = Evidence(
            ref = "Sahih Muslim · Kitab al-Iman",
            text = "«El imán es creer en Allah, en Sus ángeles, en Sus libros, en Sus " +
                "mensajeros, en el Día del Juicio y creer en el decreto divino, bueno o malo.»",
            source = "Hadiz auténtico",
        ),
        secondEvidence = Evidence(
            ref = "Corán 103:1-3",
            text = "«Por la vida del tiempo... el hombre está en pérdida, salvo los que creen, " +
                "practican la justicia y se recomiendan la verdad y la paciencia.»",
            source = "Corán",
        ),
        example = "Al final del día, repasa tus acciones: si hiciste algo recto, agradece a " +
            "Allah; si fallaste, pide perdón. Así la fe se mantiene viva y en aumento.",
        summary = "El imán es creer con el corazón, confesar con la lengua y confirmar con " +
            "las obras; crece con la obediencia.",
    ),
    LessonDef(
        title = "La fe en Allah.",
        explanation = "Creer en Allah es aceptar que Él es el único Dios: sin socios, sin " +
            "igual, Creador y Sostenedor de todo, con atributos de perfección —vida, poder, " +
            "ciencia, voluntad, misericordia y justicia—. Por eso se Le adora solo a Él y se " +
            "pide solo a Él.",
        evidence = Evidence(
            ref = "Corán 59:22-24",
            text = "«Él es Allah, además del cual no hay otro Dios, el Conocedor de lo oculto " +
                "y de lo manifiesto. Él es el Clemente, el Misericordioso. Él es Allah, además " +
                "del cual no hay otro Dios, el Rey, el Santo, la Paz, el Fiel, el Custodio, el " +
                "Poderoso, el Fuerte, el Excelente.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 20:14",
            text = "«Yo soy Allah, no hay dios sino Yo; adórame y establece la oración para " +
                "recordarme.»",
            source = "Corán",
        ),
        example = "Cuando algo te preocupe —un examen, una enfermedad, el dinero—, vuelve " +
            "primero a Allah en súplica antes de buscar solo soluciones humanas: así el " +
            "corazón aprende a confiar en Él.",
        summary = "Creer en Allah es reconocerlo Único y adorarlo solo a Él, con Sus atributos " +
            "de perfección.",
    ),
    LessonDef(
        title = "La fe en los ángeles.",
        explanation = "Los ángeles son seres creados de luz, obedientes a Allah, que no " +
            "desobedecen lo que Él les ordena. Cada persona tiene ángeles que la acompañan, " +
            "escriben sus obras y llevan su cuenta. Creer en ellos forma parte de la fe, y " +
            "negarlos es negar una realidad revelada.",
        evidence = Evidence(
            ref = "Corán 35:1",
            text = "«Alabado sea Allah, Creador de los cielos y de la tierra, que hizo de los " +
                "ángeles mensajeros dotados de alas, de dos, de tres y de cuatro.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:285",
            text = "«Creen en Allah, en Su mensajero, en el libro que Él le reveló y en los " +
                "que Él reveló; todos creen en Allah, en Sus ángeles, en Sus libros y en Sus " +
                "mensajeros...»",
            source = "Corán",
        ),
        example = "Si te cuesta levantarte a rezar, recuerda que los ángeles no se cansan de " +
            "adorar a Allah: tómalo como ejemplo para no rendirte y para hacer tus actos con " +
            "seriedad.",
        summary = "Creer en los ángeles es aceptarlos como seres de luz, obedientes a Allah, " +
            "que cumplen Su orden y registran nuestras obras.",
    ),
    LessonDef(
        title = "La fe en los libros revelados.",
        explanation = "Allah reveló libros a Sus profetas para guiar a la humanidad: la Torá " +
            "a Moisés, el Evangelio a Jesús y el Corán a Muhammad ﷺ, que confirma y rectifica " +
            "lo anterior. Creer en ellos es aceptar que cada libro fue una verdad revelada en " +
            "su tiempo y que el Corán es la guía final y está bien conservado.",
        evidence = Evidence(
            ref = "Corán 3:3-4",
            text = "«Él te ha revelado el libro con la verdad, confirmando lo que había antes " +
                "de él, y reveló la Torá y el Evangelio antes, como guía para la humanidad, y " +
                "reveló la Distinción (el Corán).»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 2:4",
            text = "«Creen en lo que te ha revelado y en lo que se reveló antes de ti, y " +
                "creen en la otra vida con certeza.»",
            source = "Corán",
        ),
        example = "El Corán se conservó en su texto original. Al estudiarlo, elige una " +
            "traducción fiable y lee el contexto de cada aleya antes de sacar conclusiones.",
        summary = "Creer en los libros es aceptar las revelaciones de Allah y tomar el Corán " +
            "como guía final.",
    ),
    LessonDef(
        title = "La fe en los profetas y mensajeros.",
        explanation = "Allah envió mensajeros a cada pueblo: hombres humanos que transmitieron " +
            "Su mensaje. Debemos creer en todos sin distinción, sin negar a ninguno ni " +
            "fabricar historias sobre ellos. Muhammad ﷺ es el último mensajero y con él se " +
            "completó el mensaje.",
        evidence = Evidence(
            ref = "Corán 40:78",
            text = "«No enviamos antes de ti sino hombres a los que les inspirábamos: " +
                "“Preguntad a los custodios de la revelación, si no lo sabéis.”»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 33:40",
            text = "«Muhammad no es el padre de ninguno de vosotros, sino el mensajero de " +
                "Allah y el sello de los profetas...»",
            source = "Corán",
        ),
        example = "Al leer la historia de los profetas, busca la lección que puedes aplicar: " +
            "su paciencia ante la oposición y su firmeza en la verdad son el modelo a seguir.",
        summary = "Creer en los profetas es aceptar a todos los mensajeros de Allah y seguir " +
            "al último, Muhammad ﷺ.",
    ),
    LessonDef(
        title = "La fe en el Día del Juicio.",
        explanation = "El Día del Juicio es el día en que Allah reunirá a toda la humanidad, " +
            "presentará cada obra y juzgará con justicia. Quien creyó y obró rectamente " +
            "entrará en el Paraíso por Su misericordia. Creer en él da sentido a la vida: " +
            "cada acto tendrá su consecuencia.",
        evidence = Evidence(
            ref = "Corán 99:6-7",
            text = "«En ese día, los que creyeron y obraron rectamente estarán en jardines de " +
                "delicia, y los que no creyeron ni creyeron en las aleyas de Allah, esos " +
                "estarán humillados.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 22:7",
            text = "«Ciertamente Allah no dejará de cumplir Su promesa: ciertamente hay un Día " +
                "en que se tocará la trompeta y se resucitará lo que hay en los cielos y en la " +
                "tierra...»",
            source = "Corán",
        ),
        example = "Antes de hablar mal de alguien o de tomar lo que no es tuyo, detente y " +
            "piensa: ese acto quedará escrito y será presentado ante Allah.",
        summary = "Creer en el Día del Juicio es aceptar la resurrección, la rendición de " +
            "cuentas y la justicia final de Allah.",
    ),
    LessonDef(
        title = "La fe en el decreto divino.",
        explanation = "Creer en el decreto (al-qadar) es saber que Allah sabe todo de " +
            "antemano y que nada ocurre fuera de Su voluntad y de Su sabiduría: tanto lo que " +
            "nos gusta como lo que nos duele. Esto no anula nuestra responsabilidad: elegimos " +
            "nuestras acciones y seremos juzgados por ellas.",
        evidence = Evidence(
            ref = "Corán 57:22",
            text = "«No ha ocurrido ninguna desgracia en la tierra ni en vosotros mismos que " +
                "no estuviera inscrita en un libro antes de que la creáramos.»",
            source = "Corán",
        ),
        secondEvidence = Evidence(
            ref = "Corán 4:79",
            text = "«Lo que te alcance de bien viene de Allah, y lo que te alcance de mal " +
                "viene de ti mismo.»",
            source = "Corán",
        ),
        example = "Si pierdes un empleo o algo no sale como esperabas, no te desesperes: " +
            "actúa con todo lo que depende de ti y deja el resultado en manos de Allah.",
        summary = "El decreto divino se acepta con confianza: Allah lo sabe todo, y nosotros " +
            "actuamos con responsabilidad.",
    ),
    LessonDef(
        title = "¿Qué es el Ihsán?",
        explanation = "Ihsán es hacer las cosas de la mejor manera posible, con perfección y " +
            "sinceridad, como si Allah lo viera. Es el nivel más alto de la adoración: que tus " +
            "actos —públicos o privados— nazcan de la conciencia de que Allah te observa.",
        evidence = Evidence(
            ref = "Sahih Muslim · Kitab al-Birr",
            text = "«Allah prescribió el ihsán en todo: cuando matéis, matad bien; cuando " +
                "sacrifiquéis, sacrificad bien; que cada uno de vosotros haga las cosas con " +
                "perfección.»",
            source = "Hadiz auténtico",
        ),
        secondEvidence = Evidence(
            ref = "Corán 67:2",
            text = "«Él os ha creado la muerte y la vida para probar quién de vosotros lo " +
                "hace mejor.»",
            source = "Corán",
        ),
        example = "Haz tu trabajo con esmero aunque nadie te mire: estudia, cumple tus " +
            "horarios y trata a tu familia con la misma calidad que si alguien te observara.",
        summary = "El ihsán es la excelencia en el acto y en la intención: hacer lo correcto " +
            "de la mejor manera.",
    ),
    LessonDef(
        title = "La relación entre Islam, Imán e Ihsán.",
        explanation = "El Islam es la práctica externa de las palabras y los actos, el Imán " +
            "es la creencia del corazón, y el Ihsán es la excelencia con que se unen ambos. " +
            "El mensajero de Allah los describió en tres frases y así los ordenó, como base " +
            "de toda la religión.",
        evidence = Evidence(
            ref = "Sahih Muslim · Kitab al-Iman",
            text = "«El Islam es que adores a Allah sin asociarle nada, establezcas la " +
                "oración, des la limosna obligatoria y ayunes el mes de Ramadán y hagas la " +
                "peregrinación. El imán es que creas en Allah, Sus ángeles, Sus libros, Sus " +
                "mensajeros, el Día del Juicio y en el decreto divino, bueno o malo. El " +
                "ihsán es que adores a Allah como si Le vieras, pues si no Le ves, Él te ve.»",
            source = "Hadiz auténtico",
        ),
        secondEvidence = Evidence(
            ref = "Corán 3:102",
            text = "«¡Oh, creyentes! Temed a Allah como se Le debe temer, y no muráis sino " +
                "siendo musulmanes.»",
            source = "Corán",
        ),
        example = "Practica los tres niveles a la vez: cumple tus obligaciones (islam), " +
            "afirma tu creencia con certeza (imán) y haz cada acción con la mejor intención " +
            "y el mejor esfuerzo (ihsán).",
        summary = "Islam, imán e ihsán son tres dimensiones de una misma fe: acto, creencia " +
            "y excelencia.",
    ),
)

/** Icono de cada lección de la sección «La creencia». */
val beliefLessonIcons: List<ImageVector> = listOf(
    Icons.Rounded.Shield,
    Icons.Rounded.Psychology,
    Icons.Rounded.AutoAwesome,
    Icons.Rounded.Stars,
    Icons.Rounded.LibraryBooks,
    Icons.Rounded.EmojiPeople,
    Icons.Rounded.Balance,
    Icons.Rounded.TrackChanges,
    Icons.Rounded.WorkspacePremium,
    Icons.Rounded.Architecture,
)
