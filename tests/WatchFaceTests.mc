import Toybox.ActivityMonitor;
import Toybox.Lang;
import Toybox.Test;

// Ponytail self-check unit tests for all pure non-trivial watch face logic (EN & ID).

(:test)
function testFormatTime(logger as Test.Logger) as Boolean {
    Test.assertEqual("00:05", DataSnapshot.formatTime(0, 5, DataSnapshot.TIME_24H, true));
    Test.assertEqual("12:05", DataSnapshot.formatTime(0, 5, DataSnapshot.TIME_12H, true));
    Test.assertEqual("1:30", DataSnapshot.formatTime(13, 30, DataSnapshot.TIME_12H, true));
    Test.assertEqual("13:30", DataSnapshot.formatTime(13, 30, DataSnapshot.TIME_SYSTEM, true));
    Test.assertEqual("12:00", DataSnapshot.formatTime(12, 0, DataSnapshot.TIME_12H, false));
    logger.debug("formatTime passed");
    return true;
}

(:test)
function testFullDateEnIdAndSteps(logger as Test.Logger) as Boolean {
    // English: Weekday + Day + Month
    Test.assertEqual("FRI 04 DEC", DataSnapshot.formatFullDate(6, 4, 12, false));
    Test.assertEqual("SUN 01 MAY", DataSnapshot.formatFullDate(1, 1, 5, false));
    // Bahasa Indonesia: Hari + Tanggal + Bulan
    Test.assertEqual("JUM 04 DES", DataSnapshot.formatFullDate(6, 4, 12, true));
    Test.assertEqual("MIN 01 MEI", DataSnapshot.formatFullDate(1, 1, 5, true));
    Test.assertEqual("RAB 17 AGU", DataSnapshot.formatFullDate(4, 17, 8, true));
    Test.assertEqual("SAB 25 OKT", DataSnapshot.formatFullDate(7, 25, 10, true));

    Test.assertEqual("--", DataSnapshot.formatSteps(null));
    Test.assertEqual("0", DataSnapshot.formatSteps(0));
    Test.assertEqual("999", DataSnapshot.formatSteps(999));
    Test.assertEqual("8,420", DataSnapshot.formatSteps(8420));
    Test.assertEqual("10,005", DataSnapshot.formatSteps(10005));
    logger.debug("fullDate (EN/ID) & formatSteps passed");
    return true;
}

(:test)
function testGoalRatioThemeAndLang(logger as Test.Logger) as Boolean {
    Test.assertEqual(0.0f, DataSnapshot.computeGoalRatio(null, 10000));
    Test.assertEqual(0.0f, DataSnapshot.computeGoalRatio(500, 0));
    Test.assertEqual(0.5f, DataSnapshot.computeGoalRatio(5000, 10000));
    Test.assertEqual(1.0f, DataSnapshot.computeGoalRatio(15000, 10000));

    Test.assertEqual(DataSnapshot.THEME_DAY, DataSnapshot.resolveTheme(DataSnapshot.THEME_AUTO, 10));
    Test.assertEqual(DataSnapshot.THEME_EVENING, DataSnapshot.resolveTheme(DataSnapshot.THEME_AUTO, 18));
    Test.assertEqual(DataSnapshot.THEME_NIGHT, DataSnapshot.resolveTheme(DataSnapshot.THEME_AUTO, 22));
    Test.assertEqual(DataSnapshot.THEME_NIGHT, DataSnapshot.resolveTheme(DataSnapshot.THEME_NIGHT, 10));

    Test.assert(DataSnapshot.resolveIndonesian(DataSnapshot.LANG_ID, false));
    Test.assert(!DataSnapshot.resolveIndonesian(DataSnapshot.LANG_EN, true));
    Test.assert(DataSnapshot.resolveIndonesian(DataSnapshot.LANG_AUTO, true));
    Test.assert(!DataSnapshot.resolveIndonesian(DataSnapshot.LANG_AUTO, false));
    logger.debug("goalRatio, theme & language passed");
    return true;
}

(:test)
function testAodShiftHrAndLocalizedLabels(logger as Test.Logger) as Boolean {
    for (var m = 0; m < 60; m++) {
        var shift = DataSnapshot.computeAodShift(m);
        Test.assert(shift[0] >= -6 && shift[0] <= 6);
        Test.assert(shift[1] >= -3 && shift[1] <= 3);
    }
    Test.assert(DataSnapshot.sanitizeHr(null) == null);
    Test.assert(DataSnapshot.sanitizeHr(0) == null);
    Test.assert(DataSnapshot.sanitizeHr(ActivityMonitor.INVALID_HR_SAMPLE) == null);
    Test.assertEqual(68, DataSnapshot.sanitizeHr(68));

    Test.assertEqual("Top Time", DataSnapshot.layoutLabel(DataSnapshot.LAYOUT_TOP_TIME, false));
    Test.assertEqual("Jam di Atas", DataSnapshot.layoutLabel(DataSnapshot.LAYOUT_TOP_TIME, true));
    Test.assertEqual("Sore", DataSnapshot.themeLabel(DataSnapshot.THEME_EVENING, true));
    Test.assertEqual("24 Jam", DataSnapshot.timeFormatLabel(DataSnapshot.TIME_24H, true));
    Test.assertEqual("Indonesia", DataSnapshot.languageLabel(DataSnapshot.LANG_ID));
    logger.debug("AOD shift, HR sanitize & localized labels passed");
    return true;
}
