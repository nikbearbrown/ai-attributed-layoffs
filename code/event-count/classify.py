"""Classify matched events by SEC filer type: 10-K filers with a US business address
(closest stand-in for Compustat North America domestic coverage) vs others."""
import csv,json,collections,statistics,sys
E=list(csv.DictReader(open('out-events.csv')))
def info(c):
    d=json.load(open(f'dl/subs/{c}.json'))
    a=(d.get('addresses') or {}).get('business') or {}
    return d, a.get('stateOrCountry') or '', bool(a.get('isForeignLocation')), d['annual_forms']
US_STATES=set('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR'.split())
for r in E:
    d,st,foreign,forms=info(r['cik'])
    r['biz']=st; r['forms']='/'.join(forms); r['sic']=d.get('sic') or ''
    r['us10k']= ('10-K' in forms) and st in US_STATES
C=collections.Counter
def rep(lbl,rs): print(f'{lbl:<66} events {len(rs):>4}  firms {len({r["cik"] for r in rs}):>4}'); return rs
a=rep('Matched SEC filers, cuts dated 2023-01 to 2026-09',E)
b=rep('  10-K filer with US business address',[r for r in E if r['us10k']])
rep('  other (20-F/40-F or foreign address)',[r for r in E if not r['us10k']])
emp=rep('  US 10-K filer, employer itself named AI (explicit/mixed)',[r for r in b if r['Attribution'] in ('explicit','mixed')])
rep('  US 10-K filer, press-only link (blamed)',[r for r in b if r['Attribution']=='blamed'])
den=[r for r in b if r['What the employer said'] in ('Denied the AI link others made','Cited AI, but also said AI was not a reason')]
print('  of which denials or mixed denials:',len(den))
att=[r for r in b if r['What the employer said']=='Credited AI; reduced through attrition, not layoffs']
print('  attrition, not layoffs:',len(att))
sized=[r for r in emp if r['roles'] and int(r['roles'])>=100]
rep('  US 10-K, employer-named, stated roles >= 100',sized)
print()
print('By year (US 10-K):',sorted(C(r['Date'][:4] for r in b).items()))
print('By year (US 10-K, employer-named):',sorted(C(r['Date'][:4] for r in emp).items()))
print('By SIC 2-digit (US 10-K):',C(r['sic'][:2] for r in b).most_common(10))
print('Excluded matched filers:',sorted({(r['sec_name'],r['biz'],r['forms']) for r in E if not r['us10k']}))
sz=[int(r['roles']) for r in b if r['roles']]
print(f'Stated roles US 10-K: n={len(sz)} median={statistics.median(sz):.0f} p25={statistics.quantiles(sz,n=4)[0]:.0f} p75={statistics.quantiles(sz,n=4)[2]:.0f}')
print('Execution (US 10-K):',C(r['Execution'] for r in b))
print('Evidence tier (US 10-K):',C(r['Evidence tier'] for r in b))
print('Events per firm (US 10-K):',sorted(C(C(r['cik'] for r in b).values()).items()))
with open('out-events-classified.csv','w',newline='') as f:
    w=csv.DictWriter(f,list(E[0].keys()));w.writeheader();w.writerows(E)
