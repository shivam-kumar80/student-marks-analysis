
import numpy as np
np.random.seed(42)
students = np.arange(1, 11)
math_marks = np.random.randint(0, 101, size= 10)
python_marks = np.random.randint(0, 101, size=10)
sql_marks = np.random.randint(0, 101, size=10)

marks_array = np.array([
    students,
    math_marks,
    python_marks,
    sql_marks
]).T

math = marks_array[:, 1]
python = marks_array[:, 2]
sql = marks_array[:, 3]

marks_only = marks_array[:, 1:]

print("\n------- Math Statistice --------")
print("Math Mean:", marks_array[:, 1].mean())
print("Math Median:", np.median(marks_array[:, 1]))
print("Math Std:", marks_array[:, 1].std())
print("Math Max", marks_array[:, 1].max())
print("Math min", marks_array[:, 1].min())


print("\n------- Python Statistice -------")
print("Python Mean:", marks_array[:, 2].mean())
print("Python Median:", np.median(marks_array[:, 2]))
print("Python Std:", marks_array[:, 2].std())
print("python Max:", marks_array[:, 2].max())
print("Python min:", marks_array[:, 2].min())


print("\n ------ SQL Statistics -------")

print("sql mean:", marks_array[:, 3].mean())
print("sql median:", np.median(marks_array[:, 3]))
print("sql std:", marks_array[:, 3].std())
print("sql max:", marks_array[:, 3].max())
print("sql min:", marks_array[:, 3].min())


print("\n------- Overall Statistice ------")

print("Subject Averages:", marks_only.mean(axis=0))
print("Overall Average:", marks_only.mean())
print("Highest Overall Mark:", marks_only.max())
print("Lowest Overall Mark:", marks_only.min())
print("Overall Standard Deviation:", marks_only.std())
print("Student   Math   Python   SQL")
for row in marks_array:
    print(f"{row[0]:<9}{row[1]:<7}{row[2]:<8}{row[3]}")
student_total = marks_only.sum(axis=1)
student_average = marks_only.mean(axis=1)
print("\nStudent   Math   Python   SQL   Total   Average")

for i, row in enumerate(marks_array):
    print(
        f"{row[0]:<9}"
        f"{row[1]:<7}"
        f"{row[2]:<8}"
        f"{row[3]:<6}"
        f"{student_total[i]:<8}"
        f"{student_average[i]:.2f}"
    )
top_index = np.argmax(student_average)

print("Total Marks of All Students:", student_total.sum())
print("Student Averages:", student_average)


print("\n======= TOP STUDENT ======")

print("Top_Index:", top_index)
print("Student ID:", marks_array[top_index, 0])
print("Top Average:", student_average[top_index])

sorted_index = np.argsort(student_average)[::-1]
top_3 = sorted_index[:3]
print("\n====== TOP 3 STUDENT =======")
for index in top_3:
    print(
        f"Student ID: {marks_array[index, 0]},"
        f"Average: {student_average[index]: .2f}"
    )
passed = (
    (math >= 40) & (python >= 40) & (sql >= 40)
)
failed = ~passed

print("\n====== STUDENT RESULT ======")

print("Student  Math  Python  SQL  Total  Average  Result")

for i, row in enumerate(marks_array):

    result = "PASS" if passed[i] else "FAIL"

    print(
        f"{row[0]:<9}"
        f"{row[1]:<6}"
        f"{row[2]:<8}"
        f"{row[3]:<6}"
        f"{student_total[i]:<7}"
        f"{student_average[i]:<9.2f}"
        f"{result}"
    )
pass_count = np.sum(passed)
fail_count = np.sum(failed)


print("\n======== SUMMARY ========")


print("Total Students:", len(students))
print("Passed Students:", pass_count)
print("Failed Students:", fail_count)