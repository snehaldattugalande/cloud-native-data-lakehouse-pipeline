import json
import os
from datetime import datetime


def generate_sample_records(output_dir: str, record_count: int = 20):
    os.makedirs(output_dir, exist_ok=True)
    sample_records = []

    for record_id in range(1, record_count + 1):
        record = {
            "record_id": f"rec_{record_id}",
            "customer_id": f"cust_{(record_id % 5) + 1}",
            "country": "US" if record_id % 2 == 0 else "CA",
            "amount": float(record_id * 12.5),
            "transaction_ts": datetime.utcnow().isoformat() + "Z",
            "metadata": {
                "source_system": "web_api" if record_id % 3 else "mobile_app",
                "tags": ["promo", "loyalty"] if record_id % 4 == 0 else ["standard"]
            },
            "is_deleted": False,
            "status": "active"
        }

        if record_id % 7 == 0:
            record["metadata"]["nested"] = {"campaign": "spring_sale", "priority": "high"}

        if record_id % 10 == 0:
            record["amount"] = None
            record["status"] = "pending"

        sample_records.append(record)

    # Add CDC-style updates and deletes
    sample_records.append({
        "record_id": "rec_5",
        "customer_id": "cust_1",
        "country": "US",
        "amount": 999.99,
        "transaction_ts": datetime.utcnow().isoformat() + "Z",
        "metadata": {"source_system": "api_gateway", "tags": ["update"]},
        "status": "active",
        "is_deleted": False
    })

    sample_records.append({
        "record_id": "rec_3",
        "customer_id": "cust_4",
        "country": "CA",
        "amount": 0.0,
        "transaction_ts": datetime.utcnow().isoformat() + "Z",
        "metadata": {"source_system": "api_gateway", "tags": ["delete"]},
        "status": "removed",
        "is_deleted": True
    })

    output_path = os.path.join(output_dir, "sample_data.json")
    with open(output_path, "w", encoding="utf-8") as f:
        for record in sample_records:
            f.write(json.dumps(record) + "\n")

    print(f"Generated {len(sample_records)} sample records to {output_path}")


if __name__ == "__main__":
    generate_sample_records(output_dir="./sample_data/incoming", record_count=20)
