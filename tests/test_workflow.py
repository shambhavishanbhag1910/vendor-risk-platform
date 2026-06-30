from src.ingestion.chunk_documents import create_chunks
from src.ingestion.build_vector_index import build_vector_index
from src.workflows.vendor_review_workflow import run_vendor_review

def test_vendor_review_workflow_v002():
    create_chunks(); build_vector_index()
    result=run_vendor_review('V002','Review vendor V002 and tell me if we should approve, reject, or escalate.')
    assert result['risk_findings']['risk_score'] > 0
    assert 'Vendor Compliance & Risk Review Report' in result['report']
    assert result['human_gate']['decision']
