"""Icon requests from GTK, Plasma and installed desktop services."""
from series import levels,signals
requests={}
def add(model,keys):
    for key in keys.split():requests[key]=model
def table(lines):
    for line in lines.strip().splitlines():
        model,keys=line.split(' ',1)
        add(model,keys)

table("""
audiopcb audio-card audio-card-analog audio-card-analog-pci audio-card-pci audio-card-digital-pci audio-card-analog-pcie audio-card-analog-isa audio-card-analog-pci-symbolic audio-card-symbolic audio-card-analog-pci-usb
dac audio-card-usb audio-card-analog-usb audio-card-digital-usb audio-card-analog-usb-symbolic audio-card-analog-usb-headset
hifi audio-speakers audio-speakers-symbolic audio-speaker-center audio-speaker-front-left audio-speaker-front-right audio-speaker-mono audio-subwoofer
headset audio-headphones audio-headset audio-headphones-symbolic audio-headset-symbolic audio-headset-bluetooth audio-card-bluetooth audio-headphones-bluetooth
earbuds audio-headphones-in-ear audio-headphones-bluetooth-symbolic audio-headphones-earbuds
audiojack audio-input-line audio-input-line-in audio-output-line audio-input-line-symbolic audio-jack
broadcast audio-radio audio-input-microphone-bluetooth radio network-transmit-receive
unlatched changes-allow changes-allow-symbolic object-unlocked object-unlocked-symbolic document-decrypt
enabled emblem-default emblem-default-symbolic emblem-checked emblem-checked-symbolic dialog-ok-symbolic checkbox-checked-symbolic
flatline audio-x-wav audio-waveform audio-x-flac audio-x-mpeg audio-mpeg audio-stream audio-x-vorbis+ogg
volumeup audio-on audio-ready audio-volume-overamplified audio-volume-overamplified-symbolic audio-volume-change
sound multimedia-volume-control-symbolic preferences-desktop-sound
muted audio-off audio-volume-off-symbolic
mic audio-input-microphone-symbolic audio-input-microphone-analog audio-input-microphone-usb microphone-sensitivity-high-symbolic microphone-sensitivity-medium-symbolic microphone-sensitivity-low-symbolic
lock changes-prevent-symbolic object-locked-symbolic system-lock-screen-symbolic
down go-down-symbolic pan-down-symbolic
up pan-up-symbolic
back pan-start-symbolic pan-left-symbolic
forward pan-end-symbolic pan-right-symbolic
acplug ac-adapter ac-adapter-symbolic
nocell battery-missing battery-missing-symbolic battery-not-available
""")
for n in levels:
    for suffix,prefix in [('','cellpack'),('-charging','charging')]:
        for key in [f'battery-{n:03d}',f'battery-level-{n}',*{0:['battery-empty'],10:['battery-caution'],20:['battery-low'],60:['battery-good'],100:['battery-full','battery-full-charged','battery-level-100-charged']}.get(n,[])]:
            add(prefix+str(n),key+suffix+' '+key+suffix+'-symbolic')
for n,quality in zip(signals,'none weak ok good excellent full'.split()):
    for prefix,transport in [('wifi','wireless'),('cell','mobile')]:
        name='network-'+transport
        for kind,variant in [('',''),('secure','-locked')]+([('limited','-limited')] if prefix=='wifi' else []):
            add(kind+prefix+str(n),f'{name}-{n}{variant} {name}-signal-{quality}{variant} {name}-signal-{quality}{variant}-symbolic')
        add(prefix+str(n),f'{name}-connected-{n:02} {name}-connected-{n}')
    for protocol in 'gprs edge umts hspa hsupa hsdpa lte 5g'.split():
        for secure,tail in [('',''),('secure','-locked')]:
            add(f'{secure}cell{n}',f'network-mobile-{n}-{protocol}{tail}')
identities={}
# Resolve by desktop identity before the often generic Icon field. A single
# setting may be exposed by System Settings, the app menu and the control centre.
def services(lines,prefix='',suffix=''):
    for line in lines.strip().splitlines():
        model,*names=line.split()
        for name in names:
            key=prefix+name+suffix
            identities[key]=model

services("""
details about-distro
accessibility access
activities activities
startup autostart
indexer baloofile
bluetooth bluetooth
thunderbolt bolt
winbuttons breezedecoration
datetime clock
palettefan colors
pickapp componentchooser
cursor cursortheme
settingspaths desktoppaths
feedback feedback
fileassociation filetypes
firewall firewall
fontcase fontinst
typographyset fonts
iconrack icons
joystick joystick
serverrack kded
keyboard keyboard
hotkeys keys
runner krunnersettings
calibration kscreen
winfx kwin_effects
winscript kwin_scripts
desktops kwin_virtualdesktops
windecor kwindecoration
winoptions kwinoptions
windowrules kwinrules
switcher kwintabbox
xbridge kwinxwayland
quicksetup landingpage
themecase lookandfeel
mouse mouse
patchbay networkmanagement
nightlight nightcolor
notificationssetup notifications
finder plasmasearch
poweractivity powerdevilactivitiesconfig
poweroptions powerdevilglobalconfig
saver powerdevilprofilesconfig
kmix pulseaudio
composition qtquicksettings
recent recentFiles
locale regionandlang
lockscreen screenlocker
profilelogin sddm
sessionexit smserver
devicehub solid_actions
splash splashscreen
appstyle style
tabletsettings tablet
touchsurface touchpad
touchscreen touchscreen
trash trash
usercards users
virtualkeys virtualkeyboard
workspace workspace
""",'kcm_')
services("""
details about
iconrack applications
wallpaper background
bluetooth bluetooth
palettefan color
datetime datetime
calibration display
keyboard keyboard
mouse mouse
multitask multitasking
patchbay network
notificationssetup notifications
account online-accounts
saver power
printer printers
privacy privacy
locale region
finder search
fileshare sharing
kmix sound
gnome-settings system
accessibility universal-access
usercards users
tabletsettings wacom
network wifi
simcard wwan
""",'gnome-','-panel')
services("""
screensaver gnome-screensaver
startup gnome-session-properties
quicksetup gnome-initial-setup
workspace gnome-ubuntu-panel
proofread kcmspellchecking
xbridge org.freedesktop.Xwayland
composition kwincompositing
windowrules org.kde.kwin_rules_dialog
wintasks org.kde.plasmawindowed
pathslist org.kde.keditfiletype
quickcontrols org.kde.plasma.settings.open
fontcase org.kde.kfontview
""")
table("""
calibration preferences-desktop-display-randr preferences-desktop-display video-display
nightlight preferences-desktop-display-nightcolor night-light-symbolic redshift-status-on
brightness video-display-brightness display-brightness-symbolic video-display-brightness-symbolic
desktops preferences-desktop-virtual preferences-desktop-virtual-desktops
switcher preferences-system-tabbox
windowrules preferences-system-windows-rules
winbuttons preferences-system-windows window
wintasks window-list preferences-system-windows-actions
winscript preferences-system-windows-scripts
winoptions preferences-system-windows-behavior
windecor preferences-desktop-theme-windowdecorations
winfx preferences-desktop-effects
xbridge xorg x
composition preferences-desktop-effects-compositing preferences-desktop-rendering
quicksetup preferences-desktop
workspace preferences-desktop-workspaces
workspacegrid org.kde.plasma.pager view-pim-tasks
splash preferences-system-splash
cursor preferences-desktop-cursors input-mouse-cursor
appstyle preferences-desktop-theme-applications
wallpaper preferences-desktop-wallpaper viewimage preferences-desktop-background
screensaver preferences-desktop-screensaver
multitask view-multiple-objects window-duplicate
accessibility preferences-desktop-accessibility preferences-desktop-accessibility-symbolic accessibility universal-access
usercards preferences-system-users avatar-default user-identity system-users system-user-list user-info preferences-desktop-personal
hotkeys preferences-desktop-keyboard-shortcut preferences-desktop-keyboard-khotkeys shortcuts
virtualkeys input-keyboard-virtual input-keyboard-virtual-on
touchsurface input-touchpad input-touchpad-symbolic touchpad_enabled preferences-desktop-touchpad
touchscreen preferences-desktop-touchscreen
tabletsettings preferences-desktop-tablet
thunderbolt preferences-desktop-thunderbolt thunderbolt
joystick preferences-desktop-gaming gnome-joystick input-joystick
fontcase preferences-desktop-font-installer kfontview
typographyset preferences-desktop-font preferences-desktop-fonts
proofread tools-check-spelling tools-check-spelling-symbolic
firewall preferences-security-firewall security-high
privacy preferences-system-privacy preferences-desktop-privacy
profilelogin preferences-system-login system-user-prompt
sessionexit system-log-out system-log-out-symbolic application-exit application-exit-symbolic
startup preferences-autostart session-properties
settingspaths preferences-desktop-paths system-file-manager-settings
activities preferences-desktop-activities preferences-activities activities
quickcontrols preferences-other
pathslist folder-development
details ktip help-about
fileassociation preferences-desktop-filetype-association
indexer preferences-desktop-baloo
notificationssetup preferences-desktop-notification preferences-desktop-notification-bell
""")
table("""
people user user-group-new system-switch-user avatar-default-symbolic
datetime preferences-system-time preferences-system-time-symbolic
calendar office-calendar x-office-calendar view-calendar view-calendar-day view-calendar-month
planner appointment-new appointment-soon appointment-missed
palettefan preferences-desktop-color preferences-desktop-color-scheme
pickapp preferences-desktop-default-applications
feedback preferences-desktop-feedback mail-message-new
iconrack preferences-desktop-icons applications-accessories
serverrack preferences-system-session-services network-server network-server-database network-server-symbolic
themecase preferences-desktop-theme-global preferences-desktop-theme
patchbay preferences-system-network-connection preferences-system-network-connections network-connect
finder plasma-search system-search-symbolic
poweractivity preferences-activities-power
poweroptions preferences-system-power preferences-system-power-management-advanced
saver preferences-system-power-management profile-powersave
locale preferences-desktop-locale preferences-desktop-language applications-education-language applications-development-translation
lockscreen preferences-desktop-screenlocker preferences-desktop-user-password
devicehub device-notifier preferences-desktop-peripherals
account preferences-system-users-accounts preferences-online-accounts goa-panel
fileshare preferences-system-network-share-windows folder-publicshare folder-shared applications-network
simcard network-mobile-available network-mobile-on network-cellular network-cellular-symbolic modem phone-simcard
vpn network-vpn network-vpn-symbolic network-vpn-activated network-wired-activated-locked network-vpn-acquiring-symbolic
ethernet network-wired network-wired-activated network-wired-available network-wired-symbolic network-wired-activated-symbolic nm-device-wired network-wired-acquiring
badcable network-wired-disconnected network-wired-disconnected-symbolic network-wired-activated-limited network-wired-no-route-symbolic network-wired-offline-symbolic
disconnected network-unavailable network-disconnect network-error network-offline network-offline-symbolic network-wireless-off network-mobile-off network-wireless-disconnected network-wireless-offline-symbolic network-wireless-disabled-symbolic
flightmode network-flightmode-on flightmode-on airplane-mode-symbolic
flightoff network-flightmode-off flightmode-off
performance profile-performance battery-ups
backup kup kup-backup preferences-system-backup system-save-session drive-harddisk-backup
vaultsafe plasmavault wallet-closed preferences-system-ssl
vaulterror plasmavault_error dialog-password-mismatch
network network-wireless-available network-wireless-on
devicehub drive drive-removable-media-usb
chip cpu
""")
services("""
palettefan org.kde.kcolorschemeeditor
themecase breezestyleconfig
locale gnome-language-selector
account org.gnome.OnlineAccounts.OAuth2
notificationssetup org.gnome.Evolution-alarm-notify
simcard org.opensc.notify
fileshare org.kde.knetattach
patchbay org.gnome.RemoteDesktop.Handover
""")
table("""
power system-shutdown system-shutdown-symbolic system-shutdown-reboot system-shutdown-panel
warning dialog-warning dialog-warning-symbolic emblem-warning emblem-important software-updates-important data-warning
error dialog-error dialog-error-symbolic emblem-error process-stop-symbolic window-close-symbolic dialog-cancel-symbolic task-reject
question dialog-question dialog-question-symbolic help-contextual
sharelink document-share edit-share share share-symbolic
sketchpen draw-freehand draw-bezier-curves edit-rename document-edit document-edit-symbolic
highlighter draw-highlight draw-highlighter
markarrow draw-arrow draw-line
markrect draw-rectangle draw-square edit-select-all edit-select-all-symbolic
markoval draw-ellipse draw-circle draw-ellipse-symbolic
picktool edit-select edit-select-symbolic
panwheel transform-browse transform-move transform-browse-symbolic
marktext draw-text insert-text
marker draw-number
pixelate pixelart-trace image-pixelate
softblur blurfx draw-blur
cliplink edit-copy-path edit-link insert-link emblem-symbolic-link
emptyhistory edit-clear-history edit-clear-list edit-clear-all
editphoto edit-image image-edit
moremenu view-more-symbolic view-more overflow-menu
thumbtack window-pin window-pin-symbolic
unpin window-unpin window-unpin-symbolic
wineruntime wine wine-winecfg wine-uninstaller
speedlimit kt-speed-limits network-speed
detached emblem-unmounted drive-removable-media-eject
disconnectusb device-not-ready emblem-unmountable
dialogbox window-dialog dialog-information-symbolic
filepreview document-print-preview document-preview view-preview
handshake network-bluetooth bluetooth-active bluetooth-active-symbolic preferences-system-bluetooth-activated network-bluetooth-activated
unlatched emblem-encrypted-unlocked
lock emblem-encrypted-locked emblem-encrypted
pause emblem-pause media-playback-paused
stop media-playback-stopped
play media-playback-playing
desktops virtual-desktops
flatline audio-mp4 audio-mp3 audio-ogg audio-flac audio-vorbis audio-x-mp3 audio-x-mp4
docs application-vnd.openxmlformats-officedocument.wordprocessingml.document
calc application-vnd.openxmlformats-officedocument.spreadsheetml.sheet application-vnd.ms-excel
impress application-vnd.openxmlformats-officedocument.presentationml.presentation application-vnd.ms-powerpoint
clear edit-none edit-select-none
folder org.kde.plasma.folder
menu show-menu open-menu-symbolic application-menu-symbolic
split filename-divider
monitor ksysguardd
globe konqueror preferences-web-browser-shortcuts
sourcefile applications-development applications-development-web
game applications-games-arcade gnome-amusements
help applications-education-miscellaneous
math applications-education-mathematics
screen preferences-desktop-display
gnome-settings gnome-settings
""")
services("""
wineruntime wine-extension-application wine-extension-appref-ms
winscript wine-extension-vbs
wintasks wine-extension-xaml wine-extension-xbap
flatline wine-extension-f4a
filepreview org.gnome.Evince-previewer
dialogbox org.kde.kdialog org.gnome.Zenity
handshake org.kde.bluedevilwizard
emoji org.freedesktop.IBus.Panel.Emojier
hotkeys gkbd-keyboard-display
planner org.gnome.Evolution-alarm-notify
desktop org.gnome.Shell
""")
table("""
trophy trophy-gold games-highscores
playingcards applications-games-card gnome-aisleriot
logicboard applications-games-logic
chessboard applications-games-board
strategy applications-games-strategy
toyblocks applications-games-children applications-toys
puzzlegame quadrapassel
storm weather-storm weather-storm-symbolic
cookiejar preferences-web-browser-cookies
proxy preferences-system-network-proxy
recordmode media-record media-record-symbolic media-recording
btoff preferences-system-bluetooth-inactive bluetooth-disabled bluetooth-disabled-symbolic bluetooth-off
btsend bluetooth-sendto bluetooth-send-file
btlevel preferences-system-bluetooth-battery network-bluetooth-activated-locked
keylight input-keyboard-brightness keyboard-brightness-symbolic
numlock input-num-on
capslock input-caps-on
keycharge input-keyboard-battery
keyboardoff input-keyboard-virtual-off
mousecharge input-mouse-battery
phonestatus phone-battery
touchdisabled touchpad_disabled touchpad-disabled-symbolic
stretchx zoom-fit-width
stretchy zoom-fit-height
warnupdate software-updates-important update-high
securityupdate software-updates-security update-security
timerprogress notification-progress-active notification-progress-inactive
updatesready software-updates-updates software-updates-release software-updates-additional software-updates-inactive
connected network-wireless-connected network-wireless-connected-symbolic
limitedwireless network-wireless-off network-wireless-disconnected network-wireless-offline-symbolic network-wireless-disabled-symbolic
mobileoffline network-mobile-off network-cellular-offline-symbolic
info violet-info
elisa violet-elisa
screen violet-screen
keycharge input-keyboard-battery-symbolic
keyboard keyboard-layout input-keyboard-symbolic
game input-gaming-battery
virtual phone phone-symbolic
desktop computer-laptop computer-symbolic
gsconnect kdeconnect kdeconnect-tray
kmail mail-unread-new
disk disk-quota disk-quota-low
warning disk-quota-high
error disk-quota-critical
bluetooth bluetooth-symbolic
refreshpower system-reboot-symbolic
suspend system-suspend-symbolic system-suspend-hibernate-symbolic
""")
services("""
btsend bluetooth-sendto org.kde.bluedevilsendfile
updatesready org.kde.discover.notifier snap-store_show-updates
""")
table("""
debianbox debian-logo distributor-logo-debian application-x-deb application-vnd.debian.binary-package
winepatch application-x-msi application-x-ms-patch
regkeys application-x-wine-extension-reg
monitorcast rygel network-transmit multimedia-player-apple-ipod-touch
displaylink preferences-desktop-remote-desktop krdc computer-laptop-remote
remoteconsole utilities-terminal-remote ktelnetservice5
shellprefs preferences-terminal
telepresence camera-web camera-web-symbolic camera-webcam camera-on-symbolic
certificate application-x-x509-ca-cert application-pkix-cert application-x-pem-file text-x-ssl-certificate
keyprompt dialog-password-symbolic
secureauth dialog-password security-high preferences-security
browserbridge plasma-browser-integration
location mark-location-symbolic mark-location find-location
mapper map-globe applications-geography maps
maproute map-route
mapsearch map-search
mapaccess map-access
appaddons preferences-plugin plugin applications-extensions application-x-addon
livepatching livepatch
opticalread media-optical drive-optical media-optical-cd application-x-cd-image
opticalwrite media-optical-burn tools-media-optical-burn
xmlfilter text-x-xslt
servicestore snapd
storelink snap-handler
packageload package-install package-x-install
snapservice snapd-desktop-integration
gsoptions gsconnect-preferences
extensiontable input-method-table
portal xdg-desktop-portal-kde
linuxportal xdg-desktop-portal
handler application-x-executable application-x-executable-symbolic application-x-ms-dos-executable
mapguide help-manual
mediatype video-x-flv video-x-generic video-mp4 video-x-matroska video-webm video-x-msvideo
smartstatus preferences-smart-status
screenedge preferences-desktop-gestures-screenedges
touchscreen preferences-desktop-gestures-touch
calibration preferences-desktop-display-color
chip preferences-devices-cpu
wintasks kwin
patchbay network-card
fileshare preferences-system-network-sharing
usb drive-removable-media-usb-pendrive
themecase preferences-desktop-plasma-theme
giftype image-gif image-x-gif
compressed application-x-bzip application-x-bzip-compressed-tar application-x-xz application-x-xz-compressed-tar application-x-zstd-compressed-tar application-zstd
worldbrowser internet-web-browser web-browser konqueror
ethernet network-wired-connected
wifi20 network-wireless-connected-25
wifi60 network-wireless-connected-50
wifi80 network-wireless-connected-75
wifi100 network-wireless-signal-excellent network-wireless-signal-excellent-symbolic
wifi0 network-wireless-acquiring network-wireless-acquiring-symbolic
cell100 network-cellular-signal-excellent-symbolic
cell80 network-cellular-signal-good-symbolic
cell40 network-cellular-signal-ok-symbolic
cell20 network-cellular-signal-weak-symbolic
cell0 network-cellular-signal-none-symbolic
network network-wireless-symbolic
wallet wallet-open
virtual phone-symbolic
""")
services("""
winepatch wine-extension-msp
regkeys wine-extension-reg
monitorcast rygel
displaylink org.gnome.RemoteDesktop.Handover
remoteconsole ktelnetservice5 vsls-launcher
shellprefs org.gnome.Terminal.Preferences
certificate gcr-viewer wine-extension-crt
keyprompt gcr-prompter
secureauth org.kde.polkit-kde-authentication-agent-1 org.gnome.evolution-data-server.OAuth2-handler
browserbridge org.kde.plasma.browser_integration.host
location geoclue-demo-agent
mapper google-maps-geo-handler
maproute openstreetmap-geo-handler
mapsearch qwant-maps-geo-handler
mapaccess wheelmap-geo-handler
appaddons org.gnome.Shell.Extensions org.kde.knewstuff-dialog
livepatching software-properties-livepatch
opticalread gnome-disk-image-mounter
opticalwrite gnome-disk-image-writer
xmlfilter libreoffice-xsltfilter
servicestore io.snapcraft.SessionAgent
storelink snap-handle-link
packageload snap-store_packagekit-session-installer
snapservice snapd-desktop-integration_snapd-desktop-integration
gsoptions org.gnome.Shell.Extensions.GSConnect.Preferences
extensiontable ibus-setup-table
portal org.freedesktop.impl.portal.desktop.kde
linuxportal xdg-desktop-portal-gtk xdg-desktop-portal-gnome
handler nautilus-autorun-software
mapguide yelp
mediatype wine-extension-f4p wine-extension-f4v wine-extension-flv
""")
# Previously generated Violet names remain valid for favourites and pinned items.
for model in 'apps desktop elisa firmware font globe ime info keys monitor mpv printer screen settings software store terminal writer'.split():
    add(model,'violet-'+model)
table("""
desktop computer-laptop
refreshpower system-reboot system-restart
""")

# Additional Dolphin, message viewer and Plasma action names.
table("""
compass compass
mail-sent mail-sent
widget-alternatives widget-alternatives
trash delete
favorite emblem-favorite
kmail message-rfc822
""")
add('elementaryfiles','io.elementary.files Io.elementary.files')
add('violet-kde-preview','violet-kde-preview')
