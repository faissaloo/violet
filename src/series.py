"""Sources for the Cycles, live-mesh and coverage passes."""
from pathlib import Path
import re

levels=range(0,101,10)
signals=range(0,101,20)
radios=['wifi','securewifi','limitedwifi','cell','securecell']
states={
 'progress':[f'seeker{phase}-{n}' for phase in range(1,5) for n in range(1,15 if phase==4 else 12)],
 'cells':[f'{kind}{i}' for kind in ['cellpack','charging'] for i in levels],
 'signal':[f'{kind}{i}' for kind in radios for i in signals],
}
modules=['instruments','hardware2','navigation','signature','actions','signals','settings_art','workshop','services','desktop_art','utility_art','finishing','utilities','applications_art','classic_tools','integration_art','program_art','compatibility','installed_art','portable_art','common_web','common_studio','common_social','common_tools','common_games']
def model_names(module):
    path=Path(__file__).with_name(module+'.py')
    if not path.exists():return []
    names=[]
    for items in re.findall(r"@register\('([^']+)'",path.read_text()):names.extend(items.split())
    for key in re.findall(r"@register\(state_ids\('([^']+)'\)",path.read_text()):names.extend(states[key])
    return names

def state_ids(key):return ' '.join(states[key])
if __name__=='__main__':
    import sys
    print(*[key for module in sys.argv[1:] or modules for key in model_names(module)])
