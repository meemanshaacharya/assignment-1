"""Build an academic decision system:
● Input: attendance %, total marks
● Decide eligibility and grade
Create a scholarship eligibility checker:
● Conditions based on CGPA, income, and attendance"""
attendence_percentage = float(input("Enter Attendence Percentage: "))
total_marks = int(input("Enter Total Marks: "))
cgpa = (total_marks/100)*4
monthly_income = int(input("Enter Monthly Income: "))

# eligibility and grade
if attendence_percentage >= 75:
    if total_marks >= 90:
        grade = "A"
    elif total_marks >= 80:
        grade = "A-"
    elif total_marks >= 70:
        grade = "B"
    elif total_marks >= 60:
        grade = "B-"
    elif total_marks >= 50:
        grade = "C"
    elif total_marks >= 40:
        grade = "C-"
    elif total_marks >= 30:
        grade = "D"
    else:
        grade = "NG"
    print(f"Eligible for grading, Final Grade is {grade}.")

else:
    print("Not Eligible for grading (attendence below 75)")

print(f"CGPA: {cgpa:.2f}")
# scholarship eligibility
if cgpa >= 3.5 and attendence_percentage >= 75 and monthly_income <= 20000:
    print("Eligible for Scholarship.")

else:
    print("Not Eligible for Scholarship.")
