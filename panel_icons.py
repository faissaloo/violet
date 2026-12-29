"""Plasma 5 looks in named SVG elements before falling through to the icon theme."""
import base64,io,re
from functools import lru_cache
from PIL import Image
from pathlib import Path
from catalog import aliases
from series import levels

def atlases():
    entries="""start-here start-here-kde
klipper
notification-active notification-empty notification-disabled notification-inactive notification-progress-active notification-progress-inactive
audio-volume-muted audio-volume-low audio-volume-medium audio-volume-high
applications-other
bookmarks
computer computer-laptop
configure
device-notifier
disk-quota disk-quota-low disk-quota-high disk-quota-critical
document-encrypt document-decrypt document-open-recent
drive
edit-delete
go-up go-next go-down go-previous go-home
input-keyboard input-mouse-battery input-keyboard-virtual-on input-keyboard-virtual-off input-caps-on input-keyboard-brightness input-keyboard-battery input-num-on
kdeconnect
keyboard-layout
list-remove list-add
mail-unread-new mail-unread
media-playback-playing media-playback-paused media-record media-eject media-skip-forward media-playback-stop media-seek-backward media-playback-stopped media-seek-forward media-playback-start media-skip-backward media-playback-pause
phone phone-battery
plasmavault
plasmavault_error
preferences-system-bluetooth-activated preferences-system-bluetooth-inactive preferences-desktop-notification preferences-system-bluetooth preferences-desktop-display-randr preferences-system-bluetooth-battery
printer
search
software-updates-inactive software-updates-security software-updates-release software-updates-additional software-updates-updates software-updates-important
system-switch-user system-reboot system-suspend system-user-prompt system-search system-suspend-hibernate system-shutdown system-save-session system-users system-lock-screen system-user-list system-log-out
video-display-brightness
view-refresh view-history
wallet-open wallet-closed
window-pin window-list window window-unpin
zoom-fit-width zoom-fit-height"""
    groups={line.split()[0].split('-')[0]:{key:aliases[key] for key in line.split()} for line in entries.splitlines()}
    groups['touchpad']={key:aliases[key] for key in ['touchpad_enabled','touchpad_disabled']}
    groups['battery']={'Battery':'cellpack0','AcAdapter':'acplug','Unavailable':'nocell',
        'profile-powersave':'saver','profile-performance':'performance','battery-ups':'performance',
        **{f'Fill{n}':f'cellpack{n}' for n in levels}}
    network={key:model for key,model in aliases.items() if key.startswith(('network-','flightmode-')) and not key.endswith('-symbolic')}
    network.update({'edit':'sketchpen','edit-hover':'sketchpen','showinfo':'info','showinfo-hover':'info'})
    groups['network']=network
    return groups

@lru_cache(None)
def layer(model,opacity,size):
    image=Image.open(Path('build/masters',model+'.png')).convert('RGBA')
    image.thumbnail((size,size),Image.Resampling.LANCZOS)
    if opacity!=1:image.putalpha(image.getchannel('A').point(lambda x:int(x*opacity)))
    encoded=io.BytesIO()
    image.save(encoded,format='PNG')
    return base64.b64encode(encoded.getvalue()).decode()

def panel_art(plasma,svg):
    for name,icons in atlases().items():
        body=''
        size=88 if name=='network' else 144
        columns=min(12,len(icons))
        for i,(key,model) in enumerate(icons.items()):
            alpha=.55 if key.endswith(('-inactive','-empty')) else 1
            x=i%columns*size
            y=i//columns*size
            def image(model,left,top,edge):
                return f'<image x="{left}" y="{top}" width="{edge}" height="{edge}" xlink:href="data:image/png;base64,{layer(model,alpha,size)}"/>'
            body+=f'<g id="{key}">'+image(model,x,y,size)
            if key.startswith('network-wireless-connected-'):
                body+=image('enabled',x+size*.56,y+size*.54,size*.45)
            # Preserve the technology label, as well as reception and SIM lock.
            tech=re.match('network-mobile-[0-9]+-([a-z0-9]+)',key)
            if tech and tech[1]!='locked':
                abbr={'hspa':'H','hsupa':'HU','hsdpa':'HD','edge':'E','gprs':'G','umts':'3G','lte':'4G','5g':'5G'}[tech[1]]
                body+=f'<text x="{x+1}" y="{y+31}" font-family="Hack" font-weight="bold" font-size="33" fill="#efffff">{abbr}</text>'
            body+='</g>'
        if name=='battery':
            # BatteryIcon.qml shows FillNN as a full cell and AcAdapter as a separate overlay.
            body+='<rect id="hint-dont-superimpose-fill" x="0" y="0" width="1" height="1" fill="none"/>'
        svg(plasma/'icons'/(name+'.svg'),body,columns*size,((len(icons)+columns-1)//columns)*size)
