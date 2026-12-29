# Loaded by Plasma before it starts desktop applications.
if [ "$(kreadconfig5 --file kdeglobals --group KDE --key widgetStyle)" = Violet ]; then
    case ":${QT_PLUGIN_PATH:-}:" in
        *":$HOME/.local/lib/violet-qt:"*) ;;
        *) export QT_PLUGIN_PATH="$HOME/.local/lib/violet-qt${QT_PLUGIN_PATH:+:$QT_PLUGIN_PATH}" ;;
    esac
    # Qt 6 applications on Plasma 5 may not have a KDE platform theme.
    export QT_STYLE_OVERRIDE="${QT_STYLE_OVERRIDE:-Violet}"
fi
