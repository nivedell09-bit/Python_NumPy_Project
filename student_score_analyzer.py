import numpy as np

scores = np.random.randint(0, 101, size=(30, 5))

print("Student Scores:")
print(scores)

student_avg = scores.mean(axis=1)

print("\nStudent Averages:")
print(student_avg)

top_student = np.argmax(student_avg)

print("\nHighest Scoring Student Index:", top_student)
print("Highest Average Score:", student_avg[top_student])

lowest_student = np.argmin(student_avg)

print("\nLowest Scoring Student Index:", lowest_student)
print("Lowest Average Score:", student_avg[lowest_student])

above_75 = np.sum(np.all(scores > 75, axis=1))

print("\nStudents scoring above 75 in ALL subjects:", above_75)

# Normalize scores between 0 and 1
normalized = (scores - scores.min()) / (scores.max() - scores.min())

print("\nNormalized Scores:")
print(normalized)

# Final Summary
class_average = student_avg.mean()

pass_rate = (np.sum(student_avg >= 50) / len(student_avg)) * 100

print("\n===== SUMMARY =====")
print("Class Average:", round(class_average, 2))
print("Top Student Index:", top_student)
print("Pass Rate:", round(pass_rate, 2), "%")
