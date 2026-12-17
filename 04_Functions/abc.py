#Functions is resuable block of the code
def welcome():
    print('Hello!! welcome to my python programing journey')
    
welcome()
#it has 3 type they are:-
#-->1.USER DEFINED FUNCTION
#-->2.IN-BUILT FUNCTION
#-->3.MODULE FUNCTION

#()->called parathesis ,pass arguments (values) to a function when calling it.
#at last print->where the funcation calls

print(max([1,2,3,4,66]))
print(min([1,2,3,4,66]))
print(type((1,2,3,4,66)))
print(max({'apple':12,'banana':44}))
from math import sqrt
print(sqrt(16))
import random
print(random.random())
print(random.randint(1,1000))

#1.CHECKING THE NUMBER IS EVEN OR ODD
def number_checking(number):
    if number%2==0:
        print('it is even')
    else:
        print('it is odd')
        
number_checking(105)

#2.CHECKING VOWELS COUNT IN A STRING
vowels='aeiou'
def count_vowels(word):
    count=0
    for i in word:
        if i in vowels:
            count+=1
    print('no of vowels',count)
    
count_vowels('chethana')

#3.CHECKING PRIME NUMBER OR NOT
def checking_number(number):
    if number <= 1:
        print('Not Prime')
    else:
        for i in range(2, number):
            if number % i == 0:
                print('Not Prime')
                break
        else:
            print('Prime')

checking_number(1)

#4.CALCULATING AVERAGE MARKS
def calculate_average(marks):
    total = 0

    for i in marks:
        total+=i
    average=total/len(marks)

    return average


marks = [80, 90, 70, 60, 100]

result = calculate_average(marks)
print("Average marks:", result)

# - print()-> displays something.
# - return->sends a value back from a function and ends its execution when reached.