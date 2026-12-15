import csv

# Read CSV file
with open("Products.csv", "r") as file:
    data = csv.DictReader(file)

    total_rows = 0
    above_500 = 0
    total_price = 0
    total_quantity = 0

    category = input("Enter category: ")

    print("\nProduct Details:")

    for row in data:
        print(row["ProductName"], row["Category"],
              row["Price"], row["Quantity"])

        total_rows += 1

        price = float(row["Price"])
        quantity = int(row["Quantity"])

        total_price += price
        total_quantity += quantity

        if price > 500:
            above_500 += 1

        if row["Category"].lower() == category.lower():
            print("Matching Product:", row["ProductName"])

    average = total_price / total_rows

    print("\nTotal Rows:", total_rows)
    print("Products Above 500:", above_500)
    print("Average Price:", average)
    print("Total Quantity:", total_quantity)