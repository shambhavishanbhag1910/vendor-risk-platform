from src.config import COMPLIANCE_RULES_FILE
from src.utils import read_csv_as_dicts
WEAK_TERMS=['reasonable efforts','may','upon request','good faith','mutually discussed','when available']

def _keyword_present(text, keywords):
    tl=text.lower()
    return any(k.strip().lower() in tl for k in keywords.split('|'))

def _weak(text): return any(t in text.lower() for t in WEAK_TERMS)

def run_legal_agent(vendor_id, retrieved_chunks):
    rules=read_csv_as_dicts(COMPLIANCE_RULES_FILE); combined=' '.join(c['text'] for c in retrieved_chunks)
    present=[]; missing=[]; weak=[]
    has_weak=_weak(combined)
    for rule in rules:
        item={k:rule[k] for k in ['rule_id','category','requirement','criticality']}
        if _keyword_present(combined, rule['keywords']) and not has_weak: present.append(item)
        elif _keyword_present(combined, rule['keywords']) and has_weak: weak.append(item)
        else: missing.append(item)
    high_missing=[x for x in missing if x['criticality'].lower()=='high']; high_weak=[x for x in weak if x['criticality'].lower()=='high']
    level='High' if len(high_missing)>=2 else 'Medium' if (high_missing or high_weak) else 'Low'
    return {'vendor_id':vendor_id,'present_clauses':present,'missing_clauses':missing,'weak_clauses':weak,'legal_risk_level':level,'contract_risk_points':min(100,len(missing)*12+len(weak)*6),'recommendation':'Escalate to legal review' if level=='High' else 'Conditional review required' if level=='Medium' else 'No major legal gap identified'}
