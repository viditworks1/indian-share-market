import json,re,html,urllib.request,os,subprocess,sys,time
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
store=json.load(open('screener_data.json')); U={u['slug']:u for u in json.load(open('universe_200.json'))}
def get(u,t=30):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
def ar_links(code):
    h=get(f'https://www.screener.in/company/{code}/consolidated/').decode('utf-8','ignore')
    i=h.find('Annual reports')
    seg=h[i:i+20000] if i>0 else h
    # pair each "Annual Report YYYY" label with the next href after it
    pairs=[]
    for m in re.finditer(r'Annual Report\s*(\d{4})',seg):
        nxt=seg.find('href="',m.end())
        if nxt<0: continue
        end=seg.find('"',nxt+6)
        pairs.append((int(m.group(1)),seg[nxt+6:end]))
    pairs.sort(reverse=True)
    seen=[]; 
    for y,u in pairs:
        if u not in [x[1] for x in seen]: seen.append((y,u))
    return [u for y,u in seen[:3]], h
TERMS={'auditor':[r'qualified opinion',r'auditor.{0,40}resign',r'resignation of.{0,30}auditor',r'emphasis of matter',r'disclaimer of opinion'],
       'rpt':[r'related part'],'contingent':[r'contingent liabilit']}
slug=sys.argv[1]
u=U[slug]; code=(store.get(slug) or {}).get('code') or (u.get('ticker') or '').replace('.NS','').replace('.BO','')
links,h=ar_links(code)
print('links',links[:3])
out={'slug':slug,'name':u['name'],'code':code,'links':links,'findings':[]}
if links:
    pdf=f'/tmp/{slug}.pdf'
    try:
        open(pdf,'wb').write(get(links[0],60))
        txt=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
        open(f'/tmp/{slug}.txt','w').write(txt)
        pages=txt.split('\f')
        for k,ws in TERMS.items():
            for w in ws:
                for i,pg in enumerate(pages,1):
                    for m in re.finditer(w,pg,re.I):
                        s=max(0,m.start()-160); out['findings'].append({'test':k,'page':i,'context':re.sub(r'\s+',' ',pg[s:m.end()+220])})
                        break
    except Exception as e: out['err']=str(e)[:80]
json.dump(out,open(f'/workspace/work/screen/ar_{slug}.json','w'),indent=1)
print('findings',len(out['findings']),out.get('err',''))
for f in out['findings'][:4]: print(' ',f['test'],'p',f['page'],f['context'][:200])
