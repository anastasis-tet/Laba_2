from random import randint


numbers = []
for i in range(10):
    numbers.append(randint(1, 50))
numbers.sort()
print(numbers)


value = int(input())


low = 0
high = len(numbers) - 1
mid = len(numbers) // 2

while numbers[mid] != value and low <= high:
    if value > numbers[mid]:
        low = mid + 1
    else:
        high = mid - 1
    mid = (low + high) // 2

if low > high:
    print('No value')
else:
    print('ID =', mid)