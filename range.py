# print(list(range(1,10,4)))

#Multiplication table
# num=int(input("Enter a number: "))
# for i in range(1,11):
#     print(i,'*',num,'=',num*i)

#Sum of first 5 numbers
# a=0
# for i in range(1,6):
#     a=a+i
# print(a)
    
#Factorial of a number
# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
#     print("Factorial of", num, "is", fact)

#NESTED FOR

# print 4x4 square of stars using nested for loops
# for i in range(4):
#     for j in range(4):
#         print("*",end=" ")
#     print()

# print a right triangle pattern
# for i in range(1,5):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# # print number triangle
# for i in range(1,5):
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print()

# # Multiplication table(1 to 5)
# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=" ")
#     print()

# # print an inverted * triangle
# for i in range(4,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# # print a pyramid pattern
# rows = 5 
# for i in range(1, rows + 1):
#     print(" " * (rows - i), end="")
#     print("* " * i)

# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print("*",end=" ")
#     print()

# a="hello world"
# print(a[-5:-1])
# print(a[:-1])
# print(a[-1:])
# print(a[::-1])

# a="hello"
# b=a.rjust(12,"h")
# print(b)

# x="welcome to python"
# y=x.split("o",2)
# print(y)

# a="hello\'s ok"
# print(a)

# a="hell\bo"
# print(a)

# a="hello"
# for i in a:
#     print(i)