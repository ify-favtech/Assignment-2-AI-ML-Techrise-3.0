""" Exercise 3 -- Students Performance Ranking system.
Topics : Functions . List . Nested Loops. If statements.
Create these functions:
. Calculate_average(scores_list)_returns average of a list scores.
. get_grade(average) - returns letter grade + remark using if-elif
. rank_students(student_data) - where students_data is a list of tupes(name,[score1,score2, score3, score4]).

The ranking function should:
. Calculate average and grade for each student
. Sort sudents by average(decending) using nesteddloops(no build-in sort)
.Print a ranked table with position, name, average, and grade.""" 


student_data = [
    ("Ifechukwu",  [82, 68, 91, 77]),
    ("Nmesoma",    [59, 63, 57, 64]),
    ("Chibuike",   [45, 36, 53, 47]),
    ("Chiamaka",   [90, 85, 89, 92]),
    ("Nzubechi",   [62, 61, 59, 65]),
    ("Chukuwudalu",[70, 74, 66, 74]),
    ("Obiefuna",   [51, 48, 43, 49]),
]
def calculate_average(scores_list):
    return sum(scores_list)/len(scores_list)

#function to sort list
def sort(any_list):
    n = len(any_list)
    for i in range(n - 1):
        max_index = i
        for j in range(i + 1, n):
            if any_list[j] > any_list[max_index]:
                max_index = j
        any_list[i], any_list[max_index] = any_list[max_index], any_list[i]
    return any_list

#function to get_grade according to average
def get_grade(average):
    if average >= 70:
        return "A, Excellent!"
    elif average >= 60 and average <= 69:
        return "B, Very Good!" 
    elif average >= 50 and average <= 59:
        return "C, Good"
    elif average >= 40 and average <= 45:
        return "D, Pass"
    else:
        return "F, Fail"
    
#overall ranking function
def rank_students(student_data):
    average_list = []
    dict_name_score ={}
    for data in student_data:
        dict_name_score[calculate_average(data[1])]= data[0]
        average = calculate_average(data[1])
        average_list.append(average)
    print(dict_name_score)
    sorted_average_list = sort(average_list)
    for average in average_list:
        my_index =  sorted_average_list.index(average)
        position = my_index + 1
        print(f"{position:<6}{dict_name_score[average]:<14}{average:>8.2f}  {get_grade(average):^7}")
        
#Calling rank_students
rank_students(student_data)






"""Exercise 6 — Multiplication Table & Pattern Generator
Topics: Functions · Nested Loops · If statements

Write a function `print_pattern_table(n)` that:
- Prints multiplication tables from 1 to n.
- Uses nested loops.
- Highlights (with *) all multiples of 3, 5, and 7 using if conditions.
- Also prints a visual pattern (e.g., triangle or square) based on n.

In main code, generate patterns for n = 10 and n = 15.
"""

def print_pattern_table(n):

    print("\nMULTIPLICATION TABLES FROM 1 TO", n)
    print("-" * 40)
    for i in range(1, n + 1):
        print("\nTable of", i)

        for j in range(1, 11):

            result = i * j
            if result % 3 == 0 or result % 5 == 0 or result % 7 == 0:
                print(i, "x", j, "=", str(result) + " *")
            else:
                print(i, "x", j, "=", result)

    print("\nTRIANGLE PATTERN")
    print("-" * 40)

    for row in range(1, n + 1):
        for col in range(row):
            print("*", end=" ")
        print()

print_pattern_table(10)
print("\n" + "=" * 50)
print_pattern_table(15)





"""Exercise 1 — Advanced Name Cipher System
Topics: Functions · Strings · Loops · If-elif-else

Create a function `encrypt_name(full_name, key)` that shifts each letter by the key value (key = length of your first name).  
Add these features:
- Handle both uppercase and lowercase.
- Preserve spaces and punctuation.
- If the key is even, also reverse the entire string after shifting.
- Write a `decrypt_name(encrypted_text, key)` function that reverses the process.
- In the main program, test both functions and show the full cycle (original → encrypted → decrypted)."""


def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:
        if char.isupper():
            encrypted += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        elif char.islower():
            encrypted += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        else:
            encrypted += char 

    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted

def decrypt_name(encrypted_text, key):

    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:
        if char.isupper():
            decrypted += chr((ord(char) - ord('A') - key) % 26 + ord('A'))
        elif char.islower():
            decrypted += chr((ord(char) - ord('a') - key) % 26 + ord('a'))
        else:
            decrypted += char  

    return decrypted




full_name = ("obidigbo favour ifechukwu")
first_name = full_name.split()[2]
key = len(first_name)
encrypted_text = encrypt_name(full_name, key)
decrypted_text = decrypt_name(encrypted_text, key)

print("\n Name Cipher System")
print("-" * 30)
print("Original Name :", full_name)
print("Key Used      :", key)
print("Encrypted     :", encrypted_text)
print("Decrypted     :", decrypted_text)





"""Exercise 2 — Smart Age & Life Stage Analyzer
Topics: Functions · Loops · If-elif-else · Tuples

Write a function `analyze_age(dob_tuple)` where `dob_tuple = (day, month, year)`.  
Inside it:
* Calculate exact age in years, months, and days (as of current date — hardcode today’s date).
* Use if-elif chains to determine life stage (Child, Teen, Young Adult, Adult, Senior, etc.).
* Return a detailed report string.
* Create another function `compare_ages(person_list)` that takes a list of (name, dob_tuple) and finds the oldest and youngest person using loops.

Test with at least 5 family members."""




today_day = 22
today_month = 6
today_year = 2026

def analyze_age(dob_tuple):
    day, month, year = dob_tuple
    
    age_years = today_year - year

    if (today_month, today_day) < (month, day):
        age_years -= 1
    age_months = today_month - month

    if age_months < 0:
        age_months += 12

    # ── Calculate Days 
    age_days = today_day - day

    if age_days < 0:
        age_days += 30

    if age_years < 2:
        life_stage = "Infant"
    elif age_years < 13:
        life_stage = "Child"
    elif age_years < 18:
        life_stage = "Teenager"
    elif age_years < 26:
        life_stage = "Young Adult"
    elif age_years < 40:
        life_stage = "Adult"
    elif age_years < 60:
        life_stage = "Middle Aged"
    else:
        life_stage = "Senior"

    report = (
        f"  Date of Birth : {day}/{month}/{year}"
        f"  Exact Age     : {age_years} years, {age_months} months, {age_days} days"
        f"  Life Stage    : {life_stage}"
    )

    return report, age_years


# ── Compare Ages Function 
def compare_ages(person_list):
    oldest_name = ""
    oldest_age = -1
    youngest_name = ""
    youngest_age = 200

    for name, dob_tuple in person_list:
        report, age_years = analyze_age(dob_tuple)

        print(f"\n  {name}")
        print(report)

        # ── Find Oldest Using Loop 
        if age_years > oldest_age:
            oldest_age = age_years
            oldest_name = name

        # ── Find Youngest Using Loop 
        if age_years < youngest_age:
            youngest_age = age_years
            youngest_name = name

    return oldest_name, oldest_age, youngest_name, youngest_age

family_members = [
    ("Grace",     (27,  9, 1996)),
    ("Bolanle",   (13,  7, 2010)),
    ("Francis",    (27, 2, 1989)),
    ("John",       (8, 12, 2016)),
    ("Mark",      (30,  1, 1957)),
]

print("=" * 45)
print("     SMART AGE & LIFE STAGE ANALYZER")
print("=" * 45)
print(f"  Today's Date  : {today_day}/{today_month}/{today_year}")
print("=" * 45)

oldest, oldest_age, youngest, youngest_age = compare_ages(family_members)

print(" " + "=" * 45)
print("         COMPARISON RESULTS")
print("=" * 45)
print(f"  Oldest  : {oldest} ({oldest_age} years)")
print(f"  Youngest: {youngest} ({youngest_age} years)")
print("=" * 45)