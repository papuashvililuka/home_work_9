import csv
import os
from collections import defaultdict

# --- კონფიგურაცია ---
FILE_NAME = "sales.csv"
HEADER = ["date", "product", "region", "units_sold", "unit_price"]
SALES_DATA_RAW = [
    ["2025-10-01", "Keyboard", "North", 5, 20.0],
    ["2025-10-01", "Mouse", "South", 10, 15.0],
    ["2025-10-02", "Keyboard", "South", 3, 21.0],
    ["2025-10-02", "Monitor", "North", 2, 150.0],
    ["2025-10-03", "Mouse", "North", 8, 14.5],
]

# --- ფაილური ოპერაციები ---

def create_sales_csv(file_path, header, data):
    """📁 ქმნის sales.csv ფაილს ნიმუშის მონაცემებით."""
    try:
        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(data)
        print(f"✅ '{file_path}' წარმატებით შეიქმნა!\n")
    except IOError as e:
        print(f"❌ ფაილის შექმნის შეცდომა: {e}")
        exit()

def read_sales_data(file_path):
    """📖 კითხულობს და ამუშავებს გაყიდვების მონაცემებს CSV ფაილიდან."""
    if not os.path.exists(file_path):
        print(f"❌ შეცდომა: '{file_path}' ფაილი არ მოიძებნა.")
        return []
        
    sales_data = []
    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    row["units_sold"] = int(row["units_sold"])
                    row["unit_price"] = float(row["unit_price"])
                    sales_data.append(row)
                except (ValueError, KeyError) as e:
                    print(f"⚠️ არასწორი ფორმატის მქონე რიგის გამოტოვება: {row} ({e})")
    except IOError as e:
        print(f"❌ ფაილის წაკითხვის შეცდომა: {e}")
    return sales_data

# --- ანალიზის ფუნქციები ---

def calculate_product_sales(data):
    """📦 ითვლის თითოეული პროდუქტისთვის გაყიდული ერთეულების ჯამს."""
    product_sales = defaultdict(int)
    for sale in data:
        product_sales[sale["product"]] += sale["units_sold"]
    return product_sales

def calculate_average_prices(data):
    """💰 ითვლის საშუალო ერთეულის ფასს რეგიონის მიხედვით."""
    region_prices = defaultdict(float)
    region_counts = defaultdict(int)
    for sale in data:
        region = sale["region"]
        region_prices[region] += sale["unit_price"]
        region_counts[region] += 1
    
    avg_prices = {
        region: region_prices[region] / count
        for region, count in region_counts.items()
    }
    return avg_prices

def find_most_popular_product(product_sales):
    """🏆 პოულობს ყველაზე მეტად გაყიდვად პროდუქტს."""
    if not product_sales:
        return "N/A", 0
    most_popular = max(product_sales, key=product_sales.get)
    return most_popular, product_sales[most_popular]

def calculate_region_revenue(data):
    """💵 ითვლის მთლიან შემოსავალს რეგიონის მიხედვით."""
    region_revenue = defaultdict(float)
    for sale in data:
        revenue = sale["units_sold"] * sale["unit_price"]
        region_revenue[sale["region"]] += revenue
    return region_revenue

# --- ჩვენების ფუნქციები ---

def print_header(title):
    """📄 ბეჭდავს ფორმატირებულ სათაურს."""
    print("-" * 40)
    print(f"{title:^40}")
    print("-" * 40)

def print_dict(data, title, value_format="{:d}"):
    """🖨️ ბეჭდავს ლექსიკონს სათაურით."""
    print(f"\n{title}:")
    if not data:
        print("  მონაცემები არ არის.")
        return
    for key, value in data.items():
        print(f"  - {key:<10}: {value_format.format(value)}")

# --- მთავარი შესრულება ---

def main():
    """▶️ მთავარი ფუნქცია, რომელიც უშვებს გაყიდვების ანალიზს."""
    create_sales_csv(FILE_NAME, HEADER, SALES_DATA_RAW)
    sales_data = read_sales_data(FILE_NAME)

    if not sales_data:
        print("გასაანალიზებელი მონაცემები არ არის. პროგრამა წყვეტს მუშაობას.")
        return

    print_header("📊 გაყიდვების ანალიზის ანგარიში 📊")

    # 1. თითოეული პროდუქტისთვის გაყიდული ერთეულების ჯამი
    product_sales = calculate_product_sales(sales_data)
    print_dict(product_sales, "📦 გაყიდული ერთეულების ჯამი პროდუქტის მიხედვით")

    # 2. საშუალო ერთეულის ფასი რეგიონის მიხედვით
    avg_prices = calculate_average_prices(sales_data)
    print_dict(avg_prices, "💰 საშუალო ფასი რეგიონის მიხედვით", value_format="${:.2f}")

    # 3. ყველაზე პოპულარული პროდუქტი
    popular_product, units_sold = find_most_popular_product(product_sales)
    print(f"\n🏆 ყველაზე პოპულარული პროდუქტი: {popular_product} ({units_sold} ერთეული)")

    # 4. მთლიანი შემოსავალი რეგიონის მიხედვით
    region_revenue = calculate_region_revenue(sales_data)
    print_dict(region_revenue, "💵 მთლიანი შემოსავალი რეგიონის მიხედვით", value_format="${:.2f}")

    # 5. კონკრეტული ფილტრები
    print("\n" + "-"*40)
    print("🔍 კონკრეტული მოთხოვნები:")
    keyboard_north = sum(s["units_sold"] for s in sales_data if s["product"] == "Keyboard" and s["region"] == "North")
    mouse_south = sum(s["units_sold"] for s in sales_data if s["product"] == "Mouse" and s["region"] == "South")
    print(f"  - კლავიატურის გაყიდული ერთეულები ჩრდილოეთში: {keyboard_north}")
    print(f"  - მაუსის გაყიდული ერთეულები სამხრეთში: {mouse_south}")
    print("-" * 40)


if __name__ == "__main__":
    main()
