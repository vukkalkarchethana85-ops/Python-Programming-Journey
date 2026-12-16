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
    
#3.PROBLEM STATEMENT
# 1. Display the order ID and food name.
# 2. Count the number of delivered orders.
# 3. Calculate the total revenue from delivered orders only.
# 4. Display the names of pending orders.
orders = [
    (101, "Pizza", 250, "Delivered"),
    (102, "Burger", 120, "Pending"),
    (103, "Biryani", 200, "Delivered"),
    (104, "Sandwich", 100, "Cancelled"),
    (105, "Pasta", 180, "Pending")
]
for i in orders:
    print('Order ID: ',i[0])
    print('Food Name: ',i[1])
    

Delivered = 0
cost=0
for i in orders:
    if i[3] == "Delivered":
        Delivered += 1
        cost+=i[2]
print("No of delivered orders:", Delivered)
print('Cost of delivered order: ',cost)

Pending=0

for i in orders:
    if i[3]=='Pending':
        Pending+=1
        print('Pending orders: ',i[1])
        
#4.PROBLEM STATEMENT    
# Your tasks:
# 1. Display each book name.
# 2. Calculate available copies for each book.
# 3. Count how many books have zero available copies.
# 4. Calculate the total available copies across all books.

# Each tuple contains:
# - Book name
# - Total copies
# - Borrowed copies

books = [
    ("Python", 5, 2),
    ("Java", 3, 3),
    ("SQL", 8, 1),
    ("HTML", 4, 4),
    ("C++", 6, 2)
]
for i in books:
    print('Book name: ',i[0])
    
avaliable=0
for i in books:
    if i[0]=='Python':
        avaliable=i[1]-i[2]
        print('available python copies: ',avaliable)
        
    elif i[0]=='Java':
        avaliable=i[1]-i[2]
        print('avalable java copies: ',avaliable)
        
    elif i[0]=='SQL':
            avaliable=i[1]-i[2]
            print('avalable sql copies: ',avaliable)
            
    elif i[0]=='HTML':
            avaliable=i[1]-i[2]
            print('avalable html copies: ',avaliable)
            
    elif i[0]=='C++':
            avaliable=i[1]-i[2]
            print('avaliable c++ copies: ',avaliable)
            

count=0
for i in books:
    avaliable1=i[1]-i[2]
    if avaliable1==0:
        count+=1
print('Total no of zeros available copes:',count)
        
count=0
for i in books:
    if i[0]=='Python':
        avaliable=i[1]-i[2]
        count+=avaliable
       
    elif i[0]=='Java':
        avaliable=i[1]-i[2]
        count+=avaliable
        
    elif i[0]=='SQL':
            avaliable=i[1]-i[2]
            count+=avaliable
            
    elif i[0]=='HTML':
            avaliable=i[1]-i[2]
            count+=avaliable
           
    elif i[0]=='C++':
            avaliable=i[1]-i[2]
            count+=avaliable
    
print('Total copies: ',count)       

#5TH PROBLEM SOLVING
# Your tasks:
# 1. Display every student's name and marks.
# 2. Count how many students passed (marks >= 40).
# 3. Count how many students failed (marks < 40).
# 4. Calculate the average marks of all students.
# 5. Find the student who scored the highest marks.
students = [
    ("Alice", 85),
    ("Bob", 35),
    ("Charlie", 92),
    ("David", 45),
    ("Eva", 67)
]
passed_student=0
failed_student=0
total_marks=0
highest_marks=0
highest_scored_student=' '
for i in students:
    student_name=i[0]
    student_marks=i[1]
    print("student name: ",student_name)
    print("student marks: ",student_marks)
    total_marks+=i[1]
    
    if student_marks>=40:
        passed_student+=1
    else:
        failed_student+=1    
               
    if i[1]>highest_marks:
        highest_marks=i[1]
        highest_scored_student=i[0]
avg_marks=total_marks/len(students)
print('total no of passed student: ',passed_student)
print('total no of failed student: ',failed_student)
print('total average marks: ',avg_marks)
print('highest scored student: ',highest_scored_student)
print('highest marks: ',highest_marks)

#6TH PROBLEM SOLVING
# Imagine you are developing a billing system for a supermarket. A customer purchases multiple products, and the cashier needs to generate the final bill.


# Each tuple contains:

# (Product Name, Price, Quantity)
# Your tasks
# 1. Display each product's name, price and quantity.
# 2. Calculate the individual cost of each product (Price × Quantity).
# 3. Calculate the final bill.
# 4. Calculate the total number of items purchased (including quantities).
# 5. Find the most expensive product based on its individual price.

products = [
    ("Laptop", 55000, 1),
    ("Mouse", 500, 2),
    ("Keyboard", 1200, 1),
    ("Headphones", 2000, 2),
    ("USB Cable", 300, 3)
]
cost=0
final_bill=0
total_no_ofitems_purchased=0
highest_product=' '
highest_cost=0
for i in products:
    product_name=i[0]
    price=i[1]
    quantity=i[2]
    
    print('prouct_name: ',product_name)
    print('price: ',price)
    print('quantity: ',quantity)
    
    cost=price*quantity
    print('product_name: ',cost)
        
    final_bill+=cost
    total_no_ofitems_purchased+=quantity
    
    if price>highest_cost:
        highest_cost=price
        highest_product=product_name
print("final bill: ",final_bill)
print('total no of items purchased: ',total_no_ofitems_purchased)
print('Most expensive product:', highest_product)
print('Highest individual price:', highest_cost)

#7TH PROBLEM SOLVING

# Your tasks:
# 1. Display every employee's name and salary.
# 2. Count employees earning more than ₹40,000.
# 3. Calculate the total salary expenditure.
# 4. Find the employee with the highest salary.
employees = {
    "Alice": 50000,
    "Bob": 30000,
    "Charlie": 65000,
    "David": 40000,
    "Eva": 25000
}
count=0
total_salary_expenditure=0
highest_salary=0
highest_employee=''
for key,value in employees.items():
    print(key,value)
    
    total_salary_expenditure+=value
    
    
    if value>40000:
        count+=1
        
    if value>highest_salary:
        highest_salary=value
        highest_employee=key
        
print('employee who earn more than 40k:',count)
print('total salary expenditure:',total_salary_expenditure)
print('highest salary:',highest_salary)
print('highest employee:',highest_employee)

#8TH PROBLEM SOLVING
# Your tasks:
# 1. Display all products and their prices.
# 2. Count products costing more than ₹5,000.
# 3. Calculate the total inventory value.
# 4. Find the cheapest product and its price.
products = {
    "Laptop": 55000,
    "Mouse": 500,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Headphones": 2000
}
count=0
total_inventory_value=0
cheapest_product=''
cheapest_price = float('inf')
for key,value in products.items():
    print(key,value)
    total_inventory_value+=value
    if value>5000:
        count+=1
        
    if value<cheapest_price:
        cheapest_price=value
        cheapest_product=key
print('product that cost more than 5k:',count)    
print('total inventory cost:',total_inventory_value)
print('cheapest price:',cheapest_price)
print('cheapest product:',cheapest_product)
