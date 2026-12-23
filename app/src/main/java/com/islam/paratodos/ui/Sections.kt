package com.islam.paratodos.ui

import androidx.annotation.StringRes
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AccessTime
import androidx.compose.material.icons.rounded.Architecture
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.AutoStories
import androidx.compose.material.icons.rounded.Balance
import androidx.compose.material.icons.rounded.Bedtime
import androidx.compose.material.icons.rounded.Book
import androidx.compose.material.icons.rounded.Campaign
import androidx.compose.material.icons.rounded.FormatListNumbered
import androidx.compose.material.icons.rounded.GppBad
import androidx.compose.material.icons.rounded.LibraryBooks
import androidx.compose.material.icons.rounded.LightMode
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.Explore
import androidx.compose.material.icons.rounded.Gavel
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material.icons.rounded.Handshake
import androidx.compose.material.icons.rounded.HowToReg
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.LocalLibrary
import androidx.compose.material.icons.rounded.MenuBook
import androidx.compose.material.icons.rounded.Message
import androidx.compose.material.icons.rounded.Mosque
import androidx.compose.material.icons.rounded.NightsStay
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material.icons.rounded.PersonAdd
import androidx.compose.material.icons.rounded.QuestionAnswer
import androidx.compose.material.icons.rounded.RecordVoiceOver
import androidx.compose.material.icons.rounded.Payments
import androidx.compose.material.icons.rounded.Translate
import androidx.compose.material.icons.rounded.VolunteerActivism
import androidx.compose.material.icons.rounded.WaterDrop
import androidx.compose.material.icons.rounded.Woman
import androidx.compose.ui.graphics.vector.ImageVector
import com.islam.paratodos.R
import com.islam.paratodos.ui.components.IslamicIcons

/** Tono de las tarjetas de sección: rosa claro o azul claro. */
enum class CardTone { Pink, Blue }

/** Definición de una sección de la pantalla principal. */
data class SectionDef(
    @StringRes val titleRes: Int,
    val icon: ImageVector,
    val tone: CardTone,
    val hidden: Boolean = false,
)

/**
 * Las quince ventanas educativas de la pantalla principal, en el orden
 * establecido. Cada ventana albergará hasta 120 lecciones (1800 en total)
 * en el almacenamiento local; en esta fase solo se prepara la estructura.
 */
val homeSections: List<SectionDef> = listOf(
    SectionDef(R.string.section_what_is_islam, Icons.Rounded.MenuBook, CardTone.Pink),
    SectionDef(R.string.section_belief, Icons.Rounded.NightsStay, CardTone.Blue),
    SectionDef(R.string.section_tawhid, Icons.Rounded.LocalLibrary, CardTone.Pink),
    SectionDef(R.string.section_pillars, Icons.Rounded.Mosque, CardTone.Blue),
    SectionDef(R.string.section_prayer, IslamicIcons.Sujud, CardTone.Pink),
    SectionDef(R.string.section_quran, Icons.Rounded.Book, CardTone.Blue),
    SectionDef(R.string.section_prophet, Icons.Rounded.Person, CardTone.Pink),
    SectionDef(R.string.section_prophets_stories, Icons.Rounded.AutoStories, CardTone.Blue),
    SectionDef(R.string.section_women, Icons.Rounded.Woman, CardTone.Pink),
    SectionDef(R.string.section_wudu, Icons.Rounded.WaterDrop, CardTone.Blue),
    SectionDef(R.string.section_new_muslims, Icons.Rounded.PersonAdd, CardTone.Pink),
    SectionDef(R.string.section_duas, Icons.Rounded.RecordVoiceOver, CardTone.Blue),
    SectionDef(R.string.section_whatsapp, Icons.Rounded.Message, CardTone.Pink),
    SectionDef(R.string.section_hadith, Icons.Rounded.AutoStories, CardTone.Blue),
    SectionDef(R.string.section_fiqh, Icons.Rounded.Gavel, CardTone.Pink),
    SectionDef(R.string.section_responses, Icons.Rounded.QuestionAnswer, CardTone.Blue),
    SectionDef(R.string.section_morals, Icons.Rounded.VolunteerActivism, CardTone.Pink),
    SectionDef(R.string.section_family, Icons.Rounded.Groups, CardTone.Blue),
    SectionDef(R.string.section_history, Icons.Rounded.Explore, CardTone.Pink),
    SectionDef(R.string.section_money, Icons.Rounded.Payments, CardTone.Blue),
    SectionDef(R.string.section_afterlife, Icons.Rounded.Bedtime, CardTone.Pink),
    SectionDef(R.string.section_catholics, Icons.Rounded.Balance, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_orthodox, Icons.Rounded.Architecture, CardTone.Pink, hidden = true),
    SectionDef(R.string.section_protestants, Icons.Rounded.FormatListNumbered, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_jehovah_witnesses, Icons.Rounded.Campaign, CardTone.Pink, hidden = true),
    SectionDef(R.string.section_mormons, Icons.Rounded.AutoAwesome, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_adventists, Icons.Rounded.AccessTime, CardTone.Pink, hidden = true),
    SectionDef(R.string.section_evangelicals, Icons.Rounded.RecordVoiceOver, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_jews_orthodox, Icons.Rounded.LibraryBooks, CardTone.Pink, hidden = true),
    SectionDef(R.string.section_jews_conservative, Icons.Rounded.LocalLibrary, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_jews_reform, Icons.Rounded.AutoStories, CardTone.Pink, hidden = true),
    SectionDef(R.string.section_jews_karaite, Icons.Rounded.Book, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_atheists, Icons.Rounded.GppBad, CardTone.Pink, hidden = true),
    SectionDef(R.string.section_agnostics, Icons.Rounded.Lightbulb, CardTone.Blue, hidden = true),
    SectionDef(R.string.section_quran_messages, Icons.Rounded.MenuBook, CardTone.Pink),
    SectionDef(R.string.section_divine_names, Icons.Rounded.LightMode, CardTone.Blue),
)

/**
 * Icono de cada lección de la sección «¿Qué es el Islam?»
 * (uno distinto por lección, para el distintivo tridimensional).
 */
val lessonIcons: List<ImageVector> = listOf(
    Icons.Rounded.Lightbulb,
    Icons.Rounded.NightsStay,
    Icons.Rounded.Explore,
    Icons.Rounded.Person,
    Icons.Rounded.RecordVoiceOver,
    Icons.Rounded.Groups,
    Icons.Rounded.VolunteerActivism,
    Icons.Rounded.Gavel,
    Icons.Rounded.Handshake,
    Icons.Rounded.HowToReg,
)
