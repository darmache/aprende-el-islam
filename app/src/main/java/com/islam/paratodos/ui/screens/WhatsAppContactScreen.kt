package com.islam.paratodos.ui.screens

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R

private const val CONTACT_NUMBER = "+213770339835"
private const val CONTACT_LINK = "https://wa.me/213770339835"
private val ContactWhatsAppGreen = Color(0xFF25D366)

/**
 * Abre el chat de WhatsApp sin cerrar nunca la app.
 *
 * El contexto local es un ContextWrapper localizado (no una Activity), por lo
 * que hace falta FLAG_ACTIVITY_NEW_TASK; sin ella Android lanza
 * AndroidRuntimeException y la app se cerraba al pulsar. Se prueba en orden:
 * WhatsApp, WhatsApp Business y, como último recurso, el navegador. Si todo
 * falla se muestra un aviso en vez de cerrar la aplicación.
 */
fun openWhatsAppContact(context: Context) {
    val link = Uri.parse(CONTACT_LINK)
    val candidates = listOf("com.whatsapp", "com.whatsapp.wsm", null)
    for (pkg in candidates) {
        val intent = Intent(Intent.ACTION_VIEW, link).apply {
            if (pkg != null) setPackage(pkg)
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        }
        try {
            context.startActivity(intent)
            return
        } catch (_: Exception) {
            // Probar el siguiente destino.
        }
    }
    Toast.makeText(
        context,
        context.getString(R.string.settings_whatsapp_missing),
        Toast.LENGTH_SHORT,
    ).show()
}

/**
 * Ventana «Comunicación por WhatsApp»: muestra el número de contacto y
 * permite pulsarlo para abrir WhatsApp y escribirnos directamente.
 */
@Composable
fun WhatsAppContactScreen(
    title: String,
    onBack: () -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val context = LocalContext.current

    fun openWhatsApp() {
        openWhatsAppContact(context)
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background)
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 20.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Spacer(modifier = Modifier.height(10.dp))

        Row(verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = onBack) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back),
                    tint = scheme.onBackground,
                    modifier = Modifier.size(26.dp),
                )
            }
            Spacer(modifier = Modifier.width(4.dp))
            Text(
                text = title,
                fontSize = 24.sp,
                fontWeight = FontWeight.Bold,
                fontFamily = FontFamily.Serif,
                color = scheme.onBackground,
            )
        }

        Box(
            contentAlignment = Alignment.Center,
            modifier = Modifier
                .align(Alignment.CenterHorizontally)
                .size(96.dp)
                .clip(CircleShape)
                .background(ContactWhatsAppGreen.copy(alpha = 0.16f)),
        ) {
            Icon(
                painter = painterResource(R.drawable.ic_whatsapp),
                contentDescription = stringResource(R.string.settings_contact),
                tint = ContactWhatsAppGreen,
                modifier = Modifier.size(52.dp),
            )
        }

        Text(
            text = stringResource(R.string.whatsapp_heading),
            fontSize = 21.sp,
            lineHeight = 30.sp,
            fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Serif,
            color = scheme.onBackground,
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )

        Text(
            text = stringResource(R.string.whatsapp_body1),
            fontSize = 16.5.sp,
            lineHeight = 27.sp,
            color = scheme.onBackground.copy(alpha = 0.88f),
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )

        Text(
            text = stringResource(R.string.whatsapp_body2),
            fontSize = 16.5.sp,
            lineHeight = 27.sp,
            color = scheme.onBackground.copy(alpha = 0.88f),
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )

        Text(
            text = stringResource(R.string.whatsapp_body3),
            fontSize = 16.5.sp,
            lineHeight = 27.sp,
            color = scheme.onBackground.copy(alpha = 0.88f),
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )

        // Tarjeta del número: pulsar el número también abre WhatsApp.
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(22.dp))
                .background(scheme.surface)
                .clickable { openWhatsApp() }
                .padding(horizontal = 20.dp, vertical = 18.dp),
        ) {
            Text(
                text = stringResource(R.string.whatsapp_number_label),
                fontSize = 13.sp,
                fontWeight = FontWeight.Medium,
                color = scheme.onSurface.copy(alpha = 0.65f),
            )
            Spacer(modifier = Modifier.height(6.dp))
            Text(
                text = CONTACT_NUMBER,
                fontSize = 26.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.primary,
                textAlign = TextAlign.Center,
            )
            Spacer(modifier = Modifier.height(4.dp))
            Text(
                text = stringResource(R.string.whatsapp_tap_number),
                fontSize = 12.5.sp,
                color = scheme.onSurface.copy(alpha = 0.6f),
                textAlign = TextAlign.Center,
            )
        }

        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(percent = 50))
                .background(ContactWhatsAppGreen)
                .clickable { openWhatsApp() }
                .padding(horizontal = 20.dp, vertical = 15.dp),
        ) {
            Icon(
                painter = painterResource(R.drawable.ic_whatsapp),
                contentDescription = stringResource(R.string.settings_contact),
                tint = Color.White,
                modifier = Modifier.size(26.dp),
            )
            Spacer(modifier = Modifier.width(10.dp))
            Text(
                text = stringResource(R.string.whatsapp_open),
                fontSize = 16.sp,
                fontWeight = FontWeight.Bold,
                color = Color.White,
            )
        }

        Text(
            text = stringResource(R.string.whatsapp_footer),
            fontSize = 14.sp,
            lineHeight = 23.sp,
            fontStyle = androidx.compose.ui.text.font.FontStyle.Italic,
            color = scheme.onBackground.copy(alpha = 0.75f),
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )

        Spacer(modifier = Modifier.height(16.dp))
    }
}
