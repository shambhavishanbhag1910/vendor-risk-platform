from src.config import VENDOR_MASTER_FILE, RISK_SIGNALS_FILE
from src.utils import read_csv_as_dicts, get_single_row

def classify_risk(score):
    if score>=85: return 'Critical'
    if score>=70: return 'High'
    if score>=40: return 'Medium'
    return 'Low'

def run_risk_agent(vendor_id, legal_findings):
    vendor=get_single_row(read_csv_as_dicts(VENDOR_MASTER_FILE),'vendor_id',vendor_id)
    signal=get_single_row(read_csv_as_dicts(RISK_SIGNALS_FILE),'vendor_id',vendor_id)
    if not vendor or not signal: raise ValueError(f'Vendor data not found for {vendor_id}')
    on_time=float(signal['on_time_delivery_pct']); defect=float(signal['defect_rate_pct']); audit=int(signal['open_audit_findings']); financial=float(signal['financial_risk_score']); esg=float(signal['esg_risk_score']); contract=float(legal_findings['contract_risk_points'])
    delivery=max(0,100-on_time); quality=min(100,defect*15); audit_risk=min(100,audit*15)
    score=round(financial*.25+esg*.20+quality*.20+delivery*.15+audit_risk*.10+contract*.10,2); level=classify_risk(score)
    drivers=[]
    if financial>=65: drivers.append('High financial risk score')
    if esg>=65: drivers.append('High ESG risk score')
    if defect>=3: drivers.append('Defect rate above acceptable threshold')
    if on_time<85: drivers.append('On-time delivery below target')
    if audit>=3: drivers.append(f'{audit} open audit findings')
    if legal_findings['missing_clauses']: drivers.append('Missing contract compliance clauses')
    if legal_findings['weak_clauses']: drivers.append('Weak or vague contract clauses')
    return {'vendor_id':vendor_id,'vendor':vendor,'risk_score':score,'risk_level':level,'risk_components':{'financial_risk':financial,'esg_risk':esg,'quality_risk':round(quality,2),'delivery_risk':round(delivery,2),'audit_risk':audit_risk,'contract_risk':contract},'top_risk_drivers':drivers,'recommendation':'Block or require executive/legal approval' if level=='Critical' else 'Escalate to human reviewer' if level=='High' else 'Conditional approval with mitigation plan' if level=='Medium' else 'Recommended approval'}
