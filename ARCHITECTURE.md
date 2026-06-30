# Architecture

## Logical System Design

```text
Supplier Documents
Contracts / Questionnaires / Audit Logs
        ↓
Ingestion Pipeline
Load → Clean → Chunk → Index
        ↓
Retriever
TF-IDF + NearestNeighbors
        ↓
Legal Agent + Risk Agent
        ↓
Human-in-the-Loop Gate
        ↓
Final Vendor Review Report
```

## Agent Responsibilities

### Legal Agent
Checks contract text against compliance requirements and identifies missing or weak clauses.

### Risk Agent
Calculates weighted supplier risk score using structured risk data and contract compliance gaps.

### Human Gate
Prevents auto-approval of high-risk suppliers and routes them for manual review.

### Report Agent
Generates a structured markdown report for procurement/compliance teams.
