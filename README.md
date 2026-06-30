# Autonomous Vendor Compliance & Risk Assessment Agent

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![RAG](https://img.shields.io/badge/RAG-TF--IDF%20Retriever-orange)
![Agents](https://img.shields.io/badge/Agents-Legal%20%7C%20Risk%20%7C%20Human%20Gate-purple)
![UI](https://img.shields.io/badge/UI-Streamlit-red)
![AWS Ready](https://img.shields.io/badge/AWS-S3%20%7C%20SQS%20%7C%20Lambda-yellow)
![Status](https://img.shields.io/badge/Status-Local%20MVP%20with%20AWS%20Skeleton-brightgreen)

## Overview

**Autonomous Vendor Compliance & Risk Assessment Agent** is an end-to-end portfolio project that demonstrates how AI-style agents can support supplier onboarding, vendor compliance review, contract risk assessment, and human-in-the-loop approval workflows.

The system reviews synthetic supplier contracts, questionnaires, audit logs, vendor master data, and risk signals to generate an evidence-backed vendor risk recommendation.

It combines document ingestion, RAG-style contract retrieval, rule-based legal compliance checks, supplier risk scoring, human approval gating, markdown report generation, Streamlit UI, evaluation tests, and an AWS deployment-ready skeleton.

This project uses **dummy synthetic data only** and is safe to publish on GitHub.

## Business Problem

Vendor onboarding and supplier risk review are often manual and scattered across contracts, questionnaires, audits, ESG requirements, delivery performance, quality defects, financial risk, and procurement policies.

A user can ask:

```text
Review vendor V002 and tell me if we should approve, reject, or escalate.
```

The system returns a structured recommendation with legal gaps, risk score, risk drivers, and required actions.

## Architecture

```text
Supplier Contracts / Questionnaires / Audit Logs
        ↓
Document Ingestion Pipeline
Load → Clean → Chunk → Metadata
        ↓
RAG Retriever
TF-IDF + NearestNeighbors
        ↓
Legal Compliance Agent + Vendor Risk Agent
        ↓
Human-in-the-Loop Gate
        ↓
Final Markdown Report + Streamlit UI
```

## Current Implementation Stack

| Layer | Current Implementation |
|---|---|
| Document ingestion | Local TXT files |
| Chunking | Python custom chunking |
| Retrieval | TF-IDF + NearestNeighbors |
| Legal Agent | Rule-based clause matching |
| Risk Agent | Weighted risk scoring |
| Workflow | Local orchestrated workflow, LangGraph-ready |
| Human Gate | Rule-based approval/escalation logic |
| Reports | Markdown reports |
| UI | Streamlit |
| Evaluation | Pytest-based checks |
| AWS Skeleton | S3 + SQS + Lambda + SAM template |

## Project Structure

```text
autonomous-vendor-compliance-risk-agent/
├── data/
│   ├── raw_docs/contracts/
│   ├── raw_docs/questionnaires/
│   ├── raw_docs/audit_logs/
│   ├── rules/compliance_rules.csv
│   ├── vendors/vendor_master.csv
│   └── risk/vendor_risk_signals.csv
├── src/
│   ├── ingestion/
│   ├── retrieval/
│   ├── agents/
│   ├── workflows/
│   ├── evaluation/
│   ├── app/
│   └── aws/
├── deployment/aws_sam/template.yaml
├── outputs/review_reports/
├── tests/
├── run_pipeline.py
├── run_agent.py
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/<your-username>/autonomous-vendor-compliance-risk-agent.git
cd autonomous-vendor-compliance-risk-agent
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Local Pipeline

```bash
python run_pipeline.py
```

This creates document chunks and a local TF-IDF retrieval index.

## Run Vendor Review Agent

```bash
python run_agent.py --vendor-id V002 --query "Review vendor V002 and tell me if we should approve, reject, or escalate."
```

Other examples:

```bash
python run_agent.py --vendor-id V001 --query "Review Alpha Components for vendor onboarding approval."
python run_agent.py --vendor-id V003 --query "Assess Delta Metals supplier risk and escalation requirement."
```

## Run Streamlit UI

```bash
streamlit run src/app/streamlit_app.py
```

## Sample Vendors

| Vendor ID | Vendor Name | Risk Profile |
|---|---|---|
| V001 | Alpha Components | Mostly compliant, low-medium risk |
| V002 | Beta Electronics | Missing clauses, high ESG and audit risk |
| V003 | Delta Metals | Critical risk, poor delivery and high defect rate |

## Sample Output

```text
Vendor: Beta Electronics
Risk Score: 71.72 / 100
Risk Level: High
Decision: Escalate to human reviewer.

Key Drivers:
- High ESG risk score
- Defect rate above acceptable threshold
- 4 open audit findings
- Missing contract compliance clauses
- Weak or vague contract clauses
```

## AWS Deployment-Ready Skeleton

The repo includes a starter AWS SAM template:

```text
deployment/aws_sam/template.yaml
```

Target AWS architecture:

```text
S3 Supplier Document Bucket
        ↓
S3 ObjectCreated Event
        ↓
SQS Ingestion Queue
        ↓
Lambda Ingestion Function
        ↓
Processed chunks / metadata
        ↓
Vector Store + Vendor Risk Store
        ↓
Query API
        ↓
LLM / Agentic Review Response
```

Deploy skeleton:

```bash
sam build -t deployment/aws_sam/template.yaml
sam deploy --guided -t deployment/aws_sam/template.yaml
```

## Testing

```bash
pytest
```

## Resume Bullet

```text
Built an autonomous Vendor Compliance and Risk Assessment Agent using multi-agent workflow orchestration, RAG-style contract retrieval, compliance-rule evaluation, supplier risk scoring, human-in-the-loop gating, markdown report generation, and Streamlit UI to automate first-level vendor onboarding decisions.
```

## Disclaimer

This project uses synthetic dummy data for educational and portfolio purposes only. It does not contain real vendor contracts, supplier records, legal documents, financial data, or confidential procurement information.
