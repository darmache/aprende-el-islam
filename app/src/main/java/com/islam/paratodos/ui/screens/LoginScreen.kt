package com.islam.paratodos.ui.screens

import androidx.annotation.StringRes
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material.icons.rounded.Mail
import androidx.compose.material.icons.rounded.Visibility
import androidx.compose.material.icons.rounded.VisibilityOff
import androidx.compose.material3.Button
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.text.input.VisualTransformation
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import com.islam.paratodos.auth.AccountSync
import com.islam.paratodos.auth.AuthCrypto
import com.islam.paratodos.auth.AuthResult
import com.islam.paratodos.auth.AuthStore

@StringRes
private fun AuthResult.errorRes(): Int = when (this) {
    AuthResult.INVALID_EMAIL -> R.string.auth_err_invalid_email
    AuthResult.WEAK_PASSWORD -> R.string.auth_err_weak_password
    AuthResult.EMAIL_EXISTS -> R.string.auth_err_email_exists
    AuthResult.NO_ACCOUNT -> R.string.auth_err_no_account
    AuthResult.WRONG_PASSWORD -> R.string.auth_err_wrong_password
    AuthResult.SUCCESS -> R.string.auth_title
}

/**
 * Pantalla obligatoria de acceso por correo y contraseña.
 *
 * No hay modo invitado: sin cuenta válida no se muestra el contenido.
 * Al autenticarse se restaura el progreso guardado de esa cuenta.
 */
@Composable
fun LoginScreen(onAuthenticated: (String) -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    var email by remember { mutableStateOf("") }
    var password by remember { mutableStateOf("") }
    var registerMode by remember { mutableStateOf(true) }
    var showPassword by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<AuthResult?>(null) }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background)
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 24.dp, vertical = 32.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(
            text = stringResource(R.string.app_name),
            fontSize = 30.sp,
            fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Serif,
            color = scheme.onBackground,
        )
        Text(
            text = stringResource(R.string.auth_title),
            fontSize = 24.sp,
            fontWeight = FontWeight.Bold,
            color = scheme.onBackground,
        )
        Text(
            text = stringResource(R.string.auth_subtitle),
            fontSize = 15.sp,
            color = scheme.onBackground.copy(alpha = 0.75f),
        )

        OutlinedTextField(
            value = email,
            onValueChange = { email = it; error = null },
            label = { Text(stringResource(R.string.auth_email)) },
            leadingIcon = { Icon(Icons.Rounded.Mail, contentDescription = null) },
            singleLine = true,
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Email),
            modifier = Modifier.fillMaxWidth(),
        )

        OutlinedTextField(
            value = password,
            onValueChange = { password = it; error = null },
            label = { Text(stringResource(R.string.auth_password)) },
            leadingIcon = { Icon(Icons.Rounded.Lock, contentDescription = null) },
            trailingIcon = {
                IconButton(onClick = { showPassword = !showPassword }) {
                    Icon(
                        imageVector = if (showPassword) Icons.Rounded.VisibilityOff else Icons.Rounded.Visibility,
                        contentDescription = stringResource(
                            if (showPassword) R.string.auth_hide_password else R.string.auth_show_password,
                        ),
                    )
                }
            },
            singleLine = true,
            visualTransformation = if (showPassword) VisualTransformation.None else PasswordVisualTransformation(),
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Password),
            modifier = Modifier.fillMaxWidth(),
        )

        error?.let { result ->
            if (result != AuthResult.SUCCESS) {
                Text(
                    text = stringResource(result.errorRes()),
                    color = MaterialTheme.colorScheme.error,
                    fontSize = 14.sp,
                )
            }
        }

        Button(
            onClick = {
                val previousEmail = AuthStore.currentEmail(context)
                val result = if (registerMode) {
                    AuthStore.register(context, email, password)
                } else {
                    AuthStore.login(context, email, password)
                }
                error = result
                if (result == AuthResult.SUCCESS) {
                    val normalized = AuthCrypto.normalizeEmail(email)
                    AccountSync.switchTo(context, previousEmail, normalized)
                    onAuthenticated(normalized)
                }
            },
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text(stringResource(if (registerMode) R.string.auth_register else R.string.auth_login))
        }

        TextButton(
            onClick = {
                registerMode = !registerMode
                error = null
            },
        ) {
            Text(
                stringResource(
                    if (registerMode) R.string.auth_switch_to_login else R.string.auth_switch_to_register,
                ),
            )
        }
    }
}
