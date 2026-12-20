package com.islam.paratodos.auth

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class AuthCryptoTest {
    @Test
    fun normalizeEmail_trimsAndLowercases() {
        assertEquals("user@example.com", AuthCrypto.normalizeEmail("  User@Example.COM "))
    }

    @Test
    fun isValidEmail_acceptsAndRejects() {
        assertTrue(AuthCrypto.isValidEmail("a.b+tag@example.co.uk"))
        assertFalse(AuthCrypto.isValidEmail("not-an-email"))
        assertFalse(AuthCrypto.isValidEmail("a@b"))
        assertFalse(AuthCrypto.isValidEmail(""))
    }

    @Test
    fun verify_acceptsCorrectPassword() {
        val salt = AuthCrypto.randomSalt()
        val hash = AuthCrypto.hashPassword("secret123", salt)
        assertTrue(AuthCrypto.verify("secret123", salt, hash))
    }

    @Test
    fun verify_rejectsWrongPasswordAndDifferentSalt() {
        val salt = AuthCrypto.randomSalt()
        val hash = AuthCrypto.hashPassword("secret123", salt)
        assertFalse(AuthCrypto.verify("otra-clave", salt, hash))
        assertFalse(AuthCrypto.verify("secret123", AuthCrypto.randomSalt(), hash))
    }
}
