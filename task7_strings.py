"""Analyze a user-entered sentence:
● Count vowels, consonants, digits, spaces
● Convert case and remove extra spaces
"""
sentence = input("Enter any strings")
vowels = "aeiou"
digits = "0123456789"
consonants = "qwrtypsdfghjklzxcvbnm"
all_caps = sentence.upper()
all_lower = sentence.lower()
new_splitted = all_lower.split()
new_sentence = " ".join(new_splitted)
vowels_count = digit_count = consonants_count = space_count = special_count = 0
for char in all_lower:
    if char in vowels:
        vowels_count = vowels_count+1
    elif char == ' ':
        space_count = space_count+1
    elif char in digits:
        digit_count = digit_count+1
    elif char in consonants:
        consonants_count = consonants_count+1
    else:
        special_count = special_count+1
print(f"Uppercase :{all_caps}")
print(f"Lowercase: {all_lower}")
print(f"New Sentence(Without extra space): {new_sentence}")
print(f"Vowels Count: {vowels_count}")
print(f"Space Count: {space_count}")
print(f"Digit Count: {digit_count}")
print(f"Consonants Count: {consonants_count}")

# Why is string processing critical in cybersecurity and NLP?
# Since, string can be username and passwords, therefore, it needs to be processed properly to avoid any vulnerabilities
# and exploitation of the user data. It's critical in cybersecurity and NLP to prevent security problems and protect user data.

# How can improper string handling introduce vulnerabilities?
# If the given user's input is not processed properly then hackers can take the benefit, i.e. unathorized access as well as
# the informations of user can be leaked.
