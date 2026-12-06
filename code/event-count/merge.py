"""Match Layoffs.fyi AI events to SEC filers by normalized name, then merge with the
AI Layoffs register (same firm within 45 days = same event)."""
import json,csv,re,collections,datetime as dt,os
sec=json.load(open('dl/sec_tickers.json'))['data']
SUF=r'\b(inc|incorporated|corp|corporation|co|company|holdings?|group|plc|ltd|limited|llc|the|class [a-z]|technologies|technology|platforms|/de|/md|/ny)\b'
def norm(s): s=s.lower().replace('&','and'); s=re.sub(r'[.,()\'’]','',s); s=re.sub(SUF,'',s); return re.sub(r'\s+',' ',s).strip()
by_name={}
for cik,name,tic,ex in sec:
    by_name.setdefault(norm(name),(cik,name,tic,ex))
ALIAS={'google':'alphabet','amazon':'amazon com','ibm':'international business machines','linkedin':'microsoft','king':'microsoft','kingcom':'microsoft','credit karma':'intuit','legalzoom':'legalzoomcom','indeed + glassdoor':None,'dutch':None}
L=json.load(open('dl/lfyi-stats.json'))['eventsByYear']
ev=[e for y in L.values() for e in y]
def lookup(c):
    n=norm(c); n=ALIAS.get(n,n) if n in ALIAS else n
    if n is None: return None
    if n in by_name: return by_name[n]
    for k,v in by_name.items():
        if k.startswith(n+' ') and len(n)>=5: return v
    return None
for e in ev: e['sec']=lookup(e['company'])
m=[e for e in ev if e['sec']]
print('Layoffs.fyi AI events',len(ev),'matched to an SEC ticker',len(m),'firms',len({e['sec'][0] for e in m}))
# keep only US 10-K filers with US address, using fetched submissions where available
os.makedirs('dl/subs',exist_ok=True)
import urllib.request,time
US=set('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR'.split())
def us10k(cik):
    p=f'dl/subs/{cik}.json'
    if not os.path.exists(p):
        req=urllib.request.Request(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json',headers={'User-Agent':'research-data-fetch/1.0'})
        d=json.load(urllib.request.urlopen(req,timeout=30)); time.sleep(0.15)
        keep={k:d.get(k) for k in ['cik','name','sic','sicDescription','stateOfIncorporation','addresses','category']}
        keep['annual_forms']=sorted({f for f in d['filings']['recent']['form'] if f in ('10-K','20-F','40-F')}); json.dump(keep,open(p,'w'))
    d=json.load(open(p)); a=(d.get('addresses') or {}).get('business') or {}
    return '10-K' in d['annual_forms'] and (a.get('stateOrCountry') in US)
L_us=[e for e in m if e['date']<='2026-09-30' and us10k(e['sec'][0])]
print('  ... US 10-K filers dated to 2026-09-30',len(L_us),'firms',len({e['sec'][0] for e in L_us}))
print('  unmatched names (sample):',sorted({e['company'] for e in ev if not e['sec']})[:60])
# merge
R=[r for r in csv.DictReader(open('out-events-classified.csv')) if r['us10k']=='True']
d=lambda s: dt.date.fromisoformat(s[:10])
U=[dict(cik=int(r['cik']),date=r['Date'],src={'register'},attr=r['Attribution'],roles=r['roles'],name=r['sec_name']) for r in R]
for e in L_us:
    hit=[u for u in U if u['cik']==int(e['sec'][0]) and abs((d(u['date'])-d(e['date'])).days)<=45]
    if hit: hit[0]['src'].add('layoffs.fyi')
    else: U.append(dict(cik=int(e['sec'][0]),date=e['date'],src={'layoffs.fyi'},attr='layoffs.fyi',roles=e.get('count'),name=e['sec'][1]))
C=collections.Counter(tuple(sorted(u['src'])) for u in U)
print('\nMerged US 10-K events 2023-01..2026-09:',len(U),'firms',len({u['cik'] for u in U}),dict(C))
emp=[u for u in U if u['attr'] in ('explicit','mixed')]
print('  register says the employer named AI:',len(emp),'| press-only:',sum(u['attr']=='blamed' for u in U),'| layoffs.fyi only (attribution uncoded):',sum(u['attr']=='layoffs.fyi' for u in U))
print('  by year:',sorted(collections.Counter(u['date'][:4] for u in U).items()))
json.dump([dict(u,src=sorted(u['src'])) for u in U],open('out-merged.json','w'),indent=0,default=str)
