# Завдання 5. Дільники та прості числа
print("Ivan Petrenko, PZ-11")

d = 14  # день народження
c = 8   # кількість літер у прізвищі
n = d * c
print(f"n = {d} * {c} = {n}")

# Усі дільники n
divisors_count = 0
divisors_sum = 0
print("Divisors:", end="")
for i in range(1, n + 1):
    if n % i == 0:
        print(f" {i}", end="")
        divisors_count += 1
        divisors_sum += i
print()
print(f"Divisors count: {divisors_count}, sum: {divisors_sum}")

# Чи є n простим (for + break + else)
if n < 2:
    print(f"{n} is not prime")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print(f"{n} is not prime")
            break
    else:
        print(f"{n} is prime")

# Усі прості числа від 2 до n
primes_count = 0
print(f"Primes up to {n}:", end="")
for candidate in range(2, n + 1):
    for i in range(2, int(candidate ** 0.5) + 1):
        if candidate % i == 0:
            break
    else:
        print(f" {candidate}", end="")
        primes_count += 1
print()
print(f"Primes count: {primes_count}")
