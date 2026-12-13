package com.islam.paratodos.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper

/**
 * Base de datos local (SQLite) preparada para alojar 1300 lecciones:
 * 13 secciones × 100 lecciones cada una.
 *
 * En esta fase solo se crea la estructura y se siembran las secciones.
 * Las lecciones se añadirán en las siguientes fases; la tabla ya está lista
 * para recibirlas sin migraciones.
 *
 * Funciona sin conexión y no requiere dependencias externas.
 */
class AppDatabase(context: Context) : SQLiteOpenHelper(
    context.applicationContext,
    DATABASE_NAME,
    null,
    DATABASE_VERSION,
) {

    companion object {
        const val DATABASE_NAME = "islam_para_todos.db"
        const val DATABASE_VERSION = 1

        /** Número de secciones educativas. */
        const val SECTION_COUNT = 13

        /** Lecciones previstas por sección. */
        const val LESSONS_PER_SECTION = 100

        /** Total de lecciones previstas. */
        const val TOTAL_LESSONS = SECTION_COUNT * LESSONS_PER_SECTION

        const val TABLE_SECTIONS = "sections"
        const val TABLE_LESSONS = "lessons"
        const val TABLE_PROGRESS = "progress"
        const val TABLE_FAVORITES = "favorites"
    }

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(
            """
            CREATE TABLE $TABLE_SECTIONS (
                id INTEGER PRIMARY KEY,
                position INTEGER NOT NULL,
                slug TEXT NOT NULL UNIQUE,
                title_es TEXT NOT NULL,
                title_ar TEXT NOT NULL
            )
            """.trimIndent(),
        )

        db.execSQL(
            """
            CREATE TABLE $TABLE_LESSONS (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                section_index INTEGER NOT NULL,
                lesson_index INTEGER NOT NULL,
                title TEXT NOT NULL,
                summary TEXT NOT NULL DEFAULT '',
                body TEXT NOT NULL DEFAULT '',
                updated_at INTEGER NOT NULL DEFAULT 0,
                UNIQUE(section_index, lesson_index)
            )
            """.trimIndent(),
        )
        db.execSQL(
            "CREATE INDEX idx_lessons_section ON $TABLE_LESSONS(section_index, lesson_index)",
        )

        db.execSQL(
            """
            CREATE TABLE $TABLE_PROGRESS (
                lesson_key INTEGER PRIMARY KEY,
                section_index INTEGER NOT NULL,
                lesson_index INTEGER NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                updated_at INTEGER NOT NULL DEFAULT 0
            )
            """.trimIndent(),
        )

        db.execSQL(
            """
            CREATE TABLE $TABLE_FAVORITES (
                lesson_key INTEGER PRIMARY KEY,
                section_index INTEGER NOT NULL,
                lesson_index INTEGER NOT NULL,
                added_at INTEGER NOT NULL DEFAULT 0
            )
            """.trimIndent(),
        )

        seedSections(db)
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        // Conservador: no se borran datos. Las próximas fases añadirán
        // migraciones incrementales aquí.
    }

    /** Inserta las 13 secciones base (sin lecciones todavía). */
    private fun seedSections(db: SQLiteDatabase) {
        val sections = listOf(
            Triple("que-es-el-islam", "¿Qué es el Islam?", "ما هو الإسلام؟"),
            Triple("la-creencia", "La creencia", "العقيدة"),
            Triple("el-tawhid", "El Tawhid", "التوحيد"),
            Triple("los-pilares", "Los pilares del Islam", "أركان الإسلام"),
            Triple("la-oracion", "La oración (Saláh)", "الصلاة"),
            Triple("el-coran", "El Corán", "القرآن الكريم"),
            Triple("el-profeta", "El profeta Muhammad ﷺ", "النبي محمد ﷺ"),
            Triple("historias-profetas", "Historias de los profetas", "قصص الأنبياء"),
            Triple("la-mujer", "La mujer en el Islam", "المرأة في الإسلام"),
            Triple("preguntas-frecuentes", "Preguntas frecuentes", "الأسئلة الشائعة"),
            Triple("nuevos-musulmanes", "Nuevos musulmanes", "المسلمون الجدد"),
            Triple("duas-recuerdos", "Súplicas y recuerdos", "الأدعية والأذكار"),
            Triple("whatsapp", "Comunicación por WhatsApp", "التواصل عبر واتساب"),
        )
        sections.forEachIndexed { index, (slug, titleEs, titleAr) ->
            val values = ContentValues().apply {
                put("position", index)
                put("slug", slug)
                put("title_es", titleEs)
                put("title_ar", titleAr)
            }
            db.insertWithOnConflict(
                TABLE_SECTIONS,
                null,
                values,
                SQLiteDatabase.CONFLICT_IGNORE,
            )
        }
    }

    /** Clave estable de una lección, igual que la usada por la interfaz. */
    fun lessonKey(sectionIndex: Int, lessonIndex: Int): Int = sectionIndex * 100 + lessonIndex

    /** Número de lecciones ya guardadas (0 en esta fase). */
    fun lessonCount(): Int {
        readableDatabase.rawQuery("SELECT COUNT(*) FROM $TABLE_LESSONS", null).use { cursor ->
            return if (cursor.moveToFirst()) cursor.getInt(0) else 0
        }
    }

    /** Número de lecciones guardadas en una sección. */
    fun lessonCount(sectionIndex: Int): Int {
        readableDatabase.rawQuery(
            "SELECT COUNT(*) FROM $TABLE_LESSONS WHERE section_index = ?",
            arrayOf(sectionIndex.toString()),
        ).use { cursor ->
            return if (cursor.moveToFirst()) cursor.getInt(0) else 0
        }
    }

    /** Progreso guardado para una lección. */
    fun isCompleted(sectionIndex: Int, lessonIndex: Int): Boolean =
        exists(
            "SELECT 1 FROM $TABLE_PROGRESS WHERE lesson_key = ? AND completed = 1",
            lessonKey(sectionIndex, lessonIndex),
        )

    /** Marca o desmarca una lección como completada. */
    fun setCompleted(sectionIndex: Int, lessonIndex: Int, completed: Boolean) {
        val values = ContentValues().apply {
            put("lesson_key", lessonKey(sectionIndex, lessonIndex))
            put("section_index", sectionIndex)
            put("lesson_index", lessonIndex)
            put("completed", if (completed) 1 else 0)
            put("updated_at", System.currentTimeMillis())
        }
        writableDatabase.insertWithOnConflict(
            TABLE_PROGRESS,
            null,
            values,
            SQLiteDatabase.CONFLICT_REPLACE,
        )
    }

    /** Indica si una lección está en favoritos. */
    fun isFavorite(sectionIndex: Int, lessonIndex: Int): Boolean =
        exists(
            "SELECT 1 FROM $TABLE_FAVORITES WHERE lesson_key = ?",
            lessonKey(sectionIndex, lessonIndex),
        )

    /** Añade o quita una lección de favoritos; devuelve el estado final. */
    fun toggleFavorite(sectionIndex: Int, lessonIndex: Int): Boolean {
        val key = lessonKey(sectionIndex, lessonIndex)
        return if (isFavorite(sectionIndex, lessonIndex)) {
            writableDatabase.delete(TABLE_FAVORITES, "lesson_key = ?", arrayOf(key.toString()))
            false
        } else {
            val values = ContentValues().apply {
                put("lesson_key", key)
                put("section_index", sectionIndex)
                put("lesson_index", lessonIndex)
                put("added_at", System.currentTimeMillis())
            }
            writableDatabase.insertWithOnConflict(
                TABLE_FAVORITES,
                null,
                values,
                SQLiteDatabase.CONFLICT_REPLACE,
            )
            true
        }
    }

    private fun exists(sql: String, key: Int): Boolean {
        readableDatabase.rawQuery(sql, arrayOf(key.toString())).use { cursor ->
            return cursor.moveToFirst()
        }
    }
}
