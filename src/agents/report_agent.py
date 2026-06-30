from src.config import REPORT_DIR


def _bullet(items):
    if not items:
        return '- None identified'
    lines = []
    for item in items:
        lines.append(f"- {item.get('requirement', item) if isinstance(item, dict) else item}")
    return '\n'.join(lines)


def generate_report(vendor_id, query, retrieved_chunks, legal_findings, risk_findings, human_gate):
    vendor = risk_findings['vendor']
    report = f"""# Vendor Compliance & Risk Review Report

## User Query

{query}

## Vendor

| Field | Value |
|---|---|
| Vendor ID | {vendor_id} |
| Vendor Name | {vendor['vendor_name']} |
| Country | {vendor['country']} |
| Category | {vendor['category']} |
| Annual Spend | USD {vendor['annual_spend_usd']} |
| Criticality | {vendor['criticality']} |

## Overall Recommendation

**{human_gate['decision']}**

## Risk Summary

| Metric | Value |
|---|---|
| Risk Score | {risk_findings['risk_score']} / 100 |
| Risk Level | {risk_findings['risk_level']} |
| Requires Human Review | {human_gate['requires_human_review']} |

## Key Risk Drivers

{_bullet(risk_findings['top_risk_drivers'])}

## Legal Compliance Findings

### Present Clauses

{_bullet(legal_findings['present_clauses'])}

### Missing Clauses

{_bullet(legal_findings['missing_clauses'])}

### Weak Clauses

{_bullet(legal_findings['weak_clauses'])}

## Retrieved Evidence

"""
    for chunk in retrieved_chunks:
        report += f"### {chunk['file_name']} | Score: {chunk['score']}\n\n{chunk['text']}\n\n"
    report += """## Required Actions

1. Review missing and weak clauses with legal/compliance team.
2. Request supplier to provide missing documents and updated contract language.
3. Require corrective action plan for audit and quality issues.
4. Reassess supplier after mitigation evidence is received.
5. Do not auto-approve high-risk or critical-risk vendors.
"""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = REPORT_DIR / f'vendor_review_{vendor_id}.md'
    output_path.write_text(report, encoding='utf-8')
    return report, output_path
