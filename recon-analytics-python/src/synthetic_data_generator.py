import os
import csv
import random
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
        
        gateway_records.append({
            "rrn": rrn,
            "auth_code": auth_code,
            "channel": channel,
            "masked_account": masked_pan,
            "gateway_amount": amount,
            "gateway_status": "SUCCESS",
            "timestamp": txn_time
        })
        
        if i == 15:
            continue
        elif i == 30:
            bank_records.append({
                "rrn": rrn,
                "auth_code": auth_code,
                "bank_amount": round(amount - 50.0, 2),
                "settlement_status": "SETTLED"
            })
        elif i == 45:
            for _ in range(2):
                bank_records.append({
                    "rrn": rrn,
                    "auth_code": auth_code,
                    "bank_amount": amount,
                    "settlement_status": "SETTLED"
                })
        else:
            bank_records.append({
                "rrn": rrn,
                "auth_code": auth_code,
                "bank_amount": amount,
                "settlement_status": "SETTLED"
            })

    with open("recon-analytics-python/data/gateway_txn_log.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=gateway_records[0].keys())
        writer.writeheader()
        writer.writerows(gateway_records)

    with open("recon-analytics-python/data/bank_settlement_log.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=bank_records[0].keys())
        writer.writeheader()
        writer.writerows(bank_records)

    print(f"[INFO] Generated {len(gateway_records)} Gateway records and {len(bank_records)} Bank records safely.")

if __name__ == "__main__":
    generate_synthetic_fintech_data()
