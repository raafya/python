# Given 2 strings, s1, and s2 return a new string made of the first, middle and last char each input string
# s1="Rafiya"
# s2="Ajmal"
# mid1=len(s1)//2
# mid2=len(s2)//2
# newstring=s1[0]+s2[0]+s1[mid1]+s2[mid2]+s1[-1]+s2[-1]
# print(newstring)

# Given two strings, s1 and s2, create a mixed String
# s1="Abc"
# s2="Xyz"
# s2=s2[::-1]
# result=""
# len1=len(s1)
# len2=len(s2)
# length=len1
# if len2>length:
#     length=len2

# for i in range(length):
#     if i<len1:
#         result=result+s1[i]
#     if i<len2:
#         result=result+s2[i]
# print(result)


#Split given string on hyphens
# str="Emma-is-a-data-scientist"
# a=str.split("-")
# for i in a:
#     print(i)

# #another way
# str="Emma-is-a-data-scientist"
# temp=""
# for i in str:
#     if i=="-":
#         print(temp)
#         temp=""
#     else:
#         temp=temp+i
# print(temp)

#Index position of substring
# a="She is my friend"
# sub="my"
# index=a.find(sub)
# print(index)

# program to get a string made of the first 2 and the last 2 chars from a given a string.
# s=input("Enter a string: ")
# if len(s)>=2:
#     result=s[0]+s[1]+s[len(s)-2]+s[len(s)-1]
# else:
#     result=""
# print(result)

#Replace r with $
# str="restart"
# a=str.replace("r","$")
# print(a.replace("$","r",1))

#another way
# s="restart"
# firstchar=s[0]
# result=firstchar
# for i in range(1,len(s)):
#     if s[i]==firstchar:
#         result=result+"$"
#     else:
#         result=result+s[i]
# print(result)

#count all lower,upper case,digits and symbols
# str="P@#yn26at^&i5ve"
# lower=upper=digits=symbols=0
# for i in str:
#     if i.islower():
#         lower+=1
#     elif i.isupper():
#         upper+=1
#     elif i.isdigit():
#         digits+=1
#     else:
#         symbols+=1
# print("lowercase",lower)
# print("uppercase",upper)
# print("digits",digits)
# print("special symbols",symbols)

# #Add ing or ly
# string=input("Enter a string: ")
# if len(string)>=3:
#     if string.endswith('ing'):
#         string+='ly'
#     else:
#         string+='ing'
# print("Result:",string)

# a=["apple","banana","grapes","banana"]
# a.clear()
# print(a)

#Find the sum of all elements in a list
# a=[15,10,11,18,5]
# total=0
# for i in a:
#     total=total+i
#     i+=1
# print("sum of all no is:",total)


#Find the length of a list
# a=[1,2,3,4,5]
# print(len(a))

#Find the largest element
# a=[56,90,89,75,23]
# num=a[0]
# for i in a:
#     if i>num:
#         num=i
# print("largest no is:",num)

#Reverse a list
# a=[98,65,34,54,77]
# a.reverse()
# print(a)

#Find even no from a list
# a=[23,55,56,82,70,89]
# even=[]
# for i in a:
#     if i%2==0:
#         even.append(i)
# print("Even no.s are:",even)

#Remove duplicates
# list1=[2,4,6,2,4,8]
# unique=[]
# for i in list1:
#     if i not in unique:
#         unique.append(i)
# print(unique)

#Count pos and neg no
# a=[2,9,-4,7,-3,-2,5]
# pos=0
# neg=0
# for i in a:
#     if i>0:
#         pos+=1
#     elif i<0:
#         neg+=1
# print("count of pos no:",pos)
# print("count of neg no:",neg)


#List comprehension
#List of squares from 1 to 10
# a=[x**2 for x in range(1,11)]
# print(a)

#From the given list create new list with only even mo
# num=[12,45,78,90,46,33,57]
# even=[x for x in num if x%2==0]
# print(even)

#Extract all vowels from the string
# a="Welcome to python"
# vow=[x for x in a if x in 'aeiouAEIOU']
# print(vow)

#Generate list of no from 1-30 that are divisible by 3
# div=[x for x in range(1,31)if x%3==0]
# print(div)
