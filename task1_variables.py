"""Model a student entity using variables:
● Full name
● Age
● CGPA
● Current semester
● Enrollment status
Print each value along with its data type.
Reassign one variable to a different type and observe the change."""
full_name = "Ram Adhikari"
age = 18
cgpa = 4.0
# current_semester = "3rd Semester"
# Current Semester: 3rd Semester and Type: <class 'str'>
current_semester = 3
#Current Semester: 3 and Type: <class 'int'>
#This shows that we don't need to declare variables type before running python, since its type is decided at runtime.
enrollment_status = True
print(f"Full Name: {full_name} and Type: {type(full_name)}")
print(f"Age: {age} and Type: {type(age)}")
print(f"CGPA: {cgpa} and Type: {type(cgpa)}")
print(
    f"Current Semester: {current_semester} and Type: {type(current_semester)}")
print(
    f"Enrollment Status: {enrollment_status} and Type: {type(enrollment_status)}")

#How does Python’s dynamic typing influence memory allocation and runtime behavior?
#Since, in python we don't need to declare datatype beforehand, but at the run time. The variablein python is just a reference
#to an object in a memory. Variables can change type as well. so, memory allocation and type checking happens at the run time.

#Why is strict type enforcement preferred in system-level software but not in scripting languages?
#In system-level software, variable type needs to be declared beforehand, which makes easier to detect errors at the compile time.
#also predict the memory usage beforehane as the memory is limited and system can crash with small error.
#But not in scripting language, for flexibility and faster development.

