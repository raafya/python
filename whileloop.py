#LOOPING STATEMENTS

#WHILE LOOP
#Multiplication table of given number
# a=int(input("Enter a no: "))
# i=1
# while i<=10:
#     print(i,"*",a,"=",i*a)
#     i+=1

a=int(input("Enter a number: "))
i=1
while i<=10:
    print(i,'*',a,'=',i*a)
    i+=1

#sum of 5 numbers
# sum=0
# i=1
# while i<=5:
#     sum=sum+i
#     i+=1
# print(sum)

s=0
i=1
while i<=5:
    s=s+i
    i+=1
print(s )

#To find the number and its square
# i=1
# while i<=10:
#     print(i,i**2)
#     i+=1

#Number sequence like 10,20,30,...300
# i=10
# while i<=300:
#     print(i, end=" ")
#     i+=10

# Print first 10 natural no in reverse order
# i=10
# while i>=1:
#     print(i)
#     i-=1

#first 10 natural numbers
# i=1
# while i<=10:
#     print(i)
#     i+=1

#BREAK STATEMENT

#Guess the correct number
# while True:
#     a=int(input("Guess a number btwn 1-10: "))
#     if a==7:
#         print("Correct! you guessed the number")
#         break
#     else:
#         print("Wrong guess,try again")

#CONTINUE STATEMENT

#print no 1-10 but skip 5
# i=1
# while i<=10:
#     if i==5:
#         i+=1
#         continue
#     print(i)
#     i+=1

#print only odd no btwn 1-10 skip even no
# i=1
# while i<=10:
#     if i%2==0:
#         i+=1
#         continue
#     print(i)
#     i+=1

#program that ask user to enter 5 numbers skip all negative numbers
# a=0
# while a<5:
#     b=int(input("Enter 5 no: "))
#     if b<0:
#         continue
#     print(b)
#     a+=1

#print no from 1-15 skip all multiple of 3
# i=1
# while i<=15:
#     if i%3==0:
#         i+=1
#         continue
#     print(i)
#     i+=1

#Reverse of a number
a=int(input("Enter a number: "))# 678
i=0
while a>0:# 678>0 67>0 6>0 0>0 False
    rem=a%10# 8 7 6
    i=i*10+rem# 8 87 876
    a=a//10# 67 6 0
print(i)# 8 87 876

#Palindrome
a=int(input("Enter a number: "))#454
i=0
temp=a#454
while temp>0:# 454>0
    rem=temp%10# 4
    i=i*10+rem #4
    temp=temp//10 #45
if a==i: 
    print("It is a palindrome")
else:
    print("Not a palindrome")




