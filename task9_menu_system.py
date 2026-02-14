"""Build a menu-driven student utility system:
1. Enter student details
2. Enter marks
3. View result summary
4. Exit
Use:
● Variables
● Input & casting
● Branching
● Loops
● Functions
● Strings
"""


roll = []
student_name = []
marks = []
n = 0


def student_details():
    global n
    n = int(input("Enter number of students: "))
    for i in range(n):
        roll.append(int(input("Enter Student Roll Number: ")))
        student_name.append(input("Enter Student Name: "))
    print("Student Details entered Successfully!\n")


def total_marks():
    if n == 0:
        print("Enter student details first!\n")
        return

    for i in range(n):
        marks.append(int(input("Enter Student Marks: ")))
    print("Marks entered Successfully!\n")


def result():
    print("\n--- Result Summary ---")
    for i in range(n):
        print("Roll:", roll[i],
              "| Name:", student_name[i],
              "| Marks:", marks[i])


def main():
    while True:
        print("\n1. Enter student details")
        print("2. Enter marks")
        print("3. View result summary")
        print("4. Exit")

        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            student_details()
        elif choice == 2:
            total_marks()
        elif choice == 3:
            result()
        elif choice == 4:
            exit()
            break
        else:
            print("Invalid Input!")


main()

# What changes would be required to convert this into a web application?
# To convert this into a web application, the process of taking input from user i.e input() and printing output i.e. print()
# can be done with help of html and css. The  data must saved in database.
