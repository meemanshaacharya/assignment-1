"""Create a basic financial calculator:
● Input: monthly income, monthly expenses
● Output: savings or deficit
Show what happens if numeric input is used without type casting.
Reasoning Questions
1. Why does Python delay type errors until runtime, unlike compiled languages?
2. How could unvalidated user input compromise real-world systems (e.g., billing,
voting)?"""
# Before type casting
"""monthly_income = input("Enter Your Monthly Income: ")
monthly_expence = input("Enter Your Monthly Expenses: ")
monthly_saving = monthly_income-monthly_expence"""
# After type casting
monthly_income = int(input("Enter Your Monthly Income: "))
monthly_expence = int(input("Enter Your Monthly Expenses: "))
monthly_saving = monthly_income-monthly_expence
print("Monthly Income: ", monthly_income)
print("Monthly Expence: ", monthly_expence)
print("Monthly Saving: ", monthly_saving)
# If numeric input is used without typecasting, TypeError occurs i.e. TypeError: unsupported operand type(s)
# for -: 'str' and 'str', since python treat the input values as string, so need to be changed to integer type.

#Why does Python delay type errors until runtime, unlike compiled languages?
#Python is dynamically typed i.e. the datatype of variables is declared at the runtime, since the datatype checking happens at
#the runtime rather while compiling and variables can change datatype aswell so, Python delay type errors until runtime.

#How could unvalidated user input compromise real-world systems (e.g., billing,voting)?
#As unvalidated users can enter false and incorrect data, manipulate the data and hence manipulate system behaviour.
# This can cause fradulent and incorrect billing, wrong voters count comprising the transparency of the data.

