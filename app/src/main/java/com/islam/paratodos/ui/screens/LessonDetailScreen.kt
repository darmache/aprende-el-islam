package com.islam.paratodos.ui.screens

import android.widget.Toast
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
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
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Favorite
import androidx.compose.material.icons.rounded.FavoriteBorder
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.School
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.ui.CardTone
import com.islam.paratodos.ui.Evidence
import com.islam.paratodos.ui.LessonDef
import com.islam.paratodos.ui.LessonStore
import com.islam.paratodos.ui.QuizQuestion
import com.islam.paratodos.ui.components.IconBadge3D
import com.islam.paratodos.ui.theme.Rose
import com.islam.paratodos.ui.theme.currentIconPrimary
import com.islam.paratodos.ui.theme.currentIconSecondary

/**
 * Detalle de una lección: título, explicación, evidencias del Corán
 * y de la Sunna auténtica, ejemplo práctico, resumen, favorito,
 * marcado de completada y salto a la lección siguiente.
 */
@Composable
fun LessonDetailScreen(
    sectionIndex: Int,
    lessonIndex: Int,
    lessons: List<LessonDef>,
    icons: List<ImageVector>,
    onBack: () -> Unit,
    onOpenLesson: (Int) -> Unit,
) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val isDark = scheme.background.luminance() < 0.5f

    val lesson: LessonDef = lessons[lessonIndex]
    val lessonId = LessonStore.lessonId(sectionIndex, lessonIndex)

    var isFavorite by remember {
        mutableStateOf(LessonStore.isFavorite(context, sectionIndex, lessonIndex))
    }
    var isCompleted by remember {
        mutableStateOf(LessonStore.isCompleted(context, sectionIndex, lessonIndex))
    }

    val hasNext = lessonIndex < lessons.lastIndex

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background),
    ) {
        // Barra superior: regreso al listado de lecciones.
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
                text = stringResource(R.string.lesson_number, lessonIndex + 1),
                fontSize = 13.sp,
                letterSpacing = 1.sp,
                fontWeight = FontWeight.SemiBold,
                color = currentIconPrimary(),
            )
        }

        LazyColumn(
            modifier = Modifier.fillMaxSize(),
            contentPadding = PaddingValues(
                start = 16.dp,
                end = 16.dp,
                top = 4.dp,
                bottom = 24.dp,
            ),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            // Título de la lección con distintivo 3D.
            item(key = "title") {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    IconBadge3D(
                        icon = icons.getOrElse(lessonIndex) { icons.first() },
                        tone = if (lessonIndex % 2 == 0) CardTone.Pink else CardTone.Blue,
                        size = androidx.compose.ui.unit.Dp(56f),
                    )
                    Spacer(modifier = Modifier.width(14.dp))
                    Text(
                        text = lesson.title,
                        fontSize = 23.sp,
                        lineHeight = 28.sp,
                        fontFamily = FontFamily.Serif,
                        fontWeight = FontWeight.Bold,
                        color = scheme.onBackground,
                    )
                }
            }

            // Explicación.
            item(key = "explanation") {
                ContentCard(
                    label = stringResource(R.string.lesson_explanation),
                    container = if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f),
                    isDark = isDark,
                ) {
                    Text(
                        text = lesson.explanation,
                        fontSize = 15.5.sp,
                        lineHeight = 24.sp,
                        color = scheme.onBackground,
                    )
                }
            }

            // Evidencia principal (Corán o hadiz auténtico).
            item(key = "evidence") {
                EvidenceCard(evidence = lesson.evidence, isDark = isDark)
            }

            // Segunda evidencia, si existe.
            lesson.secondEvidence?.let { second ->
                item(key = "evidence2") {
                    EvidenceCard(evidence = second, isDark = isDark)
                }
            }

            // Ejemplo práctico.
            lesson.example?.let { example ->
                item(key = "example") {
                    ContentCard(
                        label = stringResource(R.string.lesson_example),
                        container = if (isDark) currentIconPrimary().copy(alpha = 0.16f) else currentIconPrimary().copy(alpha = 0.12f),
                        isDark = isDark,
                    ) {
                        Text(
                            text = example,
                            fontSize = 15.5.sp,
                            lineHeight = 24.sp,
                            color = scheme.onBackground,
                        )
                    }
                }
            }

            // Resumen.
            item(key = "summary") {
                ContentCard(
                    label = stringResource(R.string.lesson_summary),
                    container = if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.20f),
                    isDark = isDark,
                ) {
                    Text(
                        text = lesson.summary,
                        fontSize = 15.5.sp,
                        lineHeight = 24.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = scheme.onBackground,
                    )
                }
            }

            // Acciones: favorito, completar y siguiente lección.
            if (lesson.questions.isNotEmpty()) {
                item(key = "quiz") {
                    QuizCard(
                        questions = lesson.questions,
                        lessonKey = LessonStore.lessonId(sectionIndex, lessonIndex),
                        isDark = isDark,
                    )
                }
            }

            item(key = "actions") {
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(10.dp),
                    ) {
                        // Favorito.
                        OutlinedButton(
                            onClick = {
                                isFavorite = LessonStore.toggleFavorite(
                                    context, sectionIndex, lessonIndex,
                                )
                            },
                            modifier = Modifier
                                .weight(1f)
                                .height(50.dp),
                            shape = RoundedCornerShape(25.dp),
                            border = androidx.compose.foundation.BorderStroke(
                                width = 1.5.dp,
                                color = if (isFavorite) currentIconPrimary() else scheme.outline.copy(alpha = 0.5f),
                            ),
                        ) {
                            Icon(
                                imageVector = if (isFavorite) {
                                    Icons.Rounded.Favorite
                                } else {
                                    Icons.Rounded.FavoriteBorder
                                },
                                contentDescription = null,
                                modifier = Modifier.size(19.dp),
                                tint = if (isFavorite) currentIconPrimary() else scheme.onBackground.copy(alpha = 0.7f),
                            )
                            Spacer(modifier = Modifier.width(7.dp))
                            Text(
                                text = stringResource(
                                    if (isFavorite) {
                                        R.string.action_remove_favorite
                                    } else {
                                        R.string.action_add_favorite
                                    },
                                ),
                                fontSize = 13.5.sp,
                                fontWeight = FontWeight.SemiBold,
                                color = if (isFavorite) currentIconPrimary() else scheme.onBackground.copy(alpha = 0.85f),
                                maxLines = 1,
                            )
                        }

                        // Completar / desmarcar.
                        OutlinedButton(
                            onClick = {
                                val newValue = !isCompleted
                                LessonStore.setCompleted(
                                    context, sectionIndex, lessonIndex, newValue,
                                )
                                isCompleted = newValue
                                if (newValue) {
                                    Toast.makeText(
                                        context,
                                        context.getString(R.string.lesson_completed_toast),
                                        Toast.LENGTH_SHORT,
                                    ).show()
                                }
                            },
                            modifier = Modifier
                                .weight(1f)
                                .height(50.dp),
                            shape = RoundedCornerShape(25.dp),
                            border = androidx.compose.foundation.BorderStroke(
                                width = 1.5.dp,
                                color = if (isCompleted) Color(0xFF10B981) else scheme.outline.copy(alpha = 0.5f),
                            ),
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.CheckCircle,
                                contentDescription = null,
                                modifier = Modifier.size(19.dp),
                                tint = if (isCompleted) Color(0xFF10B981) else scheme.onBackground.copy(alpha = 0.7f),
                            )
                            Spacer(modifier = Modifier.width(7.dp))
                            Text(
                                text = stringResource(
                                    if (isCompleted) {
                                        R.string.action_mark_pending
                                    } else {
                                        R.string.action_mark_completed
                                    },
                                ),
                                fontSize = 13.5.sp,
                                fontWeight = FontWeight.SemiBold,
                                color = if (isCompleted) Color(0xFF10B981) else scheme.onBackground.copy(alpha = 0.85f),
                                maxLines = 1,
                            )
                        }
                    }

                    // Lección siguiente (o fin de la sección).
                    Button(
                        onClick = {
                            if (hasNext) {
                                onOpenLesson(lessonIndex + 1)
                            } else {
                                onBack()
                            }
                        },
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(52.dp),
                        shape = RoundedCornerShape(26.dp),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = currentIconPrimary(),
                            contentColor = Color.White,
                        ),
                        elevation = ButtonDefaults.buttonElevation(
                            defaultElevation = 6.dp,
                            pressedElevation = 2.dp,
                        ),
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.School,
                            contentDescription = null,
                            modifier = Modifier.size(20.dp),
                        )
                        Spacer(modifier = Modifier.width(9.dp))
                        Text(
                            text = stringResource(
                                if (hasNext) R.string.action_next_lesson else R.string.action_finish_section,
                            ),
                            fontSize = 15.5.sp,
                            fontWeight = FontWeight.Bold,
                        )
                    }
                }
            }
        }
    }
}

/** Tarjeta genérica con etiqueta en mayúsculas. */
@Composable
private fun ContentCard(
    label: String,
    container: Color,
    isDark: Boolean,
    content: @Composable () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .padding(16.dp),
    ) {
        Text(
            text = label.uppercase(),
            fontSize = 11.5.sp,
            letterSpacing = 1.2.sp,
            fontWeight = FontWeight.Bold,
            color = if (isDark) currentIconSecondary() else currentIconPrimary(),
        )
        Spacer(modifier = Modifier.height(8.dp))
        content()
    }
}

/** Tarjeta de evidencia con referencia, texto y fuente. */
@Composable
private fun EvidenceCard(evidence: Evidence, isDark: Boolean) {
    val scheme = MaterialTheme.colorScheme
    val isQuran = evidence.source == stringResource(R.string.lesson_evidence_quran)

    ContentCard(
        label = stringResource(R.string.lesson_evidence),
        container = if (isQuran) {
            if (isDark) currentIconPrimary().copy(alpha = 0.16f) else currentIconPrimary().copy(alpha = 0.12f)
        } else {
            if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f)
        },
        isDark = isDark,
    ) {
        Text(
            text = evidence.text,
            fontSize = 15.5.sp,
            lineHeight = 24.sp,
            fontFamily = FontFamily.Serif,
            fontStyle = androidx.compose.ui.text.font.FontStyle.Italic,
            color = scheme.onBackground,
        )
        Spacer(modifier = Modifier.height(10.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
            // Distintivo de la fuente.
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(12.dp))
                    .background(if (isQuran) currentIconPrimary() else Color(0xFF2563EB))
                    .padding(horizontal = 10.dp, vertical = 4.dp),
            ) {
                Text(
                    text = evidence.source,
                    fontSize = 11.5.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color.White,
                )
            }
            Spacer(modifier = Modifier.width(8.dp))
            Text(
                text = evidence.ref,
                fontSize = 13.sp,
                fontWeight = FontWeight.SemiBold,
                color = scheme.onBackground.copy(alpha = 0.75f),
            )
        }
    }
}

/** Cuadro de repaso: tres preguntas con corrección inmediata. */
@Composable
private fun QuizCard(
    questions: List<QuizQuestion>,
    lessonKey: Int,
    isDark: Boolean,
) {
    val scheme = MaterialTheme.colorScheme
    val answers = remember(lessonKey) {
        mutableStateListOf<Int>().apply { repeat(questions.size) { add(-1) } }
    }
    val answeredCount = answers.count { it >= 0 }
    val correctCount = questions.indices.count { answers[it] == questions[it].correctIndex }
    val container = if (isDark) MaterialTheme.colorScheme.surfaceVariant else currentIconSecondary().copy(alpha = 0.14f)
    val labelColor = currentIconSecondary()

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .background(container)
            .padding(16.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = stringResource(R.string.quiz_title).uppercase(),
                fontSize = 11.5.sp,
                letterSpacing = 1.2.sp,
                fontWeight = FontWeight.Bold,
                color = labelColor,
            )
            Spacer(modifier = Modifier.weight(1f))
            if (answeredCount > 0) {
                Text(
                    text = stringResource(R.string.quiz_score, correctCount, questions.size),
                    fontSize = 12.5.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = Color(0xFF10B981),
                )
            }
        }
        Spacer(modifier = Modifier.height(4.dp))
        Text(
            text = stringResource(R.string.quiz_count, questions.size),
            fontSize = 13.sp,
            color = scheme.onBackground.copy(alpha = 0.70f),
        )

        questions.forEachIndexed { index, question ->
            Spacer(modifier = Modifier.height(14.dp))
            QuizQuestionItem(
                index = index,
                question = question,
                selected = answers.getOrElse(index) { -1 },
                isDark = isDark,
                onSelect = { optionIndex ->
                    if (answers[index] < 0) answers[index] = optionIndex
                },
            )
        }
    }
}

/** Una pregunta con sus opciones y la corrección tras responder. */
@Composable
private fun QuizQuestionItem(
    index: Int,
    question: QuizQuestion,
    selected: Int,
    isDark: Boolean,
    onSelect: (Int) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val green = Color(0xFF10B981)
    val red = Color(0xFFEF4444)
    val labelColor = currentIconSecondary()
    val answered = selected >= 0
    val wasCorrect = selected == question.correctIndex

    Text(
        text = stringResource(R.string.quiz_question, index + 1),
        fontSize = 12.sp,
        letterSpacing = 0.6.sp,
        fontWeight = FontWeight.Bold,
        color = labelColor,
    )
    Spacer(modifier = Modifier.height(5.dp))
    Text(
        text = question.question,
        fontSize = 15.sp,
        lineHeight = 21.sp,
        fontWeight = FontWeight.SemiBold,
        color = scheme.onBackground,
    )
    Spacer(modifier = Modifier.height(9.dp))

    question.options.forEachIndexed { optionIndex, option ->
        val isCorrectOption = optionIndex == question.correctIndex
        val isSelected = optionIndex == selected
        val markColor = when {
            answered && isSelected && isCorrectOption -> green
            answered && isSelected && !isCorrectOption -> red
            answered && isCorrectOption -> green
            else -> scheme.onBackground.copy(alpha = 0.45f)
        }
        val optionBg = when {
            answered && isSelected && isCorrectOption -> green.copy(alpha = 0.16f)
            answered && isSelected && !isCorrectOption -> red.copy(alpha = 0.16f)
            answered && isCorrectOption -> green.copy(alpha = 0.10f)
            answered -> scheme.onBackground.copy(alpha = 0.05f)
            else -> if (isDark) Color.White.copy(alpha = 0.05f) else Color.White
        }

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(14.dp))
                .background(optionBg)
                .border(
                    width = 1.5.dp,
                    color = if (answered) {
                        markColor.copy(alpha = 0.55f)
                    } else {
                        scheme.outline.copy(alpha = 0.35f)
                    },
                    shape = RoundedCornerShape(14.dp),
                )
                .clickable(enabled = !answered) { onSelect(optionIndex) }
                .padding(horizontal = 12.dp, vertical = 10.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(
                modifier = Modifier
                    .size(18.dp)
                    .border(2.dp, markColor, CircleShape),
                contentAlignment = Alignment.Center,
            ) {
                if (isSelected) {
                    Box(
                        modifier = Modifier
                            .size(9.dp)
                            .background(markColor, CircleShape),
                    )
                }
            }
            Spacer(modifier = Modifier.width(11.dp))
            Text(
                text = option,
                fontSize = 14.sp,
                lineHeight = 19.sp,
                color = scheme.onBackground.copy(
                    alpha = if (answered && !isSelected && !isCorrectOption) 0.55f else 1f,
                ),
            )
        }
        Spacer(modifier = Modifier.height(7.dp))
    }

    if (answered) {
        Text(
            text = if (wasCorrect) {
                stringResource(R.string.quiz_correct)
            } else {
                "${stringResource(R.string.quiz_wrong)} ${question.options[question.correctIndex]}"
            },
            fontSize = 13.5.sp,
            fontWeight = FontWeight.Bold,
            color = if (wasCorrect) green else red,
        )
        Spacer(modifier = Modifier.height(3.dp))
        Text(
            text = question.explanation,
            fontSize = 13.sp,
            lineHeight = 19.sp,
            color = scheme.onBackground.copy(alpha = 0.72f),
        )
    }
}
