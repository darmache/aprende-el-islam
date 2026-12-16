package com.islam.paratodos.ui

/**
 * يحول الأرقام العربية-الهندية (٠١٢٣) أو الفارسية (۰۱۲۳) إلى أرقام
 * لاتينية غربية (0123)، حتى تظهر الأرقام دائماً غربية في كل الواجهات.
 */
fun String.latinDigits(): String {
    if (none { it in '\u0660'..'\u0669' || it in '\u06F0'..'\u06F9' }) return this
    return buildString {
        this@latinDigits.forEach { c ->
            when (c) {
                in '\u0660'..'\u0669' -> append('0' + (c - '\u0660'))
                in '\u06F0'..'\u06F9' -> append('0' + (c - '\u06F0'))
                else -> append(c)
            }
        }
    }
}
