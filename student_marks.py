"""Mark totals and averages for Q49."""


def total_marks(marks):
    return sum(marks)


def average_marks(marks):
    if not marks:
        raise ValueError("provide at least one mark")
    return total_marks(marks) / len(marks)
