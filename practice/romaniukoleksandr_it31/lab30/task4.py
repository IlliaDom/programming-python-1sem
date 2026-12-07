import random
import math
from datetime import datetime
from pathlib import Path

print("Oleksandr Romaniuk, IT-31")

YEAR = 2008
random.seed(YEAR)

root = random.randint(5, 20)
number = root ** 2

factorial_number = random.randint(3, 6)

a = random.randint(12, 100)
b = random.randint(12, 100)

n = random.randint(5, 10)
k = random.randint(2, n - 1)

percent = random.choice([5, 10, 15, 20, 25, 50])
amount = random.randint(5, 20) * 20

questions = [
    (f"sqrt({number})", math.isqrt(number)),
    (f"{factorial_number}!", math.factorial(factorial_number)),
    (f"gcd({a}, {b})", math.gcd(a, b)),
    (f"comb({n}, {k})", math.comb(n, k)),
    (f"{percent}% of {amount}", percent * amount // 100)
]

score = 0

start_time = datetime.now()

for index, (question, correct_answer) in enumerate(questions, start=1):
    answer = input(f"{index}) {question} = ")

    try:
        if int(answer) == correct_answer:
            print("   correct")
            score += 1
        else:
            print(f"   wrong, answer: {correct_answer}")

    except ValueError:
        print(f"   wrong, answer: {correct_answer}")

end_time = datetime.now()
seconds = (end_time - start_time).total_seconds()

print(f"score: {score}/5, time: {seconds:.1f} s")

script_directory = Path(__file__).resolve().parent
results_directory = script_directory / "results"
results_directory.mkdir(exist_ok=True)

history_file = results_directory / "history.csv"

attempt_date = end_time.strftime("%Y-%m-%d %H:%M")

if not history_file.exists():
    with open(history_file, "w", encoding="utf-8") as file:
        file.write("# datetime;score;seconds\n")

with open(history_file, "a", encoding="utf-8") as file:
    file.write(f"{attempt_date};{score};{seconds:.1f}\n")

attempts = []

with open(history_file, "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith("#") or not line.strip():
            continue

        date, points, duration = line.strip().split(";")

        attempts.append((
            date,
            int(points),
            float(duration)
        ))

best = attempts[0]

for attempt in attempts[1:]:
    if attempt[1] > best[1]:
        best = attempt
    elif attempt[1] == best[1] and attempt[2] < best[2]:
        best = attempt

print(
    f"attempts: {len(attempts)}, "
    f"best: {best[1]}/5 in {best[2]:.1f} s "
    f"({best[0]})"
)