package com.islam.paratodos.prayer

/** Ciudad con su zona horaria oficial (maneja horario de verano donde exista). */
data class PrayerCity(
    val nameAr: String,
    val nameEs: String,
    val countryAr: String,
    val countryEs: String,
    val latitude: Double,
    val longitude: Double,
    val timeZone: String,
)

/** Ciudades principales de América Latina para el cálculo de horarios. */
val latinAmericaCities: List<PrayerCity> = listOf(
    PrayerCity("مدينة مكسيكو", "Ciudad de México", "المكسيك", "México", 19.4326, -99.1332, "America/Mexico_City"),
    PrayerCity("غوادالاخارا", "Guadalajara", "المكسيك", "México", 20.6667, -103.3496, "America/Mexico_City"),
    PrayerCity("مونتيري", "Monterrey", "المكسيك", "México", 25.6866, -100.3161, "America/Monterrey"),
    PrayerCity("بويبلا", "Puebla", "المكسيك", "México", 19.0430, -98.1980, "America/Mexico_City"),
    PrayerCity("تيخوانا", "Tijuana", "المكسيك", "México", 32.5149, -117.0382, "America/Tijuana"),
    PrayerCity("ميريدا", "Mérida", "المكسيك", "México", 20.9674, -89.6244, "America/Merida"),
    PrayerCity("بوغوتا", "Bogotá", "كولومبيا", "Colombia", 4.7109, -74.0721, "America/Bogota"),
    PrayerCity("ميديلين", "Medellín", "كولومبيا", "Colombia", 6.2442, -75.5812, "America/Bogota"),
    PrayerCity("كالي", "Cali", "كولومبيا", "Colombia", 3.4216, -76.5205, "America/Bogota"),
    PrayerCity("ليما", "Lima", "بيرو", "Perú", -12.0464, -77.0428, "America/Lima"),
    PrayerCity("أريكيبا", "Arequipa", "بيرو", "Perú", -16.4090, -71.5370, "America/Lima"),
    PrayerCity("كيتو", "Quito", "الإكوادور", "Ecuador", -0.1807, -78.4678, "America/Guayaquil"),
    PrayerCity("غواياكيل", "Guayaquil", "الإكوادور", "Ecuador", -2.1709, -79.9224, "America/Guayaquil"),
    PrayerCity("سانتياغو", "Santiago", "تشيلي", "Chile", -33.4489, -70.6693, "America/Santiago"),
    PrayerCity("بوينس آيرس", "Buenos Aires", "الأرجنتين", "Argentina", -34.6037, -58.3816, "America/Argentina/Buenos_Aires"),
    PrayerCity("قرطبة", "Córdoba", "الأرجنتين", "Argentina", -31.4201, -64.1888, "America/Argentina/Cordoba"),
    PrayerCity("روزاريو", "Rosario", "الأرجنتين", "Argentina", -32.9475, -60.6394, "America/Argentina/Cordoba"),
    PrayerCity("مونتيفيديو", "Montevideo", "الأوروغواي", "Uruguay", -34.9011, -56.1645, "America/Montevideo"),
    PrayerCity("أسونسيون", "Asunción", "باراغواي", "Paraguay", -25.2637, -57.5759, "America/Asuncion"),
    PrayerCity("لاباز", "La Paz", "بوليفيا", "Bolivia", -16.4897, -68.1193, "America/La_Paz"),
    PrayerCity("كراكاس", "Caracas", "فنزويلا", "Venezuela", 10.4806, -66.9036, "America/Caracas"),
    PrayerCity("بنما", "Ciudad de Panamá", "بنما", "Panamá", 8.9824, -79.5199, "America/Panama"),
    PrayerCity("سان خوسيه", "San José", "كوستاريكا", "Costa Rica", 9.9281, -84.0907, "America/Costa_Rica"),
    PrayerCity("غواتيمالا", "Ciudad de Guatemala", "غواتيمالا", "Guatemala", 14.6349, -90.5069, "America/Guatemala"),
    PrayerCity("سان سلفادور", "San Salvador", "السلفادور", "El Salvador", 13.6929, -89.2182, "America/El_Salvador"),
    PrayerCity("تيغوسيغالبا", "Tegucigalpa", "هندوراس", "Honduras", 14.0723, -87.1921, "America/Tegucigalpa"),
    PrayerCity("ماناغوا", "Managua", "نيكاراغوا", "Nicaragua", 12.1193, -86.2362, "America/Managua"),
    PrayerCity("هافانا", "La Habana", "كوبا", "Cuba", 23.1136, -82.3666, "America/Havana"),
    PrayerCity("سانتو دومينغو", "Santo Domingo", "جمهورية الدومينيكان", "Rep. Dominicana", 18.4861, -69.9312, "America/Santo_Domingo"),
    PrayerCity("سان خوان", "San Juan", "بورتوريكو", "Puerto Rico", 18.4655, -66.1057, "America/Puerto_Rico"),
    PrayerCity("ساو باولو", "São Paulo", "البرازيل", "Brasil", -23.5505, -46.6333, "America/Sao_Paulo"),
    PrayerCity("ريو دي جانيرو", "Río de Janeiro", "البرازيل", "Brasil", -22.9068, -43.1729, "America/Sao_Paulo"),
)
