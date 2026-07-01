"""Generates synthetic customer records."""

import random
import sys
from datetime import datetime, timezone
from pathlib import Path

from faker import Faker

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import CUSTOMER_MIN, CUSTOMER_MAX
from config.data_quality import DATA_QUALITY_PROFILE
from generator.data_quality import introduce_customer_issues


fake = Faker()

def generate(batch_id:str) -> list[dict]:
    count = random.randint(CUSTOMER_MIN, CUSTOMER_MAX)
    customers = []

    config = DATA_QUALITY_PROFILE["customer"]

    for _ in range(count):
        customer = {
            "customer_id": fake.uuid4(),
            "name": fake.name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "city": fake.city(),
            "batch_id": batch_id,
            "created_at": datetime.now(timezone.utc),
        }

        # Introduce data quality issues based on the configuration
        customer = introduce_customer_issues(customer, config)
        # introduce_customer_issues(customer, config)

        customers.append(customer)

    return customers


if __name__ == "__main__":
    print(generate("batch_001"))  # Example usage