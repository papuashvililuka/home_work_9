# პროდუქტების საწყისი სია
products = ['keyboard', 'mouse', 'monitor', 'speaker', 'webcamera']

# --- სიის ელემენტებზე წვდომა ---
print(f"პირველი პროდუქტი: {products[0]}")
print(f"ბოლო პროდუქტი: {products[-1]}")

# --- სიის მოდიფიკაცია ---
# სიის ბოლოში ახალი ელემენტის დამატება
products.append('mousepad')

# Remove a specific item from the list
# სიიდან კონკრეტული ელემენტის წაშლა
products.remove('speaker')

# --- ციკლი და ტრანსფორმაცია ---
print('\nპროდუქტები მაღალ რეგისტრში:')
for item in products:
    print(item.upper())

# --- ინფორმაცია სიის შესახებ და მისი ნაწილის აღება ---
# სიაში არსებული ელემენტების რაოდენობის მიღება
print(f"\nპროდუქტების ჯამური რაოდენობა: {len(products)}")

# სიის ნაწილის ("slice") აღება (პირველი 3 ელემენტი)
print(f'პირველი 3 პროდუქტი: {products[:3]}')

# --- სიის დალაგება ---
# სიის დალაგება ანბანის მიხედვით (ადგილზევე)
products.sort()
print(f'\nდალაგებული პროდუქტები: {products}')