
# Task 2: Food Delivery Record Cleaning

# Raw restaurant names
restaurants = [
    "  pizza palace ",
    "BURGER KING",
    "  fresh bites  ",
    "",
    "12345",
    "dominos",
    "  THE FOOD HUB ",
    "   ",
    "tasty kitchen",
    "SOUTH INDIAN CAFE"
]

# Associated amount strings
amounts = [
    "Rs 150",
    "200.50",
    "Rs 350",
    "450",
    "Rs 120",
    "275.75",
    "Rs 500",
    "300",
    "Rs 180",
    "225"
]

cleaned_restaurants = []
skipped = 0
running_total = 0.0

print("CLEANING RESTAURANT RECORDS")
print("-" * 40)

for restaurant in restaurants:

    restaurant = restaurant.strip()

    if restaurant == "" or restaurant.isdigit():
        print("Skipped:", repr(restaurant))
        skipped += 1

    else:
        clean_name = restaurant.replace("  ", " ").title()
        cleaned_restaurants.append(clean_name)
        print("Valid:", clean_name)

print("\nPROCESSING AMOUNTS")
print("-" * 40)

for amount in amounts:

    amount = amount.replace("Rs", "").strip()
    amount = float(amount)

    running_total += amount

    print("Amount:", amount, "| Running total:", running_total)

print("\nFINAL SUMMARY")
print("-" * 40)

print("Total valid records:", len(cleaned_restaurants))
print("Total skipped records:", skipped)
print("Running total amount: Rs", round(running_total, 2))
