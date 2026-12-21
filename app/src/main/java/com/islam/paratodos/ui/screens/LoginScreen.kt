package com.islam.paratodos.ui.screens

import android.widget.Toast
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
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.CircularProgressIndicator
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
import androidx.compose.runtime.rememberCoroutineScope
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
import com.islam.paratodos.supabase.SupabaseClient
import com.islam.paratodos.supabase.SupabaseConfig
import com.islam.paratodos.supabase.SupabaseOutcome
import com.islam.paratodos.supabase.SupabaseSync
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

@StringRes
private fun AuthResult.errorRes(): Int = when (this) {
    AuthResult.INVALID_EMAIL -> R.string.auth_err_invalid_email
    AuthResult.WEAK_PASSWORD -> R.string.auth_err_weak_password
    AuthResult.EMAIL_EXISTS -> R.string.auth_err_email_exists
    AuthResult.NO_ACCOUNT -> R.string.auth_err_no_account
    AuthResult.WRONG_PASSWORD -> R.string.auth_err_wrong_password
    AuthResult.NETWORK_ERROR -> R.string.auth_err_network
    AuthResult.SUPABASE_ERROR -> R.string.auth_err_supabase
    AuthResult.INVALID_RECOVERY_CODE -> R.string.auth_err_invalid_code
    AuthResult.EMAIL_CONFIRM_REQUIRED -> R.string.auth_supabase_confirm
    AuthResult.SUCCESS -> R.string.auth_title
}

/**
 * Pantalla obligatoria de acceso por correo y contraseña.
 *
 * Con Supabase configurado autentica contra Supabase Auth y sincroniza
 * el progreso con Postgres; sin configuración usa la cuenta local del
 * dispositivo. No hay modo invitado.
 */
@Composable
fun LoginScreen(onAuthenticated: (String) -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val scope = rememberCoroutineScope()
    var email by remember { mutableStateOf("") }
    var password by remember { mutableStateOf("") }
    var registerMode by remember { mutableStateOf(true) }
    var showPassword by remember { mutableStateOf(false) }
    var busy by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<AuthResult?>(null) }
    var recoveryCodeToShow by remember { mutableStateOf<String?>(null) }
    var pendingSuccessEmail by remember { mutableStateOf<String?>(null) }
    var showForgot by remember { mutableStateOf(false) }
    var recEmail by remember { mutableStateOf("") }
    var recCode by remember { mutableStateOf("") }
    var recNewPassword by remember { mutableStateOf("") }
    var forgotError by remember { mutableStateOf<AuthResult?>(null) }
    val resetDoneMsg = stringResource(R.string.auth_password_reset_done)

    fun finishSuccess(normalizedEmail: String) {
        onAuthenticated(normalizedEmail)
    }

    fun submitLocal() {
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
            if (registerMode) {
                val code = AuthStore.takePendingRecoveryCode()
                if (code != null) {
                    pendingSuccessEmail = normalized
                    recoveryCodeToShow = code
                } else {
                    finishSuccess(normalized)
                }
            } else {
                finishSuccess(normalized)
            }
        }
    }

    fun submitSupabase() {
        busy = true
        scope.launch {
            val outcome = withContext(Dispatchers.IO) {
                val client = SupabaseClient()
                val normalized = AuthCrypto.normalizeEmail(email)
                if (registerMode) client.signUp(normalized, password) else client.signIn(normalized, password)
            }
            busy = false
            when (outcome) {
                is SupabaseOutcome.Ok -> {
                    val previousEmail = AuthStore.currentEmail(context)
                    // Crea también la cuenta local espejo para que el
                    // progreso por cuenta siga funcionando sin red.
                    if (registerMode) {
                        AuthStore.register(context, email, password)
                    } else {
                        AuthStore.login(context, email, password)
                    }
                    val normalized = AuthCrypto.normalizeEmail(email)
                    AuthStore.saveSupabaseSession(
                        context,
                        outcome.session.accessToken,
                        outcome.session.refreshToken,
                        outcome.session.userId,
                    )
                    AccountSync.switchTo(context, previousEmail, normalized)
                    AuthStore.takePendingRecoveryCode()
                    SupabaseSync.syncNow(context)
                    finishSuccess(normalized)
                }
                is SupabaseOutcome.Fail -> error = outcome.result
            }
        }
    }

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
            enabled = !busy,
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
            enabled = !busy,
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

        if (busy) {
            CircularProgressIndicator()
        }

        Button(
            onClick = { if (SupabaseConfig.isConfigured) submitSupabase() else submitLocal() },
            enabled = !busy,
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text(stringResource(if (registerMode) R.string.auth_register else R.string.auth_login))
        }

        TextButton(
            onClick = {
                registerMode = !registerMode
                error = null
            },
            enabled = !busy,
        ) {
            Text(
                stringResource(
                    if (registerMode) R.string.auth_switch_to_login else R.string.auth_switch_to_register,
                ),
            )
        }

        if (!registerMode) {
            TextButton(
                onClick = {
                    recEmail = email
                    forgotError = null
                    showForgot = true
                },
                enabled = !busy,
            ) {
                Text(stringResource(R.string.auth_forgot_password))
            }
        }

        recoveryCodeToShow?.let { code ->
            AlertDialog(
                onDismissRequest = { },
                title = { Text(stringResource(R.string.auth_recovery_save_title)) },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                        Text(stringResource(R.string.auth_recovery_save_body))
                        Text(
                            text = code,
                            fontSize = 24.sp,
                            fontWeight = FontWeight.Bold,
                            color = scheme.primary,
                        )
                    }
                },
                confirmButton = {
                    Button(
                        onClick = {
                            val target = pendingSuccessEmail
                            recoveryCodeToShow = null
                            pendingSuccessEmail = null
                            if (target != null) finishSuccess(target)
                        },
                    ) {
                        Text(stringResource(R.string.auth_done))
                    }
                },
            )
        }

        if (showForgot) {
            AlertDialog(
                onDismissRequest = { showForgot = false },
                title = { Text(stringResource(R.string.auth_recovery_title)) },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                        OutlinedTextField(
                            value = recEmail,
                            onValueChange = { recEmail = it; forgotError = null },
                            label = { Text(stringResource(R.string.auth_email)) },
                            singleLine = true,
                            modifier = Modifier.fillMaxWidth(),
                        )
                        OutlinedTextField(
                            value = recCode,
                            onValueChange = { recCode = it; forgotError = null },
                            label = { Text(stringResource(R.string.auth_recovery_code_label)) },
                            singleLine = true,
                            modifier = Modifier.fillMaxWidth(),
                        )
                        OutlinedTextField(
                            value = recNewPassword,
                            onValueChange = { recNewPassword = it; forgotError = null },
                            label = { Text(stringResource(R.string.auth_new_password_label)) },
                            singleLine = true,
                            visualTransformation = PasswordVisualTransformation(),
                            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Password),
                            modifier = Modifier.fillMaxWidth(),
                        )
                        forgotError?.let { res ->
                            if (res != AuthResult.SUCCESS) {
                                Text(
                                    text = stringResource(res.errorRes()),
                                    color = MaterialTheme.colorScheme.error,
                                    fontSize = 14.sp,
                                )
                            }
                        }
                    }
                },
                confirmButton = {
                    Button(
                        onClick = {
                            val result = AuthStore.resetPasswordWithRecovery(
                                context, recEmail, recCode, recNewPassword,
                            )
                            forgotError = result
                            if (result == AuthResult.SUCCESS) {
                                showForgot = false
                                password = ""
                                recNewPassword = ""
                                recCode = ""
                                Toast.makeText(context, resetDoneMsg, Toast.LENGTH_LONG).show()
                            }
                        },
                    ) {
                        Text(stringResource(R.string.auth_done))
                    }
                },
                dismissButton = {
                    TextButton(onClick = { showForgot = false }) {
                        Text(stringResource(R.string.auth_cancel))
                    }
                },
            )
        }
    }
}
