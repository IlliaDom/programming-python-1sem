# Завдання 4. Тренажер усного рахунку
import math
import random
import sys
from datetime import datetime
from pathlib import Path

NAME = "Tars Zaliznyuk"
GROUP = "PZ-11"
YEAR = 2007  # рік народження
HISTORY_FILE = Path(__file__).resolve().parent / "results" / "history.csv"
HEADER = "# datetime;score;seconds"


def make_questions():
    """Return 5 (text, answer) pairs; answers come from math functions."""
    random.seed(YEAR)  # однакові приклади при кожному запуску
    root = random.randint(5, 20)
    number = random.randint(3, 7)
    divisor = random.randint(2, 9)
    first = divisor * random.randint(2, 9)
    second = divisor * random.randint(2, 9)
    total = random.randint(5, 10)
    chosen = random.randint(2, 4)
    percent = random.choice([5, 10, 15, 20, 25])
    amount = random.randrange(100, 501, 20)
    return [
        (f"sqrt({root * root})", math.isqrt(root * root)),
        (f"{number}!", math.factorial(number)),
        (f"gcd({first}, {second})", math.gcd(first, second)),
        (f"comb({total}, {chosen})", math.comb(total, chosen)),
        (f"{percent}% of {amount}", percent * amount // 100),
    ]


def ask(prompt):
    """Read an answer; return an int or None for non-numeric input."""
    try:
        text = input(prompt).strip()
    except EOFError:
        return None
    try:
        return int(text)
    except ValueError:
        return None


def save_attempt(started, score, seconds):
    """Append the attempt to the history file (header only for a new file)."""
    HISTORY_FILE.parent.mkdir(exist_ok=True)
    is_new = not HISTORY_FILE.exists()
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        if is_new:
            file.write(HEADER + "\n")
        file.write(f"{started:%Y-%m-%d %H:%M};{score};{seconds:.1f}\n")


def read_history():
    """Return a list of (datetime text, score, seconds) from the history file."""
    records = []
    with open(HISTORY_FILE, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(";")
            if len(parts) != 3:
                continue
            try:
                records.append((parts[0], int(parts[1]), float(parts[2])))
            except ValueError:
                continue
    return records


def main():
    """Run one attempt, save it and show the history."""
    print(f"{NAME}, {GROUP}")
    questions = make_questions()

    started = datetime.now()
    score = 0
    for number, (text, answer) in enumerate(questions, start=1):
        given = ask(f"{number}) {text} = ")
        if given == answer:
            score += 1
            print("   correct")
        else:
            print(f"   wrong, answer: {answer}")
    seconds = (datetime.now() - started).total_seconds()
    print(f"score: {score}/{len(questions)}, time: {seconds:.1f} s")

    try:
        save_attempt(started, score, seconds)
        records = read_history()
    except OSError as error:
        print(f"error: cannot use history file: {error}", file=sys.stderr)
        return 1
    # Найкраща спроба: більше балів, за рівних балів - менше часу
    best = max(records, key=lambda item: (item[1], -item[2]))
    print(f"attempts: {len(records)}, best: {best[1]}/{len(questions)} "
          f"in {best[2]:.1f} s ({best[0]})")
    return 0


sys.exit(main())
