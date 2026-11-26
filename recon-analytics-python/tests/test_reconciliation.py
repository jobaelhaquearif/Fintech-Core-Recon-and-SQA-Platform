import sys
import os
sys.path.insert(0, os.path.abspath("recon-analytics-python/src"))

from synthetic_data_generator import generate_synthetic_fintech_data
from reconciliation_engine import run_reconciliation

def test_end_to_end_reconciliation_accuracy():
    generate_synthetic_fintech_data(num_records=100)
    summary = run_reconciliation()
    
    assert summary["total_gateway_txns"] == 100, "Total transactions must be 100"
    assert summary["matched_txns"] == 97, "Exactly 97 transactions should match cleanly"
    assert summary["total_disputes"] == 3, "Exactly 3 injected disputes must be detected"
    
    breakdown = summary["disputes_breakdown"]
    assert breakdown.get("MISSING_IN_BANK") == 1, "Failed to catch MISSING_IN_BANK anomaly"
    assert breakdown.get("AMOUNT_MISMATCH") == 1, "Failed to catch AMOUNT_MISMATCH anomaly"
    assert breakdown.get("DUPLICATE_SETTLEMENT") == 1, "Failed to catch DUPLICATE_SETTLEMENT anomaly"
