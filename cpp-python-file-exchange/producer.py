from pathlib import Path

TASKS_FILE = Path("tasks.txt")

tasks = [
    "ADD 12 8",
    "SUB 25 9",
    "MUL 7 6",
    "DIV 22 7",
    "POW 2 10",
]

TASKS_FILE.write_text("\n".join(tasks) + "\n", encoding="utf-8")
print(f"Создан файл {TASKS_FILE}:")
for task in tasks:
    print("  ", task)
