class Student:
    """Клас студента університету."""

    HUMANITARIAN = "humanitarian"
    NATURAL = "natural"
    MIXED = "mixed"

    def __init__(self, direction, credits_needed, money):
        self.direction = direction
        self.credits_needed = credits_needed
        self.money = money
        self.credits = 0
        self.expelled = False
        self.expel_reason = ""

    def accept(self, visitor):
        visitor.visit(self)

    def __str__(self):
        status = "відраховано" if self.expelled else "навчається"
        return (f"Студент [{self.direction}] | "
                f"Кредити: {self.credits}/{self.credits_needed} | "
                f"Гроші: {self.money:.0f} грн | "
                f"Статус: {status}")
