
# Task 3: Food Delivery Fee Calculator

from functools import reduce

# Restaurant records
restaurants = [
    {"id": 1, "name": "Pizza Palace", "amount": 500},
    {"id": 2, "name": "Burger King", "amount": 1200},
    {"id": 3, "name": "Fresh Bites", "amount": 2500},
    {"id": 4, "name": "Dominos", "amount": 800},
    {"id": 5, "name": "Food Hub", "amount": 4000},
    {"id": 6, "name": "Tasty Kitchen", "amount": 1800}
]

# Commission calculation function
def calculate_fee(amount):

    if amount <= 1000:
        return amount * 0.05

    elif amount <= 2000:
        return amount * 0.10

    else:
        return amount * 0.15


# Calculate fee using map and lambda
restaurants_with_fees = list(
    map(
        lambda record: {
            **record,
            "fee": calculate_fee(record["amount"])
        },
        restaurants
    )
)

print("RESTAURANT COMMISSION DETAILS")
print("-" * 45)

for record in restaurants_with_fees:
    print(record)


# Filter records where fee exceeds Rs 100
audit_records = list(
    filter(
        lambda record: record["fee"] > 100,
        restaurants_with_fees
    )
)

print("\nAUDIT RECORDS (Fee above Rs 100)")
print("-" * 45)

for record in audit_records:
    print(record)


# Calculate total fee using reduce
total_fee = reduce(
    lambda total, record: total + record["fee"],
    restaurants_with_fees,
    0
)

print("\nTotal commission fee: Rs", round(total_fee, 2))
