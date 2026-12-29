"""Application identities, including GUI programs installed without an XDG launcher."""
from collections import defaultdict
from pathlib import Path
import re,shlex

# Desktop integrations with distinct jobs, even if they ship the same Icon field.
specific={}
def identities(lines):
    for line in lines.strip().splitlines():
        model,*ids=line.split()
        for name in ids:specific[name]=model

identities("""
livesession vsls-launcher
winmanual wine-extension-chm
winlegacy wine-extension-hlp
fontbook wine-extension-compositefont
wintrust wine-extension-crt
vbscript wine-extension-vbs
presentationhost wine-extension-xaml wine-extension-xbap
crashreceipt apport-gtk
faultmeter org.kde.drkonqi
printerfirmware hplj1020
blueparcel bluetooth-sendto
breezetuner breezestyleconfig
keyviewer gkbd-keyboard-display
welcomepack gnome-initial-setup
translator gnome-language-selector
imeditor kcm_keyboard
apptecla org.gnome.Tecla
opensctoken org.opensc.notify
fontlens org.kde.kfontview
editrules org.kde.kwin_rules_dialog
xnest org.freedesktop.Xwayland
compositor kwincompositing
walletsentry org.kde.kwalletd5
typepicker org.freedesktop.IBus.Panel.Emojier
wayinput org.freedesktop.IBus.Panel.Wayland.Gtk3
typeinput org.freedesktop.IBus.Panel.Extension.Gtk3
stuffbox org.kde.knewstuff-dialog
gdialog org.gnome.Zenity
oauthkey org.gnome.evolution-data-server.OAuth2-handler
discoverping org.kde.discover.notifier
activitymeter org.kde.systemmonitor
lxdrivers software-properties-drivers-lxqt
lxpackages software-properties-lxqt
qtpackages software-properties-qt
otherportal xdg-desktop-portal-gtk
colorset org.kde.kcolorschemeeditor
networkindicator nm-applet
netattach org.kde.knetattach
""")
# Alternate names, WM_CLASS values, reverse-DNS IDs and directly launchable binaries.
extra={}
def names(lines):
    for line in lines.strip().splitlines():
        model,*keys=line.split()
        for key in keys:
            if key in extra and extra[key]!=model:raise ValueError(key)
            extra[key]=model
names("""
crashreceipt Apport-gtk
slicebench cura Cura CuraEngine Ultimaker-Cura Ultimaker_Cura com.ultimaker.cura com.ultimaker.Cura cura-icon
swfprojector ruffle Ruffle rs.ruffle.Ruffle rs.ruffle.ruffle
flashmovie flash flashplayer flashplayer13 flashplayer13.exe flashplayer.exe FlashPlayer projector application-x-shockwave-flash
violetcontrols violet-settings VioletSettings violet_settings
mobilelab emulator emulator64-x86 emulator64-arm qemu-system-x86_64 qemu-system-aarch64 AndroidEmulator android-emulator emulator-check
blockengine tekkit Tekkit TechnicLauncher TechnicLauncher.jar technic-launcher
blockworld minecraft Minecraft minecraft-launcher MinecraftLauncher net.minecraft.client.main.Main java-minecraft
walletswap unstoppableswap unstoppableswap-gui UnstoppableSwap
javaantenna device-manager
sdkbridge device-connection
javamessage wma-tool
ffmonitor ffplay ffplay.bin
inkslides inkview org.inkscape.Inkview
counterdeck melt melt-7
nanonotes nano GNU-nano pico rnano
pagertext less more most pager
webterminal w3m w3mman
terminalmixer alsamixer Alsamixer
sourceprobe gdb gdb-multiarch
audioassist orca orca-autostart speech-dispatcher speech-dispatcher-dummy sd_dummy
bmptools bitmap Bitmap
resourceprobe editres Editres
xresources appres viewres Viewres
mesalab vulkaninfo glxinfo es2_info xdriinfo xvinfo xdpyinfo rendercheck x11perf
gearsbench glxgears eglgears_x11 eglgears_wayland es2gears_x11 es2gears_wayland xeglgears vkgears
triangles egltri_x11 egltri_wayland es2tri_x11 es2tri_wayland glxdemo
meshcube vkcube vkcubepp vkcube-wayland
meshball ico Ico
cubeheads glxheads xeglthreads
keyplate tastenbrett Tastenbrett
oxygenlab oxygen-demo5 oxygen-settings5
graphdesk lefty dotty Lefty
metabook mf mflua mflua-nowin inimf mf-nowin
xmail xbiff XBiff
testcalc xcalc XCalc
xclipbox xclipboard xcutsel xclip XClipboard
xtime xclock XClock oclock OClock
xlogbook xconsole XConsole
xeditpad xedit Xedit XEdit
pointertrack xeyes XEyes xev xsetpointer
glyphs xfd Xfd pango-view
fontpick xfontsel XFontSel xlsfonts
displaycurve xgamma xcmsdb xstdcmap
testcard xvidtune xrandr xrefresh
keylights xkbvleds xkbwatch xkbevd xkbbell
xgraph xload XLoad
rotateblock xlogo XLogo
inspectpixel xmag Xmag xwd xwud
manualcards xman Xman
xprompt xmessage Xmessage
xsession xsm XSm smproxy
winsetup winecfg winecfg.exe control.exe wineboot wineboot.exe
wineshell wineconsole wineconsole.exe cmd.exe
wineprobe winedbg winedbg.exe
wineexplorer winefile winefile.exe explorer.exe progman.exe
minesgame winemine.exe winemine
wineword wordpad.exe write.exe wordpad
wineplayer wmplayer.exe wmplayer
winbrowser winebrowser winebrowser.exe iexplore.exe
wintask taskmgr.exe taskmgr
winmemo notepad.exe notepad
winmanual hh.exe
winlegacy winhlp32.exe
wintrust certmgr.exe
winepatch msiexec.exe
vbscript wscript.exe cscript.exe
wineruntime wine wine64 org.winehq.wine rundll32.exe winepath winepath.exe wineserver services.exe winemenubuilder.exe start.exe
regkeys regedit regedit.exe
faultmeter drkonqi-coredump-processor drkonqi-coredump-launcher
discoverping DiscoverNotifier update-notifier
networkindicator nm-tray
wayinput ibus-ui-gtk3
typeinput ibus-daemon ibus-setup-gtk
walletsentry kwallet-query pam_kwallet_init
breezetuner breeze-settings5
dock VioletDock violetdock
firefox Navigator firefox-bin Firefox MozillaFirefox org.mozilla.firefox MozillaFirefox-bin
chromium_chromium Chromium Chromium-browser org.chromium.Chromium
google-chrome Google-chrome Google-chrome-stable
telegram-desktop_telegram-desktop TelegramDesktop telegramdesktop Telegram TelegramWidgetHelper
thunderbird Thunderbird thunderbird-bin Mail
audacity org.audacityteam.Audacity
mpv io.mpv.mpv
vlc org.videolan.vlc VLC
steam com.valvesoftware.Steam Steam steamwebhelper
gimp org.gimp.GIMP Gimp Gimp-2.10 gimp-2.10
torbrowser org.torproject.torbrowser-launcher torbrowser-launcher TorBrowser
ghostty Ghostty ghostty-gtk
discord_discord com.discordapp.Discord
slack com.slack.Slack
kdenlive Kdenlive
settings org.kde.systemsettings systemsettings5 kcmshell5
startcenter libreoffice soffice soffice.bin libreoffice-startcenter
virtual uk.community.aa-phone.production thd-phone
help help khelpcenter
font gnome-thumbnail-font
pdf evince-thumbnailer
screen intel-virtual-output
eog eog-thumbnailer
typepicker ibus
desktop gnome-shell plasma_session gnome-session-binary
start-here startplasma-x11
monitor ksysguard
update plasma-discover-update ubuntu-report-on-upgrade ubuntu-advantage-notification
docs document-viewer
drivers jockey-gtk
notificationssetup indicator-messages
software apturl
printer system-config-printer-applet
keyboard kapplykeyboardtheme setxkbmap xkbcomp xmodmap xkbprint
mouse mousetweaks xinput xset
keyprompt ssh-askpass ksshaskpass gnome-keyring-ssh
usercards user-dirs-update-gtk xdg-user-dirs-gtk-update
sessionexit ksmserver ksmserver-logout-greeter
accessibility kaccess at-spi-dbus-bus xbrlapi
startup kstart kstart5 kdeinit5
audiojack pax11publish
flatline canberra-gtk-play
network netplan
serverrack kded5 org.kde.kded5 kde-frameworks kcminit kcminit_startup
gdialog zenity
lockscreen gnome-screensaver-dialog
gearbox xsettingsd dump_xsettings gtk-query-settings gtk4-query-settings unity-settings-daemon
info xprop xhost xinit wayland-info winver.exe msinfo32.exe
search kiconfinder5
wintasks kwin_x11 x-window-manager gmenudbusmenuproxy
xnest Xephyr Xwayland
filepreview xditview xdvi-xaw xdvi.bin xdvi xdvi-xdvi wmf2x
terminal gnome-terminal.real gnome-terminal-server xfce4-terminal desktop-term
textedit gted
konsole plasma-interactiveconsole
indexer baloo_file baloo_file_extractor tracker-miner-fs-3
warnupdate update-manager-core
shellprefs gnome-terminal-preferences
mapguide gnome-help
sourcefile wish wish8.6
fontcase kfontinst kanji-fontmap-creator
certificate gcr-viewer-gtk4
screensaver ksplashqml
error xkill kwin_killer_helper
cursor kapplymousetheme xcursorgen plasma-apply-cursortheme
hifi music-player
themecase lookandfeeltool plasma-apply-lookandfeel plasma-apply-desktoptheme
palettefan plasma-apply-colorscheme
appstyle gtk-builder-tool gtk4-builder-tool
appaddons kpackagelauncherqml krunner-plugininstaller servicemenuinstaller sddmthemeinstaller
hotkeys kglobalaccel5
folder kde-open kde-open5 kioclient kioclient5 xdg-open
copy kdecp kdecp5
cliplink kdemv kdemv5
kcalc org.gnome.Calculator
kmail org.kde.kmail2
backup kup-filedigger kup-purger
wintasks xembedsniproxy
profilelogin sddm-greeter unity-greeter
joystick gamemoderun gamemode-simulate-game
displaylink spice-vdagent vmwarectrl
hotkeys xdotool
devicehub xdg-user-dirs
fileassociation gtk-launch gtk4-launch
dialogbox debconf-kde-helper kdialog_progress_helper
screenedge kscreen-console kscreen-doctor
keyviewer kcm-touchpad-list-devices
secureauth xauth polkit-gnome-authentication-agent-1
sourceprobe kdebugdialog5
inkslides gtk-encode-symbolic-svg gtk4-encode-symbolic-svg gtk4-path-tool gtk4-rendernode-tool ksvgtopng ksvgtopng5
clipboard gimp-test-clipboard-2.0
power xsetmode
settingspaths xsetroot xrdb
switcher transset
tabletsettings xsetwacom
spectacle gdm-screenshot
counterdeck kdenlive_render
pdf pdfopen pdfclose
bookmarks kbookmarkmerger
""")

identities("""
insidecase gnome-about-panel
carousel gnome-applications-panel
radiolink gnome-bluetooth-panel
inkpots gnome-color-panel
datebook gnome-datetime-panel
mirrorpanel gnome-display-panel
keyset gnome-keyboard-panel
mousetrack gnome-mouse-panel
nettool gnome-network-panel
chime gnome-notifications-panel
identitybook gnome-online-accounts-panel
ecopower gnome-power-panel
paperfeed gnome-printers-panel
worldatlas gnome-region-panel
indexdrawer gnome-search-panel
taskswitch gnome-session-properties
bluetoothshare gnome-sharing-panel
mixingdesk gnome-sound-panel
hardwaretray gnome-system-panel
shellpanel gnome-ubuntu-panel
braillepad gnome-universal-access-panel
cardfile gnome-users-panel
drawingpad gnome-wacom-panel
wifiscanner gnome-wifi-panel
homeswitch gnome-screensaver
firstsession gnome-initial-setup-copy-worker
""")

names("""
wingfx xgc Xgc
drawtest es2tri
photoeye pamx
translator gnome-language-selector
planner org.gnome.Evolution-alarm-notify
imeditor preferences-desktop-keyboard
homeswitch gnome-screensaver
insidecase org.gnome.Settings-about-symbolic
networkindicator nm-applet
netattach knetattach
ime ibus-setup
bluetooth bluetooth-manager
xresources dump-resource
firefox firefox-esr-bin
cursor xcursor
waydroid Waydroid waydroid-ui
lagrange lagrange
torbrowser tor-browser
music music-library
desktop gnome-session
welcomepack gnome-initial-setup-wrapper
blueparcel bluetooth-send
slicebench cura-lulzbot
startcenter libreoffice7.6 libreoffice24.2 LibreOffice
writer swriter soffice-writer
calc scalc
base sbase
impress simpress
draw sdraw
math smath
fontlens KFontView kfontview
ffmonitor ffmpeg-play
flashmovie Adobe_Flash_Player
keyprompt gnome-keyring-secrets gnome-keyring-pkcs11 pkcs11-register
devicehub org.gnome.SettingsDaemon.UsbProtection
startup ubuntu-xorg ubuntu-wayland
keyboard org.gnome.SettingsDaemon.Keyboard org.gnome.SettingsDaemon.MediaKeys
lockscreen org.gnome.SettingsDaemon.ScreensaverProxy
fileshare org.gnome.SettingsDaemon.Sharing
simcard org.gnome.SettingsDaemon.Wwan
saver org.gnome.SettingsDaemon.Power
flightmode org.gnome.SettingsDaemon.Rfkill
palettefan org.gnome.SettingsDaemon.Color
tabletsettings org.gnome.SettingsDaemon.Wacom
datetime org.gnome.SettingsDaemon.Datetime
accessibility org.gnome.SettingsDaemon.A11ySettings
gearbox org.gnome.SettingsDaemon.XSettings org.gnome.SettingsDaemon.Housekeeping
disk org.gnome.SettingsDaemon.DiskUtilityNotify
opensctoken org.gnome.SettingsDaemon.Smartcard
sound org.gnome.SettingsDaemon.Sound
printer org.gnome.SettingsDaemon.PrintNotifications
snapservice snap-userd-autostart
ime im-launch
bell indicator-application
java javame
""")
# These are executable aliases, distinct from the short theme icon names.
for name in ['wine','wineboot','winecfg','wineconsole','winedbg','winefile','winepath','wineserver']:
    extra[name+'-stable']=extra[name]
for name in 'eglgears_wayland eglgears_x11 egltri_wayland egltri_x11 es2_info es2gears_wayland es2gears_x11 es2tri es2tri_wayland glxdemo glxgears glxheads glxinfo vkgears xeglgears xeglthreads'.split():
    extra[name+'.x86_64-linux-gnu']=extra[name]
extra['Tor Browser']='torbrowser'
extra['Adobe Flash Player 13']='flashmovie'
extra['Android Emulator']='mobilelab'
extra['Ultimaker Cura']='slicebench'
for name in 'emoji fileshare remoteconsole btsend hotkeys xbridge simcard appaddons planner quicksetup account displaylink'.split():
    extra['violet-'+name]=name

# A launcher can name a shell wrapper or a utility with an unrelated name.
# Only use unambiguous executable names for single-program binaries.
wrappers={'sh','bash','python','python3','node','false','env','gio','wine','java','xdg-open','lxqt-sudo','pkexec','sudo','flatpak','snap','nohup','systemctl','dbus-send','setsid','kstart5','xdg-terminal-exec'}
def launcher_names(rows):
    candidates=defaultdict(set)
    for row in rows:
        path=Path(row['path'])
        if not path.is_file():continue
        data=path.read_text(errors='replace').partition('[Desktop Action')[0]
        fields=dict(s.split('=',1) for s in data.splitlines() if '=' in s)
        window=fields.get('StartupWMClass','')
        if window:candidates[window].add(row['model'])
        command=shlex.split(fields.get('Exec',''))
        while command and (command[0] in ('env','/usr/bin/env') or re.fullmatch('[A-Za-z_][A-Za-z_0-9]*=.*',command[0])):command.pop(0)
        if command:
            binary=Path(command[0]).name
            if binary and binary not in wrappers and not binary.startswith(('-','%','.')):
                candidates[binary].add(row['model'])
    for name,choices in candidates.items():
        if len(choices)==1 and '/' not in name:
            yield name,next(iter(choices))
identities("""
wineinstall local-wine-install
winerun local-wine-run
spooler wine-extension-spl
""")
names("""
wineinstall wine-installer
winerun open-wine-file wine-program-loader
spooler spoolsv.exe
secureauth violet-secureauth
""")

# Package metadata, app pixmaps and tray names are separate from desktop IDs.
names("""
dosstation DOSBox dosbox dosbox-x dosbox.exe wine-dosbox com.dosbox.DOSBox
siliconlens ghidra ghidraRun Ghidra ghidra-Ghidra ghidra-GhidraRun ghidra-GhidraClassLoader
privatesafe monero-wallet-gui monero-wallet-gui.AppImage monero-gui Monero monero org.getmonero.Monero
jvmpanel jconsole sun-tools-jconsole-JConsole jdk-jconsole-sun-tools-jconsole-JConsole
jvmdiagnostic jhsdb sun-jvm-hotspot-HSDB
usbdebug adb fastboot
cloudterminal aws aws-cli.aws aws-cli session-manager-plugin
tensorstack ollama Ollama
runningpatch canonical-livepatch
browsertest chromium.chromedriver chromedriver startchromedriver.sh
codefob firefox-authenticator-wizard
wineclock clock.exe
directtest dxdiag.exe dxdiag ddhelp.exe
oleinspector oleview.exe oleview
cabextract extrac32.exe
imageviewer view.exe
removerkit uninstaller.exe wine-uninstaller.exe
webhost mshta.exe
voicecheck dpvsetup.exe
offlinepatch wusa.exe
wineruntime dllhost.exe svchost.exe winedevice.exe dosx.exe winevdm.exe dplaysvr.exe dpnsvr.exe
wineshell conhost.exe
regkeys regsvr32.exe
store packagekit-session-installer
updatesready show-updates
firmware firmware-updater-app
freecad_freecad freecad.cmd freecad.pip
vlc gtk2vlc.py
""")
extra['Monero GUI']='privatesafe'
extra['Monero Wallet']='privatesafe'
extra['DOSBox Emulator']='dosstation'
for tool in 'accept cancel cupsaccept cupsctl cupsdisable cupsenable cupsfilter cupsreject cupstestppd driverless gs ippeveprinter ippfind ipptool lp lpadmin lpc lpinfo lpoptions lpq lpr lprm lpstat reject'.split():
    extra['cups.'+tool]='spooler' if tool in ('cancel','lpq','lprm','lpstat') else 'printer'

names("""
gnome-settings gnome-control-center org.gnome.ControlCenter
disk gnome-disks gnome-disks-state-standby-symbolic
terminal gnome-terminal
mapper kde-geo-uri-handler
apps gapplication
backup kup-daemon
opticalread unity-fallback-mount-helper
saver powerdevil org_kde_powerdevil
printer print-applet
printerfirmware hplj1020_icon
welcomepack gnome-initial-setup-first-login
breezetuner breeze-settings
modemstick ModemManager nm-device-wwan nm-mb-roam nm-wwan-tower
disconnectusb disable-device
xterm filled-xterm xterm-color
keys gcr-gnupg gcr-key
secureauth gcr-key-pair
keyprompt gcr-password
opensctoken gcr-smart-card
account goa-account goa-account-exchange goa-account-fedora goa-account-google goa-account-ms365 goa-account-msn
sharedhost goa-account-owncloud kaccounts-nextcloud kaccounts-owncloud
bell hook-notifier indicator-applet
ime ibus-engine
keyboard ibus-keyboard
extensiontable ibus-table
wallet kwalletmanager2
basicide libreoffice-basic soffice-basic
chartbench libreoffice-chart soffice-chart
startcenter libreoffice-main
livepatching livepatch_on
warnupdate livepatch_warning software-update-urgent
networkindicator nm-adhoc
vpn nm-device-wired-secure nm-vpn-active-lock
lock nm-secure-lock nm-vpn-standalone-lock
warning nm-insecure-warn
disconnected nm-no-connection
firmware org.freedesktop.fwupd
appaddons org.gnome.Extensions
displaylink org.gnome.Settings-remote-desktop-symbolic
drivers other-driver
oxygenlab oxygen-settings
proofdesk phabricator-purpose reviewboard-purpose
praat praat-480
refreshpower reboot-notifier
check recommended-driver
monitorcast rygel-full
updatesready software-update-available updates-notifier
transmission-qt transmission-devel
power un-reboot
update updates-notifier-inactive
calibration usd-xrandr
vlc vlc-kb vlc-xmas
phoenix 9119_NewShortcut4_BD0A23BC876541A2A7942D4E9D8B1E80.0
flashmovie 3A0E_flash.0 9AC9_flashplayer13.0 9E26_flashplayer13.0 BC1A_flashplayer32.0 CE48_flash.0 E59A_flashplayer13.0
winerun application-x-ms-application application-x-msdownload
presentationhost application-x-ms-xbap application-xaml+xml
sourcefile application-x-wine-extension-ascx application-x-wine-extension-aspx text-x-component
fontbook application-x-wine-extension-compositefont
mediatype application-x-wine-extension-f4p
winmanual application-x-wine-extension-its
telegram-desktop_telegram-desktop snap.telegram-desktop. snap.telegram-desktop.-symbolic
telegramquiet org.telegram.desktop-mute-symbolic snap.telegram-desktop.-mute-symbolic
telegramalert org.telegram.desktop-attention-symbolic snap.telegram-desktop.-attention-symbolic
audacity audacity16 audacity32 gnome-mime-application-x-audacity-project
translator language-selector
python python3
start-here ubuntu-logo ubuntu-logo-text ubuntu-logo-text-dark
""")
for prefix in ('filled-xterm','mini.xterm','xterm-color','xterm'):
    for n in (16,32,48):extra[f'{prefix}_{n}x{n}']='xterm'
for n,level in [('00',0),('25',20),('50',60),('75',80),('100',100)]:
    extra['nm-signal-'+n]='wifi'+str(level)
    extra['nm-signal-'+n+'-secure']='securewifi'+str(level)
for tech in ['3g','cdma-1x','edge','evdo','gprs','hspa','lte','umts']:
    extra['nm-tech-'+tech]='radio'+tech.replace('-','')
for stage in range(1,5):
    for frame in range(1,15 if stage==4 else 12):
        prefix=f'nm-stage{stage:02}' if stage<4 else 'nm-vpn'
        extra[f'{prefix}-connecting{frame:02}']=f'seeker{stage}-{frame}'

def installed_icon_names():
    from inventory import roots
    for root in roots:
        for f in (root/'icons/hicolor').glob('*/apps/*'):
            if f.suffix.lower() in ('.png','.svg','.svgz','.xpm') and f.is_file():yield f.stem
    for f in Path('/usr/share/pixmaps').iterdir():
        if f.suffix.lower() in ('.png','.svg','.svgz','.xpm') and f.is_file():yield f.stem

def variants(mapping):
    # Keep the existing SDK desktop IDs as the primary PNGs for these tools.
    for name,model in [('device-editor','java-editor'),('device-editor-cli','java-editor'),
                       ('device-selector','java-select'),('update-center','java-update')]:
        if model in mapping:mapping.setdefault(name,model)
    for name in sorted(set(installed_icon_names())-mapping.keys()):
        for suffix in ('-symbolic','.Devel'):
            if name.endswith(suffix) and name[:-len(suffix)] in mapping:
                mapping[name]=mapping[name[:-len(suffix)]]
