import Toybox.Activity;
import Toybox.ActivityMonitor;
import Toybox.Application.Properties;
import Toybox.Lang;
import Toybox.System;
import Toybox.Time;
import Toybox.Time.Gregorian;

// Pure data, localization (EN/ID) & formatting module (unit-tested in tests/WatchFaceTests.mc).
module DataSnapshot {
    const LAYOUT_FULL as Number = 0;
    const LAYOUT_TOP_TIME as Number = 1;
    const LAYOUT_MINIMAL as Number = 2;

    const THEME_AUTO as Number = 0;
    const THEME_DAY as Number = 1;
    const THEME_EVENING as Number = 2;
    const THEME_NIGHT as Number = 3;

    const TIME_SYSTEM as Number = 0;
    const TIME_12H as Number = 1;
    const TIME_24H as Number = 2;

    const LANG_AUTO as Number = 0;
    const LANG_EN as Number = 1;
    const LANG_ID as Number = 2;

    const WEEKDAYS_EN as Array<String> = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"];
    const WEEKDAYS_ID as Array<String> = ["MIN", "SEN", "SEL", "RAB", "KAM", "JUM", "SAB"];
    const MONTHS_EN as Array<String> = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];
    const MONTHS_ID as Array<String> = ["JAN", "FEB", "MAR", "APR", "MEI", "JUN", "JUL", "AGU", "SEP", "OKT", "NOV", "DES"];

    class State {
        var timeText as String = "10:42";
        var dateText as String = "JUM 04 DES";
        var stepsText as String = "0";
        var batteryText as String = "100%";
        var hrText as String? = null;
        var goalRatio as Float = 0.0f;
        var hour as Number = 10;
        var minute as Number = 42;
        var layoutId as Number = LAYOUT_TOP_TIME;
        var themeId as Number = THEME_DAY;
        var isIndonesian as Boolean = false;
        var enableAnimations as Boolean = true;
        var showSteps as Boolean = true;
        var showBattery as Boolean = true;
        var showHeartRate as Boolean = true;
    }

    function resolveIndonesian(langSetting as Number, isSystemInd as Boolean) as Boolean {
        if (langSetting == LANG_ID) {
            return true;
        }
        if (langSetting == LANG_EN) {
            return false;
        }
        return isSystemInd;
    }

    function isIndonesianActive() as Boolean {
        var ds = System.getDeviceSettings();
        var sysInd = (ds has :systemLanguage) && (ds.systemLanguage == System.LANGUAGE_IND);
        return resolveIndonesian(readIntProp("Language", LANG_AUTO), sysInd);
    }

    function layoutLabel(id as Number, isInd as Boolean) as String {
        if (id == LAYOUT_FULL) { return isInd ? "Adegan Penuh" : "Full Scene"; }
        if (id == LAYOUT_MINIMAL) { return isInd ? "Minimalis" : "Minimal"; }
        return isInd ? "Jam di Atas" : "Top Time";
    }

    function themeLabel(id as Number, isInd as Boolean) as String {
        if (id == THEME_DAY) { return isInd ? "Siang" : "Daytime"; }
        if (id == THEME_EVENING) { return isInd ? "Sore" : "Evening"; }
        if (id == THEME_NIGHT) { return isInd ? "Malam" : "Night"; }
        return isInd ? "Otomatis" : "Auto";
    }

    function timeFormatLabel(id as Number, isInd as Boolean) as String {
        if (id == TIME_12H) { return isInd ? "12 Jam" : "12-Hour"; }
        if (id == TIME_24H) { return isInd ? "24 Jam" : "24-Hour"; }
        return isInd ? "Sistem" : "System";
    }

    function languageLabel(id as Number) as String {
        if (id == LANG_EN) { return "English"; }
        if (id == LANG_ID) { return "Indonesia"; }
        return "Auto";
    }

    function formatTime(hour24 as Number, minute as Number, mode as Number, isSystem24 as Boolean) as String {
        var use24 = (mode == TIME_24H) || (mode == TIME_SYSTEM && isSystem24);
        var h = hour24;
        if (!use24) {
            h = hour24 % 12;
            if (h == 0) {
                h = 12;
            }
        }
        var hStr = use24 ? h.format("%02d") : h.format("%d");
        return hStr + ":" + minute.format("%02d");
    }

    function formatFullDate(dayOfWeek1Based as Number, dayOfMonth as Number, month1Based as Number, isInd as Boolean) as String {
        var dIdx = dayOfWeek1Based - 1;
        if (dIdx < 0 || dIdx >= 7) {
            dIdx = 0;
        }
        var mIdx = month1Based - 1;
        if (mIdx < 0 || mIdx >= 12) {
            mIdx = 0;
        }
        var dayName = isInd ? WEEKDAYS_ID[dIdx] : WEEKDAYS_EN[dIdx];
        var monName = isInd ? MONTHS_ID[mIdx] : MONTHS_EN[mIdx];
        return dayName + " " + dayOfMonth.format("%02d") + " " + monName;
    }

    function formatSteps(steps as Number?) as String {
        if (steps == null || steps < 0) {
            return "--";
        }
        var n = steps as Number;
        if (n < 1000) {
            return n.format("%d");
        }
        var thousands = n / 1000;
        var rem = n % 1000;
        return thousands.format("%d") + "," + rem.format("%03d");
    }

    function computeGoalRatio(steps as Number?, goal as Number?) as Float {
        if (steps == null || goal == null || (goal as Number) <= 0 || (steps as Number) <= 0) {
            return 0.0f;
        }
        var ratio = (steps as Number).toFloat() / (goal as Number).toFloat();
        return ratio > 1.0f ? 1.0f : ratio;
    }

    function resolveTheme(settingTheme as Number, hour24 as Number) as Number {
        if (settingTheme >= THEME_DAY && settingTheme <= THEME_NIGHT) {
            return settingTheme;
        }
        if (hour24 >= 6 && hour24 <= 16) {
            return THEME_DAY;
        }
        if (hour24 >= 17 && hour24 <= 19) {
            return THEME_EVENING;
        }
        return THEME_NIGHT;
    }

    function computeAodShift(minute as Number) as Array<Number> {
        // Deterministic pixel-shift (-6..+6 px X, -3..+3 px Y) for AMOLED burn-in protection.
        var sx = ((minute % 5) - 2) * 3;
        var sy = (((minute / 5) % 3) - 1) * 3;
        return [sx, sy];
    }

    function sanitizeHr(rawHr as Number?) as Number? {
        if (rawHr == null) {
            return null;
        }
        var v = rawHr as Number;
        if (v <= 0 || v == ActivityMonitor.INVALID_HR_SAMPLE) {
            return null;
        }
        return v;
    }

    function readIntProp(key as String, fallback as Number) as Number {
        try {
            var val = Properties.getValue(key);
            if (val instanceof Number) {
                return val as Number;
            }
        } catch (ex) {
        }
        return fallback;
    }

    function readBoolProp(key as String, fallback as Boolean) as Boolean {
        try {
            var val = Properties.getValue(key);
            if (val instanceof Boolean) {
                return val as Boolean;
            }
        } catch (ex) {
        }
        return fallback;
    }

    function readHeartRate() as Number? {
        var act = Activity.getActivityInfo();
        if (act != null && act has :currentHeartRate) {
            var live = sanitizeHr(act.currentHeartRate);
            if (live != null) {
                return live;
            }
        }
        if (ActivityMonitor has :getHeartRateHistory) {
            var iter = ActivityMonitor.getHeartRateHistory(1, true);
            var sample = iter.next();
            if (sample != null) {
                return sanitizeHr(sample.heartRate);
            }
        }
        return null;
    }

    function collect() as State {
        var s = new State();
        var clock = System.getClockTime();
        var ds = System.getDeviceSettings();
        var today = Gregorian.info(Time.now(), Time.FORMAT_SHORT);

        s.hour = clock.hour;
        s.minute = clock.min;
        s.layoutId = readIntProp("SceneLayout", LAYOUT_TOP_TIME);
        s.isIndonesian = isIndonesianActive();
        s.enableAnimations = readBoolProp("EnableAnimations", true);
        s.showSteps = readBoolProp("ShowSteps", true);
        s.showBattery = readBoolProp("ShowBattery", true);
        s.showHeartRate = readBoolProp("ShowHeartRate", true);

        var tf = readIntProp("TimeFormat", TIME_SYSTEM);
        s.timeText = formatTime(clock.hour, clock.min, tf, ds.is24Hour);
        s.dateText = formatFullDate(
            today.day_of_week as Number,
            today.day as Number,
            today.month as Number,
            s.isIndonesian
        );
        s.themeId = resolveTheme(readIntProp("SceneTheme", THEME_AUTO), clock.hour);

        var stats = System.getSystemStats();
        var pct = stats.battery.toNumber();
        if (pct < 0) {
            pct = 0;
        } else if (pct > 100) {
            pct = 100;
        }
        s.batteryText = pct.format("%d") + "%";

        var mon = ActivityMonitor.getInfo();
        if (mon != null) {
            s.stepsText = formatSteps(mon.steps);
            s.goalRatio = computeGoalRatio(mon.steps, mon.stepGoal);
        } else {
            s.stepsText = "--";
            s.goalRatio = 0.0f;
        }

        if (s.showHeartRate) {
            var hr = readHeartRate();
            s.hrText = (hr != null) ? (hr as Number).format("%d") : null;
        }

        return s;
    }
}
