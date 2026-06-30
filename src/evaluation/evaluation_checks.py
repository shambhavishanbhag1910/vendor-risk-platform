def check_escalation_correctness(result):
    score=result['risk_findings']['risk_score']; review=result['human_gate']['requires_human_review']
    return review is True if score>=70 else True

def check_report_generated(result):
    return bool(result.get('report')) and 'Vendor Compliance & Risk Review Report' in result['report']

def check_missing_clause_detection(result):
    return 'missing_clauses' in result['legal_findings'] and isinstance(result['legal_findings']['missing_clauses'], list)
