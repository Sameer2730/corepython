#1)PRINHELLO WORLD USING A FUNCTION
def greet():
    print("hello world")
greet()
# 2)PRINT YOUR NAME
def my_name():
    print("sameer")
my_name()
# 3)PRINTS CLG NAME 
def clg_name():
    print("sri vasavi institute of engineering and technology")
clg_name()
# 4) PRINT CITY
def city():
    print("machilipatnam")
city()
# 4) function calls multiple times
def greet():
    print("hello sameer")
greet()
greet()
greet()
greet()
greet()
greet()
#5)FUNCTION WITH ONE PARAMETER
def student(name):
    print("student name:",name)
student("sameer")
#6)ADD TWO NUMBERS
def add(a,b):
    print(a+b)
add(10,20)
# 7)RETURN VALUE 
def add(a,b):
    return a+b
result=add(10,20)
print(result)
# 8) square number
def square(number):
    return number*number
result=square(2)
print(result)
#9)DIFFERENCE BTW PRINT AND RETURN
def square(number):
    return number*number
result=square(5)
print(result)
#10)default parametres
def greet(name="sameer"):
    print("welcome",name)
greet()
###########################################################################
#############################################################################
###########################################################################
#############################################################################

###########################################################################
#############################################################################
# 1)CREATE A FUNCTION TO PRINT HELLO WORLD
def greet():
    return "hello world"
print(greet())
# with return
def hello_world():
    return "hello world"
print(hello_world)
# 2)create a function to print  your name 
def my_name():
    print("mohammad sameer")
my_name()
############################################################2)
def my_name():
    return "sameer"
print(my_name())
#3)add two numbers
def add(a,b):
    result=a+b
    print(result)
add(10,20)
############################################3)
def add(a,b):
    return a+b
print(add(5,3))
#4)function to subtracty two numbers
def subtract(a,b):
    result=a-b
    print(result)
subtract(10,20)
####################################################
def subtract(a,b):
    return a-b
print(subtract(5,3))
#5)MULTIPLY TWO NUMBERS
def multiply(a,b):
    result=a*b
    print(result)
multiply(2,2)
#####################################################
def multiply(a,b):
    return a*b
print(multiply(2,2))
#6)DIVIDE TWO NUMBERS
def divide(a,b):
    result=a//b
    print(result)
divide(4,2)
####################################
def divide(a,b):
    return a/b
print(divide(4,2))
#7)FIND SQUARE OF A NUMBER
def square(number):
    result=number*number
    print(result)
square(2)
##########################################
def square(number):
    return number*number
print(square(5))
#8)FIND CUBE OF A NUMBER
def cube(number):
    result=number*number*number
    print(result)
cube(2)
##############################
def cube(number):
    return number*number*number
print(cube(2))
#9)FIND REMAINDER OF TWO NUMBERS
def remainder(a,b):
    result=a%b
    print(result)
remainder(6,2)
###################################################
def remainder(a,b):
    return a%b
print(remainder(10,3))
#10)check evven or odd
def check_even_odd(number):
    if number%2==0:
        print("even")
    else:
        print("odd")
check_even_odd(2)
############################################################
def check_even_odd(number):
    if number%2==0:
        return("even")
    else:
        return("odd")
print(check_even_odd(2))
# 11)FIND LARGEST OF TRWO NUMBERS
def largest(a,b):
    if a>b:
        print("largest of ",a)
    else:
        print("largest of",b)
largest(10,20)
########################################################
def largest(a,b):
    if a>b:
        return "largest is",a
    else:
        return "largest is",b
print(largest(2,3))
#12 FIND SMALLEST OF TWO NUMBERS
def smallest(a,b):
    if a<b:
        print("smallest number is",a)
    else:
        print("smallest nunmber is",b)
smallest(10,20)
####################################33
def smallest(a,b):
    if a>b:
        return "smallest number is",a
    else:
        return "smallest number is",b
print(smallest(2,3))

#13)calculate simp]le intrest
def simple_intrest(p,r,t):
    result=(p*r*t)/100
    print(result)
simple_intrest(10000,5,2)
###############################
def simple_intrest(p,r,t):
    return (p*r*t)/100
print(simple_intrest(10000,5,2))
#14)AREA OF RECTANGLE9
def area_of_rectangle(length,width):
    area=length*width
    print(area)
area_of_rectangle(5,3)
#######################333
def area_of_rectangle(length,breadth):
    return length*breadth
print(area_of_rectangle(10,5))
#15)perimeter of rectangle
def perimeter_of_rectangle(length,width):
    perimeter=2*(length+width)
    print(perimeter)
perimeter_of_rectangle(10,5)
####################################
def perimeter_of_rectangle(length,width):
    return  2*length+width
print(perimeter_of_rectangle(10,5))
#)area of circle
def area_of_circle(radius):
    area=3.14*radius*radius
    print(area)
area_of_circle(1)
######################333
def area_of_circle(radius):
    return 3.14*radius*radius
print(area_of_circle(2))
# 17)print numbers  sum from 1 to n
def sum_numbers(n):
    total=0
    for i in range(1,n+1):
        total+=i
    return total
print(sum_numbers(3))


#18)print even numbers from 1 to n
def even_numbers(n):
    for i in range(2,n+1,2):
        print(i)
even_numbers(10)
################
def even_numbers(n):
    result=[]
    for i in range(1,n+1):
        if i%2==0:
            result.append(i)
    return result
print(even_numbers(10))
################## return usingh
def even_numbers(n):
    result=[]
    for i in range(2,n+1):
        if i%2==0:
            result.append(i)
    return result
print(even_numbers(10))
#19)PRINT ODD NUMBERS FROM 1 TO N
def odd_numbers(n):
    result=[]
    for i in range(1,n+1,):
        if i%2!=0: 
            result.append(i)
    return result
print(odd_numbers(10))
#########################
def odd_numbers(n):
    result=[]
    for i in range(1,n+1):
        if i%2!=0:
            result.append(i)
    return result
print(odd_numbers(10))
#20)sum of first n numgers
def sum_of_n_numbers(n):
    result=[]
    total=0
    for i in range(1,n+1):
        result.append(i)
        total+=i
    return total
print(sum_of_n_numbers(3))

# 21)FACTORIAL OF A NUMBER 
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
        print(fact)
factorial(3)
######################
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
print(factorial(5))

# 22)COUNT DIGITS IN A numbber
def count_digits(number):
    count=0
    while number>0:
        count+=1
        number=number//10
        print(count)
count_digits(12345)
####################333333
def count_digits(n):
    count=0
    for i in str(n):
        count+=1
    return count
print(count_digits(12345))
# 23)reverse a number 
def reverse_number(n):
    n=str(n)
    result=""
    for i in n:
        result=i+result
    return int(result)
print(reverse_number(4321))
#24)SUM OF DIGITS
def sum_of_digits(n):
    total=0
    n=abs(n)
    for i in str(n):
        total=total+int(i)
    return total
print(sum_of_digits(1234))
#25)PALINDROME NUMBER
def palindrome_number(n):
    original=str(n)
    reverse=""
    for i in original:
        reverse=i+reverse
    return original==reverse
print(palindrome_number(111))
# 26) leap year
def leap_year(year):
    if year%4==0 and year%2==0:
        return True
    else:
        return False
print(leap_year(2024))
#27)MAX OF THREE NUMBERS
def max_three_numbers(a,b,c):
    max_value=a
    for i in [b,c]:
        if i>max_value:
            max_value=i
    return max_value
print(max_three_numbers(10,25,15))
#####################
def add(a,b):
    return a+b
print(add(3,4))

def greet():
    return "sameer"
print(greet())
############################################################333
###################################################333
# MONDAY PRACTICE
def greet():
    print("sameer")
greet()
###########
def greet():
    return "sameer"
print(greet())
###################################
# function with parametres
def add(a,b):
    print(a+b)
add(2,3)
####################
def add(a,b):
    return a+b
print(add(2,3))
##############
# defaukt argumebts
# def function_name(parametre=value):
def greet(name="sameer"):
    print("hello",name)
greet()
greet("ali")
################################## default arguments and keyword argument
def greet():
    print("hello sameer")
greet()
###################################
def add(a,b):
    print(a+b)
add(2,3)
#######################333
def add(a,b):
    return a+b
result=add(2,3)
print(result)
####################
def square(z):
    return z*z
result=square(2)
print(result)
###########################################3
def student(name="sameer"):
    print("hello,",name)
student()
##########################3
def details(name,age):
    print(name,age)
details("sameer",20)
########################
############################################################################################################################
def greet(name):
    print("helllo",name)
greet("sameeer")
#################3
def greet(name):
    print("hello",name)
greet("sameer")
###############################
def add(a,b):
    print(a+b)
add(4,5)
##############################################3
def name(name,age):
    print(name,age)
name("sameer",30)
name("prashanth",400)
name("mubashi",60)
#################
def value():
    return 10
x=value()
print(x)
#################33
def name():
    return "sameer"
print(name())

##########
def add():
    return 5+10
print(add())
###############
def multiply():
    return 5*5
print(multiply())
#################
def subtract():
    return 10-5
print(subtract())
########################3
def add(n):
    return n*n
print(add(5))
#######################
def add(a,b):
    return a+b
print(add(5,10))
##########################3
def greet(name):
    return "hello",name
print(greet("sameer"))
#######################3
def area(l,w):
    return l*w
print(area(5,10))
##########################3333
def check(age):
    return age>=18
print(check(10))
###################################
def calculate(name):
    return "sameer","pandu","arsha","mubbbu"
print(calculate(name))
################3
def calculate(a,b):
    return a+b,a-b
x,y=calculate(2,3)
print(x)
print(y)
'######################################'
#functyion inside function
def add(a,b):
    return(a+b)
def multiply(a,b):
    return(a*b)
def subtract(a,b):
    return(a-b)
print(add(2,3))
print(multiply(2,3))
print(subtract(4,5))
#########################3
def largest(a,b):
    if a>b:
        return a
    else:
        return b
print(largest(6,9))
###########################33
def total():
    s=0
    for i in range(1,6):
        s=s+i
    return s
print(total())
###############################################3333
def add(a,b):
    return a+b
print(add(4,11))
############33
def add(a,b):
    return a+b
print(add(10,22))
#######################
def greet(name):
    return "sameer"
print(greet(name))
############################3
def caclculate(a,b):
    return a+b,a-b
print(calculate(5,10))
######################33333
def test():
    print("start")
    return
print("end")
test()
##########
def add():
    print(10+20)
print(add())
########################3
def add():
    return 10+20
print(add())
############################3
def marks():
    return 30,50
student=marks()
print(student)
###################
def square(num):
    return num*num
calc=square(50)
print(calc)
##############333
def check(age):
    if age>18:
        return "eligible"
    else:
        return "not eligible"
print(check(20))
###############################3
def check(age):
    if age>18:
        return "eligible"
    else:
        return "not eligible"
print(check(50))
#############################33
def double(x):
    return x*5
def total():
    return double(5)
print(total())
#########################33
def double(x):
    return x*6
def total():
    return double(10)
print(total())
#############
def test():
    return 
print(test())
#####################################
def outer():
    print("outer function")
    def inner():
        print("inner function")
    inner()
outer()
########################3
def outer():
    def inner():
        return 50
    return inner()
print(outer())
#######################
def outer():
    x=100
    def inner():
        print(x)
    inner()
outer()
#######################
def calculator(a,b):
    def add():
        return a+b
    def sub():
        return a-b
    def mult():
        return a*b
    def division():
        return a/b
    print(add())
    print(sub())
    print(mult())
    print(division())
calculator(5,10)
###################################33
def numbers(*args):
    print(args)
numbers(10,20,30,440,550,660,770,330,330,220,1)
##########################
def numbers(*args):
    for i in args:
        print(i,end=" ")
numbers(10,20,30,40,49,50)
###############################33
def multiplication(*args):
    for i in args:
        print(i*i)
multiplication(2,3,4,5)
#####################3
def total(*args):
    sum=0
    for i in args:
        sum=sum+i
    return sum
print(total(3,4,5,6,7))
###################
def student(name,*marks):
    print(marks)
    print(name)
student("sameer",40,30,50,60,70,40)
###########
def largest(*args):
    print(min(args))
largest(2,3,4,5,6,7,8,9,10)
##############
def students(**kwargs):
    print(kwargs)
students(name="sameer",age=21,marks=500,qualifications="btechaiml")
####################
def details(**kwargs):
    for key,value in kwargs.items():
        print(key,value)
details(name="sameer",age=30,city="machilipatnam")
################################################################33
def details(**kwargs):
    print(kwargs)
details(name="sameer",age=30,marks=500)
#############
def students(**kwargs):
    for key,value in kwargs.items():
        print(key,value)
students(name="sameer",age=30,marks=600)
##################
def profile(**kwargs):
    print("details")
    for key,value in kwargs.items():
        print(kwargs)
profile(name="sameer",clg="vasavi",branch="mtm")
##################
def student():
    name="sameer"
    print(name)
student()
###########################
def student():
    name="prashanth"
    print(name)
student()
######################3
def total(**kwargs):
    sum=0
    for value in kwargs.values():
        sum=sum+value
    print(sum)
total(math=50,science=60,english=60)
def show(**kwargs):
    for value in kwargs.values():
        print(value)
show(name="sameer",age=21,marks=60)
##############
def add(a,b):
    return a+b
print(add(2,3))
##################33
add=lambda a,b:a+b
print(add(2,3))
###############
square=lambda x:x*x
print(square(3))
################3
check=lambda x:"even" if x%2==0 else "odd"
print(check(8))
###########################33
maximum=lambda a,b:a if a>b else b
print(maximum(10,20))
###########################################33
numbers=[1,2,3]
result=[]
for i in numbers:
    result.append(i*2)
print(result)
###########
numbers=[1,2,3,4]
result=map(lambda x:x*2,numbers)
print(list(result))
##############################33
numbers=[1,2,3,4,5,6]
result=list(map(lambda x:x*2,numbers))
print(result)

##################/5
numbers=[1,2,3,4,5,6,7]
result=list(map(lambda x:x*2,numbers))
print(result)
###############3
numbers=[10,20,30,40,50]
result=map(str,numbers)
print(result)
#####################################
numbers=[1,2,3,4,5,6]
result=map(lambda x:x%2==0,numbers)
print(list(result))
#############3\
def square(n):
    return n*n
print(square(5))
###################33
numbers=[1,2,3,4,5,6]
result=list(map(lambda x:x*2,numbers))
print(list,result)
################
add=lambda a,b,c:a+b+c
print(add(10,20,30))
#############################
numbers=[1,2,3,4,5,6,7,8,9]
result=list(filter(lambda x:x%2==0,numbers))
print(result)
#################3
numbers=[1,2,3,4,5,6,7,8,9]
odd=list(filter(lambda x:x%2!=0,numbers))
print(odd)
###########################333
numbers=[10,20,50,100,200,40,20]
result=list(filter(lambda x:x>50,numbers))
print(result)
################3
name=["sameer","ramu","sam","prakash","sami","mubashira","prashanth"]
result=list(filter(lambda x:len(x)>4,name))
print(result)
##############
numbers=[-1,-2,-3,-4,5,6,7,8]
result=list(filter(lambda x:x<0,numbers))
print(result)
##############333
numbers=[10,20,30]
result=[]
for i in numbers:
    result.append(i+5)
print(result)
##############
numbers=[10,20,30]
result=list(map(lambda x:x+5,numbers))
print(result)
###########
numbers=[1,2,3,4,5,6,7,8,9]
result=list(map(lambda x:x*x,numbers))
print(result)
###########
names=["sameer","ali","john"]
result=list(map(lambda x:x.lower(),names))
print(result)
###########################33
numbers=[1,2,3]
result=list(map(lambda x:str(x),numbers))
print(result)
######################333
numbers=[1,2,3,4,5]
result=list(map(lambda x:x*2,numbers))
print(result)
##########
def square(x):
    return x*x
result=list(map(square,numbers))
print(result)
###############33
def add(x):
    return x+5
marks=[10,20,30]
print(list(map(lambda x:x+5,marks)))
###33
from functools import reduce
numbers=[10,20,30,40]
result=reduce(lambda x,y:x+y,numbers)
print(result)
###################
from functools import reduce
numbers=[2,3,4,5]
result=reduce(lambda x,y:x*y,numbers)
print(result)
########################33
name=["sameer","pavan","prashanth","ali"]
marks=[20,30,40,50]
result=list(zip(name,marks))
print(result)
################3
name=["sameer","prashanth"]
marks=[90,80]
grade=["A+","A"]
result=list(zip(name,":",marks,grade))
print(result)
############################33
names=["sameer","ali","john"]
for name in names:
    print(name,end=" ")
#############33
names=["sameer","ali","john","mubashi"]
for index,name in enumerate(names):
    print(index,name)

####################################################33
names=["A","B","C","D","E"]
for index,name in enumerate(names):
    print(index,name)
##############3
marks=[90,85,75,65]
for rollno,name in enumerate(marks,start=48):
    print("rollno:",rollno, "marks:",name)

#################################################################3
# file handlimg
file=open("demo.txt","r")
data=file.read()
print(data)
file.close()
###########################
