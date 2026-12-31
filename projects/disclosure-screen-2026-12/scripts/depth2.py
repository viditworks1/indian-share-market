import json,re,html,urllib.request,concurrent.futures as cf,os,sys,time
UA={'User-Agent':'Mozilla/5.0'}
REPO='/workspace/indian-share-market/projects/valuepickr-open-screen'
P='candidates.json'; D='depth_done.json'
S=json.load(open(REPO+'/state.json'))['stocks']
CONF={r['slug']:r for r in json.load(open(REPO+'/data/confluence100.json'))['rows_overall']}
if not os.path.exists(P):
    cand=[]
    for slug,v in S.items():
        tid=v.get('topic_id'); rc=v.get('reply_count') or 0; la=v.get('last_forum_activity') or ''
        if tid and rc>=20 and la>='2025-10-01':
            cand.append({'slug':slug,'name':v.get('name') or slug,'topic_id':tid,'repo_reply':rc,'repo_last':la,
                         'repo_conviction':v.get('conviction'),'repo_status':v.get('status'),'tier':v.get('market_cap_tier')})
    have={c['slug'] for c in cand}
    files={f[:-5]:os.path.getsize(REPO+'/data/'+f) for f in os.listdir(REPO+'/data') if f.endswith('.json')}
    for slug,r in CONF.items():
        if slug not in have and files.get(slug,0)>=12000:
            cand.append({'slug':slug,'name':r['name'],'topic_id':None,'repo_reply':0,'repo_last':'',
                         'repo_conviction':r.get('conviction_score'),'repo_status':'researched','tier':r.get('market_cap_tier'),'research_bytes':files.get(slug,0)})
    json.dump(cand,open(P,'w'),indent=1)
cand=json.load(open(P))
done=json.load(open(D)) if os.path.exists(D) else {}
PRIM=['concall','con call','transcript','annual report','investor presentation','capex','capacity','order book','orderbook','guidance','ebitda','segment','commissioning','q2 fy27','q1 fy27','utilisation','utilization','cash flow']
FLAG={'auditor':['auditor','qualified opinion','auditor resigned','resignation of auditor'],'rpt':['related party'],
      'contingent':['contingent liab'],'pledge':['pledge'],'sebi':['sebi','sfio','raid'],
      'promoter_sell':['promoter sold','promoter selling','promoter stake sale','promoter reduced']}
def clean(t):
    t=re.sub(r'<[^>]+>',' ',t); return re.sub(r'\s+',' ',html.unescape(t)).strip()
def fetch(c):
    tid=c.get('topic_id')
    if not tid: return c['slug'],{'no_thread':True}
    try:
        js=json.loads(urllib.request.urlopen(urllib.request.Request(f'https://forum.valuepickr.com/t/{tid}/last.json',headers=UA),timeout=10).read())
    except Exception as e:
        return c['slug'],{'err':str(e)[:40]}
    posts=js.get('post_stream',{}).get('posts',[])
    txt=' '.join(clean(p.get('cooked','')) for p in posts[-25:]).lower()
    return c['slug'],{'posts_count':js.get('posts_count'),'views':js.get('views'),'like_count':js.get('like_count'),
        'last_posted':(posts[-1]['created_at'][:10] if posts else None),'title':js.get('title'),
        'primary_hits':sorted({k for k in PRIM if k in txt}),
        'flag_hits':{k:[w for w in ws if w in txt] for k,ws in FLAG.items()}}
todo=[c for c in cand if c['slug'] not in done][:int(sys.argv[1]) if len(sys.argv)>1 else 80]
t0=time.time()
with cf.ThreadPoolExecutor(max_workers=6) as ex:
    for slug,res in ex.map(fetch,todo):
        res['flag_hits']={k:v for k,v in res.get('flag_hits',{}).items() if v}
        done[slug]=res
json.dump(done,open(D,'w'),indent=1)
print(f"done {len(done)}/{len(cand)} in {time.time()-t0:.0f}s")
