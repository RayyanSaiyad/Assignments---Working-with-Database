import requests
import json
from pathlib import Path

url = "https://jsonplaceholder.typicode.com/posts?_limit=5"

response = requests.get(url)
restaurants = response.json()

print("Mock Restaurants")

for restaurant in restaurants:
    print(restaurant["id"], restaurant["title"])

order_amounts = [150, 200, 350, 500, 650, 1000]

commissions = map(
    lambda amount: amount * (
        0.10 if amount <= 200 else
        0.15 if amount <= 500 else
        0.20
    ),
    order_amounts
)

print("\nCommission Report")

for amount, commission in zip(order_amounts, commissions):
    print(f"Order: Rs. {amount} | Commission: Rs. {commission:.2f}")

file_path = Path("data/processed/records.json")
file_path.parent.mkdir(parents=True, exist_ok=True)

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(restaurants, file, indent=2)

print("\nRecords saved successfully.")