import re,os,json,html
REPO='/workspace/indian-share-market/projects/disclosure-screen-2026-12'
WORK='/workspace/work/screen'
F=json.load(open(WORK+'/frame.json'))
rows=sorted(F.values(),key=lambda x:-(x['master'] or 0))
E=html.escape
def biz(slug,fallback):
    p=os.path.join(REPO,'names',slug+'.md')
    if os.path.exists(p):
        t=open(p).read()
        m=re.search(r'## The business(?:, briefly)?\s*\n+(.+?)(\n\n|\n## )',t,re.S)
        if m: return ' '.join(m.group(1).split())
        m=re.search(r'## Recommendation\s*\n+\*\*(.+?)\*\*',t,re.S)
        if m: return ' '.join(m.group(1).split())[:240]
    return fallback
BIZFIX={'websol-energy-system-ltd':'Solar photovoltaic cells and modules: cell manufacturing capacity sold to module makers and EPC customers.',
'samhi-hotels':'Branded hotel ownership and management: a portfolio of mid-market and upscale hotels in India, operated under franchise brands.',
'3b-blackbio-dx':'Molecular diagnostics: PCR-based test kits under the TRUPCR brand, sold in India and exported.',
'great-eastern-shipping':'Shipping: crude and product tankers and dry bulk carriers, plus an offshore support vessel business.'}
BIZ={'azad-engineering':'Precision-engineered components for energy, aerospace and defence turbines: blades and critical rotating parts.',
'va-tech-wabag':'Water and waste-water engineering, procurement and construction, plus operation and maintenance, largely for municipal and industrial clients.',
'himadri-speciality-chemical':'Carbon black and speciality carbon materials, plus coal-tar derivatives, sold into tyres, batteries and industrial uses.',
'walchandnagar-industries':'Heavy engineering: sugar plant machinery, cement and mineral processing equipment, gears and defence hardware.',
'aarti-industries':'Benzene-based speciality chemicals: diethyl aniline, nitro-chloro benzenes and intermediates for pharma, agro and dyes.',
'acutaas-chemicals':'Pharmaceutical intermediates and speciality chemicals, formerly Ami Organics, including electrolyte additives for batteries.',
'genus-power':'Smart electricity meters and metering infrastructure, sold to state distribution companies.',
'jeena-sikho-lifecare':'Ayurvedic and wellness care: a network of hospitals and clinics, sold as packages rather than per visit.',
'privi-speciality-chemicals-ltd':'Aroma chemicals and speciality ingredients: terpene-based products for flavours, fragrances and pharmaceuticals.',
'hbl-engineering-booting':'Batteries and railway signalling: VRLA cells for telecom and UPS, plus train protection systems for Indian Railways.',
'manorama-industries-creating-wealth-from-waste':'Speciality fats and butters from shea and sal: fractionated ingredients sold to chocolate, confectionery and cosmetics makers.',
'shaily-engineering':'Precision injection-moulded plastics: pen components, auto-injectors and healthcare devices for global pharma clients.',
'td-power-systems':'Generators and turbines: AC generators up to 250 MW for thermal, hydro and gas plants, sold to global OEMs.',
'dhabriya-polywood':'PVC, WPC and uPVC profiles and finished interior products, sold through dealers.',
'arrow-greentech':'Patented products: water-soluble films and sachets for detergents and agrochemicals, plus anti-counterfeiting and security products.',
'aries-agro':'Speciality plant nutrients: chelated micronutrients, water-soluble fertilisers and soil conditioners, sold to farmers through dealers.',
'sanghvi-movers':'Crane rental: crawler, truck and pick-and-carry cranes rented to power, refinery, wind and infrastructure projects.',
'20-microns-micronized-to-nano':'Micronised minerals: calcium carbonate, kaolin, talc and similar, sold into paints, plastics, paper and pharma.',
'great-eastern-shipping':'Shipping: crude and product tankers and dry bulk carriers, plus an offshore support vessel business.',
'irm-energy':'City gas distribution: PNG to homes and industry, CNG to transport, in Gujarat, Punjab, Tamil Nadu and Uttar Pradesh.',
'valiant-organics':'Speciality chemicals: chloro-phenols, amines and derivatives, sold into agrochemicals, pharmaceuticals and dyes.',
'capacit-e-infraprojects':'Procurement and construction of buildings and civil infrastructure, largely government and institutional projects.',
'samhi-hotels':'Branded hotel ownership and management: a portfolio of mid-market and upscale hotels in India, operated under franchise brands.',
'3b-blackbio-dx':'Molecular diagnostics: PCR-based test kits under the TRUPCR brand, sold in India and exported.',
'websol-energy-system-ltd':'Solar photovoltaic cells and modules: cell manufacturing capacity sold to module makers and EPC customers.',
'bcl-industries':'Grain-based ethanol, rice-bran oil and solvent extraction, plus a real-estate arm: a policy business whose demand is set by the blending mandate.',
'waaree-energies':'Solar PV modules: cells, modules and, increasingly, integrated manufacturing.',
'waaree-renewable-technologies':'Solar EPC and O&M, part of the Waaree group: builds and maintains utility-scale solar plants.',
'transrail-lighting':'Power transmission and distribution EPC: towers, substations, and increasingly railway electrification and lighting.',
'ddev-plastiks-industries':'Polymer processing: compounds and masterbatches sold into packaging, automotive and wire applications.',
'bls-international':'Visa, passport and consular outsourcing for governments, plus citizen services and digital attestation.',
'mayur-uniquoters':'Synthetic leather and coated fabrics, largely for automotive seating, sold to Indian and export OEMs.'}
LINE={
'acutaas-chemicals':('High-return pharma intermediates at 80x: the framework pays for the reinvestment, not the multiple.','The 80x: if growth halves, the entry multiple halves and the case goes with it.'),
'waaree-renewable-technologies':('100 on quality and 100 on reinvestment, the only name that scores top on both.','The 83% ROCE sits on a thin capital base, and the debt that built it is Rs 1,493 Cr against Rs 1,098 Cr of reserves.'),
'va-tech-wabag':('A 3.2x order book, 46% incremental return on capital and almost no debt, at 27x.','Fixed-price water EPC: the book only pays if it converts at the booked margin.'),
'td-power-systems':('41% incremental return on capital, 53x, with an order book at 0.7x revenue.','Thin order cover for a 53x multiple; the cycle has to hold.'),
'transrail-lighting':('92 on quality, 100 on consistency, 2.0x order book, 12x.','EPC working capital, and it is already an own in the value sleeve: size it once.'),
'hbl-engineering-booting':('78% incremental return on capital at 34.7x, with capacity being added.','The capacity evidence is a plan, not a commissioned asset.'),
'bls-international':('88 on quality, 30% ROCE, 1.19x cash conversion.','Government-contract concentration; the Punjab termination is in the auditor note.'),
'waaree-energies':('98 on quality and a Rs 49,000 Cr order book at 14x.','Borrowings up ten-fold and a moat that is a government notification.'),
'ddev-plastiks-industries':('88 on quality, ROCE 31-45%, no pledge, no dilution, at 10x.','A first-pass dive, and cash conversion is 0.60x.'),
'3b-blackbio-dx':('81 on quality, 25.5% ROCE, no debt, at 18x.','Receivables at 129 days and inventory at 187.'),
'arrow-greentech':('80 on quality, 29.6% ROCE, no debt, at 14x.','Cash conversion 0.6x and a two-quarter step-change that may be a one-off.'),
'shaily-engineering':('94 on reinvestment and 77 on asymmetry.','93x, and the capacity it is paying for is not commissioned yet.'),
'websol-energy-system-ltd':('100 on reinvestment, 7.8x, net cash.','The solar cycle and a near-death history.'),
'aries-agro':('Debtor days from 118 to 46 and ROCE from 13% to 21%.','Earnings swing from a quarterly loss to Rs 25 Cr of profit on monsoon timing.'),
'mayur-uniquoters':('80 on quality, net cash, six quarters of growth.','Cash conversion 0.59x with inventory at 170 days.'),
'dhabriya-polywood':('87 on reinvestment, 25.5% ROCE.','Operating cash flow is 0.24x of profit.'),
'sanghvi-movers':('14.9x, 15-16% ROCE, fleet being paid for.','Geared up from Rs 183 Cr to Rs 805 Cr mid-cycle.'),
'genus-power':('100 on consistency and 100 on price on the growth case.','Cash conversion of minus Rs 814 Cr against Rs 528 Cr of profit: the framework flatters it, and this is why.'),
'20-microns-micronized-to-nano':('71 on quality, 8.6x, almost no debt.','Sales flat for two years.'),
'privi-speciality-chemicals-ltd':('93 on reinvestment: 7,200 MTPA commissioned at an 80% incremental return.','43x on an aroma cycle, and promoter holding down 9.3 points.'),
'himadri-speciality-chemical':('77 on reinvestment: 50,000 MTPA of carbon capacity installed.','33.3x, with consistency at zero: it has not cleared the 15% ROCE bar in the years measured.'),
'manorama-industries-creating-wealth-from-waste':('96 on reinvestment: capacity from 15,000 to 40,000 MTPA.','34 on quality: cash conversion of 39 against 212 of profit.'),
'great-eastern-shipping':('4.8x and a strong balance sheet.','25 on reinvestment and at a cycle high: nothing to compound.'),
'bcl-industries':('Cheap at 6.3x and 0.83x book, with 2.1x cash conversion.','45 on quality and zero on consistency: it has never cleared a 15% return on capital in the years measured.'),
'irm-energy':('0.84x book and sales up 29%.','ROCE at 8% while new areas mature.'),
'jeena-sikho-lifecare':('100 on quality and reinvestment.','The audit gate is open, which halves the score and the verdict.'),
'azad-engineering':('A Rs 6,080 Cr order book at 8.9x revenue.','22 on quality: inventory at 2,067 days and cash conversion of minus Rs 72 Cr.'),
'samhi-hotels':('6.6x on trailing profit.','26 on quality: the profit is flattered by a deferred-tax credit and net debt is near 3x EBITDA.'),
'valiant-organics':('12.2x and 1.0x book.','19 on reinvestment: capital employed has grown while EBIT has not.'),
'aarti-industries':('40% sales growth.','32 on quality and minus 3% incremental return on capital.'),
'capacit-e-infraprojects':('A 3.2x order book at 6.6x.','The audit gate is open; the verdict is pass until it closes.'),
'walchandnagar-industries':('A 2.1x order book.','23 on quality, no usable annual series, profit down 90%.'),
}
PX={x['slug']:x for x in json.load(open(WORK+'/multiwatch.json'))}
G=json.load(open(WORK+'/growth.json')); P=json.load(open(WORK+'/prices_final.json'))
def price(slug):
    p=(PX.get(slug) or {}).get('price') or (P.get(slug) or {}).get('price') or (G.get(slug) or {}).get('price')
    return f"Rs {p:,.2f}" if p else '-'
def clean(n):
    n=n.split('(')[0].split(':')[0].strip()
    for suf in (' Ltd',' Limited',' Industries',' Technologies'):
        if n.endswith(suf): n=n[:-len(suf)]
    return n.strip().rstrip('.')
def f1(x): return '-' if x is None else f'{x:.0f}'
def badge(call):
    cls={'own':'b','wait for a multiple':'w','pass':'x'}.get(call,'x')
    return '<span class="badge %s">%s</span>'%(cls,call.upper())
cards=[]
for i,v in enumerate(rows,1):
    s=v['slug']; why,risk=LINE.get(s,('',''))
    b=BIZFIX.get(s) or BIZ.get(s) or biz(s,v['name'])
    cells=[('MASTER',f1(v['master'])),('QUALITY',f1(v['quality'])),('REINVEST',f1(v['reinvest'])),
           ('PRICE',f1(v['price'])),('CONSIST',f1(v['consistency'])),('ASYMM',f1(v['asym'])),('GATE',f"{v['gate']:.2f}")]
    strip=''.join('<td><span class="k">%s</span><span class="v%s">%s</span></td>'%(k,' hl' if k=='MASTER' else '',val) for k,val in cells)
    cards.append('<div class="card"><div class="chead"><span class="num">%s</span><span class="nm">%s</span><span class="tk">%s</span>%s</div>'
      '<div class="biz">%s</div>'
      '<div class="pline">%s &nbsp;|&nbsp; P/E today %s &nbsp;|&nbsp; %s</div>'
      '<table class="nums"><tr>%s</tr></table>'
      '<div class="two"><div class="col"><div class="lbl">The line that decides it</div><div class="txt">%s</div></div>'
      '<div class="col"><div class="lbl">What breaks it</div><div class="txt">%s</div></div></div>'
      '<div class="src">Source: CONSOLIDATED_FRAMEWORK_2027-01-01.md (score and line), MULTIPLE_WATCHLIST (multiples), names/%s.md, FINAL_RANKED (disclosure flags)</div></div>'
      %(i,E(clean(v['name'])),E(v['ticker'] or '-'),badge(v['call']),E(b),E(price(s)),
        (f"{v['pe']:.1f}x" if v.get('pe') else '-'),E(v['size']),strip,E(why),E(risk),E(s)))
CSS="""
@page { size: A4; margin: 13mm 11mm; }
body { font-family:'DejaVu Sans',Arial,sans-serif; font-size:8.6pt; color:#1a1a1a; }
h1 { font-size:19pt; margin:0 0 2mm 0; letter-spacing:-0.3px; }
.sub { color:#555; font-size:9pt; margin-bottom:4mm; line-height:1.4; }
h2 { font-size:12pt; margin:0 0 3mm 0; padding-bottom:1.5mm; border-bottom:2px solid #111; }
table.fw { width:100%; border-collapse:collapse; margin-bottom:3mm; }
table.fw td, table.fw th { padding:1.6mm 1.5mm; border-bottom:1px solid #ddd; font-size:8.3pt; vertical-align:top; }
table.fw th { background:#111; color:#fff; text-align:left; font-size:8pt; }
.card { border:1px solid #ccc; border-left:4px solid #111; padding:3mm 3.5mm; margin-bottom:3.4mm; page-break-inside:avoid; }
.chead { font-size:10.6pt; font-weight:bold; margin-bottom:1.4mm; }
.num { display:inline-block; width:7mm; color:#888; }
.tk { font-family:'DejaVu Sans Mono',monospace; font-size:8.2pt; color:#444; font-weight:normal; margin-left:2mm; }
.badge { float:right; font-size:7.2pt; padding:0.9mm 2.2mm; color:#fff; letter-spacing:0.6px; }
.b { background:#0b6b3a; } .w { background:#8a6d00; } .x { background:#8a2b00; }
.biz { font-size:8.5pt; color:#222; margin-bottom:1.4mm; line-height:1.3; }
.pline { font-size:8.2pt; color:#333; margin-bottom:1.6mm; }
table.nums { width:100%; border-collapse:collapse; background:#f4f4f4; margin-bottom:2mm; }
table.nums td { padding:1.4mm 1.6mm; vertical-align:top; }
.k { display:block; font-size:6.4pt; color:#666; text-transform:uppercase; letter-spacing:0.3px; }
.v { display:block; font-size:9.6pt; }
.hl { font-weight:bold; font-size:11pt; }
.two { display:table; width:100%; }
.col { display:table-cell; width:50%; vertical-align:top; padding-right:3mm; }
.lbl { font-size:6.6pt; color:#666; text-transform:uppercase; letter-spacing:0.3px; margin-bottom:0.7mm; }
.txt { font-size:8.1pt; line-height:1.32; }
.src { font-size:6.6pt; color:#888; margin-top:1.6mm; border-top:1px dotted #ccc; padding-top:1.1mm; }
.pb { page-break-after:always; }
ul { margin:1mm 0 0 4mm; padding:0; } li { margin-bottom:1.6mm; font-size:8.6pt; line-height:1.38; }
"""
def chunk(a,b): return ''.join(cards[a:b])
fw_rows=''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>'%(a,b,c,d) for a,b,c,d in [
 ('Business quality','25','Akre leg 1, Terry Smith, Mukherjea','Return on capital today, how often it cleared 15% in five annual readings, cash conversion. Failed disclosure tests cut it 8% each'),
 ('Reinvestment machine','20','<b>Akre leg 3 - the gap the repo methodology named</b>','Incremental return on capital (change in EBIT over change in capital employed, three years) x share of profit deployed back'),
 ('Price against expectation','25','Lynch PEG, Terry Smith "don\'t overpay"','Distance from today\'s multiple to the entry multiple at which that name\'s three-year case clears 1.3x. Capped at 60 where only the growth case exists'),
 ('Consistency','15','Mukherjea - persistence, not a point-in-time read','Share of annual periods clearing both 10% sales growth and 15% return on capital'),
 ('Asymmetry','15','Pabrai - heads I win, tails I don\'t lose much','The loss case from that name\'s scenario work (60%) plus debt against equity (40%)'),
])
sumrows=''
for i,v in enumerate(rows,1):
    sumrows+='<tr><td>%s</td><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'%(
      i,E(clean(v['name'])[:32]),E(v['ticker'] or '-'),E(price(v['slug'])),
      (f"{v['pe']:.1f}x" if v.get('pe') else '-'),f1(v['master']),E(v['call']))
HTML=("<!doctype html><html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"
"<h1>One list: 32 names, one framework</h1>"
"<div class='sub'>Research as of 1 January 2027. Prices and multiples 1 January 2027. The framework is the repo's own - <i>projects/valuepickr-open-screen/scripts/MASTER_SCORE_METHODOLOGY.md</i>, built from a study of eleven investors with documented long-run returns - with its one named gap (Akre's reinvestment leg) filled from the growth work. Every figure traces to a document in <i>projects/disclosure-screen-2026-12/</i>.</div>"
"<h2>The framework</h2><table class='fw'><tr><th>Component</th><th>Weight</th><th>Whose mechanism</th><th>How it is measured here</th></tr>"+fw_rows+"</table>"
"<div style='font-size:8.3pt;line-height:1.4'><b>Integrity is a multiplier, not a component.</b> Pledge above 5% multiplies the total by 0.7, promoter selling of more than 2 points in four quarters by 0.9 (more than 5 points by 0.8), dilution above 20% by 0.9, and an open auditor question by 0.5. Inventory days, receivables and cash conversion are business problems, not integrity problems, and they hit the quality component instead of the gate.</div>"
"<div style='font-size:8.3pt;line-height:1.4;margin-top:2.5mm'><b>How it ranks a cheap compounder against an expensive grower.</b> Nothing in the arithmetic knows which kind of name it is looking at. The multiple enters once, as the distance to the entry level that name's own three-year case sets; the business enters as return on capital and the evidence the return can be repeated; and being wrong enters as the loss case. A 7x name with a 13% return on capital and no reinvestment scores badly on three components and does not reach the top; an 80x name with a 34% return, a full runway and a case that clears 1.3x at 139x does.</div>"
"<div style='font-size:8.3pt;line-height:1.4;margin-top:2.5mm'><b>The verdicts.</b> <b>Own</b> is 70 or more with the gate intact. <b>Wait for a multiple</b> is 55 to 70. <b>Pass</b> is below 55. Market capitalisation is reported separately and does not change a verdict: a name above Rs 10,000 Cr can be worth owning and still be unable to produce a tenfold, and each card says which it is.</div>"
"<div class='pb'></div><h2>The list: all 32 names, one scale</h2><table class='fw'><tr><th>#</th><th>Name</th><th>Ticker</th><th>Price</th><th>P/E</th><th>Score</th><th>Verdict</th></tr>"+sumrows+"</table>"
"<div class='pb'></div><h2>The eleven owns, in rank order</h2>"+chunk(0,4)
+"<div class='pb'></div>"+chunk(4,8)
+"<div class='pb'></div>"+chunk(8,11)
+"<div class='pb'></div><h2>The ten that wait for a multiple</h2>"+chunk(11,15)
+"<div class='pb'></div>"+chunk(15,19)
+"<div class='pb'></div>"+chunk(19,21)
+"<div class='pb'></div><h2>The eleven that pass</h2>"+chunk(21,25)
+"<div class='pb'></div>"+chunk(25,29)
+"<div class='pb'></div>"+chunk(29,32)
+"<div class='pb'></div><h2>The honest bottom</h2><ul>"
"<li><b>The top is dominated by one kind of business.</b> Eight of the eleven owns trade above 14x earnings, four above 25x, and the top two at 80x and 27x. This is a reinvestment list: it rewards businesses that can put profit back into the same high-return activity, and in this universe those businesses are expensive because the runway is visible to everyone.</li>"
"<li><b>A value investor would invert the top five</b> and start with BCL at 6.3x, IRM at 0.84x book and SAMHI at 6.6x. This framework says all three are cheap for a reason it can name: BCL has never cleared a 15% return on capital in the years measured, IRM earns 8% on capital while new areas mature, and SAMHI's profit is flattered by a deferred-tax credit.</li>"
"<li><b>Four names it flatters.</b> Genus Power, ranked 17th, scores 71 on reinvestment because capital has been deployed, while its cash conversion is minus Rs 814 Cr against Rs 528 Cr of profit - a working-capital hole, not a machine. Acutaas at 80x rests entirely on the growth anchor repeating. Va Tech and TD Power carry price scores that assume no multiple compression; if growth halves, both leave the top ten.</li>"
"<li><b>It cannot see management judgment</b> beyond pledge, selling, dilution and an open audit question. It cannot tell a contracted order book from a pipeline. It scores names one at a time, and five of the eleven owns sit in the energy-transition chain - Waaree Renewable, Waaree Energies, Transrail, HBL, plus Websol in the wait list - so one policy change hits four positions at once.</li>"
"<li><b>Three earlier answers change, and the document says so.</b> BCL Industries is not a buy on this framework (25th of 32). Va Tech Wabag is (3rd, where the value list called it a watch). SAMHI is 28th despite the highest weighted return in the value construction. Transrail appears once, not twice.</li>"
"<li><b>What this is not.</b> Not investment advice, and not a promise that eleven is the right number to own. It is one ordering of the thirty-two names this exercise produced, on a framework already in the repo, with nothing filled in to complete a cell.</li>"
"</ul></body></html>")
open('/workspace/work/screen/pdf/consolidated.html','w').write(HTML)
print('html',len(HTML),'cards',len(cards))
