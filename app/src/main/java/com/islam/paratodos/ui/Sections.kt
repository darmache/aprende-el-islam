package com.islam.paratodos.ui

import androidx.annotation.StringRes
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AutoStories
import androidx.compose.material.icons.rounded.Bedtime
import androidx.compose.material.icons.rounded.Book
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
import androidx.compose.material.icons.rounded.Savings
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
    SectionDef(R.string.section_money, Icons.Rounded.Savings, CardTone.Blue),
    SectionDef(R.string.section_afterlife, Icons.Rounded.Bedtime, CardTone.Pink),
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
