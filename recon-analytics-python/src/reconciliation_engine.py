import os
import csv
import json
from collections import Counter

def run_reconciliation():
    os.makedirs("recon-analytics-python/output", exist_ok=True)
    
    with open("recon-analytics-python/data/gateway_txn_log.csv", "r", encoding="utf-8") as f:
        gw_rows = list(csv.DictReader(f))
        
    with open("recon-analytics-python/data/bank_settlement_log.csv", "r", encoding="utf-8") as f:
        bank_rows = list(csv.DictReader(f))
        
    bank_counts = Counter(row["rrn"] for row in bank_rows)
    duplicate_rrns = {rrn for rrn, count in bank_counts.items() if count > 1}
    
    bank_map = {}
    for row in bank_rows:
        if row["rrn"] not in bank_map:
            bank_map[row["rrn"]] = row
            
    disputes = []
    matched_count = 0
    breakdown = {}
    
    for gw in gw_rows:
        rrn = gw["rrn"]
        gw_amt = float(gw["gateway_amount"])
        bk = bank_map.get(rrn)
        
        if rrn in duplicate_rrns:
            bk_amt = float(bk["bank_amount"])
            issue = "DUPLICATE_SETTLEMENT"
            disputes.append({
                "rrn": rrn,
                "channel": gw["channel"],
                "issue_type": issue,
                "gateway_amount": gw_amt,
                "bank_amount": bk_amt,
                "variance": bk_amt
            })
            breakdown[issue] = breakdown.get(issue, 0) + 1
        elif bk is None:
            issue = "MISSING_IN_BANK"
            disputes.append({
                "rrn": rrn,
                "channel": gw["channel"],
                "issue_type": issue,
                "gateway_amount": gw_amt,
                "bank_amount": 0.0,
                "variance": gw_amt
            })
            breakdown[issue] = breakdown.get(issue, 0) + 1
        else:
            bk_amt = float(bk["bank_amount"])
            if round(gw_amt - bk_amt, 2) != 0:
                issue = "AMOUNT_MISMATCH"
                disputes.append({
                    "rrn": rrn,
                    "channel": gw["channel"],
                    "issue_type": issue,
                    "gateway_amount": gw_amt,
                    "bank_amount": bk_amt,
                    "variance": round(gw_amt - bk_amt, 2)
                })
                breakdown[issue] = breakdown.get(issue, 0) + 1
            else:
                matched_count += 1

    if disputes:
        with open("recon-analytics-python/output/dispute_action_report.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=disputes[0].keys())
            writer.writeheader()
            writer.writerows(disputes)
            
    summary = {
        "total_gateway_txns": len(gw_rows),
        "matched_txns": matched_count,
        "total_disputes": len(disputes),
        "match_rate_percent": round((matched_count / len(gw_rows)) * 100, 2),
        "disputes_breakdown": breakdown
    }
    
    with open("recon-analytics-python/output/recon_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4)
        
    print("[SUCCESS] Reconciliation Completed:", json.dumps(summary, indent=2))
    return summary

if __name__ == "__main__":
    run_reconciliation()
