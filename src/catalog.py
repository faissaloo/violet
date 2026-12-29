"""Mapping from installed program identities to Violet models, independent of executable paths."""
import re
from pathlib import Path

# Names used by Plasma, Dolphin, other toolkits and desktop file actions.
aliases={}
def names(art,group):
    for key in group.split():
        if key in aliases and aliases[key]!=art:raise ValueError(key)
        aliases[key]=art
for line in """
start-here start-here start-here-kde start-here-kubuntu distributor-logo-ubuntu distributor-logo-kubuntu kde plasma plasmashell
dolphin system-file-manager org.kde.dolphin dolphin
folder folder folder-open folder-drag-accept inode-directory folder-remote folder-publicshare
home user-home folder-home go-home home
docs folder-documents text-x-generic document-multiple
download folder-download folder-downloads go-down download document-save
desktop user-desktop computer desktop preferences-desktop
network network-wireless nm-device-wireless preferences-system-network network-wireless-symbolic network-connect
globe network-workgroup folder-network network-server network-wired map-globe preferences-desktop-locale knetattach mark-location-symbolic
apps applications-all applications-other applications-utilities applications-system applications-system-symbolic tools applications-development application-x-executable
trash user-trash user-trash-full edit-delete edit-trash trash-empty
back go-previous go-back arrow-left
forward go-next go-forward arrow-right
up go-up go-parent-folder arrow-up
search edit-find system-search search kfind plasma-search preferences-desktop-baloo
grid view-grid view-list-icons view-icon view-list-icons-symbolic
list view-list-details view-list-text view-list-tree view-list view-list-compact view-list-symbolic
next go-next-view
expand view-fullscreen
close window-close dialog-close
maximize window-maximize
minimize window-minimize
partitionmanager partitionmanager drive-harddisk drive-harddisk-solidstate drive-harddisk-root drive-harddisk-system drive-harddisk-ssd drive-harddisk-usb
konsole utilities-terminal konsole
kmix kmix audio-card audio-mixer
kclock org.kde.kclock org.gnome.clocks preferences-system-time org.gnome.Evolution-alarm-notify
kcalc kcalc org.kde.kcalc accessories-calculator
kmail kmail org.kde.kmail mail-unread internet-mail
elisa elisa org.kde.elisa folder-music audio-x-generic multimedia-player media-optical drive-optical
kate kate org.kde.kate
spectacle spectacle org.kde.spectacle folder-pictures
mpv mpv video-x-generic folder-videos
chromium_chromium chromium-browser chromium chromium_chromium
google-chrome google-chrome google-chrome-stable
firefox firefox firefox-esr
telegram-desktop_telegram-desktop org.telegram.desktop telegram-desktop telegram
discord_discord discord Discord
freecad_freecad org.freecad.FreeCAD freecad FreeCAD
ghostty com.mitchellh.ghostty ghostty
store snap-store app-center
firmware firmware-updater
thunderbird thunderbird org.mozilla.Thunderbird
speed steam_icon_213610
xterm mini.xterm xterm
image display-im6.q16 imagemagick
id qdigidoc4
gnome-monitor org.gnome.SystemMonitor
keyboard input-keyboard input-keyboard-virtual preferences-desktop-keyboard org.gnome.Tecla
info dialog-information ktip
ime ibus ibus-setup
net.minetest.minetest minetest
fontforge org.fontforge.FontForge
chars org.gnome.Characters
dia org.gnome.Dia
baobab org.gnome.baobab
disk org.gnome.DiskUtility
pdf org.gnome.Evince application-pdf document-print-preview
logs org.gnome.Logs
nautilus org.gnome.Nautilus
battery org.gnome.PowerStats
gnome-settings org.gnome.Settings
terminal org.gnome.Terminal
textedit org.gnome.TextEditor
eog org.gnome.eog
font org.gnome.font-viewer kfontview preferences-desktop-font preferences-desktop-font-installer
keys org.gnome.seahorse.Application dialog-password preferences-desktop-user-password security-medium
org.inkscape.Inkscape inkscape org.inkscape.Inkscape
discover plasmadiscover get-hot-new-stuff
bug apport tools-report-bug
kdenlive kdenlive
help help-browser org.gnome.Yelp help-contents
chip hwinfo
clipboard klipper edit-paste
menu kmenuedit application-menu
typing ktouch
wallet kwalletmanager
kwrite kwrite
monitor utilities-system-monitor
emoji preferences-desktop-emoticons
sound multimedia-volume-control pavucontrol
software software-properties
settings systemsettings preferences-system preferences-other session-properties
drivers jockey
printer printer document-print
torbrowser torbrowser
transmission-qt transmission
update system-software-update update-low livepatch
vim gvim vim
eid web-eid
virtual thd-virtual-phone
power system-log-out application-exit preferences-system-power-management system-shutdown
bluetooth bluetooth preferences-system-bluetooth
bookmarks bookmarks-organize bookmarks
usb drive-removable-media media-removable
java openjdk-21
runner krunner system-run
people preferences-system-users preferences-system-login
mouse preferences-desktop-mouse preferences-desktop-cursors
screen xorg window-new tab-new preferences-desktop-display-randr
writer document-new
gsconnect org.gnome.Shell.Extensions.GSConnect
""".strip().splitlines():
    art,group=line.split(' ',1)
    names(art,group)
for app in 'base calc draw impress math startcenter writer'.split():names(app,'libreoffice-'+app)
for app in 'steam vlc audacity gimp pulsar thunderbird slack praat htop firefox spectacle kate'.split():names(app,app)
from more_names import extra
for model,requests in extra.items():
    for request in requests.split():aliases[request]=model

direct={
    'io.elementary.files':'elementaryfiles',
 'violet-dock':'dock',
 'Lagrange':'lagrange','Waydroid':'waydroid','appimagekit-igdm':'igdm','debian-uxterm':'uxterm',
 'org.gnome.DiskUtility':'disk','prerex':'prerex','vprerex':'vprerex','texdoctk':'tex','sparrowwallet-Sparrow':'sparrowwallet-Sparrow',
 'torbrowser-settings':'tor-settings','chromium_daemon':'chromium_chromium','thunderbird_thunderbird':'thunderbird',
 'firmware-updater_firmware-updater-app':'firmware','org.kde.knetattach':'globe','org.freedesktop.Xwayland':'screen',
 'org.gnome.Shell':'desktop','org.gnome.RemoteDesktop.Handover':'screen','org.gnome.Zenity':'info',
 'gcr-viewer':'keys','libreoffice-xsltfilter':'writer','rygel':'mpv','vsls-launcher':'terminal','org.gnome.Terminal.Preferences':'terminal',
 'org.gnome.Shell.Extensions':'apps','python3.12':'python','hplj1020':'printer','ibus-setup-table':'ime',
 'io.snapcraft.SessionAgent':'store','snap-handle-link':'store','org.kde.plasma.browser_integration.host':'globe',
 'kcm_firewall':'keys','kcmspellchecking':'kwrite','org.kde.kwalletd5':'wallet',
 'software-properties-qt':'software','software-properties-lxqt':'software',
 'preferences-ubuntu-panel':'desktop','gnome-ubuntu-panel':'desktop','org.kde.ktouch':'typing',
 'org.kde.konsole':'konsole','org.kde.dolphin':'dolphin','org.freedesktop.IBus.Setup':'ime',
 'org.kde.discover':'discover','org.kde.drkonqi.coredump.gui':'bug',
 'org.kde.plasma-systemmonitor':'monitor','nm-connection-editor':'network',
 'org.gnome.Settings':'gnome-settings','org.kde.partitionmanager':'partitionmanager',
 'org.kde.plasma.emojier':'emoji','org.gnome.clocks':'kclock','im-config':'keyboard',
 'org.kde.kinfocenter':'chip','org.kde.kfind':'search','org.kde.khelpcenter':'help',
 'org.kde.kwalletmanager5':'wallet','org.kde.kmenuedit':'menu','systemsettings':'settings',
 'org.kde.kwrite':'kwrite','org.kde.kate':'kate','org.kde.kdenlive':'kdenlive',
 'org.kde.spectacle':'spectacle','org.kde.plasmashell':'start-here',
}
for tag,model in zip('custom_device_editor device_selector java_me_embedded_emulator uninstall update_center'.split(),'editor select emu remove update'.split()):
    direct['Java(TM)_ME_Platform_SDK_8.3-'+tag]='java-'+model
for key,model in [('DESkey Control Centre','deskey'),('Phoenix','phoenix'),('Uninstall Phoenix','remove')]:
    direct['wine-Programs-Phoenix-'+key]=model
from desktop_names import requests,identities
aliases.update(requests)
direct.update(identities)
from application_names import extra as program_names,specific
direct.update(specific)
aliases.update(program_names)
aliases.update(specific)
from common_apps import lookups
for name,art in lookups.items():
    if aliases.setdefault(name,art)!=art or direct.setdefault(name,art)!=art:
        raise ValueError(f'Conflicting application icon {name}')
def choose(row):
    key,icon=row['id'],row['icon']
    if key in direct:return direct[key]
    if key.startswith('wine-extension-'):
        return {'chm':'help','hlp':'help','compositefont':'font','crt':'keys','spl':'printer','reg':'settings',
                'vbs':'terminal','f4a':'elisa','f4p':'mpv','f4v':'mpv','flv':'mpv'}.get(key[15:],'apps')
    if key.startswith('userapp-'):return 'firefox'
    if 'OAuth2' in key:return 'keys'
    if key.startswith(('snap-store_','snapd-desktop')):return 'store'
    if key.startswith('firmware-updater_'):return 'firmware'
    if key in ['chromium_chromium','freecad_freecad','discord_discord','telegram-desktop_telegram-desktop','slack']:return key
    if key=='ghostty_ghostty':return 'ghostty'
    if icon in aliases:return aliases[icon]
    if icon.startswith(('org.gnome.Settings-','preferences-')):
        for pattern,art in [
            ('about','info'),('keyboard','keyboard'),('bluetooth','bluetooth'),('window|virtual|tabbox|desktop-effects|screensaver|display|multitask|splash','screen'),
            ('wacom|touchpad|mouse','mouse'),('gaming','steam'),('tablet|touchscreen|mobile','virtual'),('time','kclock'),
            ('users|accounts|feedback|accessibility','people'),('sound|notification','sound'),('search','search'),('network|region|sharing','globe'),
            ('power','power'),('color|appearance|theme','draw'),('privacy','keys'),('printer','printer'),('applications|icons|filetype|activities','apps'),
            ('thunderbolt','usb'),('session|system','settings')]:
            if re.search(pattern,icon):return art
    raise ValueError((key,icon))
if __name__=='__main__':
    import json
    for a in json.load(open('build/inventory.json')):
        try: choose(a)
        except ValueError as exc:print(exc)
