# Assignment 4, Question 49
# Import a student marks module

from student_marks import average_marks, total_marks

marks = [82, 91, 76, 87, 89]
print("Mock practical marks:", marks)
print("Total:", total_marks(marks))
print(f"Average: {average_marks(marks):.2f}")
