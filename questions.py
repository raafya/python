#Write a program to print "hello world"
# print("hello world")

#Sum of two no
# a=6
# b=4
# print(a+b)

#difference of two numbers
# a=7
# b=5
# print(a-b)

#cube of a number
# x=2
# y=3
# print(x**y)

#swap two numbers
# c=10
# d=20
# print(c,d)
# temp=c
# c=d
# d=temp
# print(c,d)

#simple way of swapping in python
# a=10
# b=20
# a,b=b,a
# print(a,b)

#CONDITIONAL STATEMENTS

#program to check senior citizen or not
# a=int(input("Enter your age: "))
# if a>60:
#     print("you are a senior citizen")
# else:
#     print("Not a senior citizen")    

#even or odd
# a=int(input("Enter a no: "))
# if a%2==0:
#     print("even no")
# else:
#     print("odd no")

#divisible by 7 or not
# a=int(input("Enter a no: "))
# if a%7==0:
#     print("divisible by 7")
# else:
#     print("Not divisible by 7")

#elif case
# a=int(input("Enter a no from 1-7: "))
# if a==1:
#     print("Sunday")
# elif a==2:
#     print("Monday")
# elif a==3:
#     print("Tuesday")
# elif a==4:
#     print("Wednesday")
# elif a==5:
#     print("Thursday")
# elif a==6:
#     print("Friday")
# elif a==7:
#     print("Saturday")    
# else:
#     print("invalid no")                

#percentage
# a=int(input("Enter your percentage: "))
# if a>80 and a<=100:
#     print("A+")
# elif a>71 and a<=80:
#     print("A")
# elif a>61 and a<=70:
#     print("B+")
# elif a>51 and a<=60:
#     print("B")
# elif a>41 and a<=50:
#     print("C+")
# elif a>31 and a<=40:
#     print("C")
# elif a<=30 and a<=30:
#     print("D")
# else:
#     print("Invalid percentage")

# #l and b of rectangle whether it is square or not
# a=int(input("Enter the length of rectangle: "))
# b=int(input("Enter the breadth of rectangle: "))
# if a==b:
#     print("It is a square")
# else:
#     print("Its not a square")

# #check 1 digit,2 digit or 3 digit no
# a=int(input("Enter a digit: "))
# if a>=1 and a<=9:
#     print("one digit  number")
# elif a>=10 and a<=99:
#     print("two digit number")
# elif a>=100 and a<=999:
#     print("Three digit number")
# else:
#     print("More than 3 digit")

# #largest of two numbers
# a=int(input("Enter first no: "))
# b=int(input("Enter second no: "))
# if a>b:
#     print(a)
# else:
#     print(b)

# #largest of three no
# a=int(input("Enter first no: "))
# b=int(input("Enter second no: "))
# c=int(input("Enter third no: "))
# if a>b and a>c:
#     print("Largest no is ",a)
# elif b>a and b>c:
#     print("Largest no is",b)
# else:
#     print("largest no is ",c)

#check the triangle is isosceles,scalene or equilateral
# a=int(input("Enter the first side of triangle: "))
# b=int(input("Enter the second side of triangle: "))
# c=int(input("Enter the third side of triangle: "))
# if a==b==c:
#     print("It is a equilateral triangle")
# elif a==b or a==c or b==c:
#     print("It is a isosceles triangle")
# else:
#     print("It is a scalene triangle")

# #Find profit or loss
# a=int(input("Enter the product price: "))
# b=int(input("Enter the selling price: "))
# if a<b:
#     print("Profit")
# elif a==b:
#     print("No profit and loss")
# else:
#     print("Loss")

# #Check if three sides form a valid triangle
# a=int(input("Enter the first side of triangle: "))
# b=int(input("Enter the second side of triangle: "))
# c=int(input("Enter the third side of triangle: "))
# if a+b>c and b+c>a and a+c>b:
#     print("It forms a valid triangle")
# else:
#     print("It does not form a valid triangle")

# #Check whether a number is multiple of 7 or 13
# a=int(input("Enter a number: "))
# if a%7==0:
#     print("It is multiple of 7")
# elif a%13==0:
#     print("It is multiple of 13")
# else:
#     print("Not a multiple of 7 and 13")

# #Check whether a number is between 100 and 200
# a=int(input("Enter a number: "))
# if a>100 and a<200:
#     print("The number is between 100 and 200")
# else:
#     print("Not a number between 100 and 200")

# #Check the number is positive and even
# x=int(input("Enter a number: "))
# if x>0 and x%2==0:
#     print("It is a positive even number")
# elif x>0:
#     print("The number is positive but not even")
# elif x%2==0:
#     print("It is an even number")
# else:
#     print("It's not a positive number") 

# #Accept 3 subject marks and determine if a student passed 
# a=int(input("Enter the first subject mark: "))
# b=int(input("Enter the second subject mark: "))
# c=int(input("Enter the third subject mark: "))
# if a>=40 and b>=40 and c>=40:
#     print("Passed")
# else:
#     print("Failed")

# #Check if the input year is a century year
# a=int(input("Enter the year: "))
# if a%100==0:
#     print("It is a century year")
# else:
#     print("Not a century year")

# #Accept three angles and check if they form a triangle(sum=180)
# a=int(input("Enter the first angle of triangle: "))
# b=int(input("Enter the second angle of triangle: "))
# c=int(input("Enter the third angle of triangle: "))
# if a+b+c==180:
#     print("It is a triangle")
# else:
#     print("Not a triangle")

#NESTED IF

#Check the number is divisible by 2 and 5
# a=int(input("Enter a no: "))
# if a%2==0:
#     if a%5==0:
#         print("It is divisible by both 2 and 5")
#     else:
#         print("It is divisible by 2")
# else:
#     if a%5==0:
#         print("It is divisible by 5")
#     else:
#         print("Not divisible by 2 and 5")

#Check if number is positive,and if even or odd
a=int(input("Enter a  number: "))
if a>0:
    if a%2==0:
        print("It is a positive even no")
    else:
        print("It is a positive odd number")
else:
    print("It is a negative number")

# #Check if the triangle is valid and its type
a=int(input("Enter the first side of triangle: "))
b=int(input("Enter the second side of triangle: "))
c=int(input("Enter the third side of triangle: "))
if a+b>c and b+c>a and a+c>b:
    if a==b==c:
        print("Equilateral triangle")
    elif a==b or a==c or b==c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Not a valid triangle")

#Age group classification
age=int(input("Enter your age: "))
if age>=0:
    if age<13:
        print("Child")
    elif age<=19 and age>=13:
        print("Teenager")
    elif age<60 and age>19:
        print("Adult")
    else:
        print("Senior")
else:
    print("Invalid age")

#Check eligible for voting and driving
age=int(input("Enter your age: "))
if age>=18:
    if age>=21:
        print("Eligible for voting and driving")
    else:
        print("Eligible for voting only")
else:
    print("Not eligible for voting")

#Check a number is btwn 1-100 and less than or greater than 50
x=int(input("Enter a number: "))
if x>1 and x<100:
    print("The number is between 1 and 100")
    if x<50:
        print("less than 50")
    else:
        print("Greater than 50")
else:
    print("Not a number between 1-100")
