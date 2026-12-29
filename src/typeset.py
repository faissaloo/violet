"""Lay out the opening of Emily Brontë's public-domain Wuthering Heights as a print texture."""
from pathlib import Path
from subprocess import run
from xml.sax.saxutils import escape
lines=[
'1801.—I have just returned from a',
'visit to my landlord—the solitary',
'neighbour that I shall be troubled',
'with. This is certainly a beautiful',
'country! In all England, I do not',
'believe that I could have fixed on a',
'situation so completely removed from',
'the stir of society. A perfect misan-',
'thropist’s heaven: and Mr. Heathcliff',
'and I are such a suitable pair to',
'divide the desolation between us.',
'A capital fellow! He little imagined',
'how my heart warmed towards him',
'when I beheld his black eyes withdraw',
'so suspiciously under their brows, as',
'I rode up, and when his fingers',
'sheltered themselves, with a jealous',
'resolution, still further in his waistcoat,',
'as I announced my name.']
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1500" viewBox="0 0 1200 1500">
<rect width="1200" height="1500" fill="#fff4da"/>
<g fill="#33231f" font-family="DejaVu Serif" text-anchor="middle">
<text x="631" y="143" font-size="61" font-weight="bold">WUTHERING HEIGHTS</text>
<text x="627" y="211" font-size="32" letter-spacing="8">EMILY BRONTË</text>
<path d="M119 257H536 M664 257H1081" stroke="#7b4d35" stroke-width="3"/>
<path d="M542 257l37 -6 21 -10 21 10 37 6 -37 6 -21 10 -21 -10Z" fill="#87382a"/>
<text x="600" y="335" font-size="39" letter-spacing="6">CHAPTER I.</text>
<text x="600" y="1412" font-size="34">—  1  —</text></g>
<g fill="#281e20" font-family="DejaVu Serif" font-size="44">''']
# Use the native advances of the print face to justify the paragraphs.
import ctypes as ct
lib=ct.CDLL('libcairo.so.2')
ptr=ct.c_void_p
lib.cairo_image_surface_create.restype=ptr
lib.cairo_create.restype=ptr
cv=ptr(lib.cairo_create(ptr(lib.cairo_image_surface_create(0,1,1))))
lib.cairo_select_font_face(cv,b'DejaVu Serif',0,0)
def advance(word,size):
 lib.cairo_set_font_size(cv,ct.c_double(size))
 data=(ct.c_double*6)()
 lib.cairo_text_extents(cv,word.encode(),data)
 return data[4]
for j,line in enumerate(lines):
 y=414+j*50
 words=line.split()
 width=951 if j!=0 else 896
 x=1200-124-width
 size=44
 while sum(advance(w,size) for w in words)+10*(len(words)-1)>width:size-=1
 space=(width-sum(advance(w,size) for w in words))/(len(words)-1) if j!=len(lines)-1 else 14
 for word in words:
  svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{escape(word)}</text>')
  x+=advance(word,size)+space
svg.append('</g></svg>')
Path('preview/chapter.svg').write_text(''.join(svg))
run(['inkscape','preview/chapter.svg','-w','2048','-o','preview/chapter.png'],check=True)
