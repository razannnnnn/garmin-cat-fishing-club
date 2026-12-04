import Toybox.Application.Properties;
import Toybox.Lang;
import Toybox.WatchUi;

// On-watch App Settings menu (FR165 Customize Watch Face -> Menu2) with EN / ID labels.
class CatFishingSettingsMenu extends WatchUi.Menu2 {
    function initialize() {
        var isInd = DataSnapshot.isIndonesianActive();
        Menu2.initialize({ :title => isInd ? "Pengaturan" : "Cat Fishing" });

        var layoutId = DataSnapshot.readIntProp("SceneLayout", DataSnapshot.LAYOUT_TOP_TIME);
        var themeId = DataSnapshot.readIntProp("SceneTheme", DataSnapshot.THEME_AUTO);
        var timeFmt = DataSnapshot.readIntProp("TimeFormat", DataSnapshot.TIME_SYSTEM);
        var langId = DataSnapshot.readIntProp("Language", DataSnapshot.LANG_AUTO);

        addItem(new WatchUi.MenuItem(isInd ? "Tata Letak" : "Scene Layout", DataSnapshot.layoutLabel(layoutId, isInd), :layout, null));
        addItem(new WatchUi.MenuItem(isInd ? "Tema Waktu" : "Theme", DataSnapshot.themeLabel(themeId, isInd), :theme, null));
        addItem(new WatchUi.MenuItem(isInd ? "Format Jam" : "Time Format", DataSnapshot.timeFormatLabel(timeFmt, isInd), :timeFormat, null));
        addItem(new WatchUi.MenuItem(isInd ? "Bahasa" : "Language", DataSnapshot.languageLabel(langId), :lang, null));
        addItem(new WatchUi.ToggleMenuItem(isInd ? "Animasi 5 FPS" : "5 FPS Animations", null, :anim, DataSnapshot.readBoolProp("EnableAnimations", true), null));
        addItem(new WatchUi.ToggleMenuItem(isInd ? "Langkah" : "Show Steps", null, :steps, DataSnapshot.readBoolProp("ShowSteps", true), null));
        addItem(new WatchUi.ToggleMenuItem(isInd ? "Baterai" : "Show Battery", null, :battery, DataSnapshot.readBoolProp("ShowBattery", true), null));
        addItem(new WatchUi.ToggleMenuItem(isInd ? "Detak Jantung" : "Show Heart Rate", null, :hr, DataSnapshot.readBoolProp("ShowHeartRate", true), null));
    }
}

class CatFishingSettingsDelegate extends WatchUi.Menu2InputDelegate {
    function initialize() {
        Menu2InputDelegate.initialize();
    }

    function onSelect(item as WatchUi.MenuItem) as Void {
        var id = item.getId();
        var isInd = DataSnapshot.isIndonesianActive();
        if (id == :layout) {
            var next = (DataSnapshot.readIntProp("SceneLayout", DataSnapshot.LAYOUT_TOP_TIME) + 1) % 3;
            Properties.setValue("SceneLayout", next);
            item.setSubLabel(DataSnapshot.layoutLabel(next, isInd));
        } else if (id == :theme) {
            var next = (DataSnapshot.readIntProp("SceneTheme", DataSnapshot.THEME_AUTO) + 1) % 4;
            Properties.setValue("SceneTheme", next);
            item.setSubLabel(DataSnapshot.themeLabel(next, isInd));
        } else if (id == :timeFormat) {
            var next = (DataSnapshot.readIntProp("TimeFormat", DataSnapshot.TIME_SYSTEM) + 1) % 3;
            Properties.setValue("TimeFormat", next);
            item.setSubLabel(DataSnapshot.timeFormatLabel(next, isInd));
        } else if (id == :lang) {
            var next = (DataSnapshot.readIntProp("Language", DataSnapshot.LANG_AUTO) + 1) % 3;
            Properties.setValue("Language", next);
            // Rebuild settings menu immediately so labels reflect the chosen language
            WatchUi.switchToView(new CatFishingSettingsMenu(), new CatFishingSettingsDelegate(), WatchUi.SLIDE_IMMEDIATE);
        } else if (item instanceof WatchUi.ToggleMenuItem) {
            var enabled = (item as WatchUi.ToggleMenuItem).isEnabled();
            if (id == :anim) {
                Properties.setValue("EnableAnimations", enabled);
            } else if (id == :steps) {
                Properties.setValue("ShowSteps", enabled);
            } else if (id == :battery) {
                Properties.setValue("ShowBattery", enabled);
            } else if (id == :hr) {
                Properties.setValue("ShowHeartRate", enabled);
            }
        }
    }

    function onBack() as Void {
        WatchUi.popView(WatchUi.SLIDE_IMMEDIATE);
    }
}
