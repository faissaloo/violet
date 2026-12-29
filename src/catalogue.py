"""Generate local, searchable design proofs. Exclude executable paths and command lines."""
from pack import build,master
from series import model_names
import common_apps
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
from collections import defaultdict
import json,html
plan=json.loads((build/'plan.json').read_text())
mapping=json.loads((build/'icons.json').read_text())
labels={r['model']:r['name'] for r in plan if r['status']=='menu'}
aliases=defaultdict(list)
for name,art in mapping.items():aliases[art].append(name)
keep=set(Path(__file__).with_name('approved.txt').read_text().split())
original=keep|set(Path(__file__).with_name('redesigned.txt').read_text().split())
families={'Standalone':['applications_art'],'Bundles':['portable_art'],'Classic':['classic_tools'],'Programs':['integration_art','compatibility'],'Panels':['program_art'],'Extras':['installed_art'],'Audio':['utility_art'],'Settings':['settings_art','workshop','services'],'Desktop':['desktop_art'],'Applets':['finishing'],'Utilities':['utilities'],'Signals':['signals']}
families={'Collection':['common_web','common_studio','common_social','common_tools','common_games'],**families}
labels.update(common_apps.labels)
groups=[(label,[k for module in modules for k in model_names(module)]) for label,modules in families.items()]
additional=[k for _,names in groups for k in names]
assert len(additional)==len(set(additional)) and set(additional).isdisjoint(original)
groups.extend([('Redesigned',sorted(original-keep)),('Added',sorted(set(aliases)-original-set(additional))),('Preserved',sorted(keep))])
assert sum(len(keys) for label,keys in groups)==len(aliases)
labels.update({r['model']:r['name'] for r in plan if r['model'] in model_names('integration_art')+model_names('program_art')+model_names('compatibility')})
labels.update(dict(slicebench='Ultimaker Cura',swfprojector='Ruffle',flashmovie='Flash Player',violetcontrols='Violet Settings',mobilelab='Android Emulator',blockengine='Technic Launcher',blockworld='Minecraft',walletswap='UnstoppableSwap',javaantenna='Java ME Manager',sdkbridge='Device Connection',javamessage='WMA Tool',ffmonitor='FFplay',inkslides='Inkview',counterdeck='MLT Melt',nanonotes='GNU nano',pagertext='Less',webterminal='w3m',terminalmixer='ALSA Mixer',sourceprobe='GDB',audioassist='Orca'))
from application_names import extra
for art in model_names('classic_tools'):
    labels[art]=next(key for key,value in extra.items() if value==art)
labels.update(dict(dosstation='DOSBox',siliconlens='Ghidra',privatesafe='Monero Wallet',
                   jvmpanel='JConsole',jvmdiagnostic='JHSDB',usbdebug='Android Debug Bridge',
                   cloudterminal='AWS CLI',tensorstack='Ollama',runningpatch='Canonical Livepatch',
                   browsertest='ChromeDriver',codefob='Firefox Authenticator',wineclock='Wine Clock',
                   directtest='DirectX Diagnostics',oleinspector='OLE Viewer',cabextract='Cabinet Extractor',
                   imageviewer='Wine Viewer',removerkit='Wine Uninstaller',webhost='HTML Application Host',
                   voicecheck='DirectPlay Voice',offlinepatch='Update Installer',markoval='Draw Ellipse',
                   picktool='Select',panwheel='Pan'))
labels.update(dict(telegramquiet='Telegram · Muted',telegramalert='Telegram · Unread',basicide='LibreOffice Basic',chartbench='LibreOffice Chart',sharedhost='Cloud accounts',proofdesk='Code review',modemstick='Mobile broadband'))
for art in model_names('installed_art'):
    if art.startswith('seeker'):
        phase,frame=art[6:].split('-')
        labels[art]=('VPN' if phase=='4' else 'Wi-Fi '+phase)+' · '+frame
labels.update({'audiopcb':'Sound card','dac':'USB audio interface','hifi':'Stereo speakers','headset':'Headphones','earbuds':'Earbuds','audiojack':'Audio jacks','broadcast':'Broadcast','enabled':'Default device','unlatched':'Unlock','flatline':'Waveform','volumeup':'Sound output','acplug':'Charging overlay','nocell':'Unavailable overlay'})

font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
page="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Violet · Installed artwork</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#fff;background:#202127;font:15px Hack,monospace}header{position:sticky;top:0;background:#42434c;padding:14px;display:flex;align-items:center;flex-wrap:wrap;gap:14px;box-shadow:inset 0 2px #898a96,0 2px #111}input,select{font:inherit;background:#1b1b21;color:white;border:2px inset #676873;padding:6px}main{margin:16px}section{display:grid;grid-template-columns:repeat(auto-fill,minmax(var(--cell,155px),1fr));gap:6px}a{display:flex;flex-direction:column;align-items:center;color:inherit;text-decoration:none;padding:9px;text-align:center;overflow-wrap:anywhere;min-width:0}a:hover,a:focus{background:#7532db}img{width:var(--icon,128px);max-width:100%;height:auto;margin-bottom:8px}h2{font-size:18px}a[hidden]{display:none}</style>
<header><strong>Violet</strong><input type=search placeholder="Find an icon" aria-label="Find an icon"><select aria-label="Icon size"><option>16</option><option>22</option><option>24</option><option>32</option><option>48</option><option>64</option><option>96</option><option selected>128</option><option>256</option><option>384</option></select><output></output></header><main>"""
for label,keys in groups:
    cols=8
    board=Image.new('RGB',(cols*207,86+((len(keys)+cols-1)//cols)*202),'#202127')
    draw=ImageDraw.Draw(board)
    draw.text((26,29),f'Violet    /    {label}    /    {len(keys)} designs',font=title,fill='#f3edff')
    page+=f'<div><h2>{label}</h2><section>'
    for i,art in enumerate(keys):
        name=labels.get(art,art.replace('-',' ').capitalize())
        x,y=103+i%cols*207,82+i//cols*202
        img=Image.open(master(art)).convert('RGBA').resize((155,155),Image.Resampling.LANCZOS)
        board.paste(img,(x-77,y),img)
        small=name
        if font.getlength(small)>195:
            while font.getlength(small+'…')>195:small=small[:-1]
            small+='…'
        draw.text((x,y+162),small,font=font,anchor='mt',fill='#fff')
        target=html.escape('masters/'+art+'.png',quote=True)
        titletext=html.escape(' '.join([art]+aliases[art]),quote=True)
        first=html.escape(aliases[art][0],quote=True)
        page+=f'<a href="{target}" title="{titletext}" data-name="{first}"><img alt="" src="share/icons/Violet/128x128/apps/{first}.png">{html.escape(name)}</a>'
    page+='</section></div>'
    board.save(build/(label.lower()+'.png'))
page+="""</main><script>
const q=document.querySelector('input'),size=document.querySelector('select'),all=[...document.querySelectorAll('a')];
function filter(){for(const a of all)a.hidden=!(a.textContent+' '+a.title).toLowerCase().includes(q.value.toLowerCase());document.querySelector('output').value=all.filter(a=>!a.hidden).length+' designs';for(const d of document.querySelectorAll('main div'))d.hidden=!d.querySelector('a:not([hidden])')}
size.onchange=()=>{let n=Number(size.value);document.body.style.setProperty('--icon',n+'px');document.body.style.setProperty('--cell',Math.max(127,n+25)+'px');for(const a of all)a.firstChild.src='share/icons/Violet/'+n+'x'+n+'/apps/'+encodeURIComponent(a.dataset.name)+'.png'};
q.oninput=filter;filter();</script>"""
(build/'catalogue.html').write_text(page)

# A compact proof of the names requested by pavucontrol and the Plasma panel.
selection=[
 ('multimedia-volume-control','System Sounds'),('audio-card','Audio stream'),
 ('audio-card-analog-usb','USB interface'),('audio-headphones','Headphones'),
 ('audio-speakers','Speakers'),('audio-input-microphone','Microphone'),
 ('preferences-desktop-display-nightcolor','Night Colour'),('preferences-security-firewall','Firewall'),
 ('network-wireless-80-locked','Secured Wi-Fi'),('battery-070-charging','Charging'),
 ('preferences-desktop-virtual','Desktops'),('preferences-desktop-color','Colours')]
board=Image.new('RGB',(1080,410),'#202127')
draw=ImageDraw.Draw(board)
for i,(query,label) in enumerate(selection):
    cx=90+180*(i%6)
    y=9+(i//6)*203
    image=Image.open(master(mapping[query])).convert('RGBA').resize((155,155),Image.Resampling.LANCZOS)
    board.paste(image,(cx-77,y),image)
    draw.text((cx,y+161),label,font=font,anchor='mt',fill='#fff')
board.save(build/'mixer-and-panel.png')

selection=[
    ('cura','Cura'),('ruffle','Ruffle'),('violet-settings','Violet Settings'),
    ('emulator','Android Emulator'),('tekkit','Technic Launcher'),('ffplay','FFplay'),
    ('local-wine-install','Wine Installer'),('local-wine-run','Wine Loader'),
    ('org.kde.kfontview','KFontView'),('org.kde.systemmonitor','System Activity'),
    ('libreoffice-chart','LibreOffice Chart'),('inkview','Inkview')]
board=Image.new('RGB',(1080,410),'#202127')
draw=ImageDraw.Draw(board)
for i,(query,label) in enumerate(selection):
    cx=90+180*(i%6)
    y=9+(i//6)*203
    image=Image.open(master(mapping[query])).convert('RGBA').resize((155,155),Image.Resampling.LANCZOS)
    board.paste(image,(cx-77,y),image)
    draw.text((cx,y+161),label,font=font,anchor='mt',fill='#fff')
board.save(build/'applications-extra.png')
