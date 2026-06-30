from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DOCS_DIR = PROJECT_ROOT / "data" / "raw_docs"
CHUNKS_FILE = PROJECT_ROOT / "data" / "processed" / "document_chunks.json"
VECTOR_INDEX_FILE = PROJECT_ROOT / "indexes" / "vendor_tfidf_index.pkl"
COMPLIANCE_RULES_FILE = PROJECT_ROOT / "data" / "rules" / "compliance_rules.csv"
VENDOR_MASTER_FILE = PROJECT_ROOT / "data" / "vendors" / "vendor_master.csv"
RISK_SIGNALS_FILE = PROJECT_ROOT / "data" / "risk" / "vendor_risk_signals.csv"
REPORT_DIR = PROJECT_ROOT / "outputs" / "review_reports"
CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
