"""Create reusable functions for:
● Calculating average marks
● Determining grade
● Formatting output
The main program should call these functions, not duplicate logic.
"""


def average_marks(subject1, subject2, subject3):
    return (subject1+subject2+subject3)/3


def grade_calculation(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'A-'
    elif average >= 70:
        return 'B'
    elif average >= 60:
        return 'B-'
    elif average >= 50:
        return 'C'
    elif average >= 40:
        return 'C-'
    elif average >= 30:
        return 'D'
    else:
        return 'NG'


def ouput_format(average, grade):
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


def main():
    subject1 = int(input("Enter marks for first subject: "))
    subject2 = int(input("Enter marks for second subject: "))
    subject3 = int(input("Enter marks for third subject: "))
    average = average_marks(subject1, subject2, subject3)
    grade = grade_calculation(average)
    ouput_format(average, grade)


main()

# Why is returning values better than printing inside functions?
# Returning values is better than printing inside function because the returned value can used anywhere. The retuened value
# can be paased  other functions, easily modified and compare.
