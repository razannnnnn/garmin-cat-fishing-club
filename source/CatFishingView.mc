import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.Timer;
import Toybox.WatchUi;

class CatFishingView extends WatchUi.WatchFace {
    // Palette accents matching design/palette.json
    private const COL_SHADOW as Number = 0x152238;
    private const COL_TEXT_PRIMARY as Number = 0xF5EBD3;
    private const COL_TEXT_SECONDARY as Number = 0xB9D0E8;
    private const COL_TEXT_EVE_SEC as Number = 0xE3C5B8;
    private const COL_TEXT_NIGHT_SEC as Number = 0x8FAFD1;
    private const COL_SKY_MIN_DAY as Number = 0x6BA3D6;
    private const COL_SKY_MIN_EVE as Number = 0x6B4E7D;
    private const COL_SKY_MIN_NIGHT as Number = 0x101B33;
    private const COL_LAKE_DEEP_DAY as Number = 0x294B8B;
    private const COL_LAKE_DEEP_EVE as Number = 0x2C3566;
    private const COL_LAKE_DEEP_NIGHT as Number = 0x112040;

    // 5 FPS (200 ms) burst animation kinds + high-power idle cooldown
    private const ANIM_NONE as Number = 0;
    private const ANIM_BLINK as Number = 1;
    private const ANIM_TAIL as Number = 2;
    private const ANIM_BOB as Number = 3;
    private const ANIM_SPLASH as Number = 4;
    private const ANIM_HAPPY as Number = 5;
    private const BURST_MAX_TICKS as Number = 6;   // 1.2s burst @ 5 FPS
    private const IDLE_COOLDOWN_MS as Number = 3500;

    private var _res as SceneResources?;
    private var _isSleeping as Boolean = false;
    private var _animTimer as Timer.Timer?;
    private var _idleTimer as Timer.Timer?;
    private var _animKind as Number = ANIM_NONE;
    private var _animTick as Number = 0;
    private var _burstCycle as Number = 0;

    function initialize() {
        WatchFace.initialize();
    }

    function onLayout(dc as Dc) as Void {
        if (_res == null) {
            _res = new SceneResources();
        }
    }

    function onShow() as Void {
        _isSleeping = false;
        _startWakeBurst();
    }

    function onHide() as Void {
        _stopAnim();
    }

    function onEnterSleep() as Void {
        _isSleeping = true;
        _stopAnim();
        WatchUi.requestUpdate();
    }

    function onExitSleep() as Void {
        _isSleeping = false;
        _startWakeBurst();
        WatchUi.requestUpdate();
    }

    function onSettingsUpdated() as Void {
        _stopAnim();
        if (!_isSleeping) {
            _startWakeBurst();
        }
    }

    // Plays a short 5 FPS burst (1.2s) in high-power mode, then rests for IDLE_COOLDOWN_MS.
    // All timers are unconditionally stopped in onEnterSleep() and onHide() to protect battery.
    private function _startWakeBurst() as Void {
        _stopAnim();
        if (_isSleeping) {
            return;
        }
        var snap = DataSnapshot.collect();
        if (!snap.enableAnimations || snap.themeId == DataSnapshot.THEME_NIGHT) {
            return; // Respect user toggle & calm night mode (PRD §7.2F)
        }
        if (snap.goalRatio >= 1.0f && (_burstCycle % 2 == 0)) {
            _animKind = ANIM_HAPPY;
            _burstCycle = (_burstCycle + 1) % 4;
        } else {
            var k = _burstCycle % 4;
            _burstCycle = (_burstCycle + 1) % 4;
            if (k == 0) {
                _animKind = ANIM_BOB;
            } else if (k == 1) {
                _animKind = ANIM_BLINK;
            } else if (k == 2) {
                _animKind = ANIM_SPLASH;
            } else {
                _animKind = ANIM_TAIL;
            }
        }
        _animTick = 0;
        _animTimer = new Timer.Timer();
        (_animTimer as Timer.Timer).start(method(:onAnimTick), 200, true);
    }

    function onAnimTick() as Void {
        _animTick += 1;
        if (_animTick >= BURST_MAX_TICKS || _isSleeping) {
            var wasSleeping = _isSleeping;
            _stopAnim();
            if (!wasSleeping) {
                _scheduleNextIdleBurst();
            }
        }
        WatchUi.requestUpdate();
    }

    private function _scheduleNextIdleBurst() as Void {
        if (_idleTimer != null) {
            (_idleTimer as Timer.Timer).stop();
        }
        _idleTimer = new Timer.Timer();
        (_idleTimer as Timer.Timer).start(method(:onIdleCooldown), IDLE_COOLDOWN_MS, false);
    }

    function onIdleCooldown() as Void {
        _idleTimer = null;
        if (!_isSleeping) {
            _startWakeBurst();
            WatchUi.requestUpdate();
        }
    }

    private function _stopAnim() as Void {
        if (_animTimer != null) {
            (_animTimer as Timer.Timer).stop();
            _animTimer = null;
        }
        if (_idleTimer != null) {
            (_idleTimer as Timer.Timer).stop();
            _idleTimer = null;
        }
        _animKind = ANIM_NONE;
        _animTick = 0;
    }

    function onUpdate(dc as Dc) as Void {
        if (System has :getDisplayMode) {
            var mode = System.getDisplayMode();
            if (mode == System.DISPLAY_MODE_OFF) {
                return;
            }
            if (mode == System.DISPLAY_MODE_LOW_POWER) {
                _drawAod(dc);
                return;
            }
        }

        var ds = System.getDeviceSettings();
        var burnIn = (ds has :requiresBurnInProtection) ? ds.requiresBurnInProtection : false;
        if (_isSleeping && burnIn) {
            _drawAod(dc);
            return;
        }

        if (_res == null) {
            _res = new SceneResources();
        }
        var res = _res as SceneResources;
        var snap = DataSnapshot.collect();
        res.ensureTheme(snap.themeId);

        _drawScene(dc, res, snap);
        _drawUiOverlay(dc, res, snap);
    }

    private function _drawAod(dc as Dc) as Void {
        if (_res == null) {
            _res = new SceneResources();
        }
        var res = _res as SceneResources;
        var snap = DataSnapshot.collect();
        var shift = DataSnapshot.computeAodShift(snap.minute);
        var w = dc.getWidth();
        var h = dc.getHeight();
        var cx = w / 2;
        var dy = (h - 390) / 2;
        var sx = shift[0];
        var sy = shift[1];

        dc.setColor(Graphics.COLOR_BLACK, Graphics.COLOR_BLACK);
        dc.clear();

        dc.setColor(0x566B85, Graphics.COLOR_TRANSPARENT);
        dc.drawText(cx + sx, 108 + dy + sy, res.fontSmall, snap.dateText, Graphics.TEXT_JUSTIFY_CENTER);

        dc.setColor(0x8DA5C4, Graphics.COLOR_TRANSPARENT);
        dc.drawText(cx + sx, 142 + dy + sy, res.fontClock, snap.timeText, Graphics.TEXT_JUSTIFY_CENTER);

        // Minimal dim bobber accent (< 6% total lit pixels, safe for AMOLED burn-in)
        var bx = cx - 9 + sx;
        var by = (h >= 440 ? 242 : 228) + dy + sy;
        dc.setColor(0x8F3D3D, Graphics.COLOR_TRANSPARENT);
        dc.fillRectangle(bx + 6, by, 6, 9);
        dc.setColor(0x7E8B99, Graphics.COLOR_TRANSPARENT);
        dc.fillRectangle(bx + 3, by + 9, 12, 3);
        dc.setColor(0x3E5875, Graphics.COLOR_TRANSPARENT);
        dc.fillRectangle(bx, by + 15, 18, 3);
    }

    private function _drawScene(dc as Dc, res as SceneResources, snap as DataSnapshot.State) as Void {
        var deepLake = COL_LAKE_DEEP_DAY;
        var minSky = COL_SKY_MIN_DAY;
        if (snap.themeId == DataSnapshot.THEME_EVENING) {
            deepLake = COL_LAKE_DEEP_EVE;
            minSky = COL_SKY_MIN_EVE;
        } else if (snap.themeId == DataSnapshot.THEME_NIGHT) {
            deepLake = COL_LAKE_DEEP_NIGHT;
            minSky = COL_SKY_MIN_NIGHT;
        }

        dc.setColor(deepLake, deepLake);
        dc.clear();

        var w = dc.getWidth();
        var h = dc.getHeight();
        var dx = (w - 390) / 2;
        var dy = (h - 390) / 2;
        var bgX = (w == 416) ? -2 : ((w == 454) ? -1 : 0);

        var boatX = 66 + dx;
        var boatY = 186 + dy;

        if (snap.layoutId == DataSnapshot.LAYOUT_FULL) {
            if (res.bgSky != null) { dc.drawBitmap(bgX, 0, res.bgSky as BitmapType); }
            dc.drawBitmap(54 + dx, 24 + dy / 2, res.envCloud);
            dc.drawBitmap(264 + dx, 36 + dy / 2, res.envCloud);
            if (res.bgForest != null) { dc.drawBitmap(bgX, 66 + dy, res.bgForest as BitmapType); }
            if (res.bgShore != null) { dc.drawBitmap(bgX, 144 + dy, res.bgShore as BitmapType); }
            if (res.bgLake != null) { dc.drawBitmap(bgX, 192 + dy, res.bgLake as BitmapType); }
            dc.drawBitmap(312 + dx, 168 + dy, res.envRock);
            dc.drawBitmap(36 + dx, 246 + dy, res.envLeaf);
            boatX = 60 + dx;
            boatY = 216 + dy;
        } else if (snap.layoutId == DataSnapshot.LAYOUT_MINIMAL) {
            dc.setColor(minSky, minSky);
            dc.fillRectangle(0, 0, w, 168 + dy);
            if (res.bgSky != null) { dc.drawBitmap(bgX, 66 + dy, res.bgSky as BitmapType); }
            dc.drawBitmap(42 + dx, 48 + dy / 2, res.envCloud);
            dc.drawBitmap(282 + dx, 72 + dy / 2, res.envCloud);
            if (res.bgShore != null) { dc.drawBitmap(bgX, 138 + dy, res.bgShore as BitmapType); }
            if (res.bgLake != null) { dc.drawBitmap(bgX, 186 + dy, res.bgLake as BitmapType); }
            boatX = 72 + dx;
            boatY = 210 + dy;
        } else {
            // Layout B: Scene with Top Time (Default) — edge-to-edge on 390, 416, and 454 px
            if (res.bgSky != null) { dc.drawBitmap(bgX, 0, res.bgSky as BitmapType); }
            dc.drawBitmap(48 + dx, 12 + dy / 2, res.envCloud);
            dc.drawBitmap(276 + dx, 18 + dy / 2, res.envCloud);
            if (res.bgForest != null) { dc.drawBitmap(bgX, 36 + dy, res.bgForest as BitmapType); }
            if (res.bgShore != null) { dc.drawBitmap(bgX, 114 + dy, res.bgShore as BitmapType); }
            if (res.bgLake != null) { dc.drawBitmap(bgX, 162 + dy, res.bgLake as BitmapType); }
            dc.drawBitmap(42 + dx, 216 + dy, res.envLeaf);
            dc.drawBitmap(312 + dx, 198 + dy, res.envRippleSmall);
            dc.drawBitmap(306 + dx, 138 + dy, res.envRock);
            boatX = 66 + dx;
            boatY = 186 + dy;
        }

        // Resolve animation frame indices (defaults to calm static pose)
        var catBmp = (snap.themeId == DataSnapshot.THEME_NIGHT) ? res.catSleeping : res.catFishing;
        var rodIdx = 0;
        var floatIdx = 0;
        var splashIdx = -1;
        var showFish = false;

        if (_animKind == ANIM_BLINK) {
            var bMap = [0, 1, 2, 2, 1, 0];
            catBmp = res.catBlink[bMap[_animTick % 6]];
        } else if (_animKind == ANIM_TAIL) {
            var tMap = [0, 1, 0, 2, 1, 0];
            catBmp = res.catTail[tMap[_animTick % 6]];
        } else if (_animKind == ANIM_HAPPY) {
            var hMap = [0, 1, 2, 3, 2, 1];
            catBmp = res.catHappy[hMap[_animTick % 6]];
        } else if (_animKind == ANIM_BOB) {
            var fMap = [0, 1, 2, 3, 1, 0];
            var rMap = [0, 1, 2, 2, 1, 0];
            floatIdx = fMap[_animTick % 6];
            rodIdx = rMap[_animTick % 6];
        } else if (_animKind == ANIM_SPLASH) {
            if (_animTick >= 1 && _animTick <= 3) {
                splashIdx = _animTick - 1;
                showFish = (_animTick == 2);
                catBmp = res.catSurprised;
                rodIdx = 1;
                floatIdx = 2;
            }
        }

        // Draw hero scene back-to-front at locked FR165 anchors
        if (res.bgRipples != null) { dc.drawBitmap(boatX - 9, boatY + 42, res.bgRipples as BitmapType); }
        dc.drawBitmap(boatX + 30, boatY - 3, res.objBox);
        dc.drawBitmap(boatX + 60, boatY - 39, catBmp);
        dc.drawBitmap(boatX, boatY, res.objBoat);
        dc.drawBitmap(boatX + 114, boatY - 63, res.objRods[rodIdx]);
        dc.drawBitmap(boatX + 174, boatY - 60, res.objLine);
        dc.drawBitmap(boatX + 201, boatY + 42, res.objFloats[floatIdx]);

        if (splashIdx >= 0) {
            dc.drawBitmap(boatX + 198, boatY + 18, res.objSplashes[splashIdx]);
        }
        if (showFish) {
            dc.drawBitmap(boatX + 234, boatY + 9, res.objFish);
        }
    }

    private function _drawUiOverlay(dc as Dc, res as SceneResources, snap as DataSnapshot.State) as Void {
        var secCol = COL_TEXT_SECONDARY;
        if (snap.themeId == DataSnapshot.THEME_EVENING) {
            secCol = COL_TEXT_EVE_SEC;
        } else if (snap.themeId == DataSnapshot.THEME_NIGHT) {
            secCol = COL_TEXT_NIGHT_SEC;
        }

        var w = dc.getWidth();
        var h = dc.getHeight();
        var cx = w / 2;
        var dy = (h - 390) / 2;
        var isLarge = (h >= 440); // 454x454 uses 5x (50x75) clock font

        if (snap.layoutId == DataSnapshot.LAYOUT_FULL) {
            var cyTop = isLarge ? 50 : (46 + dy / 2);
            var dateY = isLarge ? 132 : (112 + dy / 2);
            _drawShadowText(dc, cx, cyTop, res.fontClock, snap.timeText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_CENTER);
            _drawShadowText(dc, cx, dateY, res.fontSmall, snap.dateText, secCol, Graphics.TEXT_JUSTIFY_CENTER);
            _drawBottomMetrics(dc, res, snap, cx, 318 + dy, cx - 117, cx + 29, secCol);
        } else if (snap.layoutId == DataSnapshot.LAYOUT_MINIMAL) {
            var dateY = isLarge ? 44 : (42 + dy / 2);
            var clockY = isLarge ? 70 : (68 + dy / 2);
            _drawShadowText(dc, cx, dateY, res.fontSmall, snap.dateText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_CENTER);
            _drawShadowText(dc, cx, clockY, res.fontClock, snap.timeText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_CENTER);
            _drawBottomMetrics(dc, res, snap, cx, 312 + dy, cx - 115, cx + 29, secCol);
        } else {
            // Layout B: Scene with Top Time (Default) — adaptive for 390, 416, and 454 px
            var dateY = isLarge ? 40 : (34 + dy / 2);
            var clockY = isLarge ? 68 : (60 + dy / 2);
            _drawShadowText(dc, cx, dateY, res.fontSmall, snap.dateText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_CENTER);
            _drawShadowText(dc, cx, clockY, res.fontClock, snap.timeText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_CENTER);

            if (snap.showSteps) {
                _drawProgressBar(dc, res, cx - 78, 276 + dy, snap.goalRatio);
            }
            _drawBottomMetrics(dc, res, snap, cx, 304 + dy, cx - 121, cx + 29, secCol);

            if (snap.showHeartRate && snap.hrText != null) {
                var hrStr = snap.hrText as String;
                var tw = dc.getTextWidthInPixels(hrStr, res.fontSmall);
                var totalW = 24 + 9 + tw; // 9 px icon-to-value gap (PRD §5.5)
                var hx = cx - totalW / 2;
                dc.drawBitmap(hx, 331 + dy, res.iconHeartRate);
                _drawShadowText(dc, hx + 24 + 9, 333 + dy, res.fontSmall, hrStr, secCol, Graphics.TEXT_JUSTIFY_LEFT);
            }
        }
    }

    private function _drawBottomMetrics(dc as Dc, res as SceneResources, snap as DataSnapshot.State,
                                        cx as Number, y as Number, stepsX as Number, batX as Number, secCol as Number) as Void {
        // Enforced PRD §5.5 spacing: 6 px after 27px running shoe, 9 px after 24px battery icon.
        if (snap.showSteps && snap.showBattery) {
            dc.drawBitmap(stepsX, y, res.iconSteps);
            _drawShadowText(dc, stepsX + 27 + 6, y + 2, res.fontSmall, snap.stepsText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_LEFT);
            dc.drawBitmap(batX, y, res.iconBattery);
            _drawShadowText(dc, batX + 24 + 9, y + 2, res.fontSmall, snap.batteryText, secCol, Graphics.TEXT_JUSTIFY_LEFT);
        } else if (snap.showSteps) {
            var sw = dc.getTextWidthInPixels(snap.stepsText, res.fontSmall);
            var sx = cx - (27 + 6 + sw) / 2;
            dc.drawBitmap(sx, y, res.iconSteps);
            _drawShadowText(dc, sx + 27 + 6, y + 2, res.fontSmall, snap.stepsText, COL_TEXT_PRIMARY, Graphics.TEXT_JUSTIFY_LEFT);
        } else if (snap.showBattery) {
            var bw = dc.getTextWidthInPixels(snap.batteryText, res.fontSmall);
            var bx = cx - (24 + 9 + bw) / 2;
            dc.drawBitmap(bx, y, res.iconBattery);
            _drawShadowText(dc, bx + 24 + 9, y + 2, res.fontSmall, snap.batteryText, secCol, Graphics.TEXT_JUSTIFY_LEFT);
        }
    }

    private function _drawProgressBar(dc as Dc, res as SceneResources, x as Number, y as Number, ratio as Float) as Void {
        if (ratio >= 1.0f) {
            dc.drawBitmap(x, y, res.barComplete);
            dc.drawBitmap(x + 156 + 6, y - 3, res.goalStar);
            return;
        }
        dc.drawBitmap(x, y, res.barTrack);
        var fillW = ((48.0f * ratio).toNumber()) * 3;
        if (fillW > 0) {
            dc.setClip(x + 6, y + 6, fillW, 9);
            for (var fx = 0; fx < fillW; fx += 12) {
                dc.drawBitmap(x + 6 + fx, y + 6, res.barFill);
            }
            dc.clearClip();
        }
    }

    private function _drawShadowText(dc as Dc, x as Number, y as Number, font as FontResource,
                                     text as String, color as Number, justify as Number) as Void {
        dc.setColor(COL_SHADOW, Graphics.COLOR_TRANSPARENT);
        dc.drawText(x + 3, y + 3, font, text, justify);
        dc.setColor(color, Graphics.COLOR_TRANSPARENT);
        dc.drawText(x, y, font, text, justify);
    }
}
