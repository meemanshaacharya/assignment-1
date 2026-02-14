"""Create a marks analyzer:
● Input marks for n subjects
● Output total, average, highest, lowest"""
subject_mark = []
num_of_subjects = int(input("Enter number of subjects: "))

for i in range(num_of_subjects):
    mark = int(input(f"Enter marks for subject {i+1}: "))
    subject_mark.append(mark)

total = sum(subject_mark)
average = total / num_of_subjects
highest = max(subject_mark)
lowest = min(subject_mark)

print(f"Total marks: {total}")
print(f"Average marks: {average}")
print(f"Highest marks: {highest}")
print(f"Lowest marks: {lowest}")
