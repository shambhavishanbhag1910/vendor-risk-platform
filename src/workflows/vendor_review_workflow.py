from src.retrieval.retriever import retrieve
from src.agents.legal_agent import run_legal_agent
from src.agents.risk_agent import run_risk_agent
from src.agents.human_gate import run_human_gate
from src.agents.report_agent import generate_report

def run_vendor_review(vendor_id, query, top_k=5):
    chunks=retrieve(query, vendor_id=vendor_id, top_k=top_k)
    legal=run_legal_agent(vendor_id, chunks)
    risk=run_risk_agent(vendor_id, legal)
    gate=run_human_gate(risk)
    report,path=generate_report(vendor_id, query, chunks, legal, risk, gate)
    return {'vendor_id':vendor_id,'query':query,'retrieved_chunks':chunks,'legal_findings':legal,'risk_findings':risk,'human_gate':gate,'report':report,'report_path':str(path)}
