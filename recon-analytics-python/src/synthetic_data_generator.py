import os
import random
import pandas as pd
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(42)
random.seed(42)

def generate_synthetic_fintech_data(num_records=100):
    os.makedirs("recon-analytics-python/data", exist_ok=True)
    
    channels = ["VISA_CARD", "MASTERCARD", "MFS_WALLET", "NPSB_IBFT"]
    gateway_records = []
    bank_records = []
    
    base_time = datetime.now() - timedelta(hours=12)
    
    for i in range(1, num_records + 1):
        rrn = f"RRN{202611260000 + i}"
        auth_code = f"AUTH{random.randint(100000, 999999)}"
        channel = random.choice(channels)
        masked_pan = f"4111-XXXX-XXXX-{random.randint(1000, 9999)}" if "CARD" in channel else f"017XX-XXX{random.randint(100, 999)}"
        amount = round(random.uniform(500.0, 25000.0), 2)
        txn_time = (base_time + timedelta(minutes=i * 3)).strftime("%Y-%m-%d %H:%M:%S")
        
        # Gateway Log Record
        gateway_records.append({
            "rrn": rrn,
            "auth_code": auth_code,
            "channel": channel,
            "masked_account": masked_pan,
            "gateway_amount": amount,
            "gateway_status": "SUCCESS",
            "timestamp": txn_time
        })
        
        # Inject realistic anomalies for QA & Recon validation
        if i == 15:
            # Anomaly 1: Missing in Bank Settlement (Gateway Success, Bank Missing)
            continue
        elif i == 30:
            # Anomaly 2: Amount Mismatch (Fee deduction / settlement discrepancy)
            bank_records.append({
                "rrn": rrn,
                "auth_code": auth_code,
                "bank_amount": round(amount - 50.0, 2),
                "settlement_status": "SETTLED"
            })
        elif i == 45:
            # Anomaly 3: Duplicate Settlement in Bank
            for _ in range(2):
                bank_records.append({
                    "rrn": rrn,
                    "auth_code": auth_code,
                    "bank_amount": amount,
                    "settlement_status": "SETTLED"
                })
        else:
            # Normal Matched Transaction
            bank_records.append({
                "rrn": rrn,
                "auth_code": auth_code,
                "bank_amount": amount,
                "settlement_status": "SETTLED"
            })

    gw_df = pd.DataFrame(gateway_records)
    bank_df = pd.DataFrame(bank_records)
    
    gw_df.to_csv("recon-analytics-python/data/gateway_txn_log.csv", index=False)
    bank_df.to_csv("recon-analytics-python/data/bank_settlement_log.csv", index=False)
    print(f"[INFO] Generated {len(gw_df)} Gateway records and {len(bank_df)} Bank records safely.")

if __name__ == "__main__":
    generate_synthetic_fintech_data()
