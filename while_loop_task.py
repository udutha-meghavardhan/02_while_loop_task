# Print sum of even,odd , prime digits in a number 

# Num = 23456
num = 23456
even_sum = 0
odd_sum = 0
prime_sum = 0

while num > 0:
    digit = num % 10

    if digit % 2 == 0:
        even_sum += digit
    else:
        odd_sum += digit

    if digit > 1:
        is_prime = True
        i = 2
        while i <= digit // 2:
            if digit % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            prime_sum += digit

    num //= 10

print(even_sum)
print(odd_sum)
print(prime_sum)
