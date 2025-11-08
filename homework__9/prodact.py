# ფაილში ჩაწერა
with open('product.txt', 'w') as file:
    file.write('Keyboard\n')
    file.write('Mouse\n')
    file.write('Monitor\n')
    file.write('Speaker\n')
    file.write('Webcamera\n')
    file.write('Mousepad\n')

# ფაილის კითხვა და ბეჭდვა
print('Product list:')
with open('product.txt', 'r') as file:
    lines = file.readlines()

for line in lines:
    print(line.strip())  # .strip() აშორებს ზედმეტ ხაზის გადატანას
