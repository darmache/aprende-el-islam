package com.islam.paratodos.content

import java.text.Normalizer
import java.util.Locale

/**
 * Normalización de texto para la búsqueda bilingüe.
 *
 * En árabe se eliminan las vocales y signos, se unifican alef, ya y ta marbuta,
 * y se quita el tatwil. En español se quitan los acentos y se unifica la
 * puntuación. Así «oración», «Oracion» y «ORACIÓN» encuentran lo mismo, y
 * «الوُضُوء» coincide con «الوضوء».
 */
object ContentText {
    private val ARABIC_MARKS = Regex("[\\u064B-\\u065F\\u0670\\u06D6-\\u06ED]")
    private val ARABIC_TATWEEL = Regex("\\u0640")
    private val WHITESPACE = Regex("\\s+")
    private val PUNCTUATION = Regex("[\\p{P}\\p{S}]+")

    fun normalize(input: String, lang: ContentLang): String {
        if (input.isBlank()) return ""
        var text = input.lowercase(Locale.ROOT)
        text = if (lang == ContentLang.AR) {
            text
                .replace(ARABIC_MARKS, "")
                .replace(ARABIC_TATWEEL, "")
                .replace('أ', 'ا')
                .replace('إ', 'ا')
                .replace('آ', 'ا')
                .replace('ٱ', 'ا')
                .replace('ى', 'ي')
                .replace('ئ', 'ي')
                .replace('ؤ', 'و')
                .replace('ة', 'ه')
        } else {
            Normalizer.normalize(text, Normalizer.Form.NFD)
                .replace(Regex("\\p{M}+"), "")
                .replace('ñ', 'n')
        }
        text = PUNCTUATION.replace(text, " ")
        return WHITESPACE.replace(text, " ").trim()
    }

    /** Todas las palabras de la consulta deben aparecer en el texto. */
    fun matches(text: String, query: String, lang: ContentLang): Boolean {
        val haystack = normalize(text, lang)
        if (haystack.isBlank()) return false
        val tokens = normalize(query, lang).split(' ').filter { it.isNotBlank() }
        if (tokens.isEmpty()) return false
        return tokens.all { haystack.contains(it) }
    }

    /** Fragmento legible alrededor de la primera coincidencia. */
    fun snippet(text: String, query: String, lang: ContentLang, radius: Int = 70): String {
        if (text.isBlank()) return ""
        val normalizedText = normalize(text, lang)
        val needle = normalize(query, lang)
        if (needle.isBlank()) return text.take(radius * 2).trim()
        val index = normalizedText.indexOf(needle)
        if (index < 0) return text.take(radius * 2).trim()
        // La normalización puede cambiar longitudes (acentos, signos), así que
        // se recorta sobre el texto original de forma conservadora.
        val start = (index - radius).coerceAtLeast(0).coerceAtMost(text.lastIndex)
        val end = (start + radius * 2).coerceAtMost(text.length)
        val fragment = text.substring(start, end).trim()
        return if (start > 0) "…$fragment" else fragment
    }
}
