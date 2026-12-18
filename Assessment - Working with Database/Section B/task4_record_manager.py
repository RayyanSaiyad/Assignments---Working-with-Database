
# Task 4: Food Delivery Record Manager

import json
import os


# 1. Create Order class

class Order:

    def __init__(
        self,
        order_id,
        restaurant_name,
        amount,
        delivery_time_minutes,
        is_delivered
    ):
        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.delivery_time_minutes = delivery_time_minutes
        self.is_delivered = is_delivered

    # Convert object into dictionary
    def to_dict(self):
        return {
            "order_id": self.order_id,
            "restaurant_name": self.restaurant_name,
            "amount": self.amount,
            "delivery_time_minutes": self.delivery_time_minutes,
            "is_delivered": self.is_delivered
        }

    # Rebuild object from dictionary
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["order_id"],
            data["restaurant_name"],
            data["amount"],
            data["delivery_time_minutes"],
            data["is_delivered"]
        )


# 2. Save records to JSON

def save_records(records, filepath):

    try:
        folder = os.path.dirname(filepath)

        if folder:
            os.makedirs(folder, exist_ok=True)

        data = [record.to_dict() for record in records]

        with open(filepath, "w") as file:
            json.dump(data, file, indent=4)

        print("Records saved successfully.")

    except Exception as error:
        print("Saving error:", error)

    finally:
        print("Operation complete")


# 3. Load records from JSON

def load_records(filepath):

    try:
        with open(filepath, "r") as file:
            data = json.load(file)

        records = [
            Order.from_dict(item)
            for item in data
        ]

        print("Records loaded successfully.")

        return records

    except FileNotFoundError:
        print("File not found. Returning empty list.")
        return []

    except Exception as error:
        print("Loading error:", error)
        return []

    finally:
        print("Operation complete")


# 4. Create sample orders

orders = [
    Order(101, "Pizza Palace", 500, 30, True),
    Order(102, "Burger King", 350, 25, True),
    Order(103, "Fresh Bites", 700, 45, False),
    Order(104, "Dominos", 900, 35, True)
]


# 5. Save and load records

filepath = "data/processed/records.json"

save_records(orders, filepath)

loaded_orders = load_records(filepath)


# 6. Display loaded records

print("\nLOADED ORDER RECORDS")
print("-" * 40)

for order in loaded_orders:
    print(order.to_dict())

print("\nTotal loaded orders:", len(loaded_orders))
