import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

rows = []
products = ["Basic Plan", "Pro Plan", "Enterprise Plan"]
prices = {"Basic Plan": 29, "Pro Plan": 79, "Enterprise Plan": 199}

for i in range(1, 501):
    product = random.choice(products)
    rows.append({
        "order_id": i,
        "customer_name": fake.name(),
        "product": product,
        "amount": prices[product],
        "status": random.choices(["completed", "refunded", "pending"], weights=[85, 10, 5])[0],
        "order_date": random_date(datetime(2023, 1, 1), datetime(2025, 1, 1))
    })

df = pd.DataFrame(rows)
df.to_csv("sales_data.csv", index=False)
print("Data generated: sales_data.csv")