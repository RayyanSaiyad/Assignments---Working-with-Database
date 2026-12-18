import requests
import json
from pathlib import Path

def main():
    url = "https://jsonplaceholder.typicode.com/posts?_limit=5"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            print(f"API Error: Unable to fetch records. Status code: {response.status_code}")
            return

        restaurants = response.json()

    except requests.exceptions.RequestException as error:
        print("Network Error:", error)
        return

    except ValueError:
        print("Error: API returned invalid JSON.")
        return

    print("Mock Restaurants")

    for restaurant in restaurants:
        print(f"ID: {restaurant['id']} | Name: {restaurant['title']}")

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

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(restaurants, file, indent=2)

        print("\nRecords saved successfully.")

    except OSError as error:
        print("File Error:", error)


if __name__ == "__main__":
    main()
