import Toybox.Graphics;
import Toybox.Lang;
import Toybox.WatchUi;

// Lean resource cache for FR165 (128 KB RAM): keeps only the active theme's backgrounds loaded.
// shortcut: bitmaps are fixed to FR165 390x390 (3x scale); add resource-qualifier folders when supporting other sizes.
class SceneResources {
    var fontClock as FontResource;
    var fontSmall as FontResource;

    // Active theme background layers
    var loadedTheme as Number = -1;
    var bgSky as BitmapType?;
    var bgForest as BitmapType?;
    var bgShore as BitmapType?;
    var bgLake as BitmapType?;
    var bgRipples as BitmapType?;

    // Static environment & hero sprites
    var envCloud as BitmapType;
    var envRock as BitmapType;
    var envLeaf as BitmapType;
    var envRippleSmall as BitmapType;

    var objBoat as BitmapType;
    var objBox as BitmapType;
    var objLine as BitmapType;
    var objFish as BitmapType;
    var objRods as Array<BitmapType>;
    var objFloats as Array<BitmapType>;
    var objSplashes as Array<BitmapType>;

    var catFishing as BitmapType;
    var catSleeping as BitmapType;
    var catSurprised as BitmapType;
    var catBlink as Array<BitmapType>;
    var catTail as Array<BitmapType>;
    var catHappy as Array<BitmapType>;

    // UI icons & modular progress bar
    var iconSteps as BitmapType;
    var iconBattery as BitmapType;
    var iconHeartRate as BitmapType;
    var barTrack as BitmapType;
    var barFill as BitmapType;
    var barComplete as BitmapType;
    var goalStar as BitmapType;

    function initialize() {
        fontClock = WatchUi.loadResource(Rez.Fonts.FontClock) as FontResource;
        fontSmall = WatchUi.loadResource(Rez.Fonts.FontSmall) as FontResource;

        envCloud = WatchUi.loadResource(Rez.Drawables.EnvCloud) as BitmapType;
        envRock = WatchUi.loadResource(Rez.Drawables.EnvRock) as BitmapType;
        envLeaf = WatchUi.loadResource(Rez.Drawables.EnvLeaf) as BitmapType;
        envRippleSmall = WatchUi.loadResource(Rez.Drawables.EnvRippleSmall) as BitmapType;

        objBoat = WatchUi.loadResource(Rez.Drawables.ObjBoat) as BitmapType;
        objBox = WatchUi.loadResource(Rez.Drawables.ObjBox) as BitmapType;
        objLine = WatchUi.loadResource(Rez.Drawables.ObjLine) as BitmapType;
        objFish = WatchUi.loadResource(Rez.Drawables.ObjFish) as BitmapType;

        objRods = [
            WatchUi.loadResource(Rez.Drawables.ObjRod0) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjRod1) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjRod2) as BitmapType
        ];
        objFloats = [
            WatchUi.loadResource(Rez.Drawables.ObjFloat0) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjFloat1) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjFloat2) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjFloat3) as BitmapType
        ];
        objSplashes = [
            WatchUi.loadResource(Rez.Drawables.ObjSplash0) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjSplash1) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.ObjSplash2) as BitmapType
        ];

        catFishing = WatchUi.loadResource(Rez.Drawables.CatFishing) as BitmapType;
        catSleeping = WatchUi.loadResource(Rez.Drawables.CatSleeping) as BitmapType;
        catSurprised = WatchUi.loadResource(Rez.Drawables.CatSurprised) as BitmapType;
        catBlink = [
            catFishing,
            WatchUi.loadResource(Rez.Drawables.CatBlink1) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.CatBlink2) as BitmapType
        ];
        catTail = [
            catFishing,
            WatchUi.loadResource(Rez.Drawables.CatTail1) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.CatTail2) as BitmapType
        ];
        catHappy = [
            catFishing,
            WatchUi.loadResource(Rez.Drawables.CatHappy1) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.CatHappy2) as BitmapType,
            WatchUi.loadResource(Rez.Drawables.CatHappy3) as BitmapType
        ];

        iconSteps = WatchUi.loadResource(Rez.Drawables.IconSteps) as BitmapType;
        iconBattery = WatchUi.loadResource(Rez.Drawables.IconBattery) as BitmapType;
        iconHeartRate = WatchUi.loadResource(Rez.Drawables.IconHeartRate) as BitmapType;
        barTrack = WatchUi.loadResource(Rez.Drawables.BarTrack) as BitmapType;
        barFill = WatchUi.loadResource(Rez.Drawables.BarFill) as BitmapType;
        barComplete = WatchUi.loadResource(Rez.Drawables.BarComplete) as BitmapType;
        goalStar = WatchUi.loadResource(Rez.Drawables.GoalStar) as BitmapType;

        ensureTheme(DataSnapshot.THEME_DAY);
    }

    function ensureTheme(themeId as Number) as Void {
        if (loadedTheme == themeId) {
            return;
        }
        // Release old theme layers before loading the new theme to minimize peak Graphics Pool usage.
        bgSky = null;
        bgForest = null;
        bgShore = null;
        bgLake = null;
        bgRipples = null;

        if (themeId == DataSnapshot.THEME_EVENING) {
            bgSky = WatchUi.loadResource(Rez.Drawables.BgEveSky) as BitmapType;
            bgForest = WatchUi.loadResource(Rez.Drawables.BgEveForest) as BitmapType;
            bgShore = WatchUi.loadResource(Rez.Drawables.BgEveShore) as BitmapType;
            bgLake = WatchUi.loadResource(Rez.Drawables.BgEveLake) as BitmapType;
            bgRipples = WatchUi.loadResource(Rez.Drawables.BgEveRipples) as BitmapType;
        } else if (themeId == DataSnapshot.THEME_NIGHT) {
            bgSky = WatchUi.loadResource(Rez.Drawables.BgNightSky) as BitmapType;
            bgForest = WatchUi.loadResource(Rez.Drawables.BgNightForest) as BitmapType;
            bgShore = WatchUi.loadResource(Rez.Drawables.BgNightShore) as BitmapType;
            bgLake = WatchUi.loadResource(Rez.Drawables.BgNightLake) as BitmapType;
            bgRipples = WatchUi.loadResource(Rez.Drawables.BgNightRipples) as BitmapType;
        } else {
            bgSky = WatchUi.loadResource(Rez.Drawables.BgDaySky) as BitmapType;
            bgForest = WatchUi.loadResource(Rez.Drawables.BgDayForest) as BitmapType;
            bgShore = WatchUi.loadResource(Rez.Drawables.BgDayShore) as BitmapType;
            bgLake = WatchUi.loadResource(Rez.Drawables.BgDayLake) as BitmapType;
            bgRipples = WatchUi.loadResource(Rez.Drawables.BgDayRipples) as BitmapType;
        }
        loadedTheme = themeId;
    }
}
