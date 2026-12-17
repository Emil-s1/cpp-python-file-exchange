from pathlib import Path

TASKS_FILE = Path("tasks.txt")
ANSWERS_FILE = Path("answers.txt")

def calculate_in_python(operation, a, b):
    if operation == "ADD":
        return a + b
    if operation == "SUB":
        return a - b
    if operation == "MUL":
        return a * b
    if operation == "DIV":
        return a / b
    if operation == "POW":
        return a ** b
    raise ValueError(f"Неизвестная операция: {operation}")

tasks = [line.split() for line in TASKS_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
answers = [line.strip() for line in ANSWERS_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]

print("\\nПРОВЕРКА РЕЗУЛЬТАТОВ")
print("-" * 58)

if len(tasks) != len(answers):
    raise SystemExit(f"Ошибка: заданий {len(tasks)}, ответов {len(answers)}")

all_ok = True
for index, (task, answer_text) in enumerate(zip(tasks, answers), start=1):
    operation, a_text, b_text = task
    expected = calculate_in_python(operation, float(a_text), float(b_text))
    actual = float(answer_text)
    ok = abs(expected - actual) < 1e-9
    all_ok = all_ok and ok
    status = "OK" if ok else "ОШИБКА"
    print(f"{index}. {' '.join(task):12} C++: {actual:.10g} | Python: {expected:.10g} | {status}")

print("-" * 58)
print("Все ответы совпадают!" if all_ok else "Обнаружены несовпадения.")
if not all_ok:
    raise SystemExit(1)
