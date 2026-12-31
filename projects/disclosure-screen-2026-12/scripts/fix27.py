import json,re,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
exec(open('fetch_screener.py').read().split('store=json.load')[0].split("STORE='screener_data.json'")[1])
store=json.load(open('screener_data.json')); U={u['slug']:u for u in json.load(open('universe_200.json'))}
bad=[k for k,v in store.items() if not v.get('data')]
names=json.load(open('notjudgeable.json'))
slug_by_name={u['name']:s for s,u in U.items()}
todo=[(n,slug_by_name.get(n)) for n in names if slug_by_name.get(n)][:int(sys.argv[1])]
def clean_name(n):
    n=re.split(r'\s[-–:|]\s|:|\(|\|',n)[0]; n=re.sub(r'\b(ltd|limited|the)\b\.?','',n,flags=re.I); return n.strip(' .,-')
for n,slug in todo:
    code=None
    try:
        js=json.loads(urllib.request.urlopen(urllib.request.Request('https://www.screener.in/api/company/search/?q='+urllib.parse.quote(clean_name(n)),headers=UA),timeout=15).read())
        if js:
            parts=[p for p in js[0]['url'].strip('/').split('/') if p and p!='company' and p!='consolidated' and p!='standalone']
            code=parts[0] if parts else None
    except Exception: pass
    if code:
        p,d=fetch(code)
        if isinstance(d,dict):
            store[slug]={'code':code,'url':p,'data':d,'err':None}
            print('OK',n[:34],code)
        else: print('FAIL',n[:34],code,d)
    else: print('NOCODE',n[:34])
    json.dump(store,open('screener_data.json','w'))
    time.sleep(5.0)
print('with data',sum(1 for v in store.values() if v.get('data')))
