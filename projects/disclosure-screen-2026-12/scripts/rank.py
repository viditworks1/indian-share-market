import json,urllib.request,urllib.parse,http.cookiejar,concurrent.futures as cf,math,csv
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)); op.addheaders=[('User-Agent',UA)]
def get(u): return op.open(u,timeout=20).read().decode('utf-8','ignore')
try: get('https://fc.yahoo.com')
except Exception: pass
crumb=get('https://query1.finance.yahoo.com/v1/test/getcrumb').strip()
rows=json.load(open('screen_rows.json'))
U={u['slug']:u for u in json.load(open('universe_200.json'))}
def g(d,*ks):
    for k in ks:
        if not isinstance(d,dict): return None
        d=d.get(k)
        if isinstance(d,dict): d=d.get('raw') if 'raw' in d else d
    return d if isinstance(d,(int,float)) else None
def q(r):
    sym=U[r['slug']].get('ticker')
    if not sym or not sym.endswith(('.NS','.BO')): return r
    try:
        js=json.loads(get(f"https://query1.finance.yahoo.com/v10/finance/quoteSummary/{sym}?modules=price,summaryDetail,defaultKeyStatistics,financialData&crumb={urllib.parse.quote(crumb)}"))
        x=js['quoteSummary']['result'][0]
        r['px']=g(x,'price','regularMarketPrice'); r['mcap']=g(x,'price','marketCap')
        r['pe']=g(x,'summaryDetail','trailingPE'); r['pb']=g(x,'defaultKeyStatistics','priceToBook')
        r['revg']=g(x,'financialData','revenueGrowth'); r['earg']=g(x,'financialData','earningsGrowth')
        r['roe']=g(x,'financialData','returnOnEquity'); r['de']=g(x,'financialData','debtToEquity')
    except Exception as e: r['qerr']=str(e)[:40]
    return r
cand=[r for r in rows if r['verdict'] in ('PASS','PASS WITH FLAGS')]
with cf.ThreadPoolExecutor(max_workers=4) as ex:
    cand=list(ex.map(q,cand))
out=[]
for r in cand:
    if not r.get('mcap') or not r.get('pe'): continue
    revg=(r.get('revg') or 0)*100; p4=r.get('pat_4q_change')
    gs=[x for x in [revg, p4] if x is not None]
    gg=max(6,min(35,(sum(gs)/len(gs)) if gs else 10))
    base=(1+gg/100)**3
    risk=0.0
    risk+=0.06*len([w for w in (r.get('watch') or '').split(',') if w])
    if (r.get('pe') or 0)>45: risk+=0.08
    if (r.get('pledge_pct') or 0)>0: risk+=0.05
    if (r.get('mcap') or 0)<2e9: risk+=0.08
    if r['verdict']=='PASS WITH FLAGS': risk+=0.05
    risk=min(0.40,risk)
    exp=base*(1-risk)
    out.append({**r,'g_est':round(gg,1),'base_3y':round(base,2),'risk_disc':round(risk,2),'exp_3y':round(exp,2)})
out.sort(key=lambda z:-z['exp_3y'])
json.dump(out,open('ranked.json','w'),indent=1)
print("ranked",len(out))
for i,z in enumerate(out[:20],1):
    print(f"{i:>2} {z['name'][:32]:32} {z['verdict'][:16]:16} exp {z['exp_3y']:.2f} base {z['base_3y']:.2f} g {z['g_est']:.0f}% PE {(z.get('pe') or 0):.0f} mc {(z.get('mcap') or 0)/1e7:.0f}")
