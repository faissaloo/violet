from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import check_output
import os
chrome=os.getenv('CHROME','google-chrome')
with TemporaryDirectory() as d:
 p=Path(d)/'check.html'
 p.write_text('<!doctype html><base href="'+Path.cwd().as_uri()+'/">'+Path('index.html').read_text()+"""<script>
 window.onload=()=>{
 if(!document.getElementById('status').textContent.includes('10 applications'))throw Error('wrong initial count')
 const images=[...document.querySelectorAll('main img,#panel img')]
 if(getComputedStyle(document.querySelector('header')).backgroundColor!==getComputedStyle(document.querySelector('.bar')).backgroundColor)throw Error('material mismatch')
 for(const el of document.querySelectorAll('header,nav,footer,aside,.bar,#grid,body')){
  if(getComputedStyle(el).backgroundImage!=='none')throw Error('textured background')
 }
 const query=document.querySelector('.search input')
 query.value='calc'
 query.dispatchEvent(new Event('input'))
 if(grid.querySelectorAll('.app:not([hidden])').length!==1)throw Error('filter')
 query.value=''
 query.dispatchEvent(new Event('input'))
 modes[1].querySelector('img').click()
 if(!grid.classList.contains('list'))throw Error('list failed')
 modes[0].click()
 if(grid.classList.contains('list') || grid.querySelectorAll('.app:not([hidden])').length!==10)throw Error('grid failed')
 if(images.some(i=>!i.naturalWidth))throw Error('unloaded')
 for(const img of images){
 img.dispatchEvent(new MouseEvent(img.closest('.app')?'dblclick':'click',{bubbles:true,altKey:true}))
 if(!document.getElementById('compare').href.endsWith(img.src.split('/').slice(-2).join('/')))throw Error('comparison link')
 if(!detail.open || detail.querySelector('img').src!==img.src)throw Error('detail')
 detail.click()
 if(detail.open)throw Error('dismiss')
 }
 document.body.textContent='OK '+new Set(images.map(i=>i.src)).size
 }
 </script>""")
 out=check_output([str(chrome),'--headless','--disable-gpu','--user-data-dir='+d,'--dump-dom',p.as_uri()]).decode()
 assert '<body>OK 29' in out,out[-300:]
 print('29 distinct assets loaded and inspected')
 # Check all comparison paths as well as the two display modes.
 p.write_text('<base href="'+Path('preview').resolve().as_uri()+'/">'+Path('preview/lighting.html').read_text()+"""<script>
 window.onload=()=>{
 if(!newImage.naturalWidth||!previousRender.naturalWidth)throw Error('comparison load')
 if(models.options.length!==29)throw Error('comparison count')
 wipe.click()
 divider.value=23
 divider.dispatchEvent(new Event('input'))
 if(area.id!=='split'||slider.hidden||area.style.getPropertyValue('--pos')!=='23%')throw Error('split')
 pair.click()
 if(area.id||!slider.hidden)throw Error('side by side')
 models.value='controls/home.png'
 models.onchange()
 if(!previousRender.src.endsWith('/before/controls/home.png')||!newImage.src.endsWith('/controls/home.png'))throw Error('home')
 document.body.textContent='Comparison OK'
 }
 </script>""")
 out=check_output([str(chrome),'--headless','--disable-gpu','--user-data-dir='+d,'--dump-dom',p.as_uri()]).decode()
 assert '<body>Comparison OK' in out,out[-300:]
 for folder in ('icons','controls'):
  current={f.name for f in Path('preview',folder).glob('*.png')}
  old={f.name for f in Path('preview/before',folder).glob('*.png')}
  assert current==old and len(current)==(11 if folder=='icons' else 18)
 print('Comparison sources, selection, split and side-by-side modes verified')
