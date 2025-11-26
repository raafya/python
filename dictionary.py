#count how many times each no appears
# numbers=[1,2,2,3,4,4,4,5]
# count={}
# for i in numbers:
#     if i in count:
#         count[i]+=1
#     else:
#         count[i]=1
# print(count)

# #Swap keys and values in a dictionary
# data={'x':10,'y':20,'z':30}
# swap={value: key for key,value in data.items()}
# print(swap)

# #or
# data={'x':10,'y':20,'z':30}
# swapped={}
# for i,j in data.items():
#     swapped[j]=i
# print(swapped)

# #Take two list and create a dictionary
# keys=['name','age','city']
# values=['Alice',25,'New York']
# dict=dict(zip(keys,values))
# print(dict)

# #or
# keys=['name','age','city']
# values=['Alice',25,'New York']
# person={}
# for i in range(len(keys)):
#     person[keys[i]]=values[i]
# print(person)

# #Sum of all values in dictionary
# data={'a':10,'b':20,'c':30}
# total=0
# for i in data.values():
#     total=total+i
# print(total)

# #Create dict of no 1-5 and their cubes
# cube={i:i**3 for i in range(1,6)}
# print(cube)

# #or
# cubes={}
# for i in range(1,6):
#     cubes[i]=i**3
# print(cubes)

#Create a dictionary of even no and their cubes
numbers={x:x**3 for x in range(1,11) if x%2==0}
print(numbers)

#Convert two list into a dictionary
a=[1,2,3]
b=['x','y','z']
d={a[i]:b[i] for i in range(len(a))}
print(d)

#create dict with words as key and their lengths as value
# dict={'apple','orange','grape'}
# d={i:i(len(dict))}