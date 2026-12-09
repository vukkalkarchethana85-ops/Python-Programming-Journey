#Day 1 journey of my programing universe!!!
print("welcome to the universe of programming!!")
print("In the universe of programming we have many programming languages such as","\n","Python", "Java","\n" "C++", "JavaScript")
#Variables can be used to store current values and later can be used or modified according to the user's needs!!!....
#types of varables:-
name="Python"
age=99
cgpa=8.5
student=True
print("What language did u choose to study??","\n",name)
print(type(name))
print(type(age))
print(type(cgpa))
print(type(student))

#Taking a input
lord_name=input("Enter a name you like to store: ")
print("whatsapp!!",lord_name)

#Concatenation
print("whatsapp!!"+lord_name)

# lets us do some exercise
first_name=input("Enter your First_name:")
last_name=input("Enter your last_name:")
age=53
height=1.85
print(first_name,last_name,"is a super hero and his age is",age,"and his height is",height,"m")

#Type conversion and Type casting
#int and float
num=int(input("Enter a number of yor choice:"))
print(type(num))
print(num+20)

print(float(num)+20)

print(11+3.666678)#implicit data type
print(int(11.99999)+int(3.9999)) # explicit data type

#Sum of Two numbers
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=a+b
print("sum:",c)

# Strings are immutable in python universe.if we want to change the string we have to create a new string to make the changes.Strings have different methods 
name="Tony Stark"
print(name.upper())
print(name.lower())
print(name)#The changes will not be applied to the original stringgg
# for commenting we can use ctrl+/ to comment multi selected line
print(name.find("s"))# return index of the string follow 0 indexingggggg
print(name.find("T"))
#replace
print(name.replace("Tony Stark","Captain America"))
print(name)
# in used to check presenceof string
print("k" in name)
print("g" in name)

# Method	Purpose
# .lower()	Converts to lowercase
# .upper()	Converts to uppercase
# .capitalize()	Capitalizes first character
# .title()	Capitalizes each word
# .find()	Finds position
# .index()	Finds position; raises error if absent
# .count()	Counts occurrences
# .startswith()	Checks beginning
# .endswith()	Checks ending
# .replace()	Replaces characters
# .strip()	Removes surrounding whitespace
# .split()	Splits a string
# .join()	Joins strings
# .isalnum()	Checks letters and numbers
# .isalpha()	Checks alphabetic characters
# .isdigit()	Checks digits

# operations
sum=10+5
sub=10-5
mul=10*5
div=10/5 #int.float part of the division
mod=10%5 # gives remainder part of the division
exp=10**5
divv=10//5 # it removes the float part of the division
print(sum,sub,mul,div,mod,exp,divv)

#operator precender
#()>**>*,/,//,%>+,- follows left to right associativityyy
x=(2+5)*4
print(x)
y=2**8+45
print(y)

#Comparison operator
# >,<,>=,<=,==,!=

#logical operator
#and -> return True when both condition are true
#or -> return True if one condition is true
#not -> return true if the condition is false 
st1=15>21
st2=21>15
print(st1)
print(st2)
print(st1 or st2)
print(st1 and st2)
print(not st1 ,"\n" ,not st2)

#Conditional statements
marks=int(input("Enter your marks: "))
if marks>=80 and marks<=100:
    print('A')
elif marks>=60 and marks<80:
    print('B')
elif marks>=40 and marks<60:
    print('C')
elif marks>=0 and marks<40:
    print('Fail')
else:
    print('Invalid marks!!')
    
#BUILDING FIRST CALCULATOR AS MINI PROJECT!!!
a=int(input("enter a number: "))
b=int(input("enter a number: "))
operator=input('enter an operator(+,-,*,/,//,%,**): ')
if operator in ['/', '//', '%'] and b == 0:
    print("Cannot divide by zero")
elif operator=='+':
    print(a+b)
elif operator=='-':
    print(a-b)
elif operator=='*':
    print(a*b)
elif operator=='/':
    print(a/b)
elif operator=='//':
    print(a//b)
elif operator=='%':
    print(a%b)
elif operator=='**':
    print(a**b)
else:
    print('Invalid operator!!')

#range function
#range(start,stop,step)

# While loop -> excute a block of code as long as the condition is true
count=0
while count<5:
    print('welcome to python programming universe',count)
    count+=1
print('end of the code')

i=1
while i<=5:
    print(i*"*")
    i=i+1


i=5
while i>0:
    print(i*'*')
    i-=1

#for loop-> excute the code based on the number of iterations
for i in range(6):
    print(i)
    
for i in range(0,21):
    if i%2==0:
        print(i)
   
for i in range(0,21,2):
    print(i)
    
for i in range(1,11):
    print('7 x',i,'=',7*i)
    
    
#Break statement-> it stops the code at that point
#Continue statement->it skip that the part of the code

for i in range(0,31,3):
    if i==21:
        break
    if i%3==0:
        print(i)
        
for i in range(0,31,3):
    if i==21:
        continue
    if i%3==0:
        print(i)
        
#DATA TYPES :-NON PRIMITIVE DATA TYPES
#1.LIST :- they are mutable and can store different types / collection of the data [] is used to denote the list
a="chethana"
print(a.index('c'))
print(type(a))
b=[10,20,30,40,50,'chethana','sony','tony stark',99.5,99]
print(b.index(40))
print(type(b))
print(b[-1])
print(b[0:10])
print(b.index(99))   
b.append(98)
b.insert(2,45)
print(b)
print(len(b))
#list type
# Method	Purpose
# append()	Adds one element at the end
# extend()	Adds multiple elements
# insert()	Inserts an element at a position
# remove()	Removes a specified value
# pop()	Removes and returns an element
# clear()	Removes all elements
# index()	Returns the index of a value
# count()	Counts occurrences
# sort()	Sorts the list
# reverse()	Reverses the list
# copy()	Creates a shallow copy

l1=[10,10,20,20,38.55,99,5,'True',00,'l1']
print(l1,type(l1))
l1.append(40)
print(l1)
l1.extend([35,45,55,65])
print(l1)
l1.insert(0,100)
print(l1)
l1.remove(100)
print(l1)
x=l1.pop()
print(l1)
print(x)
print(l1.index(38.55))
print(l1.count(10))
l2=[23,44,1,2,1,2,3,4,5,6,7,99]
l2.sort()
print(l2)
l2.reverse()
print(l2)# 
l3 = l1.copy()
print(l3)
l1.clear()
print(l1)
print(l2)
print(l3)

#LOOPING IN LIST:-
l1=[10,20,30,35,40,45,50,55,60,65,76]
for i in l1:
    print(i)
    
i=0
while i<len(l1):
    print(l1[i])
    i=i+1

#2.TUPLE :- they are immutable and used () to denote it
xy=(99,89,45,76,87,56,4,7,99,99)
yx=99,89,45,76,87,56,4,7,99,99
print(type(yx))
print(type(xy))
print(xy.count(99))
print(xy.index(87))

# index()	Returns the index of a value
# count()	Counts occurrences
#LOOPING IN TUPLE
subjects = ("Python", "SQL", "Java", "DSA")
for i in subjects:
    print(i)
    
i=0
while i<len(subjects):
    print(subjects[i])
    i+=1

#3.SET:-it is a collection of uniquie data collection, it is doesnot support duplicate values,it is a mutable data type,it is denoted by{}

za={99,99,89,89,88,77,66,55}
print(type(za),za)
for i in za:
    print(i)
# Method	Purpose
# remove()	Removes an element; raises KeyError if absent
# discard()	Removes an element; no error if absent
# pop()	Removes and returns an arbitrary element
# clear()	Removes all elements

a = {10, 20, 30, 40}

a.remove(20)
print(a)

a.discard(100)
print(a)

a.pop()
print(a)

a.clear()
print(a)

#LOOPING IN THE SET
numbers = {10, 20, 30, 40, 50}
for i in numbers:
    print(i)

values=list(numbers)
i=0
while i<len(values):
    print(values[i])
    i+=1
    
#4.DICTIONARY:-it is key value pair,key has unique value it also denoted by{}

student = {
    "name": "Chethana",
    "age": 21,
    "department": "CSE",
    "marks": 90
}
print(student['name'],student['age'])
print(student.get('city'))
student['CGPA']=9.5
student['goal']='fde'
print(student,type(student))
# get()	Retrieves a value
# keys()	Returns all keys
# values()	Returns all values
# items()	Returns key-value pairs
# update()	Adds or updates entries
# pop()	Removes a specified key
# popitem()	Removes the last inserted pair
# clear()	Removes all entries
# copy()	Creates a shallow copy
# setdefault()	Returns value; inserts key if absent
# fromkeys()	Creates a dictionary from given keys
print(student.keys())
print(student.values())
print(student.items())
student.update({'working hour':9,'total hour of sleep':8.5})
print(student)
student.pop('age')
print(student)
student.popitem()
print(student)
student.setdefault("age", 21)
print(student)
keys = ["name", "age", "marks"]
student = dict.fromkeys(keys, 0)
print(student)
b=student.copy()
print(b)
student.clear()
print(student)
marks={
       'math':99,
       'english':89,
       'social':100
       }
print(marks)
for key in marks:
    print(key,marks[key])