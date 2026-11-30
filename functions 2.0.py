#Create a function

def greet():
    print("Hello world")
greet()


#------------------------------------

#Function calling

def hii():
    print("Hii")
hii()
hii()
hii()

def hello(name="student"):
    print("Hello", name)
hello()
hello("Poojitha")
hello("Yogitha")

#---------------------------------------

# sum of two numbers by using def.
def add():
    a = 5
    b = 10
    print(a+b)
add()


#---------------------------------------

# Functions with parameters

def greet(name):                 # name is a parameter     
    print("Heyy",name)           # "lambuu", "Pramod", "Salam" are the arguments.
greet("lambuu")
greet("Pramod")
greet("Salam")

#------------------------------------------

# Function with multiple parameters.

def add(a,b,c):
    print(a+b+c)
add(12,13,14)
add(9,8,7)
add(4,6,8)


#------------------------------------

# Return statement
def multiply(x,y):
    return x*y
result = multiply(2,5)        # print() displays a value.   
print(result)                 # return sends a value back to the caller.

def add(m,n):
    return m+n
a = add(10,5)
print(a*4)

#--------------------------------------------

# Positional Arguements
def student(name,age,branch):
    print(name)
    print(age)
    print(branch)
student("Poojitha",18,"CSE")

def details(name,age,clg,city):
    print(name)
    print(age)
    print(clg)
    print(city)
    print("MySelf",name,'.',"I'm",age, "years old.","Iam studying at", clg, ", and Iam from",city)
details("Yogitha",18,"RGM","Kurnool")

#-------------------------------------
# Keyword Arguements
def student(name,age):
    print(name,age)

student(age=18, name = "Salam")

# Note: Here, we changed the order but it assigns the corect values because we mentioned parameter names.

def student(age,name):
    print(age, name)
student(name= "Pramod", age= 18)

# Default Arguements 

def greet(name="bouni"):
    print("Hello",name)
greet()
greet("lambuu")

# If we don't provide an arguement, it uses the default value.
