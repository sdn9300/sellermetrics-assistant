#!/usr/bin/env python3
"""Conservative curation of the raw Adaption expansion for SellerMetrics.
Keyword rules are deliberately auditable; ambiguous rows stay out of curated data.
"""
import csv, re, collections, pathlib, shutil, json
base=pathlib.Path('workspace/goals/daily-data-hackathon-monitoring/files/adaption-submission')
raw_path=pathlib.Path('workspace/user/files/seed_dataset.csv.csv')
rows=list(csv.DictReader(raw_path.open(encoding='utf-8-sig',newline='')))
seed=list(csv.DictReader((base/'seed_dataset.csv').open(encoding='utf-8',newline='')))
seedkeys={re.sub(r'\W+',' ',r['instruction'].lower()).strip() for r in seed}
drift_phrases=["multi-sector","supermarket","creative industry","farm-to-market","global sales teams","sales and marketing silos","banking","vat","franchise","enterprise","sponsorship","payroll","export sme","rural land","recruitment","mlm","efd","fintech","cloud-derived","beauty service","nhil","quarterly earnings","asx","b2b","saas","pedagogical","microfinance","fmcg","boda boda","digital protocol","federal grant","hospitality","somali","poultry","aviation","wlan","tax compliance","safari","spaza","quota settings","industrial sectors","sdr handoff","life insurance","telecom","restaurant","agribusiness","b-bbee","marine enterprise","qsr","bafo","mdf governance","real estate","nft","mid-career reps","tourism","enterprise deal","coffee export","ramp time","farmer","industrial automation","foreign exchange","agricultural","billion-dollar","invoices","auction","trade show","qualified lead","food shop","oil and gas","healthcare","go-to-market","financial recruits","m-pesa","cooperative","challenger sale","biofuel","flagship stores","pharma","construction project","meddpicc","cross-border financial","peer-to-peer","widget","geep","affiliate equity","farmer cooperative","outreach timing","pricing psychology","personal assets","financial reporting","unit-based lending","cocoa","logistics mobile","mobile money","mobile wallet","mobile payment","mobile transaction","mobile orders","mobile return fees","mobile money fees"]
strong=["e-commerce","ecommerce","online store","storefront","seller","marketplace","d2c","rfm","cart","checkout","conversion","funnel","average order value","aov","repeat purchase","repeat customer","repeat buyers","customer lifetime","clv","ltv","churn","win-back","return rate","returns","refund","sku","inventory","stockout","stock-out","reorder","ga4","session","abandonment","discount","coupon","free shipping","shipping","courier","delivery","basket","bestseller","product listing","catalog","gross merchandise","net sales","gross sales","net revenue","customer segment","segmentation","new customer","returning customer","customer acquisition","cac","retention","loyalty","cohort","order cancellation","product reviews","page load","traffic","visitor","retargeting","email marketing","cross-sell","upsell","recommendation engine","flash sale","guest checkout","order value","basket size","contribution margin per order","product category","product return","purchase frequency","lifetime value","lifetime spend","dormant customers","lapsed buyers","seasonal shoppers","promo","promotional offer","price elasticity","discount depth","order density","last-mile delivery","attribution","customer journey","organic growth","organic repeat","sales forecasting","seasonality","inventory turnover","product bundling","bundling strategy"]
bench=re.compile(r'(\d+\s*[-–]\s*\d+\s*%|ideal target|healthy ratio|comprising\s+\d|twenty to forty percent|thirty to forty percent|sixty to seventy percent|exceed fifty percent|initial benchmark)',re.I)
manual_review={43,126,175,199,224,300}
manual_remove={68,88,130,133,162,222,249,274,277,279,282,284,290} # exact/near duplicates, keep first occurrence
# 162 is first NPS, so actually keep 162 and remove 274 only
manual_remove.discard(162)
seen=set(); log=[]; kept=[]
for i,r in enumerate(rows,1):
    p,c=r['prompt'].strip(),r['completion'].strip(); low=p.lower(); key=re.sub(r'\W+',' ',low).strip()
    if r['expand_row_source']=='original' or key in seedkeys:
        verdict,reason='seed','original seed row, retained once from seed file'
    elif i in manual_remove:
        verdict,reason='remove','duplicate or near-duplicate of an earlier kept prompt'
    elif key in seen:
        verdict,reason='remove','duplicate prompt'
    else:
        seen.add(key)
        dh=[d for d in drift_phrases if d in low]
        sh=[s for s in strong if s in low]
        if dh:
            verdict,reason='remove','domain drift: '+', '.join(dh[:3])
        elif i in manual_review or bench.search(c) or bench.search(p):
            verdict,reason='review','ambiguous relevance or possible unsupported benchmark/target; excluded pending manual review'
        elif sh:
            verdict,reason='keep','e-commerce/customer analytics signals: '+', '.join(sh[:4])
            kept.append({'instruction':p,'input':'','output':c})
        else:
            verdict,reason='review','no clear e-commerce signal in prompt; excluded pending manual review'
    style=[]
    if 'next check' not in c.lower(): style.append('no Next check')
    if 'caveat' not in c.lower(): style.append('no Caveat')
    log.append({'row':i,'source':r['expand_row_source'],'domain':r['domain'],'verdict':verdict,'reason':reason,'style_flags':'; '.join(style),'instruction':p})
out=base/'sellermetrics-assistant'
for d in ['data','evaluation','demo']:
    (out/d).mkdir(parents=True,exist_ok=True)
shutil.copyfile(base/'seed_dataset.csv',out/'data/original-seed.csv')
shutil.copyfile(raw_path,out/'data/raw-adaption-expansion.csv')
shutil.copyfile(base/'held_out_test_prompts.csv',out/'evaluation/held-out-prompts.csv')
if (base/'demo/01-adaption-job-failed.png').exists():
    shutil.copyfile(base/'demo/01-adaption-job-failed.png',out/'demo/01-adaption-job-failed.png')
curated=[{'instruction':r['instruction'],'input':r.get('input',''),'output':r['output']} for r in seed]+kept
with (out/'data/curated-dataset.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['instruction','input','output']);w.writeheader();w.writerows(curated)
with (out/'data/curation-log.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(log[0]));w.writeheader();w.writerows(log)
counts=collections.Counter(r['verdict'] for r in log)
style_counts={
 'raw_next_check':sum('next check' in r['completion'].lower() for r in rows),
 'raw_caveat':sum('caveat' in r['completion'].lower() for r in rows),
 'curated_next_check':sum('next check' in r['output'].lower() for r in curated),
 'curated_caveat':sum('caveat' in r['output'].lower() for r in curated),
}
summary={'raw_rows':len(rows),'seed_rows':len(seed),'similar_rows':sum(r['expand_row_source']=='similar' for r in rows),'counts':dict(counts),'curated_rows':len(curated),'kept_new':len(kept),'style':style_counts}
(out/'evaluation/curation-summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
