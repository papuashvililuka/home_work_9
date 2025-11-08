# მომხმარებლისგან პროდუქტის მონაცემების მიღება
name = input("Enter the product name: ")
units_sold = int(input("Enter the number of units sold: "))
unit_price = float(input("Enter the unit price: "))

# ლექსიკონის (dictionary) შექმნა პროდუქტის ინფორმაციით
product = {
    'name': name,
    'units_sold': units_sold,
    'unit_price': unit_price
}

# ჯამური შემოსავლის გამოთვლა
total_revenue = product['units_sold'] * product['unit_price']

# საწყისი ინფორმაციის დაბეჭდვა
print(f"\nProduct Name: {product['name']}")
print(f"Total Revenue: {total_revenue}")

# ლექსიკონში ახალი ინფორმაციის (რეგიონის) დამატება
region = input("Enter the region: ")
product['region'] = region

# გაყიდული ერთეულების რაოდენობის განახლება
new_units_sold = int(input("Update units sold: "))
product['units_sold'] = new_units_sold

# განახლებული ლექსიკონის სრული ინფორმაციის დაბეჭდვა
print('\nUpdated product info:')
for key, value in product.items():
    print(f"{key}: {value}")

# განახლებული ჯამური შემოსავლის გამოთვლა და დაბეჭდვა
new_total_revenue = product['units_sold'] * product['unit_price']
print(f"New Total Revenue: {new_total_revenue}")
