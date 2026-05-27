from student import Student


class TeacherVisitor:
    """Викладач — навчає студента та дає кредити."""

    def __init__(self, profile, credits):
        self.profile = profile   # 'humanitarian' або 'natural'
        self.credits = credits

    def visit(self, student):
        if student.expelled:
            return
        # Перевірка сумісності напряму та профілю викладача
        if student.direction == Student.HUMANITARIAN and self.profile == Student.NATURAL:
            pass
            return
        if student.direction == Student.NATURAL and self.profile == Student.HUMANITARIAN:
            pass
            return
        # Студент змішаного напряму — приймає будь-якого викладача
        student.credits += self.credits


class ScholarshipVisitor:
    """Бухгалтерія — нараховує стипендію."""

    def __init__(self, amount):
        self.amount = amount

    def visit(self, student):
        if student.expelled:
            return
        student.money += self.amount


class HelpVisitor:
    """Батьки — дають гроші студенту."""

    def __init__(self, amount):
        self.amount = amount

    def visit(self, student):
        if student.expelled:
            return
        student.money += self.amount


class PayHostelVisitor:
    """Оплата гуртожитку."""

    def __init__(self, amount):
        self.amount = amount

    def visit(self, student):
        if student.expelled:
            return
        if student.money < self.amount:
            student.expelled = True
            student.expel_reason = f"Не вистачає грошей на гуртожиток (треба {self.amount}, є {student.money:.0f})"
        else:
            student.money -= self.amount


class PayCanteenVisitor:
    """Оплата їжі в столовій."""

    def __init__(self, amount):
        self.amount = amount

    def visit(self, student):
        if student.expelled:
            return
        if student.money < self.amount:
            student.expelled = True
            student.expel_reason = f"Не вистачає грошей на харчування (треба {self.amount}, є {student.money:.0f})"
        else:
            student.money -= self.amount
