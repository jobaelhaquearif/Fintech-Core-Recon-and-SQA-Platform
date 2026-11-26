import os
import json
import pandas as pd

def run_reconciliation():
    os.makedirs("recon-analytics-python/output", exist_ok=True)
    
    gw_df = pd.read_csv("recon-analytics-python/data/gateway_txn_log.csv")
    bank_df = pd.read_csv("recon-analytics-python/data/bank_settlement_log.csv")
    
    # Detect Duplicate Settlements in Bank
    bank_counts = bank_df["rrn"].value_counts()
    duplicate_rrns = bank_counts[bank_counts > 1].index.tolist()
    
    # Deduplicate bank records for clean amount comparison while flagging duplicates
    bank_dedup = bank_df.drop_duplicates(subset=["rrn"], keep="first")
    
    merged = pd.merge(gw_df, bank_dedup, on=["rrn", "auth_code"], how="outer")
    
    disputes = []
    matched_count = 0
    
    for _, row in merged.iterrows():
        rrn = row["rrn"]
        gw_amt = row.get("gateway_amount")
        bk_amt = row.get("bank_amount")
        
        if rrn in duplicate_rrns:
            disputes.append({
                "rrn": rrn,
                "channel": row.get("channel", "UNKNOWN"),
                "issue_type": "DUPLICATE_SETTLEMENT",
                "gateway_amount": gw_amt,
                "bank_amount": bk_amt,
                "variance": bk_amt
            })
        elif pd.isna(bk_amt):
            disputes.append({
                "rrn": rrn,
                "channel": row.get("channel", "UNKNOWN"),
                "issue_type": "MISSING_IN_BANK",
                "gateway_amount": gw_amt,
                "bank_amount": 0.0,
                "variance": gw_amt
            })
        elif round(gw_amt - bk_amt, 2) != 0:
            disputes.append({
                "rrn": rrn,
                "channel": row.get("channel", "UNKNOWN"),
                "issue_type": "AMOUNT_MISMATCH",
                "gateway_amount": gw_amt,
                "bank_amount": bk_amt,
                "variance": round(gw_amt - bk_amt, 2)
            })
        else:
            matched_count += 1

    disputes_df = pd.DataFrame(disputes)
    disputes_df.to_csv("recon-analytics-python/output/dispute_action_report.csv", index=False)
    
    summary = {
        "total_gateway_txns": int(len(gw_df)),
        "matched_txns": int(matched_count),
        "total_disputes": int(len(disputes)),
        "match_rate_percent": round((matched_count / len(gw_df)) * 100, 2),
        "disputes_breakdown": disputes_df["issue_type"].value_counts().to_dict() if not disputes_df.empty else {}
    }
    
    with open("recon-analytics-python/output/recon_summary.json", "w") as f:
        json.dump(summary, f, indent=4)
        
    print("[SUCCESS] Reconciliation Completed:", json.dumps(summary, indent=2))
    return summary

if __name__ == "__main__":
    run_reconciliation()
