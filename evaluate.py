from app import engine
import json
cases=[('minimum FD deposit','sample_1.pdf','1,000'),('senior citizen FD interest rate for 1 year','sample_1.pdf','8.00%'),('UPI limit after PIN reset','sample_2.pdf','5,000'),('Neo credit card cashback','sample_3.pdf','1.0%'),('savings account interest rate','sample_4.pdf',None),('personal loan foreclosure charge before 24 months','sample_5.pdf','3%'),('KYC documents','sample_6.pdf','Aadhaar'),('weather in Pune',None,None),('Does FinBase offer a 30-year home loan?',None,None)]
results=[]
for q,source,expected in cases:
 a=engine.answer(q); hits=engine.retrieve(q); rank=next((i+1 for i,h in enumerate(hits) if h['source']==source),None); results.append(dict(question=q,expected_source=source,expected_text=expected,source_rank=rank,source_pass=(a['sources'][0]['source']==source if a['sources'] else source is None),keyword_pass=expected in a['answer'] if expected else None,answer=a['answer'],mode=a['mode']))
print(json.dumps(results,indent=2,ensure_ascii=False)); open('evaluation.json','w').write(json.dumps(results,indent=2,ensure_ascii=False))
