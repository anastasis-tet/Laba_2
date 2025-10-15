list_of_prime_numbers = []
limit = 100
for num in range(2, limit + 1):
    divisor_count = 0
    for divider in range(1, num + 1):
        if num % divider == 0:
            divisor_count += 1
    if divisor_count == 2:
        list_of_prime_numbers.append(num)
print("Простые числа до 100:\n", list_of_prime_numbers)