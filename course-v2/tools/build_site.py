"""Build and stage a self-contained static course. No private project docs included."""
import argparse, shutil, subprocess, sys
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--output',required=True);a.add_argument('--production',action='store_true');args=a.parse_args()
out=Path(args.output).resolve()
if out==ROOT or out in ROOT.parents: raise ValueError('Unsafe output path')
if out.exists() and any(out.iterdir()): raise ValueError('Output directory must be empty; choose a new directory')
for tool in ['validate_package.py','build_notes.py','build_quizzes.py','build_preview_data.py']:
 subprocess.run([sys.executable,str(ROOT/'tools'/tool)],check=True)
out.mkdir(parents=True,exist_ok=True)
html=(ROOT/'index.html').read_text(encoding='utf-8')
if args.production:
 html=html.replace('Release Candidate','Power BI Foundation').replace('Release candidate','Power BI Foundation').replace('Awaiting release approval','19.5 classroom hours')
(out/'index.html').write_text(html,encoding='utf-8')
for folder in ['css','js','generated']:
 shutil.copytree(ROOT/folder,out/folder)
class Assets(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);url=a.get('src') if tag=='script' else a.get('href') if tag=='link' and a.get('rel')=='stylesheet' else None
  if url and not (out/url).is_file(): raise FileNotFoundError(url)
Assets().feed(html)
assert not (out/'docs').exists() and not (out/'content').exists()
for p in out.rglob('*.js'):subprocess.run(['node','--check',str(p)],check=True)
print('PASS: runtime staged and checked:',out)
