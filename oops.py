#  OOPS CONCEPTS START
class car:
    pass
c1=car()
c2=car()
c3=car()
c4=car()
print(c1)
print(c2)
print(c3)
print(c4)


#############################333
class student:
    def __init__(self):
        print("student created")
s1=student()
s2=student()
s3=student()
s4=student()
s5=student()
s6=student()
###############
class student:
    def __init__(self,name):
        self.name=name
student("sameer")
######################################
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s2=student("rahul")
print(s1.name)
print(s2.name)
###################333
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s2=student("rahul")
print(s1)
print(s2)
####################333
class student:
    def __init__(self,name):
        print("self:",self)
        self.name=name
s1=student("sameer")
######################3
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("name:",self.name)
s1=student("sameer")
s2=student("rahul")
s1.show()
s2.show()
############
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("name",self.name)
s1=student("sameer")
s2=student("rahul")
s1.show()
s2.show()
############################################3
class bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def show(self):
        print(self.name,self.balance)
s1=bankaccount("sameer",1000)
s2=bankaccount("rahul",500)
s1.show()
s2.show()
#######################333
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("name",self.name)
s1=student("sameer")
s2=student("prashanth")
s1.show()
s2.show()
############################333
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
print(s1.name)
##########################################333
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s1.name="kiran"
print(s1.name)
#####################################
class student:
    def __init__(self,name):
        self.name=name
s1=student("prashanth")
print(s1.name)
#############
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s2=student("prashanth")
print(s1.name)
print(s2.name)
############################################
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s1.name="prakash"
print(s1.name)
###################3
class student:
    def __init__(self,name):
        print(self)
        self.name=name
s1=student("sameer")
s2=student("pavan")
####################
class student:
    def __init__(self,name):
        self.name=name 
s1=student("sameer")
s2=student("prav")
s1.name="sam"
print(s1.name)
print(s2.name)
#####################################33
class student:
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s2=student("prashanth")
s1.name="pandu"
s2.name="arsha"
print(s1.name)
print(s2.name)
###############################
class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def show(self):
        print("name:",self.name)
        print("age:",self.age)
        print("marks:",self.marks)
        print('____________________________________')
s1=student("sameer",20,85)
s2=student("pandu",20,95)
s3=student("prashath",20,80)
s1.show()
s2.show()
s3.show()
###############################################################################
class student:
    def __init__(self,name,age,marks,percentage):
        self.name=name
        self.age=age
        self.marks=marks
        self.percentage=percentage
    def show(self):
        print("name:",self.name)
        print("age:",self.age)
        print("marks:",self.marks)
        print("percentage:",self.percentage)
        print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
s1=student("sameer",20,85,75)
s2=student("prashanth",20,80,70)
s3=student("pavan",21,86,78)
s4=student("rohan",21,90,79)
s1.show()
s2.show()
s3.show()
s4.show()
#######################
class student:
    def __init__(self,name,age):
        self.name=name 
        self.age=age
s1=student("sameer",20)
print("name:",s1.name)
print("age:",s1.age)
#########################################
# class student:
#     def __init__(self):
#         print("student object created")
# s1=student()
# s2=student()
#####################
# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# s1=student("sameer",20)
# s2=student("prashanth",20)
# print(s1.name,s1.age)
# print(s2.name,s2.age)
# ####################
# class car:
#     def __init__(self,brand):
#         self.brand=brand
# c1=car("bmw")
# c2=car("audi")
# print(c1.brand)
# print(c2.brand)
# ##########
# class student:
#     def __init__(self):
#         self.name="unkown"
#         self.age=0
# s1=student()
# print(s1.name,s1.age)
# ##########
# class house:
#     def __init__(self):
#         self.walls="built"
#         self.electricity="connected"
#         self.doors="installed"
#         print("house is constructed")
############################################################
class house:
    def __init__(self):
        self.walls="built"
    def open_door(self):
        print("door opened")
    def turn_on_fan(self):
        print("fan is on")
#######################################
#INSTANCE METHOD
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("name:",self.name)
s1=student("sameer")
s1.show()
######class method
# class student:
#     college="vasavi"
#     def show_college(cls):
#         print("college",cls.college)
# student.show_college()
########
class math:
    def add(a,b):
        print("sum:",a+b)
math.add(2,3)
#####################3
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
s1=student("sameer",21)
print(s1.name,s1.age)
#######################
class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
s1=student("sameer",20,95)
print(s1.name,s1.age,s1.marks)
#####################
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print(self.name)
s1=student("sameer")
s1.show()
###########################################3
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("name is:",self.name)
s1=student("sameer")
s1.show()
#############################3
class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def show(self):
        print(self.name,self.age,self.marks)
s1=student("sameer",20,90)
s1.show()
######################################################
class student:
    clg="vasavi"
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s2=student("ravi")
print(s1.clg,s2.clg)

print('#######################################################3')

####################################3
class student:
    clg="vasavi colledge"
    def __init__(self,name):
        self.name=name
s1=student("sameer")
s2=student("ravi")
s1.clg="gudlawalleru"
print(s1.clg)
print(s2.clg)
#####################33
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print(self.name)
s1=student("sameer")
s1.show()
#################################3
# class student:
#     clg="sri vasavi colledge"
#     def show_clg(cls):
#         print(cls.clg)
# student.show_clg()
######################################3
class student:
    def add(a,b):
        return a*b
print(student.add(2,6))

#################
class test:
    value=10
    def show(self):
        print(self.value)
    def show2(cls):
        print(cls.value)
    def show3(vsl):
        print("hello")
t=test()
t.show()
t.show2()
t.show3()
######################################
# INHERITANCE
print('#############################################################')
print('#############################################################################')
print('###############################################################################################')
print('#####################################################################################################################')
class parent:
    def show(self):
        print("this is a parent class")
class child(parent):
    pass
c=child()
c.show()
########
class child(parent):
    def show(Self):
        print("child method")
##################################33
class animal:
    def eat(self):
        print("eating food")
animal.eat(animal)
#########################
class student:
    def study(self):
        print("studying a maths")
s1=student()
s1.study()
##############################################
class student:
    def show(self,name):
        print(name)
s1=student()
s1.show("sameer")
######################
class student:
    def show(self,name):
        print(name)
s1=student()
s1.show("sameer")
#########################################333
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("name:",self.name)
s1=student("sameer")
s1.show()
###################################################################
class animal:
    def eat(self):
        print("animal is eating")
class dog(animal):
    def bark(self):
        print("dog is barking")
d=dog()
d.eat()
d.bark()
#################################3
class parent:
    def __init__(self,name):
        self.name=name
class student(parent):
    def show(self):
        print(self.name)
s=student("sameer")
s.show()
#################
class animal:
    def sound(self):
        print("animal makes sound")
class dog(animal):
    def bark(self):
        print("akshaya is barking")
d=dog()
d.bark()
d.sound()
####################################################3
###################################33
class father:
    def work(self):
        print("father is working")
class son(father):
    def studying(self):
        print("son is studying")
s=son()
s.studying()
s.work()
####################################################3
###################################################################33
##########mobile smartphoe
class mobile:
    def call(self):
        print("calling")
class smartphone(mobile):
    def camera(self):
        print("taking photoes")
d=smartphone()
d.camera()
d.call()
###############################
class vehicle:
    def drive(self):
        print("vehicle with drive")
class car(vehicle):
    def speed(self):
        print("car fast moving")
c=car()
c.speed()
c.drive()
###############################
class person:
    def __init__(self,name):
        self.name=name
class student(person):
    def show(self):
        print(self.name)
s=student("sameer")
s.show()
################################
class animal:
    def sound(self):
        print("animal")
class cat(animal):
    def drink(self):
        print("cat drinks milk")
c=cat()
c.drink()
c.sound()
##################################################################
class father:
    def work(self):
        print("father is working")
class son(father):
    def study(self):
        print("son is studying")
c=son()
c.study()
c.work()
#########################################3
class bird:
    def fly(self):
        print("bird is flying")
class eagle(bird):
    def sky(self):
        print("eagle will fly high")
c=eagle()
c.sky()
c.fly()
#####################################33
#############################################33
class parent:
    def __init__(self,name):
        self.name=name
class student(parent):
    def studying(self):
        print("student is studying")
s=student("sameer")
s.studying()
######################################################################################################3333
#####################################################################################################3
##############################################################################################3333333
print("PRACSTOSING ALL CODES")
class student:
    def show(self):
        print("iam student")
s1=student()
s1.show()
##############################################3
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=student("sameer")
s1.display()
##########################
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=student("sameer")
s1.display()
############################
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=student("sameer")
s1.display()
#################################################
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=student("ali")
s1.display()
######################################
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)
s1=student("sameer",20)
s1.display()
##################################################################
class student:
    def __init__(self,name,age,marks,clg):
        self.name=name
        self.age=age
        self.marks=marks
        self.clg=clg
    def display(self):
        print(self.name)
        print(self.age)
        print(self.marks)
        print(self.clg)
s1=student("sameer",20,90,"sri vasavi institute of engineering and technology")
s1.display()
###############################
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=student("sameer")
s1.display()
#################################################3
class dog:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=dog("puppy")
s2=dog("scoopy")
s3=dog("rocky")
s1.display()
s2.display()
s3.display()
#############################333
class dog:
    def __init__(self,name):
        self.name=name
    def bark(self):
        print("the dog is barking")
s1=dog("rockey")
s1.bark()
##############################################
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)
s1=student("sameer",20)
s2=student("pandu",24)
s3=student("arsha",35)
s1.display()
s2.display()
s3.display()
####################################3
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
s1=student("sameer")
s1=student("ali")
s1.display()
############################################33
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        return self.name,self.age
s1=student("sameer",20)
name,age=s1.display()
print(name)
print(age)
###############################3
class animal:
    def __init__( self,name):
        self.name=name
class dog(animal):
    def barks(self):
        print("the dog is barking")
s=dog("sameer")
s.barks()
#############################################
class animal:
    def __init__(self):
        print("animal constructor")
class dog(animal):
    def __init__(self):
        print("dog standing on road")
d=animal()
d=dog()
#############################3333
class person:
    def __init__(self):
        self.name="sameer"
class student(person):
    def show(self):
        print(self.name)
s=student()
s.show()
###########
class dog:
    def bark(self):
        print("bow bow")
d=dog()
d.bark()
########################################33
class student:
    def __init__(self):
        self.age=20
    def show(self):
        print(self.age)
s=student()
s.show()
#############################33
class student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("self.name:",self.name)
s=student("sameer")
s.display()
#######################################33
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)
s=student("sameer",20)
s2=student("prashanth",30)
s.display()
s2.display()
#####################
class human:
    def speak(self):
        print("human is speaking")
class student(human):
    def study(self):
        print("student is studying")
s=student()
s.speak()
s.study()
#################################
class animal:
    def fly(self):
        print("bird  is flying")
class zebra(animal):
    def line(self):
        print("zebra has both black and white lines")
class ziraffee(animal):
    def tallest(self):
        print("ziraffee is tallest")
class cheethah(animal):
    def fastest(self):
        print("fastest")
class horse(animal):
    def fastrunner(self):
        print("fastest runner")
s=animal()
s.fly()
s=zebra()
s.line()
s=ziraffee()
s.tallest()
s=cheethah()
s.fastest()
s=horse()
s.fastrunner()
#####################################33
class animal:
    def living(self):
        print("animal is living")
class cow:
    def milk(animal):
        print("cow gives milk")
class cat:
    def drinks(animal):
        print("cat drinks milk")
class dog:
    def bark(animal):
        print("dog always bark")
s=animal()
s.living()
s=cow()
s.milk()
s=cat()
s.drinks()
s=dog()
s.bark()
#################################
class animal:
    def eat(self):
        print("all animals eat and drink")
class dog(animal):
    def chicken(self):
        print("dog eating chicken")
class puppy(animal):
    def milk(self):
        print("puppy drinking milk")
s=animal()
s.eat()
s=dog()
s.chicken()
s=puppy()
s.milk()
#########################
#####single level imheritamce
class animal:
    def eat(self):
        print("animal is eating")
class dog(animal):
    def bark(self):
        print("dog is barking")
c=dog()
c.eat()
c.bark()
############################3
class father:
    def work(self):
        print("father is working")
class mother:
    def housewife(self):
        print("mother is a housewife")
class son(father,mother):
    def study(self):
        print("son is studying")
s=son()
s.work()
s.housewife()
s.study()
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
class animal:
    def eat(self):
        print("all animals eat")
class dog(animal):
    def milk(self):
        super().eat()
        print("dog drinks milk")
c=dog()
c.eat()
###################33
class animal:
    def __init__(self):
        print("animal constructor")
class dog(animal):
    def __init__(self):
        super().__init__()
        print("dog constructor")
d=dog()
#############################################3
class animal:
    def sound(self):
        print("animal makes sound")
class dog(animal):
    def sound(self):
        print("dog sound is bow bow")
class cat(animal):
    def sound(self):
        print("cat sound is meow meow")
a=animal()
a.sound()
d=dog()
d.sound()
c=cat()
c.sound()
#######################
class dog:
    def sound(self):
        print("dog barks")
class cat:
    def sound(self):
        print("cat sound is meow meow")
def something_sound(obj):
    obj.sound()
d1=dog()
c1=cat()
something_sound(d1)
something_sound(c1)
##############################3333
class parent:
    def __init__(self):
        print("parent is working")
class student(parent):
    def __init__(self):
        super().__init__()
        print("student is studying")
s=student()
##########
class person:
    def __init__(self,name):
        self.name=name
class student(person):
    def __init__(self,name,roll):
        super().__init__(name)
        self.roll=roll
s=student("sameer",48)
print(s.name)
print(s.roll)
######################
class parent:
    def __init__(self,name):
        self.name=name
        print("parent is working")
class student(parent):
    def __init__(self):
        super().__init__(name)
        print("student is studying")
s=student()
###################
class father:
    def work(self):
        print("father is working")
class mother:
    def housewife(Self):
        print("mother is a homemaker")
class son(father,mother):
    def study(self):
        print("son  is studying")
s=son()
s.work()
s.housewife()
s.study()
#################3
class grandparent:
    def home(self):
        print("he is security guard")
class father(grandparent):
    def work(self):
        print("he work in bank")
class son(father):
    def study(self):
        print("son is studying")
s=son()
s.home()
s.work()
s.study()
############################################3
class animal:
    def sound(self):
        print("animal is sounding")
class dog(animal):
    def sound(self):
        print("dog makes sound")
s=dog()
s.sound()
#######################################3
class student:
    def work(self):
        print("student is working")
class teacher(student):
    def work(self):
        super().work()
        print("teacher is also working")
s=teacher()
s.work()
##############################
class parent:
    def __init__(self):
        self.name=name
        print("parent is working")
class student(parent):
    def __init__(self):
        super().__init__()
        print("student is working")
s=student()
######POLYMORPHISM
class animal:
    def sound(self):
        print("animal makes sound")
class dog(animal):
    def sound(self):
        print("dog makes sound")
class cat(animal):
    def sound(self):
        print("cat calls meow meow")
a=animal()
d=dog()
c=cat()
a.sound()
d.sound()
c.sound()

####################
class animal:
    def sound(self):
        print("animal makes sound")
class dog(animal):
    def sound(self):
        super().sound()
        print("dog makes sound")
d=dog()
d.sound()
#########################
class animal:
    def __init__(self):
        print("animal sound")
class student(animal):
    def __init__(self):
        super().__init__()
        print("student studying")
s=student()
#########################################
class father:
    def work(self):
        print("father is working")
class mother:
    def works(Self):
        print("mother is also working")
class son(father ,mother):
    def study(self):
        print("son is studying")
s=son()
s.study()
s.work()
s.works()
##################333
# class a:
#     def show(self):
#         print("a is working")
# class b(a):
#     def show(self):
#         print("b is also working")
# class c(a):
#     def show(self):
#         print("c is is also working")
# class d(b,c):
#     pass
# D=d()
# a.show()
# b.show()
# c.show()
#############################33
# ENCAPSULATION
class bankaccount:
    def __init__(self):
        self.balance=1000
    def deposit(self,amount):
        self.balance+=amount


#########################3
class animal:
    def sound(self):
        print("animal is making sound")
class dog(animal):
    def sound(self):
        print("dog is making sound")
class cat(animal):
    def sound(animal):
        print("cat making meow")
a=animal()
s=dog()
v=cat()
a.sound()
s.sound()
v.sound()

######################
# ENCAPSULATION
class student:
    def __init__(self):
        self.marks=90
s=student()
print(s.marks)
s.marks=10
print(s.marks)
##########################
class student:
    def __init__(self):
        self.marks=90
s=student()
print(s.marks)
s.marks=180
print(s.marks)
#

##############################################3
class student:
    def __init__(self):
        self.marks=-50
s=student()
print(s.marks)
#####################
class student:
    def __init__(self):
        self.__marks=800
    def show(self):
        return self.__marks
s=student()
print(s.show())
######3######################################33
##########################################33
# pub;llioc 
class student:
    def __init__(self):
        self.name="sameer"
s=student()
s.name="prashanth"
print(s.name)
#######################
class student:
    def __init__(self,age):
        self.age=age
s=student(60)
print(s.age)
#############################33333
class student:
    def __init__(self):
        self.age=1000
s=student()
print(s.age)
#################3
class student:
    def __init__(self):
        self.name="sameer"
s=student()
s.name="mubashu"
print(s.name)
#####################33
class student:
    def start(car):
        print("car started")
s=student()
s.start()
##############################
###########################
##########
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
s1=student("sameer",20)
print(s1.name)
print(s1.age)

######################
class bank:
    def __init__(self,balance):
        self.balance=balance
b=bank(5000)
print(b.balance)
b.balance=10000
print(b.balance)
###################################3
class car:
    def __init__(self,speed):
        self.speed=speed
c=car(60)
print(c.speed)
c.speed=120
print(c.speed)
##############PRIVATE
class student:
    def __init__(self,balance):
        self.__balance=balance
    def get__balance(self):
        return self.__balance
s=student(5000)
print(s.get__balance())
#################################3
class student:
    def __init__(self,age):
        self.__age=age
    def get_age(self):
        return self.__age
s=student(90)
print(s.get_age())

######################
class bank:
    def __init__(self):
        self.__balance=1000
    def get_balance(self):
        return self.__balance
b=bank()
print(b.get_balance())
############################################3
##########################################################
###################################################################33
class student:
    def __init__(self):
        self.name="sameer"
s=student()
s2.name="prashanth"
print(s1.name)
print(s2.name)
##################################
class student:
    def __init__(self,age):
        self.age=21
s1=student()
s1.age=27
print(s1.age)
####################################
class student:
    def __init__(self):
        self.__marks=90
    def get_marks(self):
        return self.__marks
