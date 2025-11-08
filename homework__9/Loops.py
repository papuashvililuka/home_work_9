# 1. სია
numbers = list(range(1, 11))

# 2. ყველა რიცხვი
print("All numbers:")
for n in numbers:
    print(n)

# 3. მხოლოდ ლუწები
print("\nEven numbers:")
for n in numbers:
    if n % 2 == 0:
        print(n)

# 4. while ციკლი
print("\nCounting with while loop:")
i = 1
total = 0
while i <= 5:
    print(i)
    total += i
    i += 1

# 5. ჯამი
print(f"\nTotal sum: {total}")

# 6. მხოლოდ ლუწები
print("\nEven numbers with while loop:")
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i)
    i += 1