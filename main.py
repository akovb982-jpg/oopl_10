import os
from student import Student
from visitors import (TeacherVisitor, ScholarshipVisitor,
                      HelpVisitor, PayHostelVisitor, PayCanteenVisitor)


def parse_and_simulate(filename):
    print(f"\nОбробка файлу: {filename}")

    if not os.path.exists(filename):
        print("Файл не знайдено")
        return

    with open(filename, 'r', encoding='utf-8') as f:
        lines = [l.strip() for l in f if l.strip()]

    direction = lines[0]
    credits_needed = int(lines[1])
    money = float(lines[2])

    student = Student(direction, credits_needed, money)

    print(f"Напрям навчання: {direction}")
    print(f"Потрібно кредитів: {credits_needed}")
    print(f"Початкова сума: {money:.0f} грн")

    for line in lines[3:]:
        parts = line.split()
        action = parts[0]
        sub = parts[1] if len(parts) > 1 else ""
        amount = int(parts[2]) if len(parts) > 2 else 0

        if action == "teach":
            visitor = TeacherVisitor(sub, amount)
        elif action == "obtain" and sub == "scholarship":
            visitor = ScholarshipVisitor(amount)
        elif action == "obtain" and sub == "help":
            visitor = HelpVisitor(amount)
        elif action == "pay" and sub == "hostel":
            visitor = PayHostelVisitor(amount)
        elif action == "pay" and sub == "canteen":
            visitor = PayCanteenVisitor(amount)
        else:
            continue

        student.accept(visitor)

        if student.expelled:
            break

    print(f"\nПідсумок:")
    print(f"{student}")

    if student.expelled:
        print(f"Причина відрахування: {student.expel_reason}")
        print("Результат: студент не отримає диплом")
    elif student.credits >= student.credits_needed:
        print("Результат: студент отримує диплом")
    else:
        print(f"Не вистачає кредитів: {student.credits_needed - student.credits}")
        print("Результат: студент не отримає диплом через недостатню кількість кредитів")


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    for i in range(1, 3):
        parse_and_simulate(os.path.join(base, f"input0{i}.txt"))
