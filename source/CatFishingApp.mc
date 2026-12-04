import Toybox.Application;
import Toybox.Lang;
import Toybox.WatchUi;

class CatFishingApp extends Application.AppBase {
    private var _view as CatFishingView?;

    function initialize() {
        AppBase.initialize();
    }

    function getInitialView() as [Views] or [Views, InputDelegates] {
        _view = new CatFishingView();
        return [_view as CatFishingView];
    }

    function getSettingsView() as [Views] or [Views, InputDelegates] or Null {
        return [new CatFishingSettingsMenu(), new CatFishingSettingsDelegate()];
    }

    function onSettingsChanged() as Void {
        if (_view != null) {
            (_view as CatFishingView).onSettingsUpdated();
        }
        WatchUi.requestUpdate();
    }
}
