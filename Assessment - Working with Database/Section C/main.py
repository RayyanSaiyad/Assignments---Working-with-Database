
import requests
import json
from pathlib import Path
from order import Order

records = []

API_URL = "https://jsonplaceholder.typicode.com/posts?_limit=10"
FILE_PATH = Path(__file__).resolve().parent.parent / "data" / "processed" / "records.json"


def fetch_restaurants():
    try:
        response = requests.get(API_URL, timeout=10)

        if response.status_code == 200:
            data = response.json()

            for item in data:
                restaurant_id = item["id"]

                existing = next(
                    (record for record in records
                     if record.order_id == restaurant_id),
                    None
                )

                restaurant = Order(
                    restaurant_id,
                    item["title"],
                    restaurant_id * 100,
                    True
                )

                if existing is None:
                    records.append(restaurant)

                print(
                    f"ID: {restaurant.order_id} | "
                    f"Name: {restaurant.name} | "
                    f"Amount: ₹{restaurant.amount}"
                )

            print("\nRestaurants fetched successfully.")

        else:
            print("API error. Status code:", response.status_code)
            print("Fetch skipped.")

    except requests.exceptions.RequestException as error:
        print("Network/API error:", error)
        print("Fetch skipped.")

    except ValueError:
        print("Invalid JSON response. Fetch skipped.")


def add_restaurant():
    name = input("Enter restaurant name: ").strip()

    while not name:
        print("Restaurant name cannot be empty.")
        name = input("Enter restaurant name: ").strip()

    while True:
        try:
            amount = float(input("Enter restaurant amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid input. Please enter a numeric amount.")

    while True:
        status_input = input("Is the restaurant active? (yes/no): ").strip().lower()

        if status_input in ("yes", "no"):
            status = status_input == "yes"
            break

        print("Please enter yes or no.")

    new_id = max(
        (record.order_id for record in records),
        default=0
    ) + 1

    restaurant = Order(new_id, name, amount, status)
    records.append(restaurant)

    print("\nRestaurant added successfully.")
    print(restaurant.to_dict())


def calculate_commission():
    if not records:
        print("No records available. Fetch or add restaurants first.")
        return

    commission_rate = 0.10

    commission_data = map(
        lambda record: (record, record.amount * commission_rate),
        records
    )

    filtered_data = filter(
        lambda item: item[1] > 0,
        commission_data
    )

    print("\nRestaurant Commission Report")

    for record, commission in filtered_data:
        print(
            f"Name: {record.name} | "
            f"Amount: ₹{record.amount:.2f} | "
            f"Commission: ₹{commission:.2f}"
        )


def save_records():
    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    data = [record.to_dict() for record in records]

    try:
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("\nRecords saved successfully.")

    except (OSError, TypeError) as error:
        print("Error saving records:", error)


def load_records():
    global records

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)

        records = [Order.from_dict(item) for item in data]

        print("\nRecords loaded successfully.")

        for record in records:
            print(record.to_dict())

    except FileNotFoundError:
        print("No saved records found. Save records first.")

    except (OSError, json.JSONDecodeError, KeyError, TypeError) as error:
        print("Error loading records:", error)


def main():
    while True:
        print("\n===== FOOD DELIVERY LIVE DATA PIPELINE =====")
        print("1. Fetch and display restaurants")
        print("2. Add a new restaurant")
        print("3. Calculate commission")
        print("4. Save and load records")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            fetch_restaurants()

        elif choice == "2":
            add_restaurant()

        elif choice == "3":
            calculate_commission()

        elif choice == "4":
            save_records()
            load_records()

        elif choice == "5":
            print("Thank you for using the pipeline.")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
