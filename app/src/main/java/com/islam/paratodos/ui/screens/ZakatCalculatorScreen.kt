package com.islam.paratodos.ui.screens

import android.content.Context
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.islam.paratodos.R
import java.text.NumberFormat
import java.util.Locale

private fun parseAmount(text: String): Double {
    val cleaned = text.replace("٬", "").replace("٫", ".").replace(" ", "").replace(",", ".")
    return cleaned.toDoubleOrNull() ?: 0.0
}

@Composable
private fun AmountField(
    label: String,
    value: String,
    onChange: (String) -> Unit,
) {
    OutlinedTextField(
        value = value,
        onValueChange = onChange,
        label = { Text(label) },
        singleLine = true,
        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
        modifier = Modifier.fillMaxWidth(),
    )
}

/** Calculadora de zakat: suma el patrimonio, resta deudas y aplica el 2,5 %. */
@Composable
fun ZakatCalculatorScreen(langAr: Boolean, onBack: () -> Unit) {
    val context = LocalContext.current
    val scheme = MaterialTheme.colorScheme
    val prefs = remember { context.getSharedPreferences("zakat_calc_v1", Context.MODE_PRIVATE) }
    var cash by remember { mutableStateOf(prefs.getString("cash", "") ?: "") }
    var goldGrams by remember { mutableStateOf(prefs.getString("gold", "") ?: "") }
    var silverGrams by remember { mutableStateOf(prefs.getString("silver", "") ?: "") }
    var trade by remember { mutableStateOf(prefs.getString("trade", "") ?: "") }
    var debts by remember { mutableStateOf(prefs.getString("debts", "") ?: "") }
    var goldPrice by remember { mutableStateOf(prefs.getString("gold_price", "") ?: "") }
    var silverPrice by remember { mutableStateOf(prefs.getString("silver_price", "") ?: "") }

    fun save() {
        prefs.edit()
            .putString("cash", cash)
            .putString("gold", goldGrams)
            .putString("silver", silverGrams)
            .putString("trade", trade)
            .putString("debts", debts)
            .putString("gold_price", goldPrice)
            .putString("silver_price", silverPrice)
            .apply()
    }

    fun field(
        current: String,
        set: (String) -> Unit,
    ): (String) -> Unit = { v -> set(v); save() }

    val assets = parseAmount(cash) +
        parseAmount(goldGrams) * parseAmount(goldPrice) +
        parseAmount(silverGrams) * parseAmount(silverPrice) +
        parseAmount(trade)
    val net = (assets - parseAmount(debts)).coerceAtLeast(0.0)
    val nisabGold = 85.0 * parseAmount(goldPrice)
    val nisabSilver = if (parseAmount(silverPrice) > 0) 595.0 * parseAmount(silverPrice) else 0.0
    val threshold = when {
        nisabGold > 0 && nisabSilver > 0 -> minOf(nisabGold, nisabSilver)
        nisabGold > 0 -> nisabGold
        else -> nisabSilver
    }
    val due = if (threshold > 0 && net >= threshold) net * 0.025 else 0.0
    val fmt = remember(langAr) {
        NumberFormat.getNumberInstance(if (langAr) Locale("ar") else Locale("es")).apply {
            maximumFractionDigits = 2
            minimumFractionDigits = 0
        }
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(scheme.background)
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 18.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .statusBarsPadding()
                .padding(vertical = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            IconButton(onClick = onBack) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.action_back),
                    tint = scheme.onBackground,
                    modifier = Modifier.size(26.dp),
                )
            }
            Text(
                text = stringResource(R.string.zakat_calc_title),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.onBackground,
            )
        }

        AmountField(stringResource(R.string.zakat_cash), cash, field(cash) { cash = it })
        AmountField(stringResource(R.string.zakat_gold_grams), goldGrams, field(goldGrams) { goldGrams = it })
        AmountField(stringResource(R.string.zakat_silver_grams), silverGrams, field(silverGrams) { silverGrams = it })
        AmountField(stringResource(R.string.zakat_trade), trade, field(trade) { trade = it })
        AmountField(stringResource(R.string.zakat_debts), debts, field(debts) { debts = it })
        AmountField(stringResource(R.string.zakat_gold_price), goldPrice, field(goldPrice) { goldPrice = it })
        AmountField(stringResource(R.string.zakat_silver_price), silverPrice, field(silverPrice) { silverPrice = it })

        Spacer(modifier = Modifier.height(4.dp))
        Column(
            verticalArrangement = Arrangement.spacedBy(6.dp),
            modifier = Modifier
                .fillMaxWidth()
                .background(scheme.surfaceVariant, androidx.compose.foundation.shape.RoundedCornerShape(16.dp))
                .padding(16.dp),
        ) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text(stringResource(R.string.zakat_net), fontSize = 15.sp, color = scheme.onSurfaceVariant)
                Text(fmt.format(net), fontSize = 15.sp, fontWeight = FontWeight.Bold, color = scheme.onSurface)
            }
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text(stringResource(R.string.zakat_nisab), fontSize = 15.sp, color = scheme.onSurfaceVariant)
                Text(
                    if (threshold > 0) fmt.format(threshold) else "—",
                    fontSize = 15.sp, fontWeight = FontWeight.Bold, color = scheme.onSurface,
                )
            }
            Text(
                text = stringResource(R.string.zakat_due),
                fontSize = 15.sp,
                color = scheme.onSurfaceVariant,
            )
            Text(
                text = fmt.format(due),
                fontSize = 30.sp,
                fontWeight = FontWeight.Bold,
                color = scheme.primary,
            )
            if (threshold > 0 && net < threshold) {
                Text(
                    text = stringResource(R.string.zakat_below),
                    fontSize = 13.5.sp,
                    color = scheme.onSurfaceVariant,
                )
            }
            Text(
                text = stringResource(R.string.zakat_note),
                fontSize = 12.5.sp,
                color = scheme.onSurfaceVariant,
            )
        }
        Spacer(modifier = Modifier.height(18.dp))
    }
}
