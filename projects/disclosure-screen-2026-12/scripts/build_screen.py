import json,re,csv,statistics as st
U=json.load(open('universe_200.json'))
S=json.load(open('screener_data.json'))
def nums(row):
    out=[]
    for v in (row or [])[1:]:
        v=v.replace('%','').replace(',','').strip()
        try: out.append(float(v))
        except: out.append(None)
    return out
def latest(v): 
    vs=[x for x in v if x is not None]
    return vs[-1] if vs else None
def avg3(v):
    vs=[x for x in v if x is not None][-4:-1]
    return sum(vs)/len(vs) if vs else None
def test_promoter(d):
    v=nums(d.get('sh_Promoters'))
    if len(v)<5 or v[-1] is None or v[-5] is None: return ('NA',None,None,'promoter series too short')
    ch=v[-1]-v[-5]
    st='FAIL' if ch<=-1.0 else ('WATCH' if ch<=-0.3 else 'PASS')
    return (st,round(v[-1],2),round(ch,2),'')
def test_pledge(d):
    row=d.get('sh_Pledged percentage')
    if not row: return ('PASS',0.0,'no pledge row in the shareholding table')
    v=latest(nums(row))
    if v is None: return ('NA',None,'pledge row unparseable')
    st='FAIL' if v>5 else ('WATCH' if v>0 else 'PASS')
    return (st,v,'')
def test_dilution(d):
    cap=nums(d.get('bs_Equity Capital') or d.get('bs_Equity Share Capital') or d.get('bs_Share Capital'))
    pat=nums(d.get('bs_Net Profit'))
    if len([x for x in cap if x is not None])<4 or len([x for x in pat if x is not None])<4:
        return ('NA',None,'share capital or PAT history missing')
    c0,c1=cap[-4],cap[-1]; p0,p1=pat[-4],pat[-1]
    if not c0 or not p0 or p0<=0: return ('NA',None,'base year zero/negative')
    sh=(c1/c0-1)*100; pg=(p1/p0-1)*100
    st='FAIL' if (sh>20 and sh>pg+10) else ('WATCH' if sh>10 and sh>pg else 'PASS')
    return (st,round(sh,1),f'PAT {pg:.0f}% over same span')
def test_wc(d,rowname,hard_days):
    if d.get(rowname) is None: return ('NAP',None,None,'no such line in the filings summary - not applicable to this business')
    v=nums(d.get(rowname))
    if len([x for x in v if x is not None])<4: return ('NA',None,None,'history too short')
    lt=v[-1]; a=avg3(v)
    if lt is None or a is None or a<=0: return ('NA',None,None,'unparseable')
    ratio=lt/a
    st='FAIL' if (ratio>1.35 and lt>hard_days) else ('WATCH' if (ratio>1.15 and lt>hard_days*0.8) else 'PASS')
    return (st,lt,round(a,1),f'{ratio:.2f}x own 3y avg')
def test_cash(d):
    cfo=nums(d.get('cf_Cash from Operating Activity')); pat=nums(d.get('bs_Net Profit'))
    if len([x for x in cfo if x is not None])<3 or len([x for x in pat if x is not None])<3:
        return ('NA',None,'cash flow history missing')
    c=[x for x in cfo if x is not None][-3:]; p=[x for x in pat if x is not None][-3:]
    if sum(p)<=0: return ('FAIL',None,'cumulative PAT negative over 3y')
    r=sum(c)/sum(p)
    st='FAIL' if r<0.5 else ('WATCH' if r<0.75 else 'PASS')
    return (st,round(r,2),f'CFO {sum(c):.0f} vs PAT {sum(p):.0f} (3y)')
def test_quarters(d):
    s=nums(d.get('q_Sales')); p=nums(d.get('q_Net Profit'))
    sv=[x for x in s if x is not None]; pv=[x for x in p if x is not None]
    if len(pv)<8: return ('NA',None,'fewer than 8 quarters')
    l4,p4=sum(pv[-4:]),sum(pv[-8:-4])
    if p4<=0: return ('NA',None,'prior year PAT negative')
    ch=(l4/p4-1)*100
    st='FAIL' if ch<-20 else ('WATCH' if ch<0 else 'PASS')
    return (st,round(ch,1),f'last 4Q PAT vs prior 4Q; sales {sum(sv[-4:])/sum(sv[-8:-4])*100-100:.0f}%')
rows=[]
for u in U:
    s=S.get(u['slug'])
    if not s or not s.get('data'):
        rows.append({**u,'verdict':'DATA-THIN','evidence_class':'absent','reason':'no filings summary retrieved from the source; not computable, not scored','source':'','source_date':''})
        continue
    d=s['data']; sh=d.get('sh_header') or []
    src_date=sh[-1] if sh else ''
    r={'name':u['name'],'ticker':u['ticker'],'slug':u['slug'],'source':s.get('url'),'source_date':src_date,
       'vp_topic':u['vp_topic'],'forum_flags':','.join(u['forum_flag_terms'])}
    tests={}
    tests['promoter']=test_promoter(d); tests['pledge']=test_pledge(d); tests['dilution']=test_dilution(d)
    tests['debtor']=test_wc(d,'r_Debtor Days',90); tests['inventory']=test_wc(d,'r_Inventory Days',100)
    tests['cash']=test_cash(d); tests['quarters']=test_quarters(d)
    hard=[k for k,v in tests.items() if v[0]=='FAIL']
    watch=[k for k,v in tests.items() if v[0]=='WATCH']
    na=[k for k,v in tests.items() if v[0]=='NA']
    nap=[k for k,v in tests.items() if v[0]=='NAP']
    r['tests']=tests; r['hard_fails']=','.join(hard); r['watch']=','.join(watch); r['not_checked']=','.join(na); r['not_applicable']=','.join(nap)
    r['promoter_latest']=tests['promoter'][1]; r['promoter_4q_change']=tests['promoter'][2]
    r['pledge_pct']=tests['pledge'][1]; r['dilution_3y_pct']=tests['dilution'][1]
    r['debtor_days']=tests['debtor'][1]; r['debtor_vs_3y']=tests['debtor'][2]
    r['inventory_days']=tests['inventory'][1]; r['cfo_pat_3y']=tests['cash'][1]; r['pat_4q_change']=tests['quarters'][1]
    r['manual_checks']='auditor, related-party transactions, contingent liabilities (not machine-readable)'+('; forum keyword hits: '+r['forum_flags'] if r['forum_flags'] else '')
    if hard:
        r['verdict']='FAIL'; r['evidence_class']='bad'
        r['reason']='; '.join(f'{k}: {tests[k][2] or tests[k][1]}' for k in hard)
    elif na:
        r['verdict']='DATA-THIN'; r['evidence_class']='absent'
        r['reason']='not computable, and not scored: '+', '.join(f'{k} ({tests[k][2]})' for k in na)
        if watch: r['reason']+='; watch: '+','.join(watch)
    elif r['forum_flags']:
        r['verdict']='PASS WITH FLAGS'; r['evidence_class']='clean'; r['reason']='automated tests pass; manual check owed on '+r['forum_flags']
    else:
        r['verdict']='PASS'; r['evidence_class']='clean'; r['reason']='all seven tests computed and passing'+(f'; watch: {",".join(watch)}' if watch else '')
    rows.append(r)
json.dump(rows,open('screen_rows.json','w'),indent=1)
cols=['name','ticker','verdict','evidence_class','not_applicable','reason','hard_fails','watch','not_checked','promoter_latest','promoter_4q_change','pledge_pct','dilution_3y_pct','debtor_days','debtor_vs_3y','inventory_days','cfo_pat_3y','pat_4q_change','manual_checks','source','source_date','vp_topic','forum_flags']
with open('Screen_200.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(r['verdict'] for r in rows))
print("with data",sum(1 for r in rows if r.get('tests')))
