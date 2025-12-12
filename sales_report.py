import csv

input_file = "sales.csv"
output_file = "daily_report.txt"

total_sales = 0
total_items = 0

with open(input_file, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total_sales += float(row["amount"])
        total_items += int(row["quantity"])

with open(output_file, "w") as outfile:
    outfile.write("=== Daily Artisan Sales Report ===\n")
    outfile.write(f"Total Items Sold: {total_items}\n")
    outfile.write(f"Total Sales: ${total_sales:.2f}\n")

print("Report generated:", output_file)
