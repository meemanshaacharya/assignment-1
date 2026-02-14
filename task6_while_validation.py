"""Accept subject marks only between 0 and 100.
Re-prompt until valid input is entered.
"""

while True:
    subject_marks = int(input("Enter Subject Marks (0-100)"))
    if subject_marks > 0 and subject_marks < 100:
        print("Valid Input!")
        break
    else:
        print("Invalid Input!")


# Why is validation better handled with while loops than for loops?
# Validation is better handled with while loops than for loops because we don't know how many attempts the user will take, so while
# works best in this situations where we don't know the number of iterations.While For loops are used until a condition is met.
