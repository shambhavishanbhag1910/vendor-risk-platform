def run_human_gate(risk_findings):
    score=risk_findings['risk_score']; level=risk_findings['risk_level']
    if score>=85: decision='Blocked - Critical risk. Legal/procurement leadership review required.'; review=True
    elif score>=70: decision='Escalate to human reviewer.'; review=True
    elif score>=40: decision='Conditional approval with mitigation plan.'; review=False
    else: decision='Recommended approval.'; review=False
    return {'risk_level':level,'decision':decision,'requires_human_review':review}
