# function to find factorial of a number
# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# num=int(input("Enter a no: "))
# print("factorial",factorial(num))

# #function to check whether a no is odd or even
# def oddeven(n):
#     if n%2==0:
#         return "Even"
#     else:
#         return "odd"
# num=int(input("Enter a no: "))
# print(oddeven(num))

# # function to find the largest of 3 no
# def largest(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>a and b>c:
#         return b
#     else:
#         return c
#     return a,b,c
# a=int(input("Enter a number:"))
# b=int(input("Enter a number:"))
# c=int(input("Enter a number:"))
# print("Largest number is: ",(largest(a,b,c)))

# # function to count the no of vowels in a string
# def vowels(n):
#     vowels="aeiouAEIOU"
#     count=0
#     for i in n:
#         if i in vowels:
#             count+=1
#     return count
# num=input("Enter a string: ")
# print(vowels(num))

# # function to find the sum of all elements in a list
# def sum(s):
#     total=0
#     for i in s:
#         total+=i
#     return total
# s=[25,56,78,66,3]
# print(sum(s))

#Factorial of a number using recursion
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)

# num = int(input("Enter a number: "))
# print("factorial of",num,'is',factorial(num))

#Find max of two numbers using lambda
# max=lambda a,b:a if a>b else b
# a= int(input("Enter a number: "))
# b= int(input("Enter a number: "))
# print("max num is",max(a,b))

#Find cube of all no in a list using map() and lambda
# a=[2,3,4,5]
# cubes=list(map(lambda x:x**3,a))
# print(a)
# print("cubes",cubes)

#Find the product of all no using reduce() and lambda
# from functools import reduce
# num=[1,2,3,4,5]
# product=reduce(lambda x,y:x*y,num)
# print("product is",product)

#Convert a list of strings to uppercase using map() and lambda
# words=['apple','banana','cherry']
# uppercase=list(map(lambda x:x.upper(),words))
# print("Uppercase words",uppercase)

#Find numbers divisible by both 3 and 5 using lambda
# numbers=[10,15,20,30,45,50,60]
# div=list(filter(lambda x:x%3==0 and x%5==0,numbers))
# print("no's that are divisible by both 3 and 5 is",div)

# random no btwn 1-10
# import random
# a=random.randint(1,10)
# while 1:
#     n=int(input("Enter a no btwn 1-10: "))
#     if n==a:
#         print("You guessed it right")
#         break
#     elif n>a:
#         print("Too high,try again") 
#     else:
#         print("Too low,try again")
    
# students
f=open("students.txt","x")
f.close()

