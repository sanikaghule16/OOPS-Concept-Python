#class and object
class Dog:
    color="black"
    age=3
    def doginfo(self):
        print("dog color is:",self.color)
        print("dog age is:",self.age)
tommy=Dog()
print(tommy.color)
tommy.doginfo()

#single Inheritance

class Person: #parent class
    def show(self):
        print("i am a person")
class Student(Person): #student class
    def study(self):
        print("i am a student")
s1=Student()# object created with child class
s1.show()#parent class method called
s1.study()

#multiple inheritance
class Mother:
    mothername=""
    def mother(self):
        print(self.mothername)
class Father:
    fathername=""
    def father(self):
        print(self.fathername)
class son(Mother,Father):
    def parents(self):
        print("father:",self.fathername)
        print("mother:",self.mothername)
s1=son()
s1.fathername="Dattatray"
s1.mothername="Yogita"
s1.parents()
print("--------------------------------------------------------")

#polymorphism
def add(x,y,z=0):
    return x+y+z
print(add(2,3))
print(add(2,3,4))
