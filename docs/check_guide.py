"""Test the local guide without changing the desktop or using an existing profile."""
from pathlib import Path
import os, re, subprocess, tempfile

root = Path(__file__).resolve().parents[1]
page = (root / 'DESIGN.html').read_text()
for link in re.findall(r'(?:href|src)="([^"]+)"', page):
    if link.startswith('#'):
        assert f'id="{link[1:]}"' in page, link
    else:
        target = (root / link).resolve()
        assert target.is_relative_to(root) and target.is_file(), link

test = """
<script>
window.addEventListener('load',()=>{
 const assert=(ok,message)=>{if (!ok){document.body.dataset.result=message;throw new Error(message)}};
 assert([...document.images].every(i=>i.naturalWidth),'image');
 assert(document.querySelectorAll('nav a').length===8,'navigation');
 assert(document.getElementById('3-choose-colours-by-role').nextElementSibling.nextElementSibling.querySelectorAll('code i').length===16,'swatches');
 assert(document.documentElement.scrollWidth<=innerWidth,'overflow');
 assert(apply.disabled && check.checked,'initial state');
 check.click(); assert(!apply.disabled,'pending');
 apply.click(); assert(apply.disabled && !check.checked && document.activeElement===check,'apply');
 restore.click(); assert(check.checked && !apply.disabled,'restore');
 document.body.dataset.result='passed';
});
</script>
"""
(root/'build').mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=root/'build') as tmp:
    probe = Path(tmp)/'test.html'
    probe.write_text(page.replace('<html lang="en-GB">','<html lang="en-GB"><base href="'+root.as_uri()+'/">').replace('</html>',test+'</html>'))
    for width in [1440,640]:
        args = [os.environ.get('CHROME','google-chrome'),'--headless','--disable-gpu',
                '--no-first-run','--disable-background-networking','--user-data-dir='+tmp+'/profile',
                '--window-size='+str(width)+',960','--dump-dom',probe.as_uri()]
        result = subprocess.run(args, text=True, capture_output=True,timeout=40)
        assert 'data-result="passed"' in result.stdout, re.findall(r'<body[^>]*>',result.stdout) or result.stderr[-300:]
        print(width,'passed')
