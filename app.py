'''for i in range(0,10):
    if i%2==0:
        print(i)

a=100
b=30
print("the integer division of a and b is:",a//b)
print("the float divison of  and b is:",a/b)
   
print(4*(6+5))
print(4*6+5)
print(4+6*5)
print((5>4) and (3==5))
print(not (5>4))
print((5>4) or (3==5))
print(not ((5>4) or (3==5)))
print((True and True) and (True==True))
print((not False) or (not True)) 

result=3*1.5+4
print(result)
print(type(result))


num=25
print("square root of 25 is:", num**0.5)
print("square of 25 is:", num**2)

x="apple"
y=3.6
z=8
print (type(x))
print(type(y))
print(type(z))

x={1,2,3,4,5}
if(type(x)==set):
    print("x is a set")
elif(type(x)==list):
    print("x is a list")
else:
    print ("x is tuple")


print ("""  Twinkle, twinkle, little star,
         How I wonder what you are!
         Up above the world so high, 
        Like a diamond in the sky. 
       When the blazing sun is gone,
        When he nothing shines upon, 
        Then you show your little light,
       Twinkle, twinkle, all the night.""")
       
import sys
print(sys.version
    )


color_list=["red","green","white","black"]
print("first color:", color_list[0], "\nlast color:", color_list[-1])

radius=6
PI=3.14
AREA=PI*radius**2
print("area of circle is:",AREA)
      
a=5
b=5
c=5
sum=a+b+c
if a==b==c:
    print("all the numbers are same")
    print(sum*3)
else:
    print(sum)
    
a=2
b=10
sum=a+b
if 15<=sum<=20:
    print(20)
else:
    print("the sum is:",sum)

name= "Binita Banjara"
age=20
address="panauti-4, kharibot "
print(name ) 
print(age )
print(address )

x=5
y=2
print((x+y)*(x+y))

a="binita"
b="banjara"
print(a+b) 
x=30
y=20
sum=30+20
print("30+20=",sum)

a=10
b=3.5
c="python"
print(type(a))
print(type(b))
print(type(c))

name= input("enter your name")
print("hello",name )
roses=input("enter the number of roses")
roses=int(roses)
print("Number of roses=",roses) 
N = int(input("Enter number of strings: "))
string = ""
for i in range(N):
    s = input("Enter the string : ")
    string = string + s
print(string)


name = str(input("Enter your name: "))
print("Good Evening, " + name)

roses = input("Enter the number of roses : ")
roses = int(roses)
print("integer value = ", roses)
print(type(roses))
100 
#lab 2
#1.wap to calculate the difference between a given number and 17,if the number is greater than 17 return double the absolute difference
num=int(input("enter a number: "))
if num>17:
    print("the difference is:", (num-17)*2) 
else:    print("the difference is:", 17-num)
  
#2
#wap  to determine if the given number from user is even or odd with appropriate message
num=int(input("enter a number: "))
if num%2==0:
    print("the number is even")
else:
    print("the number is odd")
     
#3.wap to count the number 4 in a given list

list1=[1,4,6,8,4,9,4,2]
count=0
for i in list1:
    if i==4:
        count+=1
print("the number of 4 in the list is:", count)

#4.wap to swap two variables
a=5
b=10
print("before swapping: a=",a, "b=",b)
temp=a
a=b
b=temp

print("after swapping: a=",a, "b=",b)

#5.write a python program to check whether  a given number is an integer or string or a list or set
x= 56
if type(x)==int:
    print("the value is an integer")
elif type(x)==str:
    print("the value is a string")
elif type(x)==list:
    print("the value is a list")
elif type(x)==set:
    print("the value is a set")
else:    print("the value is of unknown type")


#6.wap that takes two numbers as input and prints their sum, difference, product and quotient
num1=int(input("enter first number: "))
num2=int(input("enter second number: "))
print("the sum is:", num1+num2)
print("the difference is:", num1-num2)
print("the product is:", num1*num2)
if num2!=0:
    print("the quotient is:", num1/num2)

#7.take an input from user then reverse the string using slicing
string=input("enter a string: ")
reverse_string=string[::-1]
print("the reversed string is:", reverse_string)

#8.write the code to take input from user and store it in a variable spam then print hello if 1 is stored in spam print hi if 2 is stored in spam and priont greetings if anything else is stored in spam
spam=input("enter a value for spam: ")
if spam=="1":
    print("hello")
elif spam=="2":
    print("hi")
else:
    print("greetings")
   
#9.wap that takes two numbers as input and print their sum ,difference, product and quotient using match case
num1=int(input("enter first number: "))
num2=int(input("enter second number: "))
print ("""
enter the operation you want to perform:
1. sum (+)
2. difference (-)
3. product (*)
4. quotient (/)
""")
choice=int(input("enter the operation: "))
match choice:
    case 1:
        print("the sum is:", num1+num2)
    case 2:
        print("the difference is:", num1-num2)
    case 3:
        print("the product is:", num1*num2)
    case 4:
        if num2!=0:
            print("the quotient is:", num1/num2)
        else:
            print("division by zero is not allowed")
    case _:
        print("invalid operation")
        
#10.write the script that asks the user for name and age , then print a message that tells them the year they will turn 100 years old
name=input("enter your name: ")
age=int(input("enter your age: "))
current_year=2026
year_turn_100=current_year+(100-age)
print(f"{name}, you will turn 100 years old in the year {year_turn_100}.")

#11.write a program that converts the temperature from celsius to fahrenheit and vice versa based on user input
print("""1. Celsius to Fahrenheit
2. Fahrenheit to Celsius""")
choice=int(input("enter the conversion you want to perform: "))
match choice:
    case 1:
        celsius=float(input("enter temperature in celsius: "))
        fahrenheit=(celsius*9/5)+32
        print(f"{celsius} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit.")
    case 2:
        fahrenheit=float(input("enter temperature in fahrenheit: "))
        celsius=(fahrenheit-32)*5/9
        print(f"{fahrenheit} degrees Fahrenheit is equal to {celsius} degrees Celsius.")
    case _:
        print("invalid choice")
        
#11.create a program that asks for an age and print "child" if age is less than 12, "teenager" if age is between 13 and 19, "adult" if age is between 20 and 64, and "senior" if age is 65 or above     

age=int(input("enter your age:"))
if age<12:
    print("child")
elif age<19:
    print("teenager")
else: 
    print("adult")     

#13.write a python program that takes a letter grade(A,B,C,D,F) as input and print the corresponding grade point average(GPA). include an else statement to handle invalid input

grade=input("enter a letter grade (A,B,C,D,F): ")
if grade=="A":
    print("GPA: 4.0")           
elif grade=="B":
    print("GPA: 3.0")
elif grade=="C":
    print("GPA: 2.0")
elif grade=="D":
    print("GPA: 1.0")
elif grade=="F":
    print("GPA: 0.0")
else:
    print("invalid input. please enter a valid letter grade (A,B,C,D,F).")
        
  
#14.wap that takes number and prints whether it is even odd or invalid for non integer input. this program should first chcek if the input is a valid integer and then check for the other  conditions

user_input=input("enter a number: ")
try:#try block to attempt to convert the input to an integer
    num=int(user_input)
    if num%2==0:
        print("the number is even")
    else:
        print("the number is odd")
except ValueError:
    print("invalid input. please enter a valid integer.")   
 
"""  15. An extra day is added to the calendar almost every four years as February 29, and the day is
called a leap day. It corrects the calendar for the fact that our planet takes approximately 365.25
days to orbit the sun. A leap year contains a leap day.
In the Gregorian calendar, three conditions are used to identify leap years:
• The year can be evenly divided by 4, is a leap year, unless:
• The year can be evenly divided by 100, it is not a leap year, unless:
• The year is also evenly divisible by 400. Then it is a leap year.
This means that in the Gregorian calendar, the years 2000 and 2400 are leap years, while 1800,
1900, 2100, 2200, 2300 and 2500 are not leap years.
Given a year, determine whether it is a leap year. If it is a leap year, return the Boolean True
otherwise return False."""
year=int(input("enter a year: "))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("True")
else:
    print("False")
    
#python lists 
#definition 
#creating list in python
#class work of python 02-14
fruits=["apple","banana","cherry"]
print(fruits)
#multiline list
numbers=[1,2,3,
         4,5,6,
         7,8,9]
print(numbers)
#list with different data types
mixed_list=[1,"hello",3.14,True]
print(mixed_list)
#accessing list elements
print(fruits[0]) #first element
print(fruits[1]) #second element
print(fruits[2]) #third element     
#negative indexing
print(fruits[-1]) #last element     
print(fruits[-2]) #second last element
print(fruits[-3]) #third last element
#slicing lists
print(fruits[0:2]) #first two elements
print(fruits[1:]) #from second element to end
print(fruits[:2]) #first two elements
print(fruits[:]) #all elements
#type of list
print(type(fruits))
#create a list using list() constructor
numbers=list((1,2,3,4,5))
print(numbers)
#blanlk list
empty_list=[]
print(empty_list)
#list with duplicate elements
duplicate_list=[1,2,2,3,4,4,5]
print(duplicate_list)
#eliminate duplicates using set
unique_list=list(set(duplicate_list))
print(unique_list)  
#0  1  2  3  4  5  silicing ko lagi
#-6 -5 -4 -3 -2 -1
print("")
#classwork
emp=["milan",102,"Nepal"]
Dept1=["CS",10]
Dept2=["IT",11]
HOD_CS=[10,"Dr. Smith"]
HOD_IT=[11,"Dr. Johnson"]
print("printing emp data")
print(" Name: %s\n ID: %d\n Country: %s" % (emp[0], emp[1], emp[2]))
print("\nprinting department data")
print(" Department 1: Name: %s\n ID: %d" % (Dept1[0], Dept1[1]))
print(" Department 2: Name: %s\n ID: %d" % (Dept2[0], Dept2[1]))    
print("\nprinting HOD data")
print(" HOD of CS: ID: %d\n Name: %s" % (HOD_CS[0], HOD_CS[1]))
print(" HOD of IT: ID: %d\n Name: %s" % (HOD_IT[0], HOD_IT[1]))
print(type(emp),type(Dept1),type(Dept2),type(HOD_CS),type(HOD_IT))
list=[["welcome", "to", "python"], ["programming", "is", "fun"]]
print(list[0][0]) #welcome
print(list[0][1]) #to
print(list[0][2]) #python   
print(list[0][0]) #first 5 elements
#just to print welcome to python
print(list[0]) #welcome to python
#why? because list[0] is a list itself which contains the elements "welcome", "to", "python". when we print list[0], it prints the entire sublist as a single element. if we want to print each word separately, we can use indexing to access each element of the sublist. for example, list[0][0] will give us "welcome", list[0][1] will give us "to", and list[0][2] will give us "python".
print(list[1][0]) #programming
print(list[1][1]) #is   
print(list[1][2]) #fun
print(list[1]) #programming is fun)
#silicing in list
print(fruits[0:2]) #first two elements
print(fruits[1:]) #from second element to end   
print(fruits[:2]) #first two elements
print(fruits[:]) #all elements
print(fruits[-3:-1])


#important for exam 
#list operations and its types
#changing addin g and removing elements
#change an element in the list
fruits=["apple","banana","cherry"]
print("original list:", fruits)
fruits[1]="blueberry"
print("after changing second element:", fruits)
list1=[1,2,3,4,5]
print("original list:", list1)
list1[0]=10
print("after changing first element:", list1)
list1[1:3]=[20,30] #why? because we are replacing the elements at index 1 and 2 with the new values 20 and 30. the slice list1[1:3] refers to the elements at index 1 and 2, which are currently 2 and 3. by assigning a new list [20,30] to this slice, we are effectively replacing those two elements with the new values. after this operation, the list will be updated to [10,20,30,4,5].

print("after changing second and third elements:", list1)

fruit=["apple","banana","cherry","orange","grape","kiwi"]
print("original list:", fruit)
fruit[-1:-4]=["blueberry","mango"] #why? because we are replacing the elements at index 1, 2, and 3 with the new values "blueberry" and "mango". the slice fruit[1:4] refers to the elements at index 1, 2, and 3, which are currently "banana", "cherry", and "orange". by assigning a new list ["blueberry","mango"] to this slice, we are effectively replacing those three elements with the new values. after this operation, the list will be updated to ["apple","blueberry","mango","grape","kiwi"].
print("after changing second, third and fourth elements:", fruit)
#addition of elements using list methods
fruits=["apple","banana","cherry"]
print("original list:", fruits)
fruits.append("orange")
print("after appending orange:", fruits)
fruits.insert(1,"blueberry")    
print("after inserting blueberry at index 1:", fruits)




#1. write a python program to find the sum of n natural numbers
n=int(input("enter a number"))
sum=0
for n in range (1,n+1):
    
 sum=sum+n 


print("the sum of n natural numbers is",sum)
#2. write a program to read an intteger from user for all non negative integers i<n print i^2
n=int(input("enter a number"))
for i in range (0,n):
 print(i**2)

#3. wap that prints all the numbers from 0 to 6 except 3 and 6
for i in range(0,7):
    if i==3 or i==6:
        continue
    print(i)

#4. write a program to find the fibonacci series up ton numbers
n=int(input("enter a number"))
a=0
b=1
print("fibonacci series up to", n, ":")
while a<=n:
    print(a, end=" ")
    a,b=b,a+b

#5wap to find those numbers which are divisible by 7 and multiple of 5 between 1500 and 2700
for i in range(1500,2701):
    if i%7==0 and i%5==0:
        print(i)

#6. wap to guess a number between 1 and 9
import random

# Generate a random target number between 1 and 9 inclusive
target_number = random.randint(1, 9)

# Loop continuously until the user guesses correctly
while True:
    try:
        # Prompt the user for input and convert it to an integer
        guess = int(input("Guess a number between 1 and 9: "))
        
        # Check if the guess matches the target number
        if guess == target_number:
            print("Well guessed!")
            break  # Exit the loop and end the program
        else:
            print("Wrong guess, try again!")
            
    except ValueError:
        # Handle cases where the input is not a valid integer
        print("Please enter a valid integer.")


    
#7wap to find input n numbers from user , count the number of even and odd numbers and exit until the user input 0
even_count=0
odd_count=0
while True:
    try:
        num=int(input("enter a number (0 to exit): "))
        if num==0:
            break
        elif num%2==0:
            even_count+=1
        else:
            odd_count+=1
    except ValueError:
        print("please enter a valid integer.")
print("number of even numbers:", even_count)
print("number of odd numbers:", odd_count)


#8 wapp that accepts a string and calculates the number of digits and letters. sample data python3.2 expected outcome : letters:6 digits 2



text=input("enter a string")
letter=0
digit=0
for char in text:
    if char.isdigit():
        digit=digit+1
    elif char.isalpha():
        letter=letter+1
        print("letter is:" , letter)
        print("Digit is:", digit)
        
#9. rock paper scissor game  , restart the game until the user wants to quit press n when the game ends
import random
choices=["rock","paper","scissor"]
while True:
    user_choice=input("enter your choice (rock, paper, scissor) or 'n' to quit: ")
    if user_choice=='n':
        print("thanks for playing!")
        break
    elif user_choice not in choices:
        print("invalid choice. please try again.")
        continue
    computer_choice=random.choice(choices)
    print(f"computer chose: {computer_choice}")
    
    if user_choice==computer_choice:
        print("it's a tie!")
    elif (user_choice=="rock" and computer_choice=="scissor") or (user_choice=="paper" and computer_choice=="rock") or (user_choice=="scissor" and computer_choice=="paper"):
        print("you win!")
    else:
        print("computer wins!")
        
#10. multiplication table of 1 to 10
for i in range(1,11):
    print(f"multiplication table of {i}:")
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")
    print() #print a blank line after each table

#11. reverse a word
word=input("enter a word: ")
reverse_word=word[::-1]
print("the reversed word is:", reverse_word)
'''
'''
#pattern using nested loop 

*
**
***
****
***** 
****
***
**
*

n=5
for i in range(1,6):
    print("*" * i)
for i in range(4,0,-1):
    print("*" * i)

#1.write a python program to print all the items in a list
list=[1,2,3,4,5,6]
print(list[:]) #all elements
#o/p:[1, 2, 3, 4, 5, 6]

#2.use range function to print all the even numbers from 1 to 10
for i in range (1,10):
 if i%2==0:
    print(i)
 else:
    print(odd)

#3. write a python program to find the second smallest number in a list without builtin functions
lst = [10, 5, 25, 8, 30]

largest = lst[0]
smallest = lst[0]

for num in lst:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("Largest =", largest)
print("Smallest =", smallest)
#O/P:
Largest = 30
Smallest = 5

#4.Find second smallest and second largest 
lst = [10, 5, 25, 8, 30]

lst.sort()

print("Second Smallest =", lst[1])
print("Second Largest =", lst[-2])
o/p:
Second Smallest = 8
Second Largest = 25

#5.wap to find the sum of all the numbers in a list 
lst = [10, 20, 30, 40]

total = 0

for num in lst:
    total += num

print("Sum =", total)
o/p:
Sum = 100

#6. Write a Python program to multiply all the items in a list.
lst = [2, 3, 4, 5]

product = 1

for num in lst:
    product *= num

print("Product =", product)
o/p:
Product = 120

#7. Write a Python program to check if a list is empty or not.
lst = []

if len(lst) == 0:
    print("List is empty")
else:
    print("List is not empty")
o/p:
List is empty

#8. Write a Python program to print the numbers of a specified list after removing even numbers from it.
lst = [1, 2, 3, 4, 5, 6, 7, 8]

for num in lst:
    if num % 2 != 0:
        print(num)
o/p:
1
3
5
7


9. Write a Python Program to print a specified list after removing the 0th, 4th and 5th element.
Sample list: [‘Red’, ‘Green’, ‘White’, ‘Black’, ‘Pink’, ‘Yellow’]
Expected Output: [‘Green’, ‘White’, ‘Black’]

lst = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

result = [lst[i] for i in range(len(lst)) if i not in (0, 4, 5)]

print(result)
o/p:['Green', 'White', 'Black']

#.10. Write a Python Program to check if each number is prime in a given list of numbers. Print
#the prime numbers if any, otherwise print “no prime numbers”.
lst = [4, 5, 8, 11, 14, 17]

found = False

for num in lst:
    if num > 1:
        prime = True

        for i in range(2, num):
            if num % i == 0:
                prime = False
                break

        if prime:
            print(num)
            found = True

if not found:
    print("No prime numbers")
  o/p:
5
11
17  
#11. Write a Python program to remove duplicates from a list.
lst = [1, 2, 2, 3, 4, 4, 5]
new_list = []
for item in lst:
    if item not in new_list:
        new_list.append(item)
print(new_list)
o/p:[1, 2, 3, 4, 5]

#12. Write a Python Program to merge two lists and removes all duplicates from the combined list.
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
merged = list1 + list2
result = []
for item in merged:
    if item not in result:
        result.append(item)
print(result)
o/p:[1, 2, 3, 4, 5, 6]

#13. Write a Python Program to print a list in a reverse order.
lst = [10, 20, 30, 40, 50]

print(lst[::-1])
o/p:[50, 40, 30, 20, 10]

14. Write a Python program to sort a given list of strings (numbers) numerically.
Original list:
['4', '12', '45', '7', '0', '100', '200', '-12', '-500']
Sort the said list of strings(numbers) numerically:
[-500, -12, 0, 4, 7, 12, 45, 100, 200]
lst = ['4', '12', '45', '7', '0', '100', '200', '-12', '-500']

numbers = []

for item in lst:
    numbers.append(int(item))

numbers.sort()

print(numbers)
o/p:[-500, -12, 0, 4, 7, 12, 45, 100, 200]

#15. Apply various functions like append, remove, pop, insert, sort, max, min in a list.
lst = [5, 2, 9, 1, 5, 6]
lst.append(3)
print("After append:", lst)
lst.remove(5)
print("After remove:", lst)
lst.pop()
print("After pop:", lst)
lst.insert(2, 4)    
print("After insert:", lst)
lst.sort()
print("After sort:", lst)
print("Max:", max(lst))
print("Min:", min(lst))
o/p
After append: [5, 2, 9, 1, 5, 6, 3]
After remove: [2, 9, 1, 5, 6, 3]
After pop: [2, 9, 1, 5, 6]
After insert: [2, 9, 4, 1, 5, 6]
After sort: [1, 2, 4, 5, 6, 9]
Max: 9
Min: 1

#16. Write a python program to copy a content of one list to another.
list1 = [10, 20, 30, 40]

list2 = list1.copy()

print("Original:", list1)
print("Copied:", list2)
o/p:
Original: [10, 20, 30, 40]
Copied: [10, 20, 30, 40]

#17. Write a Python Program to sort a list of lists by a given index of the inner list.
lst = [[2, 5], [1, 9], [4, 3], [3, 7]]

lst.sort(key=lambda x: x[1])

print(lst)

#18. Write a Python program to generate and print a list of the first and last 5 elements where

#the values are square numbers between 1 and 15 (both included).
squares = []

for i in range(1, 16):
    squares.append(i ** 2)

print("First 5:", squares[:5])
print("Last 5:", squares[-5:])
o/p:
First 5: [1, 4, 9, 16, 25]
Last 5: [121, 144, 169, 196, 225]

#19. Write a Python program to insert a given string at the beginning of all items in a list.
#Sample list : [1,2,3,4], string : emp
#Expected output : ['emp1', 'emp2', 'emp3', 'emp4']
lst = [1, 2, 3, 4]

result = []

for item in lst:
    result.append("emp" + str(item))

print(result)
o/p:['emp1', 'emp2', 'emp3', 'emp4']


#20. Write a Python program to insert n values in a list and find those values in a list that are
#greater than a specified number.
n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    value = int(input("Enter value: "))
    lst.append(value)

num = int(input("Enter comparison number: "))

print("Numbers greater than", num, "are:")

for item in lst:
    if item > num:
        print(item)
       

#5 WAP to simulate a do-while loop for password checking until the correct password is entered.
correct_password = "password123"
while True:
    user_input = input("Enter the password: ")
    if user_input == correct_password:
        print("Access granted!")
        break
    else:
        print("Incorrect password, try again.")
        

def add(a,b): #function definition
    z=a+b
    print(z)
    return z
m= add(2,4)
print("sum:", m)
print("sum:", add(10,40))
    #functions chai marks ma sodxa
    #files bata 8 marks ma sodxa

#using functiin we have to ask for 2 numbers from user and have to add subtract multiply and divide those numbers and print the result
def add(a,b):
    return a+b
def subtract(c,d):
    if c>d:
        return c-d
    else:
        return d-c
def multiply(e,f):
    return e*f
def divide(g,h):
    if h!=0:
        return g/h
    else:
        return "division by zero is not allowed"
num1=int(input("enter first number: "))
num2=int(input("enter second number: "))
print("the sum is:", add(num1,num2))
print("the difference is",subtract(num1,num2))
print("the product is",multiply(num1,num2))
print("the division is",divide(num1,num2))
    

#explain the use of funtion def from a example program to find the area of a shapes
def area_of_circle(radius):
    PI=3.14
    area=PI*radius**2
    return area 
#functions are built in and user defined 

#arguments/parameters 
# default arguments, keyword arguments(nameed arguments), positional argument, arbitarty arguments( ).

#docstrings
def area_of_rectangle(length, width):
    """This function calculates the area of a rectangle given its length and width."""
    area = length * width
    return area
print (area_of_rectangle.__doc__)
`
from operator import add


num1,num2 = 5,15
ans= add(num1,num2)
print(f"the addition of (num1) and (num2) results (ans).")



def fahrenheit_to_celsius(fahrenheit):
  return (fahrenheit - 32) * 5 / 9
fahrenheit=int(input("enter fahrenheit "))


print("fahrenheit_to_celsius",fahrenheit_to_celsius(fahrenheit))
def my_function(name = "friend"):
  print("Hello", name)

my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus") 
#default arguments
def myfunction(country="norway"):
  print("i am from "+country)
  myfunction("sweden")
  myfunction("india")
  
  myfunction("brazil")

  
for i in range (1,10):
 if i%2==0:
    print(i)
 else:
    print("odd")

#1.write a python program to convert tuple to string
my_tuple = ('H', 'e', 'l', 'l', 'o')
my_string = ''.join(my_tuple)
print(my_string)
o/p:Hello
#2.write a poython program to get fourth element from the last of a tuple
my_tuple = (1, 2, 3, 4, 5, 6, 7, 8)
fourth_from_last = my_tuple[-4]
print(fourth_from_last)
o/p:5

#3.write a pythom program to find repeated item in a tuple
my_tuple = (1, 2, 3, 4, 5, 2, 6, 7, 8, 1)
repeated_items = set()
for item in my_tuple:
    if my_tuple.count(item) > 1:
        repeated_items.add(item)
print("Repeated items:", repeated_items)
o/p:Repeated items: {1, 2}

#4. Write a Python program to replace the last value of tuples in a list.
#Sample list: [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
#Expected Output: [(10, 20, 100), (40, 50, 100), (70, 80, 100)]

sample_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
expected_output = [(x, y, 100) for x, y, z in sample_list]
print(expected_output)
o/p: [(10, 20, 100), (40, 50, 100), (70, 80, 100)]

#5.Write a Python program to sort a tuple by its float element.
#Sample data: [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
#Expected Output: [('item3', '24.5'), ('item2', '15.10'), ('item1', '12.20')]
sample_data = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
sorted_data = sorted(sample_data, key=lambda x: float(x[1]), reverse=True)
print(sorted_data)

#6. Write a Python program to convert a given string list to a tuple.
#Original string: python 3.0
#<class 'str'>
#Convert the said string to a tuple:
#('p', 'y', 't', 'h', 'o', 'n', '3', '.', '0')
#<class 'tuple'>
original_string = "python 3.0"
print(type(original_string))
converted_tuple = tuple(original_string)
print(converted_tuple)
print(type(converted_tuple))
o/p:
<class 'str'>
('p', 'y', 't', 'h', 'o', 'n', ' ', '3', '.', '0')  
<class 'tuple'>


#7. Write a Python program to calculate the product, multiplying all the numbers in a given tuple.
#Original Tuple:
#(4, 3, 2, 2, -1, 18)
#Product - multiplying all the numbers of the said tuple: -864
#Original Tuple:
#(2, 4, 8, 8, 3, 2, 9)
#Product - multiplying all the numbers of the said tuple: 27648
t = (4, 3, 2, 2, -1, 18)

product = 1

for i in t:
    product *= i

print("Product =", product)
o/p:Product = -864

8. Write a Python program to calculate the average value of the numbers in a given tuple of
tuples.
Original Tuple:
((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
Average value of the numbers of the said tuple of tuples:
[30.5, 34.25, 27.0, 23.25]
Original Tuple:
((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))
Average value of the numbers of the said tuple of tuples:
[25.5, -18.0, 3.75]
t = ((10, 10, 10, 12),
     (30, 45, 56, 45),
     (81, 80, 39, 32),
     (1, 2, 3, 4))

result = []

for i in range(len(t[0])):
    total = 0

    for row in t:
        total += row[i]

    result.append(total / len(t))

print(result)
o/p:[30.5, 34.25, 27.0, 23.25]

9. Write a Python program to convert a given tuple of positive integers into an integer.
Original tuple:
(1, 2, 3)
Convert the said tuple of positive integers into an integer:
123
Original tuple:
(10, 20, 40, 5, 70)
Convert the said tuple of positive integers into an integer:
102040570
t = (1, 2, 3)

result = int(''.join(map(str, t)))

print(result)
o/p:123
#10. Write a Python program to compute the element-wise sum of given tuples.
Original lists:
(1, 2, 3, 4)
(3, 5, 2, 1)
(2, 2, 3, 1)
Element-wise sum of the said tuples:
(6, 9, 8, 6)
t1 = (1, 2, 3, 4)
t2 = (3, 5, 2, 1)   
t3 = (2, 2, 3, 1)
result = tuple(a + b + c for a, b, c in zip(t1, t2, t3))
print(result)   
o/p:(6, 9, 8, 6)
11. Write a Python program to compute the sum of all the elements of each tuple stored inside a
list of tuples.
Original list of tuples:
[(1, 2), (2, 3), (3, 4)]
Sum of all the elements of each tuple stored inside the said list of tuples:
[3, 5, 7]
Original list of tuples:
[(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
Sum of all the elements of each tuple stored inside the said list of tuples:
[9, -1, 7, 8]
list_of_tuples = [(1, 2), (2, 3), (3, 4)]
result = [sum(t) for t in list_of_tuples]
print(result)
o/p:[3, 5, 7]
#12. Write a Python program to create an intersection, a union, set difference and a symmetric difference of sets. Also find the length, maximum and minimum values in a set.
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
intersection = set1.intersection(set2)
union = set1.union(set2)    
difference = set1.difference(set2)
symmetric_difference = set1.symmetric_difference(set2)
print("Intersection:", intersection)
print("Union:", union)
print("Difference:", difference)
print("Symmetric Difference:", symmetric_difference)
o/p:Intersection: {4, 5}
Union: {1, 2, 3, 4, 5, 6, 7, 8}
Difference: {1, 2, 3}
Symmetric Difference: {1, 2, 3, 6, 7, 8}

#13. Write a Python program that finds all pairs of elements in a list whose sum is equal to a given value.
def find_pairs(lst, target_sum):
    pairs = []
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] + lst[j] == target_sum:
                pairs.append((lst[i], lst[j]))
    return pairs
numbers = [1, 2, 3, 4, 5, 6]
target = 7  
print(find_pairs(numbers, target))
o/p:[(1, 6), (2, 5), (3, 4)]

#14. Write a Python program to find the longest common prefix of all strings. Use the Python set.
strings = ["flower", "flow", "flight"]

prefix = ""

for chars in zip(*strings):
    if len(set(chars)) == 1:
        prefix += chars[0]
    else:
        break

print("Longest Common Prefix:", prefix)
o/p:Longest Common Prefix: fl
#15. Write a Python program to find the two numbers whose product is maximum among all the pairs in a given list of numbers. Use the Python set.
nums = {1, 5, 2, 8, 10, 3}

nums = list(nums)

max_product = nums[0] * nums[1]
pair = (nums[0], nums[1])

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        product = nums[i] * nums[j]

        if product > max_product:
            max_product = product
            pair = (nums[i], nums[j])

print("Pair:", pair)
print("Maximum Product:", max_product)
o/p:Pair: (10, 8)
Maximum Product: 80
#types of python fucntion arguments
def cart(item,price=100):
    print(item,"cost is",price)
cart(item="pen")
cart(item ="handbag",price=100000)
cart(price=500,item="shirt")
#keyword argument
def students(fn,ln):
    print(fn,ln)
students(fn="bini",ln="class")
students(ln=input('lm'),fn=input('fm'))
#k eyword only arguments
def myfunction(*,x):
    print(x)
myfunction(x=3)
def myfunction(*,x,y):
    print(x,y)
myfunction(x=3,y=4)
def nameage(*,name,age):
    print(name,age)

nameage(name="bini",age=20)
def function(n1,n2):
    print("number 1:", n1)
    print("number 2:", n2)
    print("passing two arguments")
function(10,20)
print("passing two arguments")
function(30,20      )
#passingonlyone argument
try:
    function(10)
except TypeError as e:
    print("error:", e)
def myfunc(x,/):
    print(x)
    myfunc(10)  
def myfunc(x,y,/,z):
    print(x+y+z)
print("evaluating postional only arguments")

myfunc(1,2,z=3)
#combine positional only and keyword only arguments
def myfunc(a,b,/,*,c,d):
    print(a+b+c+d)
    myfunc(1,2,c=3,d=4)
    #arbitrary arguments *args and **kwargs
def myfunc(*args,**kwargs):
    print("positional arguments:", args)
    print("keyword arguments:", kwargs)
myfunc(1,2,3,name="bini",age=20)
def greet(**words):
    for key, value in words.items():
        print(f"{key}: {value}")
greet(name="Alice", greeting="Hello", language="English")
greet(name="Bob", greeting="Hi", language="Spanish", time="Morning")
def myfunc(**kid):
    print("his first name is:", kid["fname"])
    myfunc(fname="bini", lname="class")
    #kwargs are used to pass a variable number of keyword arguments to a function. they are represented by **kwargs in the function definition. when the function is called, any keyword arguments passed to it will be collected into a dictionary called kwargs. this allows you to handle an arbitrary number of keyword arguments without having to define them explicitly in the function signature. you can access the values of these keyword arguments using their keys in the kwargs dictionary.
def myfunc(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")    
myfunc(name="Alice", greeting="Hello", language="English")
myfunc(name="Bob", greeting="Hi", language="Spanish", time="Morning")   
#f use garne string use garnu format use garnu
#now using format method
name = "Alice"
greeting = "Hello"
language = "English"
print("Name: {}, Greeting: {}, Language: {}".format(name, greeting, language))
#using f-string
print(f"Name: {name}, Greeting: {greeting}, Language: {language}")
#using f-string with expressions
print(f"Name: {name.upper()}, Greeting: {greeting.lower()}, Language: {language.capitalize()}") 


def percent(math,sci,**opt):
    print("maths:",math)
    print("sci:",sci)
s=math+sci
for k,v in optional.items():
    print("{}:{}".format(k,v))
    s=s+v
    return  s/(len(opt)+2)
#prime fibonacci factorial palindrome 4 marks using function important for exam
#prie 
def prime(n):
 if n in[2,3]:
    return True
    if(n==1)or (n%2==0):
        return False
    r=3
    while r*r<=n:
        if n%r==0:
            return False
    r+=2    
    return True
print(prime(11))
print(prime(int(input("enter a number"))))

#1. Write a Python program to create a python dictionary with the following key-value pairs:
#‘name’:’Hari’, ‘age’:’29’, ‘city’:’Bhaktapur’. Then print the value associated with the key ‘age’.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
print(my_dict['age'])
o/p:29
#2. Write a Python program to add a key-value pair ‘occupation’: ‘Engineer’ into an existing dictionary.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
my_dict['occupation'] = 'Engineer'
print(my_dict)
o/p:{'name': 'Hari', 'age': '29', 'city': 'Bhaktapur', 'occupation': 'Engineer'}

#3. In the above dictionary, change the value of ‘city’ to ‘Kathmandu’.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
my_dict['city'] = 'Kathmandu'
print(my_dict)
o/p:{'name': 'Hari', 'age': '29', 'city': 'Kathmandu'}
#4. Write a Python program to remove a key ‘age’ from the dictionary
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
del my_dict['age']
print(my_dict)
o/p:{'name': 'Hari', 'city': 'Bhaktapur'}
#5. Write a python program to loop to iterate through the dictionary from the first question and print all
#keys and their corresponding values.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
for key, value in my_dict.items():
    print(f"{key}: {value}")
o/p:
name: Hari
age: 29
city: Bhaktapur
#6. Write a Python program to get the key, value and item in a dictionary.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
print("Keys:", my_dict.keys())
print("Values:", my_dict.values())
print("Items:", my_dict.items())
o/p:
Keys: dict_keys(['name', 'age', 'city'])
Values: dict_values(['Hari', '29', 'Bhaktapur'])
Items: dict_items([('name', 'Hari'), ('age', '29'), ('city', 'Bhaktapur')])

#7. Write a python script to check whether the key ‘email’ exists in the dictionary. If it does not exist print ‘key not found’.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
if 'email' in my_dict:
    print("Key 'email' exists in the dictionary.")
else:
    print("Key 'email' not found.")
    o/p:Key 'email' not found.
Write a Python script to merge two Python dictionaries.
dict1 = {‘a’: 1, ‘b’: 2} and dict2 = {‘b’: 3, ‘c’:4} merge them into a single dictionary. What happens
to the value of the key ‘b’?
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}

merged_dict = {**dict1, **dict2}

print(merged_dict)
#o/p:{'a': 1, 'b': 3, 'c': 4}

#9. Create a script that converts a list of tuples, [(‘a’, 1), (‘b’, 2), (‘c’, 3)], into a dictionary.
list_of_tuples = [('a', 1), ('b', 2), ('c', 3)]
converted_dict = dict(list_of_tuples)
print(converted_dict)
o/p:{'a': 1, 'b': 2, 'c': 3}
#10. Use the get() method to fetch the value of ‘age’ from the above dictionary. If the ‘age’ is not a key,
#it should return ‘Key not available’.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
age = my_dict.get('age', 'Key not available')
print(age)
o/p:29

#11. Write a Python program to find all keys in a dictionary that have the given value.
my_dict = {'a': 1, 'b': 2, 'c': 1, 'd': 3}
value_to_find = 1
keys_with_value = [key for key, value in my_dict.items() if value == value_to_find]
print(keys_with_value)
o/p:['a', 'c']
#12.Write a Python program to sort a dictionary by its keys.
my_dict = {'b': 2, 'a': 1, 'c': 3}
sorted_dict = dict(sorted(my_dict.items()))
print(sorted_dict)
o/p:{'a': 1, 'b': 2, 'c': 3}
#13.Write a Python program to sort a dictionary by values instead of keys.
my_dict = {'a': 3, 'b': 1, 'c': 2}
sorted_dict = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print(sorted_dict)
o/p:{'b': 1, 'c': 2, 'a': 3}

#14.Write a Python script to check whether a given key already exists in a dictionary.
my_dict = {'name': 'Hari', 'age': '29', 'city': 'Bhaktapur'}
key_to_check = 'age'
if key_to_check in my_dict:
    print(f"Key '{key_to_check}' exists in the dictionary.")
else:
    print(f"Key '{key_to_check}' does not exist in the dictionary.")
o/p:Key 'age' exists in the dictionary.



15. Write a Python program to sort a list alphabetically in a dictionary.
Sample: num_dict = {'n1': [2, 3, 1], 'n2': [5, 1, 2], 'n3': [3, 2, 4]}
Output: {'n1': [1, 2, 3], 'n2': [1, 2, 5], 'n3': [2, 3, 4]}
num_dict = {'n1': [2, 3, 1], 'n2': [5, 1, 2], 'n3': [3, 2, 4]}
sorted_dict = {key: sorted(value) for key, value in num_dict.items()}
print(sorted_dict)
o/p:{'n1': [1, 2, 3], 'n2': [1, 2, 5], 'n3': [2, 3, 4]}

#16. Given a dictionary d = {‘a’:1, ‘b’:2, ‘c’:3}, write a python script to reverse the key-value pairs to
#get a new dictionary.
d = {"a": 1, "b": 2, "c": 3}
reverse = {}
for key, value in d.items():
    reverse[value] = key
print(reverse)
o/p:{1: 'a', 2: 'b', 3: 'c'}
17. Write a Python program to create a dictionary from a string.
Note: Track the count of the letters from the string.
Sample string : ‘engineerings’
Expected output: {‘e’: 3, ‘n’: 2, ‘g’: 2, ‘i’: 2, ‘r’: 1, ‘s’: 1}
string = "engineerings"

count = {}

for ch in string:
    if ch in count:
        count[ch] = count[ch] + 1
    else:
        count[ch] = 1

print("Dictionary:", count)

# 18. Find the highest 3 values of corresponding keys in a dictionary
d = {
    'a': 25,
    'b': 80,
    'c': 45,
    'd': 100,
    'e': 60
}

values = sorted(d.values(), reverse=True)

top3 = values[:3]

print("Highest 3 values:", top3)

for value in top3:
    for key in d:
        if d[key] == value:
            print(key, ":", value)
            
#19. Drop empty items from a dictionary
d = {
    'c1': 'Red',
    'c2': 'Green',
    'c3': None
}

new_dict = {}

for key, value in d.items():
    if value is not None:
        new_dict[key] = value

print("Original Dictionary:", d)
print("New Dictionary:", new_dict)

# 20. Find the specified number of maximum values in a dictionary
d = {
    'a': 5,
    'b': 14,
    'c': 32,
    'd': 35,
    'e': 24,
    'f': 100,
    'g': 57,
    'h': 8,
    'i': 100
}

n = int(input("Enter number of maximum values: "))

sorted_items = sorted(d.items(), key=lambda x: x[1], reverse=True)

result = []

for item in sorted_items[:n]:
    result.append(item[0])

print(result)

#21. Find the key of maximum and minimum values
d = {
    'a': 5,
    'b': 14,
    'c': 32,
    'd': 35
}

max_key = max(d, key=d.get)
min_key = min(d, key=d.get)

print("Maximum key:", max_key)
print("Minimum key:", min_key)
        # maximum minimum
#find the largest among given using functions 

x=[4,66,8,24,12,2]

def find_largest(numbers):
    largest = numbers[0]      # assume first element is largest
    
    for num in numbers:
        if num > largest:
            largest = num
    
    return largest
result = find_largest(x)
print("Largest number is:", result)
exam ma use na gaarne 
#Python lambda functions
#syantax lambda arguments : expression
add = lambda a, b: a + b
print(add(3, 4))
greet =lambda : print("hello world")
greet()

greet=lambda name: print("hello,", name)
greet('binita')
def f(x):
    return x*2
a=int(input("enter a number"))
print("multiplies by:",f(a))

 
 
check = lambda n: "Even" if n % 2 == 0 else "Odd"

num = int(input("Enter a number: "))
print(check(num))
 
#map function in python
price = float(input("Enter original price: "))
gst_percent = float(input("Enter GST percentage: "))

gst_amount = (price * gst_percent) / 100
final_price = price + gst_amount

print("Price without GST =", price)
print("GST amount =", gst_amount)
print("Price with GST =", final_price)
from functools import reduce

def add(x, y):
    return x + y

numbers = [10, 20, 30]
result = reduce(add, numbers)

print(result)

#labsheet 7
#1. Create a function named “greet” that prints “Hello World!”.
def greet():
    print("Hello World!")

greet()
output: Hello World! 
 
 #2. WAPP to find maximum of three input numbers 
def maximum(a, b, c):
    return max(a, b, c)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))

print("Maximum number is:", maximum(x, y, z))
 
output:
Enter first number: 33
Enter second number: 22
Enter third number: 211
Maximum number is: 211
def maximum(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))

print("Maximum number is:", maximum(x, y, z))
    

#3.Write a Python function to calculate the factorial of a number (a non-negative integer) with and without
#using recursion. The function accepts the number as an argument.

def factorial(n):
    fact=1
    for i in  range(1, n+1):
        fact = fact*i
    return fact
num = int(input("enter a number:"))
print("factorial=",factorial(num))
output: 
enter a number:5
factorial=120

#4. Write a Python function that takes length and width and returns area and perimeter of a rectangle
def rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

l = float(input("Enter length: "))
w = float(input("Enter width: "))

a, p = rectangle(l, w)

print("Area =", a)
print("Perimeter =", p)
output:
Enter length: 4
Enter width: 6
Area = 24.0
Perimeter = 20.0

#5. Modify above function so that it has default values of 2 for both length and width
def rectangle(length=2, width=2):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

a, p = rectangle()
print("Using default values:")
print("Area =", a)
print("Perimeter =", p)

a, p = rectangle(5, 3)
print("Using user values:")
print("Area =", a)
print("Perimeter =", p)
output:
Using default values:
Area = 4
Perimeter = 8
Using user values:
Area = 15
Perimeter = 16

#6.Write a Python function that accepts radius and returns the area and circumference of a circle. Import Pi from Math
from math import pi
def circle(radius):
    area=pi*radius*radius
    circumference=2*pi*radius
    return area, circumference

r=(input("enter radius"))
a,c = circle(float(r))
print("area is", a)
print("circumference is",c)
output:
enter radius5
area is 78.53981633974483
circumference is 31.41592653589793

#7.Write a function that takes two arguments, name and age and returns a dictionary with these as keys and
#their respective values.
def func(name,age):
    return{"name":name,"age":age}
name=input("What is your name ?")
age=int(input("What is your age"))
result=func(name,age)
print(result)
o/p:
What is your name ?binita banjara
What is your age20
{'name': 'binita banjara', 'age': 20}

#8. Write a Python function to find maximum, minimum, sum and multiplication of all numbers in a list
def list_operations(numbers):
    maximum = max(numbers)
    minimum = min(numbers)
    total = sum(numbers)

    product = 1
    for i in numbers:
        product *= i

    return maximum, minimum, total, product

nums = [2, 3, 4, 5]

mx, mn, s, p = list_operations(nums)

print("Maximum =", mx)
print("Minimum =", mn)
print("Sum =", s)
print("Multiplication =", p)
output:
Maximum = 5
Minimum = 2
Sum = 14
Multiplication = 120

#9. Write a Python program to demonstrate positional argument and keyword arguments in function
#positional argument
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Sita", 20)
output:
Name: Sita
Age: 20
#keyword argument
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Sita")
output:
Name: Sita
Age: 20

#10. Create a function that takes a list and a number, return a list after adding the number to the list preventing it from changing the original list
def add(lst, num):
    newlist = lst.copy()   
    newlist.append(num)
    return newlist

original = [1, 2, 3]
result = add(original, 4)

print("Original list:", original)
print("New list:", result)

#11.Write a function that takes a list of numbers and print each number doubled

def num(numbers):
    for i in numbers:
        print(i*2)
nums= [1,2,3,4,5]
num(nums)
print("the doubled numbers are ",num)
output:
2
4
6
8
10

#12.Define a function called calculate_average that takes a list of numbers and returns the average
def average(numbers):
    return sum(numbers) / len(numbers)

nums = [10, 20, 30, 40]
avg = average(nums)

print("Average =", avg)
output:
Average = 25.0

#13.Write a Python function that checks whether a passed string is a palindrome or not.
def palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False

text = input("Enter a string: ")

if palindrome(text):
    print("Palindrome")
else:
    print("Not Palindrome")
    output:
    Enter a string: non
Palindrome
#14. Write a Python function that takes a string as input and counts uppercase and lowercase characters
def count_case(s):
    upper = 0
    lower = 0

    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1

    return upper, lower

text = input("Enter a string: ")
u, l = count_case(text)

print("Uppercase letters:", u)
print("Lowercase letters:", l)
output:
Enter a string: binita
Uppercase letters: 0
Lowercase letters: 6

#15. Write a Python recursive function to find factorial of any given number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

num = int(input("Enter a number: "))
print("Factorial =", factorial(num))
output:
Enter a number: 4
Factorial = 24

#chapter 8
class myclass:
    def instance_method(self):
        print("This is an instance method.")

myclass().instance_method()

class Student:
    school_name = "Python School"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name

    @classmethod
    def from_string(cls,data_str):
        name= data_str.split("-")[0]
        return cls(name)
    
student1=Student.from_string("John-Doe-20")
print(student1.name)

Student.change_school("New Python -School")
print(Student.school_name)        

class Additions:

    @staticmethod
    def add(a, b):
        return a + b

print(Additions.add(5, 3))


class employee:
    def display(self):
        print("hello my name is binita banjara ")

        emp_obj=employee()
        emp_obj.display()
    
class Bike:
    name=""
    gear=0

    
    

# Creating an object
bike1 = Bike()

# Accessing attributes
bike1.gear=11
bike1.name="hero"

# Assigning new value to an attribute
bike1.gear = 5

print("Updated Gear:", bike1.gear)

class Dog:
    pass

# Instantiating the class
dog1 = Dog()

# Assigning attributes
dog1.name = "Tommy"
dog1.age = 3

# Accessing attributes
print("Dog Name:", dog1.name)
print("Dog Age:", dog1.age)

class Dog:
    species = "Canis familiaris"  # Class attribute
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def bark(self):
        print(self.name, "says Woof! Woof!")


    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Breed:", self.breed)

# Creating object
dog1 = Dog("Tommy", 3, "German Shepherd")
dog2= Dog("Buddy", 2, "Golden Retriever")

# Calling methods
dog1.display()
dog1.bark()
dog2.display()
dog2.bark()


#LAB SHEET NO 8.
#1.write a program to reverse a string
def reverse_string(s):
    return s[::-1]

text=input("enter a string")
print("reversed string", reverse_string(text))
output: enter a string binita
reversed string atinib 

#2.write a pythonn progrom to check whether a number falls within a given range.
def check_range(num,start,end):
    if start<=num <=end:
        print("the number is in the range")
    else:
        print("number is outside the range ")

check_range(5,1,10)
o/p:the number is in the range


#3.write a python function that accepts a tring and counts the numbe rof vowels and consonants
def count_vowels_consonants(s):
    vowels = "aeiouAEIOU"
    v_count = 0
    c_count = 0

    for ch in s:
        if ch.isalpha():
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1

    print("Vowels =", v_count)
    print("Consonants =", c_count)

count_vowels_consonants("Hello World")
output:Vowels = 3
Consonants = 7

#4. Write a Python function that takes a list and returns a new list with distinct elements from the first list. 
def distinct_list(lst):
    return list(set(lst))

numbers = [1, 2, 2, 3, 4, 4, 5]
print(distinct_list(numbers))
o/p:[1, 2, 3, 4, 5]

#5. Write a Python function to create and print a list where the values are the squares of numbers between 
#1 and 20 (both included).
def squarelist():
    return [x**2 for x in range(1, 21)]

print(squarelist())
o/p:[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400]

#6.Write a Python program to access a function inside a function. 
def outer_function():
    print("This is the outer function.")

    def inner_function():
        print("This is the inner function.")

    inner_function()

outer_function()

#7. Write a Python program to detect the number of local variables declared in a function. 

def count_local():
    a = 10
    b = 20
    c = 30

    print("Number of local variables:",
          count_local.__code__.co_nlocals)

count_local()
o/p:Number of local variables: 3
#8.Write a Python program to count the even and odd numbers from a given list and also print them
#  separately. 
def count_even_odd(lst):
    even_count = 0
    odd_count = 0
    even_numbers = []
    odd_numbers = []

    for num in lst:
        if num % 2 == 0:
            even_count += 1
            even_numbers.append(num)
        else:
            odd_count += 1
            odd_numbers.append(num)

    print("Even count:", even_count)
    print("Even numbers:", even_numbers)
    print("Odd count:", odd_count)
    print("Odd numbers:", odd_numbers)'''
# #error handling
# #try expect block
# #try block works as 
# a=[1,2,3]
# try:
#     print(a[5])
#     print("this is try block")
# except IndexError:
#     print("index error")
#zerodivisionerror
# print('one')
# print('two')
# try:
#     print(10/2)
# except ZeroDivisionError:
#     print("division by zero error")

# print(10/0)
# try:
#     print(10/2)
#     print("no exception")
# except ZeroDivisionError:
#     print("division by zero error")
#case3:
# try:
#     print(10/0)
#     print("no exception")
# except ZeroDivisionError:
#     print(10/0)
 #try except finally

# lab sheet no 10


# 1. Write a function in python to read the content from a text file "poem.txt" line by line and
# display the same on screen
# def read_poem():
#     with open("poem.txt", "r") as file:
#         for line in file:
#             print(line, end="")

# read_poem()
# output:
# twinkle twinkle little star 
# how i wonder how you are
# up above the world so high 
# like a diamond in the sky
#2. Write a Python program to read first n lines of a file.
# n = int(input("Enter number of lines: "))

# with open("poem.txt", "r") as file:
#     for i in range(n):
#         line = file.readline()
#         if line == "":
#             break
#         print(line, end="")
# output:
# Enter number of lines: 2
# twinkle twinkle little star 
# how i wonder how you are
#3. Write a Python program to count the number of lines in a text file which starts with an alphabet “T”.
# count=0
# with open("poem.txt","r") as file:
#     for line in file:
#         if line.startswith("t"):
#             count=count+1
#             print("number of lines starting with t:",count)
# o/p:number os lines starting with t: 1
#4. Write a Python program to append text to a file and display the text.
# text = input("Enter text to append: ")

# with open("poem.txt", "a") as file:
#     file.write(text + "\n")

# with open("poem.txt", "r") as file:
#     print("\nFile contents:")
#     print(file.read())
# o/p:Enter text to append: 4. Append text to a file and display the text

# File contents:
# twinkle twinkle little star 
# tow i wonder how you are
# up above the world so high 
# like a diamond in the sky
# 4. Append text to a file and display the text
#5. Write a Python program to read a file line by line and store it into a list.
# file=open("poem.txt","r")
# lines=[]
# for line in file:
#     lines.append(line.strip())
# file.close()
# print(lines)
# o/p:['twinkle twinkle little star', 'tow i wonder how you are', 'up above the world so high', 'like a diamond in the sky', '4. Append text to a file and display the text']
#6. Write a Python program to read a file line by line and store it into a variable.
# file=open("poem.txt",'r')
# content=""
# for line in file:
#     content+=line
# file.close()
# print(content)
# o/p:twinkle twinkle little star 
# tow i wonder how you are
# up above the world so high 
# like a diamond in the sky
# 4. Append text to a file and display the text

# 7. Write a Python program to read a file line by line store it into an array.
# file=open("poem.txt","r")
# array=[]
# for line in file:
#     array.append(line.strip())
# file.close()
# print(array)
# o/p:['twinkle twinkle little star', 'tow i wonder how you are', 'up above the world so high', 'like a diamond in the sky', '4. Append text to a file and display the text']
#8.8. Write a Python program to count and display the total number of words in a file.
# count=0
# with open("poem.txt","r") as file:
#     for line in file:
#         words=line.split()
#         count+=len(words)
# print("Total number of words in the file:", count)
# o/p:Total number of words in the file: 32
#9.Write a function in Python to read lines from a text file "notes.txt". Your function should find
# and display the occurrence of the word "the".
# def count_word():
#     count=0
#     with open("notes.txt","r") as file:
#         for line in file:
#             words=line.split()
#             count += words.count("the")
#     print("Occurrences of the word 'the':", count)
# count_word()   
# o/p:Occurrences of the word 'the': 5
#10. Write a Python program to write a list to a file.
# list=["apple", "banana", "cherry", "date"]
# with open("fruits.txt", "w") as file:
#     for item in list:
#         file.write(item + "\n")
# print("List written to file successfully.")
# List written to file successfully.
