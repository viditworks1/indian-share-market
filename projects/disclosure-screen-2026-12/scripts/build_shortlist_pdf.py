import re,os,json,html
REPO='/workspace/indian-share-market/projects/disclosure-screen-2026-12'
def rd(p): return open(os.path.join(REPO,p)).read()
inv=rd('INVEST_RANKING_2027-01-01.md'); mw=rd('MULTIPLE_WATCHLIST_2027-01-01.md')
def rows(block,start,end=None):
    i=block.find(start); j=block.find(end,i+1) if end else len(block)
    out=[]
    for l in block[i:j].split('\n'):
        if l.startswith('| ') and not l.startswith('|---') and not re.match(r'\| *#',l) and '| Name |' not in l:
            out.append(l)
    return out
def cells(l): return [c.strip() for c in l.strip().strip('|').split('|')]
buys=[cells(l) for l in rows(inv,'## The eight buys','## The tail')]
tail=[cells(l) for l in rows(inv,'## The tail','## Not a recommendation')]
watch=[cells(l) for l in rows(inv,'## Not a recommendation','## What would change this list')]
state={}
for l in rows(mw,'### The state every name is in',None):
    c=cells(l)
    if len(c)>=6 and c[1] in ('buy','tail','anticipation'): state[c[0]]=c
WVAL={}
for l in mw.split('\n'):
    if not l.startswith('| '): continue
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)>=2 and c[-1].startswith(('value, W','growth, W')):
        kind,w=c[-1].split(', W ')
        WVAL[c[0][:20]]=(kind,w)
def wval(name):
    n=name.lower()
    for k,v in WVAL.items():
        m=min(len(n),len(k),14)
        if n[:m]==k.lower()[:m]: return v
    return None
def find_state(name):
    n=name.lower().strip()
    for k,v in state.items():
        kk=k.lower().strip()
        m=min(len(n),len(kk),14)
        if n[:m]==kk[:m]: return v
    return None
BIZFIX={'websol-energy-system-ltd':'Solar photovoltaic cells and modules: cell manufacturing capacity sold to module makers and EPC customers.',
'samhi-hotels':'Branded hotel ownership and management: a portfolio of mid-market and upscale hotels in India, operated under franchise brands.',
'3b-blackbio-dx':'Molecular diagnostics: PCR-based test kits under the TRUPCR brand, sold in India and exported.',
'great-eastern-shipping':'Shipping: crude and product tankers and dry bulk carriers, plus an offshore support vessel business.'}
def biz(slug,fallback):
    if slug in BIZFIX: return BIZFIX[slug]
    p=os.path.join(REPO,'names',slug+'.md')
    if os.path.exists(p):
        t=open(p).read()
        m=re.search(r'## The business(?:, briefly)?\s*\n+(.+?)(\n\n|\n## )',t,re.S)
        if m: return ' '.join(m.group(1).split())
        m=re.search(r'## Recommendation\s*\n+\*\*(.+?)\*\*',t,re.S)
        if m: return ' '.join(m.group(1).split())[:260]
    return fallback
SLUG={'BCL Industries':'bcl-industries','Websol Energy System':'websol-energy-system-ltd','Transrail Lighting':'transrail-lighting','DDev Plastiks':'ddev-plastiks-industries','BLS International':'bls-international','IRM Energy':'irm-energy','Valiant Organics':'valiant-organics','Mayur Uniquoters':'mayur-uniquoters','SAMHI Hotels':'samhi-hotels','3B Blackbio DX':'3b-blackbio-dx','20 Microns':'20-microns-micronized-to-nano','Waaree Renewable':'waaree-renewable-technologies','Aries Agro':'aries-agro','Great Eastern Shipping':'great-eastern-shipping','Dhabriya Polywood':'dhabriya-polywood','Sanghvi Movers':'sanghvi-movers','Waaree Energies':'waaree-energies','Arrow Greentech':'arrow-greentech'}
BIZ={'Azad Engineering':'Precision-engineered components for energy, aerospace and defence turbines: blades and critical rotating parts.','Va Tech Wabag':'Water and waste-water engineering, procurement and construction, plus operation and maintenance, largely for municipal and industrial clients.','Himadri Speciality Chemical':'Carbon black and speciality carbon materials, plus coal-tar derivatives, sold into tyres, batteries and industrial uses.','Walchandnagar Industries':'Heavy engineering: sugar plant machinery, cement and mineral processing equipment, gears and defence hardware.','Aarti Industries':'Benzene-based speciality chemicals: diethyl aniline, nitro-chloro benzenes and intermediates for pharma, agro and dyes.','Acutaas Chemicals':'Pharmaceutical intermediates and speciality chemicals, formerly Ami Organics, including electrolyte additives for batteries.','Genus Power':'Smart electricity meters and metering infrastructure, sold to state distribution companies.'}
RISK={'Azad Engineering':'Inventory at 2,067 days, and cash conversion of minus Rs 72 Cr against Rs 103 Cr of profit over three years (FINAL_RANKED, Part 3). The order book is real; the cash is not yet.','Va Tech Wabag':'Water EPC is fixed-price: the 3.2x book only pays off if it converts at the booked margin. The inventory series is missing from the source, so working capital could not be checked (FINAL_RANKED, Part 4).','Himadri Speciality Chemical':'Size: at Rs 28,607 Cr a tenfold needs Rs 2.86 lakh crore (FINAL_RANKED, Part 2). At 33.5x the capacity is already in the price.','Walchandnagar Industries':'Equity issued faster than it was earned, with profit down 90% over the same span (FINAL_RANKED, Part 3). A turnaround, not a compounder, until the cash follows.','Aarti Industries':'Incremental return on capital of minus 3% over three years: capital employed grew while EBIT fell (GROWTH_SLEEVE). At 26.2x, 40% sales growth has not produced a return.','Acutaas Chemicals':'Size and price: Rs 34,836 Cr at 79.3x (FINAL_RANKED, Part 2). The capacity is real; the arithmetic of a tenfold is not.','Genus Power':'Cash conversion of minus Rs 814 Cr against Rs 528 Cr of profit over three years (FINAL_RANKED, Part 3). The meter order book is being funded on the balance sheet.'}
CAPB=('Procurement and construction of buildings and civil infrastructure, largely government and institutional projects.',
      'The auditor question is unresolved. At 6.6x with a 3.2x order book it would top the list but for the audit gate, and no multiple makes it a buy while that is open (MULTIPLE_WATCHLIST).')
E=html.escape
def badge(call):
    cls={'BUY':'b','WAIT':'w','WATCH':'x'}[call]
    return '<span class="badge %s">%s</span>'%(cls,call)
def block(n,name,ticker,price,pe,entry,exitm,er,erlabel,business,case,risk,src,call):
    return ('<div class="card"><div class="chead"><span class="num">%s</span><span class="nm">%s</span>'
            '<span class="tk">%s</span>%s</div><div class="biz">%s</div>'
            '<table class="nums"><tr>'
            '<td><span class="k">Price 1 Jan 2027</span><span class="v">%s</span></td>'
            '<td><span class="k">P/E today</span><span class="v">%s</span></td>'
            '<td><span class="k">Entry P/E (1.3x)</span><span class="v hl">%s</span></td>'
            '<td><span class="k">Exit P/E (1.0x)</span><span class="v">%s</span></td>'
            '<td><span class="k">%s</span><span class="v hl">%s</span></td></tr></table>'
            '<div class="two"><div class="col"><div class="lbl">What carries the case</div><div class="txt">%s</div></div>'
            '<div class="col"><div class="lbl">What breaks it</div><div class="txt">%s</div></div></div>'
            '<div class="src">Source: %s</div></div>')%(
            n,E(name),E(ticker),badge(call),E(business),E(price),E(pe),E(entry),E(exitm),E(erlabel),E(er),E(case),E(risk),E(src))
RISK_BUY={
'BCL Industries':'ROCE of 12.8% is the lowest of the eight, and a related-party contingent (Kushal Impex) grew four-fold in a year. Both are why the position is capped rather than core.',
'Websol Energy System':'The solar cycle, and a company that came close to failing before this cycle. The stop prices that risk rather than dismissing it.',
'Transrail Lighting':'EPC working capital, and a short listed history. The growth consumes cash even when the order book is full.',
'DDev Plastiks':'A first-pass dive, not a finished one: the open items are in names/ddev-plastiks-industries.md.',
'BLS International':'Government-contract concentration. The auditor\'s emphasis of matter records the Punjab Government terminating a master service agreement with two subsidiaries.',
'IRM Energy':'ROCE at 8% on a regulated-return business while new geographies mature, which is below the cost of capital until they do. No stop or exit multiple was ever computed for it.',
'Valiant Organics':'The whole case is ROCE returning from 5% toward 30%, and the auditor names contingent liabilities as a key audit matter. Nothing yet settles which way it goes.',
'Mayur Uniquoters':'Cash conversion of 0.59x with inventory at 170 days, and it is already 5% above its entry multiple.'}
cards=[]; n=0
for c in buys:
    n+=1; nm,tk,px,er=c[1],c[2],c[3],c[4]; why=c[-1]
    st=find_state(nm) or ['','','-','-','-','']
    slug=SLUG.get(nm,'')
    risk=RISK_BUY.get(nm,'See names/%s.md for the open items.'%slug)
    cards.append(block(n,nm,tk,px,st[2],st[3],st[4],er,'3-yr weighted return',biz(slug,nm),why,risk,'INVEST_RANKING (buy), MULTIPLE_WATCHLIST (multiples), names/%s.md'%slug,'BUY'))
for c in tail:
    n+=1; nm,tk,px,er=c[1],c[2],c[3],c[4]; why=c[-1]
    st=find_state(nm) or ['','','-','-','-','']
    slug=SLUG.get(nm,'')
    try:
        head=(float(st[3].rstrip('x'))/float(st[2].rstrip('x'))-1)*100
        case='Weighted three-year return of %s at today\'s price. Entry multiple %s against %s today: %s%.0f%% %s.'%(er,st[3],st[2],'+' if head>=0 else '',head,'of headroom' if head>=0 else 'to go')
    except Exception:
        case='Weighted three-year return of %s at today\'s price.'%er
    cards.append(block(n,nm,tk,px,st[2],st[3],st[4],er,'3-yr weighted return',biz(slug,nm),case,why,'INVEST_RANKING (tail: the exclusion reason), MULTIPLE_WATCHLIST (multiples), names/%s.md'%slug,'WAIT'))
for c in watch:
    n+=1; nm,tk,px,mult=c[1],c[2],c[3],c[4]; step=c[-1]
    st=find_state(nm) or ['','','-','-','-','']
    if nm.startswith('Capacit'):
        b,risk=CAPB; entry='none given'; exitm='none'
        wv=wval(nm)
        er='1.05x'; lbl='Value case 3-yr return'
        src='INVEST_RANKING (watch), MULTIPLE_WATCHLIST (no entry multiple), names/capacit-e-infraprojects.md'
    else:
        b=BIZ.get(nm,nm); risk=RISK.get(nm,'See the watch-list entry.'); entry=st[3]; exitm='none'
        wv=wval(nm)
        if wv: er=wv[1]+'x'; lbl=('Growth case 3-yr return' if wv[0]=='growth' else 'Value case 3-yr return')
        else: er='not computed'; lbl='3-yr return'
        src='INVEST_RANKING (watch), MULTIPLE_WATCHLIST (multiples and the case W), GROWTH_SLEEVE, FINAL_RANKED (flags)'
    cards.append(block(n,nm,tk,px,st[2],entry,exitm,er,lbl,b,step,risk,src,'WATCH'))
extra=''
summ=''
for c in buys:
    st=find_state(c[1]) or ['','','','-','-']
    summ+=("<tr><td class='c'>%s</td><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td class='hl'>%s</td><td>%s</td></tr>"
           %(E(c[0]),E(c[1]),E(c[2]),E(c[3]),E(c[4]),E(st[3]),E(st[4])))
for c in tail+watch:
    st=find_state(c[1]) or ['','','-','-','-','']
    why=c[-1]
    extra+=("<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td class='hl'>%s</td><td class='sm'>%s</td></tr>"
            %(E(c[1]),E(c[2]),E(c[3]),E(st[2]),E(st[3]),E(why[:190]+('...' if len(why)>190 else ''))))
CSS="""
@page { size: A4; margin: 13mm 11mm; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 8.6pt; color:#1a1a1a; }
h1 { font-size: 19pt; margin:0 0 2mm 0; letter-spacing:-0.3px; }
.sub { color:#555; font-size:9pt; margin-bottom:5mm; line-height:1.4; }
h2 { font-size: 12pt; margin:0 0 3mm 0; padding-bottom:1.5mm; border-bottom:2px solid #111; }
table.sum { width:100%; border-collapse:collapse; margin-bottom:4mm; }
table.sum td, table.sum th { padding:1.7mm 1.5mm; border-bottom:1px solid #ddd; font-size:8.8pt; }
table.sum th { background:#111; color:#fff; text-align:left; font-size:8pt; }
td.c { color:#777; }
td.sm { font-size:7.2pt; color:#333; line-height:1.25; }
table.sum td:nth-child(3), table.sum td:nth-child(4), table.sum td:nth-child(5) { white-space:nowrap; }
.hl { font-weight:bold; }
.card { border:1px solid #ccc; border-left:4px solid #111; padding:3mm 3.5mm; margin-bottom:3.6mm; page-break-inside:avoid; }
.chead { font-size:11pt; font-weight:bold; margin-bottom:1.5mm; }
.num { display:inline-block; width:7mm; color:#888; }
.nm { }
.tk { font-family:'DejaVu Sans Mono',monospace; font-size:8.4pt; color:#444; font-weight:normal; margin-left:2mm; }
.badge { float:right; font-size:7.2pt; padding:0.9mm 2.2mm; color:#fff; letter-spacing:0.6px; }
.b { background:#0b6b3a; } .w { background:#8a6d00; } .x { background:#8a2b00; }
.biz { font-size:8.6pt; color:#222; margin-bottom:2mm; line-height:1.32; }
table.nums { width:100%; border-collapse:collapse; background:#f4f4f4; margin-bottom:2mm; }
table.nums td { padding:1.6mm 2mm; width:20%; vertical-align:top; }
.k { display:block; font-size:6.6pt; color:#666; text-transform:uppercase; letter-spacing:0.3px; }
.v { display:block; font-size:10pt; }
.two { display:table; width:100%; }
.col { display:table-cell; width:50%; vertical-align:top; padding-right:3mm; }
.lbl { font-size:6.6pt; color:#666; text-transform:uppercase; letter-spacing:0.3px; margin-bottom:0.8mm; }
.txt { font-size:8.2pt; line-height:1.34; }
.src { font-size:6.7pt; color:#888; margin-top:1.8mm; border-top:1px dotted #ccc; padding-top:1.2mm; }
.pb { page-break-after:always; }
ul { margin:1mm 0 0 4mm; padding:0; } li { margin-bottom:1.8mm; font-size:8.8pt; line-height:1.4; }
"""
def chunk(lo,hi): return ''.join(cards[lo:hi])
HTML=("<!doctype html><html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"
"<h1>The shortlist: 26 companies</h1>"
"<div class='sub'>Research as of 1 January 2027. Prices and multiples 1 January 2027. Every figure traces to a document in <i>projects/disclosure-screen-2026-12/</i>; business descriptions are the company's line of business, not a figure from the accounts.</div>"
"<h2>The eight buys</h2><table class='sum'><tr><th>#</th><th>Name</th><th>Ticker</th><th>Price</th><th>3-yr weighted return</th><th>Entry P/E (1.3x)</th><th>Exit P/E (1.0x)</th></tr>"+summ+"</table>"
"<div style='font-size:8.5pt;line-height:1.4'>Equal weight, no single name above 15% of the equity allocation. Seven of the eight clear 1.3x at today's price; Mayur Uniquoters is 5% above its entry multiple and needs that much off. Three of them - IRM Energy, Valiant Organics and Mayur Uniquoters - have no exit multiple, because no stop was ever computed for them and none is invented here.</div>"
"<table style='width:100%;border-collapse:separate;border-spacing:3mm 0;margin-top:6mm'><tr>"
"<td style='width:33%;border:1px solid #ccc;border-top:4px solid #0b6b3a;padding:3mm;vertical-align:top'><div style='font-weight:bold;font-size:10pt'>8 buys</div><div style='font-size:8.3pt;line-height:1.35;margin-top:1mm'>Cleared every disclosure gate, priced so the three-year case clears 1.3x today. Equal weight, capped at 15% of the equity allocation each.</div></td>"
"<td style='width:33%;border:1px solid #ccc;border-top:4px solid #8a6d00;padding:3mm;vertical-align:top'><div style='font-weight:bold;font-size:10pt'>10 in the tail</div><div style='font-size:8.3pt;line-height:1.35;margin-top:1mm'>Ranked on the same arithmetic and not bought: either the price has not reached the entry multiple, or the business has a stated doubt.</div></td>"
"<td style='width:33%;border:1px solid #ccc;border-top:4px solid #8a2b00;padding:3mm;vertical-align:top'><div style='font-weight:bold;font-size:10pt'>8 on watch</div><div style='font-size:8.3pt;line-height:1.35;margin-top:1mm'>Fail on price today and carry a dated, contracted step-change. A watch list, not a recommendation, and not a promotion path into the buys.</div></td>"
"</tr></table>"
"<h2 style='margin-top:7mm'>What the twenty-six have in common, and where they differ</h2>"
"<ul style='font-size:8.5pt'>"
"<li><b>Seventeen of the twenty-six are already at or below their entry multiple.</b> The list is not mostly a hunt for new entries; it is a watch on the ones that fall back above entry and on the five approaching their exit.</li>"
"<li><b>Five carry an exit multiple</b> - BCL 9.1x, Websol 11.0x, Transrail 16.9x, DDev 14.2x, BLS 19.8x - because five had a stop computed and the exit multiple is that same arithmetic expressed as a multiple.</li>"
"<li><b>Three have no exit multiple</b> (IRM Energy, Valiant Organics, Mayur Uniquoters) and <b>two have no entry multiple</b> (Capacit'e, Walchandnagar). Each absence is stated on its own card rather than filled with a number.</li>"
"<li><b>The multiples are the fixed record.</b> They were derived once, on 1 January 2027, from the scenario arithmetic in the two construction documents, and they do not move when the price moves. Only the rupee equivalents and today's multiples are restated each run.</li>"
"</ul>"
"<div style='font-size:8.4pt;line-height:1.4;margin-top:3mm'><b>How to read a card.</b> The grey strip carries the four numbers that decide the name: the price and multiple today, the entry multiple at which the three-year case clears 1.3x, the exit multiple at which it stops clearing 1.0x, and the weighted three-year return. \"What carries the case\" is the evidence, with its annual-report page where one exists; \"what breaks it\" is the specific risk, not a generic one. Every card names the documents its figures come from.</div>"
"<div class='pb'></div><h2>The ten in the tail, and the eight on the watch list</h2><table class='sum'><tr><th>Name</th><th>Ticker</th><th>Price</th><th>P/E today</th><th>Entry P/E</th><th>Why it is not one of the eight</th></tr>"+extra+"</table>"
"<div class='pb'></div><h2>The eight buys, in rank order</h2>"+chunk(0,4)
+"<div class='pb'></div>"+chunk(4,8)
+"<div class='pb'></div><h2>The ten in the tail: wait for the level</h2>"+chunk(8,12)
+"<div class='pb'></div>"+chunk(12,16)
+"<div class='pb'></div>"+chunk(16,18)
+"<div class='pb'></div><h2>The eight on the watch list: not a recommendation</h2>"+chunk(18,22)
+"<div class='pb'></div>"+chunk(22,26)
+"<div class='pb'></div><h2>What is not known</h2><ul>"
"<li><b>56 of the 348 names have no annual report.</b> 26 are SME listings with no filings page behind the screener stub; 30 have a page that returns no annual-report link or a dead one. For those, a low score means no evidence recorded, not no step-change (TWO_LENSES, Revision 7).</li>"
"<li><b>Two names on this list have no entry multiple.</b> Capacit'e Infraprojects, because the auditor question is unresolved and no multiple makes it a buy while it is open; Walchandnagar Industries, because the source carries a price but no usable trailing earnings and capital series, so there is no denominator.</li>"
"<li><b>Three names have no exit multiple.</b> IRM Energy, Valiant Organics and Mayur Uniquoters: the exit multiple comes from the same loss-case arithmetic a stop would have come from, and that arithmetic was never run for those three.</li>"
"<li><b>International Gemmological Institute is unresolved on the exchange lookup</b> and is not on this list; it cannot be priced or ranked until that is settled.</li>"
"<li><b>Waaree Renewable's borrowings are unreconciled.</b> Borrowings rose from Rs 146 Cr to Rs 1,493 Cr in one year against reserves of Rs 1,098 Cr. The order-book extraction for the name was rejected as implausible (Rs 228.92 Cr at p5) and no order-book claim is made for it anywhere in this document.</li>"
"<li><b>Thirty names are unrated in the growth construction</b>, with no annual profit and capital series in the source. Unrated, not rejected.</li>"
"<li><b>What none of this is.</b> Not investment advice, and not a valuation of the businesses beyond the scenarios in the documents. The loss cases are real: 40-50% in the value construction, 55-80% in the growth construction.</li>"
"</ul></body></html>")
open('shortlist.html','w').write(HTML)
print('html bytes',len(HTML),'cards',len(cards),'state rows',len(state))
