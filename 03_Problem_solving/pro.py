# # Problem 01: Student Performance Analyzer

# ## Problem Statement

# Write a Python program to analyze student academic performance using a list of tuples.

# Each tuple contains the student's name and their marks. The program should process the student records and generate a performance report.

# ### Given Input

# ```python
# students = [
#     ("Alice", 85),
#     ("Bob", 42),
#     ("Charlie", 92),
#     ("David", 35),
#     ("Eva", 67)
# ]
# ```

# ### Requirements

# 1. Display the name and marks of every student.
# 2. Check whether each student has passed or failed.
#    - Passing marks: 40 or above.
#    - Below 40: Fail.
# 3. Count the total number of students who passed.
# 4. Calculate the total marks obtained by all students.
# 5. Calculate the average marks of the class.
# 6. Identify the student who scored the highest marks.
# 7. Display the highest marks along with the student's name.

# ### Programming Concepts Used

# - Lists and tuples
# - Tuple indexing
# - For loops
# - If-else conditions
# - Counters
# - Accumulators
# - Conditional variable updating
# - Basic mathematical operations

# ### Expected Output

# ```text
# Name_of_student: Alice
# Marks: 85
# Alice Pass

# Name_of_student: Bob
# Marks: 42
# Bob Pass

# Name_of_student: Charlie
# Marks: 92
# Charlie Pass

# Name_of_student: David
# Marks: 35
# David Fail

# Name_of_student: Eva
# Marks: 67
# Eva Pass

# Total pass count: 4
# Total marks: 321
# Average marks: 64.2
# Highest Marks: 92
# Highest Scorer: Charlie
# ```

# ### Constraints

# - Do not use built-in functions such as `max()` or `sum()` for the calculations.
# - Use loops and conditional statements to solve the problem.

students = [
    ("Alice", 85),
    ("Bob", 42),
    ("Charlie", 92),
    ("David", 35),
    ("Eva", 67)
]
for student in students:
    print("Name_of_student:",student[0])
    print("Marks: ",student[1])

for student in students:
    Marks=student[1]
    if Marks>=40:
        print(student[0],'Pass')
    else:
        print(student[1],'Fail')


Pass=0
for student in students:
    Marks=student[1]
    if Marks>=40:
        Pass+=1
print("total pass count:",Pass)

total_score=0
for student in students:
    total_score+=student[1]
print("total_marks",total_score)

total_score=0
for student in students:
    total_score+=student[1]
    total_score1=total_score/len(students)
    
print("Average_marks",total_score1)

highest_marks = 0
highest_student = ""

for student in students:
    if student[1] > highest_marks:
        highest_marks = student[1]
        highest_student = student[0]

print("Highest Marks:", highest_marks)
print("Highest Scorer:", highest_student)

# 2.PROBLEM STATMENT
# Each tuple contains:
# - Item name
# - Price per item
# - Quantity purchased
# Your tasks:
# 1. Display each item's name, price and quantity.
# 2. Calculate the total price of each item.
# 3. Calculate the grand total bill.
# 4. Find the most expensive item based on its total price.
# 5. Count how many different products were purchased

items = [
    ("Laptop", 55000, 1),
    ("Mouse", 500, 2),
    ("Keyboard", 1200, 1),
    ("Headphones", 2000, 2),
    ("USB", 300, 3)
]
for i in items:
    print("item name: ",i[0])
    print("Price per item: ",i[1])
    print("quantity purchased: ",i[2])

for i in items:
    total_price=i[1]*i[2]
    print(i[0],"price for each item : ",total_price)
    
price=0   
for i in items:
    price+=i[1]*i[2]
print('total garnd bill: ',price)
    
expensive_item=''
cost=0
for item in items:
    total_price=item[1]*item[2]
    if total_price > cost:
        expensive_item=item[0]
        cost=total_price
print("Expensive item:",expensive_item)   

count=0
for i in items:
    count+=i[2]
    print('Count of prducts:',count)