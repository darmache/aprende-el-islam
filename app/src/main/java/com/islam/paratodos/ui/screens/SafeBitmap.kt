package com.islam.paratodos.ui.screens

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory

/**
 * Decodifica una imagen de assets reduciéndola a [maxDim] píxeles como
 * máximo, para evitar picos de memoria (OutOfMemoryError) en dispositivos
 * con poca RAM al mostrar imágenes grandes a pantalla completa.
 * Devuelve null si la imagen no se puede leer.
 */
fun decodeAssetBitmap(context: Context, path: String, maxDim: Int = 1200): Bitmap? = runCatching {
    val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
    context.assets.open(path).use { BitmapFactory.decodeStream(it, null, bounds) }
    var sample = 1
    var width = bounds.outWidth
    var height = bounds.outHeight
    while (width > maxDim || height > maxDim) {
        width /= 2
        height /= 2
        sample *= 2
    }
    val options = BitmapFactory.Options().apply { inSampleSize = sample }
    context.assets.open(path).use { BitmapFactory.decodeStream(it, null, options) }
}.getOrNull()
