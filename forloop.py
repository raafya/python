#FOR LOOP

#Multiplication table of a number
# a=int(input("Enter a no: "))
# b=[1,2,3,4,5,6,7,8,9,10]
# for i in b:
#     print(i,'*',a,'=',i*a)

# #forloop basic
# a="python"
# for i in a:
#     print(i)

#sum of 5 numbers
# sum=0
# a=[10,22,36,48,50]
# for i in a:
#     sum=sum+i
# print(sum)

#Count vowels in a string
# r=(input("Enter a word: "))
# count=0
# a="aeiouAEIOU"
# for i in r:
#     if i in a:
#         count+=1
# print("No.of vowels is",count)

#find the sum of all elements in a list
# sum=0
# a=[10,20,30,40,50]
# for i in a:
#     sum=sum+i
# print("Sum of elements in a list",sum)

#Find the largest number in a list
# a=[5,12,8,20,3]
# num=a[0]
# for i in a:
#     if i>num:
#         num=i
# print("Largest number",num)

#find the length of list(no.of items)
# fruits=["apple","banana","cherry"]
# count=0
# for i in fruits:
#     count+=1
# print("No.of items=",count)

#Print only even numbers in a list
# a=[2,5,7,8,10,13,14]
# for i in a:
#     if i%2==0:
#         print(i)

# a=[2,5,7,8,10,13,14]
# even=0
# for i in a:
#     if i%2==0:
#         even+=1
# print(even)

#Multiply all numbers in a list
# a=[2,3,4,5]
# mul=1
# for i in a:
#     mul=mul*i
# print(mul)

#Break-forloop

#stop printing numbers while 5 is found
# a=[1,2,3,4,5,6,7,8,9,10]
# for i in a:
#     if i==5:
#         break
#     print(i)

#Search for an item in a list
# a=[10,30,60,38,93]
# s=38
# for i in a:
#     if i==s:
#         print("found",i)
#         break
# else:
#     print("Not found")

# find first even no
# a=[3,7,9,12,15,20]
# for i in a:
#     if i%2==0:
#         print("Even no. founded",i)
#         break
#     print(i)

# stop printing names when anu found
# a=["Rahul","Sneha","Anu","Ravi","Kiran"]
# for i in a:
#     if i=="Anu":
#       print("Anu founded")
#       break
#     print(i)

# stop checking when negative no found
# a=[10,20,15,-5,25,30]
# for i in a:
#     if i<0:
#         print("Negative number found")
#         break
#     print(i)

#Continue-Forloop
#Skip no 5 while printing
# a=[1,2,3,4,5,6,7]
# for i in a:
#     if i==5:
#         continue
#     print(i)

#print only even numbers
# a=[1,2,3,4,5,6,7,8]
# for i in a:
#     if i%2!=0:
#         continue
#     print(i)

#Skip names that starts with A
# a=["Anu","Rahul","Asha","Sneha","Ravi"]
# for i in a:
#     if i.startswith("A"):
#         continue
#     print(i)

#Skip the numbers that are multiple of 3
# a=[1,2,3,4,5,6,7,8,9,10]
# for i in a:
#     if i%3==0:
#         continue
#     print(i)

#Skip negative numbers and show only positive no
# a=[10,-3,5,-1,8,0,-6]
# for i in a:
#     if i<0:
#         continue
#     print(i)