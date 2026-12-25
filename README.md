# Aprende el Islam

**Aprende el Islam** is a native Android educational application (Kotlin + Jetpack Compose + Material 3) that aims to introduce Islam to people and teach Muslims — especially new Muslims — the essentials of their religion in a simple and clear way.

The interface and content are available in **Spanish and Arabic**. The app works offline for lessons and Quran text; the Internet permission is used only for the optional surah-audio feature inside the Quran reader.

## About the app

> An Islamic educational app that aims to introduce people to Islam and teach Muslims the affairs of their religion in an easy, clear way — especially new Muslims.

**Our mission:** spreading beneficial knowledge and introducing Islam through the Holy Quran and the authentic Prophetic Sunnah.

**What the app offers**

- The pillars of Islam and of faith
- Tawhid and Islamic creed (ʿaqīdah)
- Ablution (wuḍūʾ) and prayer (ṣalāh)
- Authentic supplications (duʿāʾ) and remembrances (adhkār)
- Explanation of the meanings of the Holy Quran
- Islamic morals and manners
- The biography of the Prophet Muhammad ﷺ
- Answers to questions about Islam

**Content sources:** the Holy Quran and the authentic Prophetic Sunnah, with documented evidence and reviewed content and translations.

**Our goal:** making learning Islam easier for everyone, whatever their language or level of knowledge.

## Features

- **Fully offline lessons** generated into `app/src/main/assets/lessons/` by the Python builders in `scripts/` (strict quality checks: verified Quran verses and hadith references, seven sections per lesson including a practical example, three languages with no mixing).
- **Quran reader** with the complete Mushaf text bundled in `app/src/main/assets/quran/quran.json`, plus optional surah audio.
- **Full settings screen**: light/dark appearance, five beautiful color themes with live preview, independent icon colors (primary, secondary, or one color for all icons), and app language (Spanish / Arabic) — all persisted locally.
- **Modern Islamic launcher icon**: adaptive icon with a golden crescent, eight-pointed star, and dome on a deep-navy gradient; the launcher label is “Aprende el Islam” (Arabic: «تعلم الاسلام»).
- **Prayer times worldwide**: 143 countries and 281 cities (the 67 Latin American cities stay first for compatibility), search by country/city, GPS option, 17 calculation methods (MWL, ISNA, Umm al-Qura, Egyptian, Karachi, Tehran, Gulf, Kuwait, Qatar, Singapore, UOIF France, Diyanet Turkey, Russia, Dubai, Morocco, Algeria, Tunisia) with automatic selection by country.
- **Precise astronomical engine** (Meeus/NOAA solar ephemeris, iterative hour-angle solving, seconds precision, automatic DST via `ZoneId`, high-latitude night-portion fallback compatible with Aladhan).
- **Fifteen offline adhan sounds** with preview and selection; exact alarm scheduling (`setAlarmClock`), silent notification channel plus a foreground media service that plays the full adhan with the alarm audio stream, wake lock and vibration; rescheduling on boot, time/timezone change and app update.
- **About screen** with the app presentation, and developer contact via WhatsApp.
- No ads, no analytics (an account is required, stored only on the device).

## Tech stack

| Area | Technology |
| --- | --- |
| Language | Kotlin (JVM 17) |
| UI | Jetpack Compose, Material 3 |
| Navigation | Navigation Compose |
| Database | Room (local progress & favorites, SharedPreferences) |
| Min / Target / Compile SDK | 26 / 35 / 35 |
| Build | Gradle wrapper 9.9.3, Android Gradle Plugin via version catalog |

## Project structure

```
app/src/main/
├── java/com/islam/paratodos/ (package id: com.aprendeelislam.app)
│   ├── MainActivity.kt          # Theme, language and icon-color state (persisted)
│   ├── ui/
│   │   ├── AppNav.kt            # Navigation host, bottom bar, drawer
│   │   ├── theme/               # Color.kt, Theme.kt (themes & icon colors)
│   │   ├── screens/             # Home, Settings, About, lessons, Quran reader…
│   │   ├── components/          # Islamic art, badges, icons
│   │   └── lessons/             # Lesson models and repository
│   └── data/                    # Room database
├── assets/
│   ├── lessons/                 # Generated lesson JSON (ar/es)
│   └── quran/quran.json         # Complete Mushaf text (114 surahs)
└── res/                         # Launcher icons, drawables, values (es/ar)
scripts/                         # Lesson builders & validators (Python)
.github/workflows/android.yml    # CI: builds APK + AAB artifacts
```

## Build

Requirements: JDK 17 and the Android SDK (API 35).

```bash
# Debug APK
./gradlew :app:assembleDebug
# → app/build/outputs/apk/debug/app-debug.apk

# Release AAB (unsigned without a signing config)
./gradlew :app:bundleRelease
# → app/build/outputs/bundle/release/app-release.aab
```

Using the exact toolchain installed on the development device:

```bash
$HOME/tools/gradle-8.9/bin/gradle assembleDebug
```

## Continuous integration

GitHub Actions (`.github/workflows/android.yml`) builds the Debug APK and the Release AAB on every push/pull request to `main` and uploads them as workflow artifacts.

## Privacy & security

- No signing keystores, API keys, or credentials live in this repository (see `.gitignore`).
- Progress, favorites, theme, icon colors, and language are stored only on the device.
- The WhatsApp contact button simply opens `https://wa.me/213770339835`.

## Image credits (CC BY-SA)

The following Wikimedia Commons images are used under **Creative Commons Attribution-ShareAlike** and have been cropped/adapted for the app:

- `welcome_bg.jpg` — *Silhouette of Badshahi Mosque at sunset* by **Siraj Ul Hassan** (CC BY-SA 3.0) — https://commons.wikimedia.org/wiki/File:Silhouette_of_Badshahi_Mosque_at_sunset.jpg
- `kaaba_header.jpg` — *Kaaba, Makkah3* by **Moataz Egbaria (معتز اغبارية)** (CC BY-SA 3.0) — https://commons.wikimedia.org/wiki/File:Kaaba,_Makkah3.jpg
- `islamic_header.jpg` — *Jameh Mosque of Yazd, dome interior* by **Diego Delso / 1375 work** (CC BY-SA 4.0) — https://commons.wikimedia.org/wiki/File:Jameh_Mosque_of_Yazd_dome_interior.jpg
- `creencia_header.jpg` — *2020 Suleymaniye mosque, prayer hall interior dome* (CC BY-SA 4.0) — https://commons.wikimedia.org/wiki/File:2020_Suleymaniye_mosque,_prayer_hall_interior_dome.jpg
- `tawhid_header.jpg` — *Names of Allah calligraphy in mihrab of a mosque* (CC0 / public domain) — https://commons.wikimedia.org/wiki/File:Names_of_Allah_calligraphy_in_mihrab_of_a_mosque.jpg

Attribution is also shown inside the app (Menu → About).

## Audio credits (adhan)

All adhan recordings are bundled in `res/raw` and play offline:

- `adhan.mp3` — default adhan included in previous releases.
- `adhan_beautiful.ogg` — *Adhan* by **Adam-synagda** (CC0, Wikimedia Commons).
- `adhan_sabah_fakhry.mp3` — adhan recited by **Sabah Fakhri** (public domain, Wikimedia Commons).
- `adhan_aaqib_azeez.mp3` — *Adhan* by **Aaqib Azeez** (CC0, Wikimedia Commons).
- `adhan_short.ogg` — short adhan by **Aishatu98** (CC0, Wikimedia Commons).
- `adhan_makkah_fajr.ogg` — Fajr adhan of Makkah (CC0, Archive.org).
- `adhan_doha_fajr.ogg`, `adhan_doha_maghrib.ogg` — Doha, Qatar adhans (public domain, Archive.org).
- `adhan_adlan.mp3` — **Adlan Al-Farqani** (public domain, Archive.org).
- `adhan_egypt_harak.mp3` — **Abdulnasser Harak**, Egypt (public domain, Archive.org).
- `adhan_fouad.ogg` — Fajr adhan by **Fouad Adan** (public domain, Archive.org).
- `adhan_moazzam_isha.ogg` — Isha adhan by **Moazzam Mirza** (public domain, Archive.org).
- `adhan_klcc.ogg` — Dhuhr adhan at KLCC Mosque, Kuala Lumpur (CC0, Archive.org).
- `adhan_suraihi.ogg` — emotive adhan by **Abdulmajid Al-Suraihi** (public domain, Archive.org).
- `adhan_sari.ogg` — Algerian adhan by **Sayyid Ahmad Sari** (public domain, Archive.org).

## Developer

**Darmache fatah 🇩🇿** — WhatsApp: [+213770339835](https://wa.me/213770339835)

---

*We ask Allah to make this work beneficial and sincere for His noble Face.*

## Package and release

- **App name:** Aprende el Islam (Arabic: تعلم الاسلام)
- **Package:** `com.aprendeelislam.app`
- **Category:** Education
- **Version:** 1.6 (versionCode 7)
- **APK:** see the latest release on this repository (signed with the official release key, V1+V2+V3).
- **Languages:** Spanish and Arabic (RTL)
- **Minimum Android:** 8.0 (API 26); target SDK 36
- **No ads, no analytics, no data selling.**
- **Privacy policy:** https://telegra.ph/Política-de-privacidad--Islam-Para-Todos-12-21-2
- **Support contact:** micaminoalislammx@gmail.com — WhatsApp +213770339835
- **Developer:** darmache — markdou118@gmail.com
