import json,re,html,urllib.request,os,sys,time,random
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
STORE='screener_data.json'
def tables(h):
    out=[]
    for m in re.finditer(r'<table[^>]*>(.*?)</table>',h,re.S):
        rows=[]
        for r in re.finditer(r'<tr[^>]*>(.*?)</tr>',m.group(1),re.S):
            cells=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',c))).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r.group(1),re.S)]
            if cells: rows.append(cells)
        if rows: out.append(rows)
    return out
def find_row(tabs,label):
    for t in tabs:
        for row in t:
            if row and row[0].lower().startswith(label.lower()):
                return row
    return None
def find_table_with(tabs,label):
    for t in tabs:
        for row in t:
            if row and row[0].lower().startswith(label.lower()):
                return t
    return None
def parse(h):
    tabs=tables(h)
    d={}
    sh=find_table_with(tabs,'Promoters')
    if sh:
        hdr=sh[0]; d['sh_header']=hdr
        for lab in ['Promoters','Pledged percentage','FIIs','DIIs','Government']:
            r=find_row([sh],lab)
            if r: d['sh_'+lab]=r
    for lab in ['Debtor Days','Inventory Days','Days Payable','Cash Conversion Cycle','Working Capital Days','ROCE %','ROE %']:
        r=find_row(tabs,lab)
        if r: d['r_'+lab]=r
    for lab in ['Cash from Operating Activity','Cash from Investing Activity','Net Cash Flow']:
        r=find_row(tabs,lab)
        if r: d['cf_'+lab]=r
    for lab in ['Equity Capital','Equity Share Capital','Share Capital','Borrowings','Reserves','Total Assets','Sales','Net Profit','Expenses']:
        r=find_row(tabs,lab)
        if r: d['bs_'+lab]=r
    q=find_table_with(tabs,'Sales')
    if q:
        d['q_header']=q[0]
        for lab in ['Sales','Net Profit','EPS in Rs']:
            r=find_row([q],lab)
            if r: d['q_'+lab]=r
    # key ratios block
    for k in ['Market Cap','Current Price','Stock P/E','Book Value','Dividend Yield','ROCE','ROE','Face Value','High / Low']:
        m=re.search(r'<span class="name">\s*'+re.escape(k)+r'\s*</span>\s*<span class="nowrap value">(.*?)</span>',h,re.S)
        if m: d['k_'+k]=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',m.group(1)))).strip()
    return d
def fetch(code):
    for path in [f'https://www.screener.in/company/{code}/consolidated/', f'https://www.screener.in/company/{code}/']:
        try:
            h=urllib.request.urlopen(urllib.request.Request(path,headers=UA),timeout=20).read().decode('utf-8','ignore')
            if 'company-ratios' in h:
                return path,parse(h)
        except Exception as e:
            err=str(e)
            if '429' in err: return None,'429'
    return None,'404'
store=json.load(open(STORE)) if os.path.exists(STORE) else {}
U=json.load(open('universe_sym2.json'))
todo=[u for u in U if u['how']!='none' and u['slug'] not in store][:int(sys.argv[1])]
t0=time.time(); n429=0
for u in todo:
    code=(u.get('code') or (u.get('sym') or '').replace('.NS','').replace('.BO','')).strip()
    if not code: continue
    path,d=fetch(code)
    if d=='429':
        n429+=1; time.sleep(25)
        path,d=fetch(code)
    store[u['slug']]={'code':code,'url':path,'data':d if isinstance(d,dict) else None,'err':None if isinstance(d,dict) else d}
    json.dump(store,open(STORE,'w'))
    time.sleep(5.2)
print(f"fetched {len(todo)} in {time.time()-t0:.0f}s, 429s {n429}, store {len(store)}")
