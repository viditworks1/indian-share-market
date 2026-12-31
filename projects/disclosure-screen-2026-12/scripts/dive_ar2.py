import json,re,subprocess,sys,os,pymupdf
slug=sys.argv[1]; pdf=f'/tmp/{slug}.pdf'; png=f'/tmp/{slug}'
d=pymupdf.open(pdf); n=d.page_count
# find candidate pages by header text, then OCR only those
targets={}
for i in range(n):
    t=d[i].get_text()
    if re.search(r"INDEPENDENT AUDITOR.?S REPORT",t,re.I) and 'auditor' not in targets: targets['auditor']=i
    if re.search(r"Contingent Liabilit",t,re.I) and 'contingent' not in targets: targets['contingent']=i
    if re.search(r"Related Part",t,re.I) and 'rpt' not in targets: targets['rpt']=i
out={}
for k,i in targets.items():
    pix=d[i].get_pixmap(dpi=220); p=f'{png}_{k}.png'; pix.save(p)
    txt=subprocess.run(['tesseract',p,'-'],capture_output=True,text=True).stdout
    out[k]={'page':i+1,'text':txt}
    print(f"== {k} page {i+1} ==")
    print(txt[:900].replace('\n',' '))
    print()
json.dump(out,open(f'ar2_{slug}.json','w'),indent=1)
