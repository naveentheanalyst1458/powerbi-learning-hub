from pathlib import Path
import json,csv,datetime,collections
r=Path(__file__).resolve().parents[1]
load=lambda name:json.loads((r/name).read_text(encoding='utf-8'))
read=lambda name:list(csv.DictReader((r/'datasets'/name).open(encoding='utf-8-sig')))
manifest=load('config/course-manifest.json'); assert len(manifest['lessons'])==13 and sum(x['minutes'] for x in manifest['lessons'])==1170
for d in manifest['lessons']:
    id=d['id']; assert (r/'content'/f'{id}.md').is_file() and sum(d['pacingMinutes'])==90
    q=load(f'quizzes/{id}.json'); assert q['passPercent']==80 and len(q['questions'])==5
    for x in q['questions']: assert 0<=x['correct']<len(x['options']) and len(set(x['options']))==len(x['options'])
    assert load(f'labs/{id}.json')['activities']
    for x in load(f'resources/{id}.json'): assert (r/x['localPath']).is_file()
raw=read('Supermarket_Sales_Raw.csv'); products={x['Product']:int(x['Standard_Unit_Cost']) for x in read('Supermarket_Products.csv')}; stores={x['Branch'] for x in read('Supermarket_Stores.csv')}; calendar=read('Supermarket_Date.csv')
assert len(raw)==13 and len(products)==3 and len(stores)==3
assert [x['Date'] for x in calendar]==[(datetime.date(2026,1,1)+datetime.timedelta(days=i)).isoformat() for i in range(365)]
seen=set(); rows=[]; exclusions=[]
for x in raw:
    key=tuple(x.values()); id=x['Sale_ID']
    if key in seen: exclusions.append(id); continue
    seen.add(key)
    if not x['Unit_Price']: exclusions.append(id); continue
    try: q=int(x['Quantity']); p=int(x['Unit_Price'])
    except ValueError: exclusions.append(id); continue
    branch=x['Branch'].strip(); branch='Bengaluru' if branch=='Bangalore' else branch
    product=x['Product'].title(); day='2026-11-03' if x['Sale_Date']=='03/11/2026' else x['Sale_Date']; cost=q*products[product]
    assert branch in stores and day in {x['Date'] for x in calendar}
    rows.append(dict(saleId=id,date=day,branch=branch,product=product,quantity=q,unitPrice=p,sales=q*p,cost=cost,grossProfit=q*p-cost))
assert len(rows)==10 and set(exclusions)=={'S005','S011','S012'} and len({x['saleId'] for x in rows})==10
assert rows==load('datasets/cleaned-sales.json')['records']
assert tuple(sum(x[k] for x in rows) for k in ['quantity','sales','cost','grossProfit'])==(72,23000,16100,6900)
for k,v,expected in [('branch','sales',{'Bengaluru':11000,'Mysuru':7000,'Hassan':5000}),('branch','quantity',{'Bengaluru':35,'Mysuru':22,'Hassan':15}),('product','sales',{'Rice':13000,'Milk':6000,'Fruits':4000}),('product','quantity',{'Rice':26,'Milk':30,'Fruits':16}),('date','sales',dict(zip([f'2026-11-0{i}' for i in range(1,6)],[8000,6000,3000,4000,2000])))]:
    actual=collections.defaultdict(int)
    for x in rows:actual[x[k]]+=x[v]
    assert dict(actual)==expected
assert [x['saleId'] for x in rows if x['quantity']>=10]==['S001','S002','S005']
assert sum(len(c['questions']) for c in load('docs/day-13-interview-bank.json'))==22
print('PASS: 13 lessons, 1170 minutes, 65 quiz questions, 22 final interview questions, all local dataset paths, calendar keys and sample KPI reconciliation.')
