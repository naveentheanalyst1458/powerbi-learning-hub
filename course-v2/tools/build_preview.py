"""Inline trusted local CSS and scripts into a self-contained preview."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text()
html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (ROOT/m[1]).read_text()+'</style>',html)
html=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+ (ROOT/m[1]).read_text().replace('</script','<\\/script')+'</script>',html)
out=ROOT.parent/'Power_BI_Release_Candidate.html'
out.write_text(html,encoding='utf-8');print(out)
