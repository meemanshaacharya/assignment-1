"""Create a student performance score:
● Input: assignment score, lab score, exam score
● Use weighted formula to compute final score
Display result with proper formatting."""

# For this, The total marks is calculated by combining the weightened marks of exam score and practical(lab & assignment)
student_name = input("Enter Student Name: ")
exam_score = int(input("Enter exam score out of 100: "))
assignment_score = int(input("Enter assignment score out of 100: "))
lab_score = int(input("Enter lab score out of 100: "))
final_score = (0.50*exam_score+0.25*assignment_score+0.25*lab_score)
print("\n*********************************Result***************************************")
print(
    f"Exam Score: {exam_score} \nAssignment Score: {assignment_score} \nLab Score: {lab_score}")
print(f"Final Score: {round(final_score)}/100")

# 1. Why is operator precedence critical in scientific or financial software?
# Operator precedence determines the order in which operation is performed in a given expression. As higher precedence operator
# is given first priority like division and multiplication then addition and subtraction. The small error during calculation in
# scientific or financial can lead to wrong results resulting in dangerous outcome which can affect whole population.

# 2. How could floating-point precision errors affect real-world applications?
# Computers can't store all decimal numbers, so number is stored approximately, so during calculation this small roundup can result
# to different or incorrect result.For Example,In medical field, a tiny error in drug dosage can affect patient safety.
