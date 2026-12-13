package com.islam.paratodos.ui

import androidx.annotation.DrawableRes
import androidx.annotation.StringRes
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.slideInVertically
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Favorite
import androidx.compose.material.icons.rounded.Home
import androidx.compose.material.icons.rounded.Info
import androidx.compose.material.icons.rounded.MenuBook
import androidx.compose.material.icons.rounded.Search
import androidx.compose.material.icons.rounded.Settings
import androidx.compose.material3.DrawerValue
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalDrawerSheet
import androidx.compose.material3.ModalNavigationDrawer
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.NavigationDrawerItem
import androidx.compose.material3.NavigationDrawerItemDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.rememberDrawerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.islam.paratodos.R
import com.islam.paratodos.ui.components.IslamicLogo
import com.islam.paratodos.ui.screens.AboutScreen
import com.islam.paratodos.ui.screens.HomeScreen
import com.islam.paratodos.ui.screens.LessonDetailScreen
import com.islam.paratodos.ui.screens.PlaceholderScreen
import com.islam.paratodos.ui.screens.SearchScreen
import com.islam.paratodos.ui.screens.QuranReaderScreen
import com.islam.paratodos.ui.screens.RichLessonDetailScreen
import com.islam.paratodos.ui.screens.RichSectionScreen
import com.islam.paratodos.ui.screens.SectionScreen
import com.islam.paratodos.ui.screens.SettingsScreen
import com.islam.paratodos.ui.screens.WelcomeScreen
import com.islam.paratodos.ui.islamLessons
import com.islam.paratodos.ui.lessons.LessonLang
import com.islam.paratodos.ui.theme.AppAccent
import com.islam.paratodos.ui.theme.AppFont
import com.islam.paratodos.ui.theme.Rose
import kotlinx.coroutines.launch
import com.islam.paratodos.ui.theme.currentIconPrimary

/** Contenido real de una sección que ya tiene lecciones. */
private data class SectionLessons(
    @StringRes val titleRes: Int,
    @DrawableRes val headerImage: Int,
    val lessons: List<LessonDef>,
    val icons: List<ImageVector>,
)

private fun sectionLessonsFor(index: Int): SectionLessons? = when (index) {
    0 -> SectionLessons(
        titleRes = homeSections[0].titleRes,
        headerImage = R.drawable.islamic_header,
        lessons = islamLessons,
        icons = lessonIcons,
    )
    1 -> SectionLessons(
        titleRes = R.string.section_belief_full,
        headerImage = R.drawable.creencia_header,
        lessons = beliefLessons,
        icons = beliefLessonIcons,
    )
    2 -> SectionLessons(
        titleRes = R.string.section_tawhid,
        headerImage = R.drawable.tawhid_header,
        lessons = tawhidLessons,
        icons = tawhidLessonIcons,
    )
    else -> null
}

/** Rutas de navegación de la aplicación. */
object Routes {
    const val WELCOME = "welcome"
    const val INICIO = "inicio"
    const val LECCIONES = "lecciones"
    const val BUSCAR = "buscar"
    const val FAVORITOS = "favoritos"
    const val AJUSTES = "ajustes"
    const val ACERCA = "acerca"
    const val SECCION = "seccion/{index}"
    const val LECCION = "leccion/{section}/{lesson}"
    const val QURAN_READER = "quran"

    fun seccion(index: Int) = "seccion/$index"
    fun leccion(section: Int, lesson: Int) = "leccion/$section/$lesson"
}

private data class BottomTab(
    val route: String,
    @StringRes val labelRes: Int,
    val icon: ImageVector,
)

private val bottomTabs = listOf(
    BottomTab(Routes.INICIO, R.string.nav_home, Icons.Rounded.Home),
    BottomTab(Routes.LECCIONES, R.string.nav_lessons, Icons.Rounded.MenuBook),
    BottomTab(Routes.BUSCAR, R.string.nav_search, Icons.Rounded.Search),
    BottomTab(Routes.FAVORITOS, R.string.nav_favorites, Icons.Rounded.Favorite),
    BottomTab(Routes.AJUSTES, R.string.nav_settings, Icons.Rounded.Settings),
)

@StringRes
private fun titleFor(route: String?): Int = when (route) {
    Routes.LECCIONES -> R.string.nav_lessons
    Routes.BUSCAR -> R.string.nav_search
    Routes.FAVORITOS -> R.string.nav_favorites
    Routes.AJUSTES -> R.string.nav_settings
    Routes.ACERCA -> R.string.drawer_about
    else -> R.string.app_name
}

@Composable
fun AppNav(
    darkMode: Boolean,
    accent: AppAccent,
    uiLanguage: LessonLang,
    iconPrimary: Color?,
    iconSecondary: Color?,
    iconOneColor: Boolean,
    font: AppFont,
    fontPercent: Int,
    onFontChange: (AppFont) -> Unit,
    onFontScaleChange: (Int) -> Unit,
    onToggleDark: () -> Unit,
    onSetDarkMode: (Boolean) -> Unit,
    onAccentChange: (AppAccent) -> Unit,
    onIconPrimaryChange: (Color?) -> Unit,
    onIconSecondaryChange: (Color?) -> Unit,
    onIconOneColorChange: (Boolean) -> Unit,
    onResetIconColors: () -> Unit,
    onSelectLanguage: (LessonLang) -> Unit,
    onWelcomeChanged: (Boolean) -> Unit,
) {
    val navController = rememberNavController()
    val backStackEntry by navController.currentBackStackEntryAsState()
    val currentRoute = backStackEntry?.destination?.route
    val drawerState = rememberDrawerState(DrawerValue.Closed)
    val scope = rememberCoroutineScope()
    val appContext = LocalContext.current

    LaunchedEffect(currentRoute) {
        onWelcomeChanged(currentRoute == Routes.WELCOME)
    }

    fun navigateTo(route: String) {
        navController.navigate(route) {
            popUpTo(Routes.INICIO) { saveState = true }
            launchSingleTop = true
            restoreState = true
        }
    }

    ModalNavigationDrawer(
        drawerState = drawerState,
        gesturesEnabled = currentRoute != Routes.WELCOME,
        drawerContent = {
            AppDrawer(
                currentRoute = currentRoute,
                onNavigate = { route ->
                    scope.launch { drawerState.close() }
                    navigateTo(route)
                },
            )
        },
    ) {
        Scaffold(
            containerColor = MaterialTheme.colorScheme.background,
            contentWindowInsets = WindowInsets(0, 0, 0, 0),
            bottomBar = {
                if (currentRoute != null && currentRoute != Routes.WELCOME) {
                    AppBottomBar(
                        currentRoute = currentRoute,
                        onSelect = ::navigateTo,
                    )
                }
            },
        ) { padding ->
            NavHost(
                navController = navController,
                startDestination = Routes.WELCOME,
                modifier = Modifier.padding(padding),
                enterTransition = { fadeIn(tween(320)) },
                exitTransition = { fadeOut(tween(220)) },
                popEnterTransition = { fadeIn(tween(320)) },
                popExitTransition = { fadeOut(tween(260)) },
            ) {
                composable(
                    route = Routes.WELCOME,
                    enterTransition = { fadeIn(tween(520)) },
                    exitTransition = { fadeOut(tween(220)) },
                ) {
                    WelcomeScreen(
                        onStart = {
                            navController.navigate(Routes.INICIO) {
                                popUpTo(Routes.WELCOME) { inclusive = true }
                            }
                        },
                    )
                }

                composable(
                    route = Routes.INICIO,
                    enterTransition = {
                        fadeIn(tween(360)) +
                            slideInVertically(
                                tween(420, easing = FastOutSlowInEasing),
                            ) { it / 14 } +
                            scaleIn(
                                tween(420, easing = FastOutSlowInEasing),
                                initialScale = 0.985f,
                            )
                    },
                ) {
                    HomeScreen(
                        darkMode = darkMode,
                        onToggleDark = onToggleDark,
                        onOpenMenu = { scope.launch { drawerState.open() } },
                        onSectionSelected = { index ->
                            navController.navigate(Routes.seccion(index))
                        },
                    )
                }

                bottomTabs.forEach { tab ->
                    if (tab.route != Routes.INICIO) {
                        composable(
                            route = tab.route,
                            enterTransition = {
                                fadeIn(tween(300)) +
                                    slideInVertically(
                                        tween(380, easing = FastOutSlowInEasing),
                                    ) { it / 16 }
                            },
                        ) {
                            if (tab.route == Routes.AJUSTES) {
                                SettingsScreen(
                                    darkMode = darkMode,
                                    accent = accent,
                                    uiLanguage = uiLanguage,
                                    iconPrimary = iconPrimary,
                                    iconSecondary = iconSecondary,
                                    iconOneColor = iconOneColor,
                                    onSetDarkMode = onSetDarkMode,
                                    onAccentChange = onAccentChange,
                                    onSelectLanguage = onSelectLanguage,
                                    onIconPrimaryChange = onIconPrimaryChange,
                                    onIconSecondaryChange = onIconSecondaryChange,
                                    onIconOneColorChange = onIconOneColorChange,
                                    onResetIconColors = onResetIconColors,
                                    font = font,
                                    fontPercent = fontPercent,
                                    onFontChange = onFontChange,
                                    onFontScaleChange = onFontScaleChange,
                                )
                            } else if (tab.route == Routes.BUSCAR) {
                                SearchScreen(
                                    onOpenLesson = { section, lesson ->
                                        navController.navigate(Routes.leccion(section, lesson))
                                    },
                                )
                            } else {
                                PlaceholderScreen(
                                    title = stringResource(tab.labelRes),
                                    icon = tab.icon,
                                    showBack = false,
                                    onBack = {},
                                )
                            }
                        }
                    }
                }

                composable(route = Routes.ACERCA) {
                    AboutScreen(onBack = { navController.popBackStack() })
                }

                composable(route = Routes.QURAN_READER) {
                    QuranReaderScreen(onBack = { navController.popBackStack() })
                }

                composable(
                    route = Routes.SECCION,
                    arguments = listOf(navArgument("index") { type = NavType.IntType }),
                ) { entry ->
                    val index = (entry.arguments?.getInt("index") ?: 0)
                        .coerceIn(0, homeSections.lastIndex)
                    val richSection = index == 0 || index == 1 || index == 2 ||
                        index == 3 || index == 5 || index == 8 || index == 9 ||
                        com.islam.paratodos.content.LessonCatalog.hasContent(
                            appContext, index,
                        )
                    if (richSection) {
                        // Secciones con lecciones extensas en español y árabe:
                        // 03 · ¿Qué es el Islam?, 04 · La creencia (aqeedah), 05 · El Tawhid y 08 · El Corán.
                        val richHeader = if (index == 2) {
                            R.drawable.tawhid_header
                        } else {
                            R.drawable.islamic_header
                        }
                        val richIcons = if (index == 2) tawhidLessonIcons else lessonIcons
                        RichSectionScreen(
                            sectionIndex = index,
                            title = stringResource(homeSections[index].titleRes),
                            headerImage = richHeader,
                            icons = richIcons,
                            onBack = { navController.popBackStack() },
                            onOpenLesson = { lesson ->
                                navController.navigate(Routes.leccion(index, lesson))
                            },
                            onOpenQuranReader = {
                                navController.navigate(Routes.QURAN_READER)
                            },
                        )
                    } else {
                        val content = sectionLessonsFor(index)
                        if (content != null) {
                            // Secciones con lecciones reales (04 · La creencia, 05 · El Tawhid).
                            SectionScreen(
                                sectionIndex = index,
                                title = stringResource(content.titleRes),
                                headerImage = content.headerImage,
                                lessons = content.lessons,
                                icons = content.icons,
                                onBack = { navController.popBackStack() },
                                onOpenLesson = { lesson ->
                                    navController.navigate(Routes.leccion(index, lesson))
                                },
                            )
                        } else {
                            // El resto de secciones siguen siendo páginas temporales.
                            PlaceholderScreen(
                                title = stringResource(homeSections[index].titleRes),
                                icon = homeSections[index].icon,
                                showBack = true,
                                onBack = { navController.popBackStack() },
                            )
                        }
                    }
                }

                composable(
                    route = Routes.LECCION,
                    arguments = listOf(
                        navArgument("section") { type = NavType.IntType },
                        navArgument("lesson") { type = NavType.IntType },
                    ),
                ) { entry ->
                    val section = (entry.arguments?.getInt("section") ?: 0)
                        .coerceIn(0, homeSections.lastIndex)
                    val richLesson = section == 0 || section == 1 || section == 2 ||
                        section == 3 || section == 5 || section == 8 || section == 9 ||
                        com.islam.paratodos.content.LessonCatalog.hasContent(
                            appContext, section,
                        )
                    if (richLesson) {
                        val available = com.islam.paratodos.content.LessonCatalog
                            .availableCount(appContext, section)
                            .coerceAtLeast(1)
                        val lesson = (entry.arguments?.getInt("lesson") ?: 0)
                            .coerceIn(0, available - 1)
                        val richIcons = if (section == 2) tawhidLessonIcons else lessonIcons
                        RichLessonDetailScreen(
                            sectionIndex = section,
                            lessonNumber = lesson + 1,
                            icons = richIcons,
                            onBack = { navController.popBackStack() },
                            onOpenLesson = { next ->
                                navController.navigate(Routes.leccion(section, next)) {
                                    popUpTo(Routes.seccion(section)) { inclusive = false }
                                    launchSingleTop = true
                                }
                            },
                        )
                    } else {
                        val content = sectionLessonsFor(section) ?: sectionLessonsFor(1)!!
                        val lessons = content.lessons
                        val lesson = (entry.arguments?.getInt("lesson") ?: 0)
                            .coerceIn(0, lessons.lastIndex)
                        LessonDetailScreen(
                            sectionIndex = section,
                            lessonIndex = lesson,
                            lessons = lessons,
                            icons = content.icons,
                            onBack = { navController.popBackStack() },
                            onOpenLesson = { next ->
                                navController.navigate(Routes.leccion(section, next)) {
                                    popUpTo(Routes.seccion(section)) { inclusive = false }
                                    launchSingleTop = true
                                }
                            },
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun AppBottomBar(
    currentRoute: String,
    onSelect: (String) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme

    NavigationBar(
        containerColor = scheme.surface,
        tonalElevation = 0.dp,
    ) {
        bottomTabs.forEach { tab ->
            val selected = currentRoute == tab.route
            NavigationBarItem(
                selected = selected,
                onClick = { onSelect(tab.route) },
                icon = {
                    Icon(
                        imageVector = tab.icon,
                        contentDescription = null,
                    )
                },
                label = {
                    Text(
                        text = stringResource(tab.labelRes),
                        fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
                    )
                },
                colors = NavigationBarItemDefaults.colors(
                    selectedIconColor = currentIconPrimary(),
                    selectedTextColor = currentIconPrimary(),
                    indicatorColor = currentIconPrimary().copy(alpha = 0.16f),
                    unselectedIconColor = scheme.onSurface.copy(alpha = 0.55f),
                    unselectedTextColor = scheme.onSurface.copy(alpha = 0.55f),
                ),
            )
        }
    }
}

@Composable
private fun AppDrawer(
    currentRoute: String?,
    onNavigate: (String) -> Unit,
) {
    val scheme = MaterialTheme.colorScheme
    val appName = stringResource(R.string.app_name)

    ModalDrawerSheet(drawerContainerColor = scheme.surface) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(20.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                IslamicLogo(
                    modifier = Modifier.size(42.dp),
                    color = currentIconPrimary(),
                    ringColor = currentIconPrimary().copy(alpha = 0.55f),
                )
                Spacer(modifier = Modifier.width(10.dp))
                Text(
                    text = appName,
                    fontSize = 17.sp,
                    fontWeight = FontWeight.Bold,
                    fontFamily = FontFamily.Serif,
                    color = scheme.onSurface,
                )
            }

            Spacer(modifier = Modifier.height(24.dp))

            val drawerItems = bottomTabs + listOf(
                BottomTab(Routes.ACERCA, R.string.drawer_about, Icons.Rounded.Info),
            )

            drawerItems.forEach { item ->
                NavigationDrawerItem(
                    label = { Text(stringResource(item.labelRes)) },
                    icon = { Icon(item.icon, contentDescription = null) },
                    selected = currentRoute == item.route,
                    onClick = { onNavigate(item.route) },
                    colors = NavigationDrawerItemDefaults.colors(
                        selectedContainerColor = currentIconPrimary().copy(alpha = 0.16f),
                        selectedIconColor = currentIconPrimary(),
                        selectedTextColor = currentIconPrimary(),
                    ),
                    modifier = Modifier.padding(vertical = 2.dp),
                )
            }
        }
    }
}
