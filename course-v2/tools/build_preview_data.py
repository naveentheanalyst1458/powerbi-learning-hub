from pathlib import Path
import json,base64
ROOT=Path(__file__).resolve().parents[1]
def load(p):return json.loads((ROOT/p).read_text())
def group(folder):return {p.stem:json.loads(p.read_text()) for p in sorted((ROOT/folder).glob('*.json'))}
items={'COURSE':load('config/course-manifest.json'),'LABS':group('labs'),'INTERVIEWS':group('interview'),'FINAL_BANK':load('docs/day-13-interview-bank.json'),'RESOURCES':group('resources'),'SALES':load('datasets/cleaned-sales.json')['records'],'CSV_FILES':{p.name:base64.b64encode(p.read_bytes()).decode() for p in sorted((ROOT/'datasets').glob('*.csv'))}}
(ROOT/'generated/preview-data.js').write_text(''.join('const '+k+' = '+json.dumps(v,ensure_ascii=False)+';\n' for k,v in items.items()))
