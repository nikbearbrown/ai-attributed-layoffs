"""Count AI-attributed layoff events usable for the paper's main test.
Inputs: AI Layoffs register CSV (argv[1]), SEC company_tickers_exchange.json (argv[2]).
Outputs: funnel printed; event list written to argv[3]."""
import csv, json, sys, re, collections, statistics
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')))
sec = json.load(open(sys.argv[2]))
sec_by_ticker = {}
for cik, name, tic, exch in sec['data']:
    sec_by_ticker.setdefault(tic.upper(), (cik, name, exch))
US_EXCH = {'NYSE', 'Nasdaq', 'NYSE American', 'NYSE Arca', 'Cboe', 'OTC'}

def num(s):
    m = re.search(r'\d[\d,]*', s or '')
    return int(m.group().replace(',', '')) if m else None

def size(r):
    return num(r['Roles counted']) or num(r['Roles reported (not counted)'])

ATTR_EMPLOYER = {'explicit', 'mixed'}   # the employer itself named AI
rows = []
for r in R:
    tic = (r['Ticker'] or '').strip().upper()
    exch = (r['Exchange'] or '').strip()
    hit = sec_by_ticker.get(tic) if (tic and exch in US_EXCH) else None
    rows.append(dict(r, cik=hit[0] if hit else '', sec_name=hit[1] if hit else '',
                     sec_filer=bool(hit), roles=size(r)))

def report(label, rs):
    firms = {r['cik'] or r['Company'] for r in rs}
    print(f'{label:<62} events {len(rs):>4}   firms {len(firms):>4}')
    return rs

print('== Funnel (live register) ==')
s = report('All rows', rows)
s = report('Kind = cut (drop workforce statements)', [r for r in s if r['Kind'] == 'cut'])
s = report('Not reversed', [r for r in s if r['Execution'] != 'reversed'])
s = report('Dated 2023-01-01 to 2026-09-30 (Compustat Q3 cutoff)', [r for r in s if '2023-01-01' <= r['Date'] <= '2026-09-30'])
s = report('Listed on a US exchange and in SEC ticker list', [r for r in s if r['sec_filer']])
core = s
us = report('  ... of which headquartered in the United States', [r for r in s if r['Country'] == 'United States'])
emp = report('  ... US HQ and the employer itself named AI (explicit/mixed)', [r for r in us if r['Attribution'] in ATTR_EMPLOYER])
press = report('  ... US HQ, press-only link (blamed)', [r for r in us if r['Attribution'] == 'blamed'])
print()
print('US-HQ SEC filers, by year:', sorted(collections.Counter(r['Date'][:4] for r in us).items()))
print('US-HQ SEC filers, by attribution:', collections.Counter(r['Attribution'] for r in us))
print('US-HQ SEC filers, by employer position:', collections.Counter(r['What the employer said'] for r in us).most_common())
print('US-HQ SEC filers, by sector:', collections.Counter(r['Sector'] for r in us).most_common(12))
print('US-HQ SEC filers, by job family (any):', collections.Counter(j.strip() for r in us for j in r['Job families'].split(';') if j.strip()).most_common(12))
sz = [r['roles'] for r in us if r['roles']]
print(f'Roles stated: {len(sz)} of {len(us)} events; median {statistics.median(sz):.0f}; '
      f'<100: {sum(x<100 for x in sz)}, 100-999: {sum(100<=x<1000 for x in sz)}, >=1000: {sum(x>=1000 for x in sz)}')
print('Events per firm (US-HQ):', collections.Counter(collections.Counter(r['cik'] for r in us).values()))
print('Same, employer-named only:', len(emp), 'events,', len({r['cik'] for r in emp}), 'firms; roles>=100:',
      sum(1 for r in emp if (r['roles'] or 0) >= 100))
print('After Sep 30 2026 (outside Compustat window, US-HQ SEC filers):',
      sum(1 for r in rows if r['Kind']=='cut' and r['Date']>'2026-09-30' and r['sec_filer'] and r['Country']=='United States'))
print('Foreign-HQ SEC filers in window:', sorted({r['sec_name'] for r in core if r['Country']!='United States'}))
with open(sys.argv[3], 'w', newline='') as f:
    cols = ['Event ID','Company','Date','Country','Sector','Attribution','What the employer said','Execution','Evidence tier','roles','Job families','Ticker','Exchange','cik','sec_name','Source URL']
    w = csv.DictWriter(f, cols, extrasaction='ignore'); w.writeheader(); w.writerows(sorted(core, key=lambda r: r['Date']))
