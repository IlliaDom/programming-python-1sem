# Завдання 2. Розклад тижня
print("Tars Zaliznyuk, PZ-11")

schedule = {
    "Mon": ["Programming", "Discrete Math", "English"],
    "Tue": ["Programming", "Physics"],
    "Wed": ["Programming", "Discrete Math"],
    "Thu": ["Programming", "English"],
}


def count_subjects(week):
    """Return a dict: subject -> number of pairs per week."""
    counts = {}
    for subjects in week.values():
        for subject in subjects:
            counts[subject] = counts.get(subject, 0) + 1
    return counts


# Таблиця: день, кількість пар, предмети
print(f"{'Day':<5}{'Pairs':>5}  Subjects")
for day, subjects in schedule.items():
    print(f"{day:<5}{len(subjects):>5}  {', '.join(subjects)}")

total = 0
for subjects in schedule.values():
    total += len(subjects)
print(f"Pairs per week: {total}")

busiest_day = max(schedule, key=lambda day: len(schedule[day]))
print(f"Busiest day: {busiest_day} ({len(schedule[busiest_day])} pairs)")

# Множина різних предметів (sorted - щоб порядок виводу був стабільним)
all_subjects = set()
for subjects in schedule.values():
    all_subjects.update(subjects)
print(f"All subjects: {sorted(all_subjects)}, count: {len(all_subjects)}")

monday = set(schedule["Mon"])
wednesday = set(schedule["Wed"])
print(f"Mon and Wed: {sorted(monday & wednesday)}")
print(f"Mon but not Wed: {sorted(monday - wednesday)}")

counts = count_subjects(schedule)
print(f"Pairs per subject: {counts}")

# Рейтинг від найбільшої кількості пар до найменшої
ranking = sorted(counts.items(), key=lambda item: item[1], reverse=True)
print("Ranking:")
for place, (subject, pairs) in enumerate(ranking, start=1):
    print(f"{place}. {subject} - {pairs}")
