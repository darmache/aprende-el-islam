package com.islam.paratodos.content

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class ContentTextTest {
    @Test
    fun `arabic search ignores vowels and alef variants`() {
        val text = "الوُضُوءُ واجبٌ قبل الصلاة"
        assertTrue(ContentText.matches(text, "الوضوء", ContentLang.AR))
        assertTrue(ContentText.matches(text, "الصلاة", ContentLang.AR))
        assertFalse(ContentText.matches(text, "الزكاة", ContentLang.AR))
    }

    @Test
    fun `spanish search ignores accents and case`() {
        val text = "La oración es el segundo pilar del Islam"
        assertTrue(ContentText.matches(text, "ORACION", ContentLang.ES))
        assertTrue(ContentText.matches(text, "pilar", ContentLang.ES))
        assertFalse(ContentText.matches(text, "ayuno", ContentLang.ES))
    }

    @Test
    fun `all query words must appear`() {
        val text = "La ablución antes de la oración"
        assertTrue(ContentText.matches(text, "ablucion oracion", ContentLang.ES))
        assertFalse(ContentText.matches(text, "ablucion ayuno", ContentLang.ES))
    }

    @Test
    fun `blank text never matches`() {
        assertFalse(ContentText.matches("", "islam", ContentLang.ES))
        assertFalse(ContentText.matches("islam", "", ContentLang.ES))
    }

    @Test
    fun `normalization keeps useful letters`() {
        assertEquals("oracion", ContentText.normalize("ORACIÓN", ContentLang.ES))
        assertEquals("الوضوء", ContentText.normalize("الوُضُوء", ContentLang.AR))
    }
}
