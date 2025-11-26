# class-human
#     blood
#     identity
#     organs
#     memory
#     emotions
#     def walk()
#         pass
#     def talk()
#         pass
#     def eat()
#         pass
#     def sleep()
#         pass
# objects-alexander,rafiya

# class-remotemodel
#     Name
#     color
#     button-type
#     play()
#     pause()
#     previous()
#     next()
#     ok()

# objects-tv remote,gaming remote,ac remote

# class-laptopmodel
#     Name
#     color
#     gb
#     processor
#     audio()
#     vedio()
#     programming()

# objects-hp,dell,lenovo

# class mobilemodel

# class Car:
#     def start(self,brand,model):
#         print("started",brand,model)
# bmw=Car()
# bmw.start("BMW","i7")
# duster=Car()
# duster.start("Duster","RXZ")

# class Student:
#     def show(self,name,marks):
#         print("students",name,marks)
# rafiya=Student()
# rafiya.show("Rafiya",97)
# ayana=Student()
# ayana.show("Ayana",96)

# class Employee:
#     def details(self,name,salary):
#         print("employee",name,salary)
# Rafiya=Employee()
# Rafiya.details("rafiya",75000)
# sana=Employee()
# sana.details("sana",67000)

# class Mobile:
#     def specs(self,brand,price):
#         print("mobile",brand,price)
# apple=Mobile()
# apple.specs("iphone",75000)
# android=Mobile()
# android.specs("realme",40000)

# class Book:
#     def info(self,title,author,price):
#         print("book",title,author,price)
# book1=Book()
# book1.info("Never lie","Freida",410)
# book2=Book()
# book2.info("Obsessed","James",1192)

# class Teacher:
#     def display(self,name,subject):
#         print("teacher",name,subject)
# sumitha=Teacher()
# sumitha.display("Sumitha","Maths")
# anitha=Teacher()
# anitha.display("Anitha","English")

# class Bankaccount:
#     def create_account(self,name,balance):
#         print("account created for",name,"with balance",balance)
#         self.n=name
#         self.b=balance
#     def deposit(self,amount):
#         self.b=self.b+amount
#         print("deposit amount",amount)
#     def display(self):
#         print("Account holder name:",self.n)
#         print("Account balance:",self.b)
# acc1=Bankaccount()
# acc1.create_account("Rafiya",12000)
# acc1.deposit(4000)
# acc1.display()

# class Employee:
#     def set_details(self,name,salary):
#         print("Employee name",name,"and salary is",salary)
#         self.n=name
#         self.s=salary
#     def increment(self,amount):
#         self.s=self.s+amount
#         print("incremented amount",amount)
#     def show(self):
#         print("employee name",self.n)
#         print("incremented salary",self.s)
# rafiya=Employee()
# rafiya.set_details("Rafiya",45000)
# rafiya.increment(500)
# rafiya.show()    


# class Employee:
#     def __init__(self,name,salary):
#         print("Employee name is",name,"and salary is",salary)
#         self.n=name
#         self.s=salary
#     def bonus(self):
#         bonus_amount=self.s*0.10
#         total_amount=self.s+bonus_amount
#         print("bonus amount is",bonus_amount)
#         print("total amount is",total_amount)
# rafiya=Employee("Rafiya",65000)
# rafiya.bonus()

# class Car:
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model
#     def show(self):
#         print("Car details:",self.brand,self.model)
# Swift=Car("Swift","dezire")
# Swift.show()
# BMW=Car("BMW","i7")
# BMW.show()

# class BankAccount:
#     def __init__(self,name,balance):
#         self.name=name
#         self.balance=balance
#     def deposit(self,amount):
#         self.amount=self.balance+amount
#     def display(self):
#         print("Account details:",self.name,self.amount)
# bank1=BankAccount("Rafiya",54600)
# bank1.deposit(400)
# bank1.display()
# bank2=BankAccount("Ajmal",78000)
# bank2.deposit(2000)
# bank2.display()

#SINGLE INHERITANCE

# class Person:
#     def __init__(self,name,age):
#         self.n=name
#         self.a=age
# class Student(Person):
#     def __init__(self,name,age,roll_no,course):
#         super().__init__(name,age)
#         self.r=roll_no
#         self.c=course
#     def display(self):
#         print(f"Details:\nname={self.n}\nage={self.a}\nroll_no={self.r}\ncourse={self.c}")
# student1=Student("Rafiya",21,25,"BCA")
# student1.display()

# class Employee:
#     def __init__(self,name,salary):
#         self.n=name
#         self.s=salary
# class Manager(Employee):
#     def __init__(self,name,salary,department):
#         super().__init__(name,salary)
#         self.d=department
#     def display(self):
#         print(f"Name = {self.n}\nSalary = {self.s}\nDepartment={self.d}")
# employee=Manager("Rafiya",45000,"Software Engineer")
# employee.display()

# class Animal: 
#     def __init__(self,species):
#         self.s=species
#     def sound(self):
#         print("general messege")
# class Dog(Animal):
#     def __init__(self,species,breed,color):
#         super().__init__(species)
#         self.b=breed
#         self.c=color
#     def display(self):
#         print(f"species={self.s}\nbreed={self.b}\ncolor={self.c}")
# dog=Dog("Canis lupus familiaris","German Shepherd","white")
# dog.display()

# class Teacher:
#     def __init__(self,name,department):
#         self.n=name
#         self.d=department
# class Subject(Teacher):
#     def __init__(self,name,department,subject_name):
#         super().__init__(name,department)
#         self.s=subject_name
#     def display(self):
#         print(f"Teacher details:\nName={self.n}\nDepartment={self.d}\nSubject name={self.s}")
# fathima=Subject("Fathima","BCA","Java")
# fathima.display()

#MULTIPLE INHERITANCE

# class Personal:
#     def __init__(self,name,age,phno):
#         self.name=name
#         self.age=age
#         self.phno=phno
# class Academic:
#     def __init__(self,course,grade):
#         self.c=course
#         self.g=grade
# class Student(Personal,Academic):
#     def __init__(self,name,age,phno,course,grade):
#         Personal.__init__(self,name,age,phno)
#         Academic.__init__(self,course,grade)
#         print(f"Student details:\nname:{self.name}\nage:{self.age}\nphno:{self.phno}\ncourse:{self.c}\ngrade:{self.g}")
# obj=Student("Rafiya",21,8590096829,"BCA","A+")

# class Camera:
#     def capture(self):
#         print("Capturing photo")
# class Phone:
#     def make_calls(self):
#         print("Making a phone call")
# class Smartphone(Camera,Phone):
#     def internet(self):
#         print("internet available")
# obj=Smartphone()
# obj.internet()
# obj.capture()
# obj.make_calls()

# class Person:
#     def __init__(self,name):
#         self.n=name
# class Employee:
#     def __init__(self,id):
#         self.id=id
# class Teacher(Person,Employee):
#     def __init__(self,name,id):
#         Person.__init__(self,name)
#         Employee.__init__(self,id)
#         print(f"name:{self.n},employee id:{self.id}")
# tchr=Teacher("Rafiya",24563)

# class Vehicle:
#     def __init__(self,brand,model):  
#         self.b=brand
#         self.m=model
# class Engine:
#     def __init__(self,power):
#         self.p=power
# class Car(Vehicle,Engine):
#     def __init__(self,brand,model,power):
#         Vehicle.__init__(self,brand,model)
#         Engine.__init__(self,power)
#         print(f"Car brand:{self.b} model:{self.m} engine power:{self.p}")
# obj=Car("Toyota","Fortuner",200)

#MULTILEVEL INHERITANCE
# class Vehicle:
#     def __init__(self,type):
#         self.type=type
#     def display(self):
#         print("Vehicle type:",self.type)
# class Car(Vehicle):
#     def __init__(self,type,brand,model):
#         super().__init__(type)
#         self.b=brand
#         self.m=model
#     def displaycar(self):
#         print("Car brand:",self.b, "model:",self.m)
# class ElectricCar(Car):
#     def __init__(self, type, brand, model,batterycapacity):
#         super().__init__(type, brand, model)
#         self.battery=batterycapacity
#     def display_car(self):
#         print("Battery capacity:",self.battery)
# obj=ElectricCar("Car","tata","tiago ev","59kwh")
# obj.display()
# obj.displaycar()
# obj.display_car()

# class Person:
#     def __init__(self,name):
#         self.n=name
# class Employee(Person):
#     def __init__(self, name,salary):
#         super().__init__(name)
#         self.s=salary
# class Manager(Employee):
#     def __init__(self,name,salary,department):
#         super().__init__(name,salary)
#         self.d=department
#     def display(self):
#         print(f"name:{self.n} salary:{self.s} department:{self.d}")
# obj=Manager("Rafya",57000,"Tester")
# obj.display()

# class Student:
#     def __init__(self,name):
#         self.n=name
# class Graduate(Student):
#     def __init__(self,name,ug):
#         super().__init__(name)
#         self.ug=ug
# class PostGraduate(Graduate):
#     def __init__(self,name,ug,pg):
#         super().__init__(name,ug)
#         self.pg=pg
#     def display(self):
#         print(f"name:{self.n} graduates in:{self.ug} postgraduates in:{self.pg}")
# obj=PostGraduate("Rafya","BCA","MCA")
# obj.display()

# class Animal:
#     def __init__(self,species):
#         self.s=species
# class Mammal(Animal):
#     def __init__(self,species,has_fur):
#         super().__init__(species)
#         self.fur=has_fur
# class Dog(Mammal):
#     def __init__(self,species,has_fur,breed):
#         super().__init__(species,has_fur)
#         self.b=breed
#     def display(self):
#         print(f"species:{self.s} has fur:{self.fur} breed:{self.b}")
# obj=Dog("Canine",True,"Golden Retriever")
# obj.display()

#HIERARCHICAL INHERITANCE
# class Vehicle:
#     def __init__(self,brand,model):
#         self.b=brand
#         self.m=model
# class Car(Vehicle):
#     def carinfo(self):
#         print(f"brand: {self.b} model:{self.m} is a four wheeler car")
# class Bike(Vehicle):
#     def bikeinfo(self):
#         print(f"brand: {self.b} model:{self.m} is a two wheeler bike")
# obj=Car("Toyota","Fortuner")
# obj.carinfo()
# obj2=Bike("Yamaha","R15")
# obj2.bikeinfo()

# class Person:
#     def __init__(self,name,age):
#         self.n=name
#         self.a=age
# class Student(Person):
#     def study(self):
#         print(f"name:{self.n} age:{self.a} is studying")
# class Teacher(Person):
#     def teach(self):
#         print(f"name:{self.n} age:{self.a} is teaching")
# obj=Student("Rafya",21)
# obj.study()
# obj2=Teacher("Catherine",28)
# obj2.teach()

# class Animal:
#     def __init__(self,species):
#         self.s=species
# class Dog(Animal):
#     def sound(self):
#         print(f"{self.s} Make sounds like boww")
# class Cat(Animal):
#     def sound(self):
#         print(f"{self.s} make sounds like meow")
# obj=Dog("Dog")
# obj.sound()
# obj2=Cat("Cat")
# obj2.sound()

# class Employee:
#     def __init__(self,name,salary):
#         self.n=name
#         self.s=salary
# class Manager(Employee):
#     def manage(self):
#         print(f"{self.n} is managing team with salary {self.s}")
# class Devoloper(Employee):
#     def devolop(self):
#         print(f"{self.n} is developer with salary {self.s}")
# obj=Manager("Rafya",57000)
# obj.manage()
# obj2=Devoloper("Zera",55000)
# obj2.devolop()

#HYBRID INHERITANCE

#RAISE
# try:
#     age=int(input("Enter your age: "))
#     if age<18:
#         raise ValueError("Not eligible to vote")
#     else:
#         print("Eligible for vote:",age)
# except ValueError as msg:
#     print(msg)

# try:
#     a=100
#     b=int(input("Enter a number: "))
#     if b==0:
#         raise ZeroDivisionError("Cannot divided by zero")
#     else:
#         result=a/b
#         print(result)
# except ZeroDivisionError as e:
#     print(e)

# try:
#     name=input("Enter a name: ")
#     if not name.isalpha():
#         raise TypeError("Invalid input! please enter a string")
#     else:
#         print("Hello",name)
# except TypeError as t:
#     print(t)

# try:
#     mark=int(input("Enter your mark: "))
#     if mark<0 or mark>100:
#         raise ValueError("Marks must be between 0-100")
#     else:
#         print("your mark is",mark)
# except ValueError as v:
#     print(v)

# try:
#     pas=input("Enter a password: ")
#     if len(pas)<6:
#         raise Exception("password must contain atleast 6 digits")
#     else:
#         print("Valid password",pas)
# except Exception as msg:
#     print(msg)

#ASSERT
# try:
#     a=int(input("Enter a no: "))
#     assert a>0, "it is not a positive no"
#     print("positive no",a)
# except AssertionError as msg:
#     print(msg)

# try:
#     a=input("Enter password: ")
#     assert len(a)>=6, "Enter atleast 6 charecters"
#     print("valid password")
# except AssertionError as d:
#     print(d)

# try:
#     list=[1,2,3,4]
#     assert len(list)>0,"It is an empty list"
#     print("List is not empty",list)
# except AssertionError as error:
#     print(error)

# numerator=int(input("Enter a no: "))
# denominator=int(input("Enter a no: "))
# try:
#     assert denominator !=0, "Denominator cannot be zero"
#     result=numerator/denominator
#     print("denominator is not zero", result)
# except AssertionError as dn:
#     print(dn)
    
#USER DEFINED EXCEPTION

