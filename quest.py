numbers = [10, 20, 30]
total = 100

for number in numbers:
    total = total - number
    if total < 60:
        total = total + 5

print(total)