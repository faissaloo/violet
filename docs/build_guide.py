"""Build the offline reading copy from DESIGN.md and the Violet theme."""
from pathlib import Path
import re
import markdown

root = Path(__file__).resolve().parents[1]
source = (root / 'DESIGN.md').read_text()
md = markdown.Markdown(extensions=['tables', 'toc'], extension_configs={'toc': {'toc_depth': '2-2'}})
body = md.convert(source)
body = re.sub(r'<code>(#[0-9a-f]{6})</code>',
              r'<code><i aria-hidden="true" style="background:\1"></i>\1</code>', body)
body = re.sub(r'<table>.*?</table>', lambda m: '<div class="table">'+m[0]+'</div>', body, flags=re.S)
body = body.replace('<h3 id="controls-and-keyboard-behaviour">', '''
<section class="sample" aria-label="Interactive button example">
<label><input type="checkbox" checked> Show file extensions</label>
<button type="button">Restore defaults</button>
<button type="button" disabled>Apply</button>
<output aria-live="polite">No pending changes</output>
</section>
<p class="note">Try Tab, Space and Apply. This example keeps its settings in this page only.</p>
<h3 id="controls-and-keyboard-behaviour">''')
assert 'class="sample"' in body
template = (root / 'docs/guide.html.in').read_text()
(root / 'DESIGN.html').write_text(template.replace('@@NAV@@',md.toc).replace('@@GUIDE@@',body))
