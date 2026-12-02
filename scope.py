## Scope

# 1. Local scope

def student():
    name = "Poojitha"
    print(name)

student()


# 2. Enclosing Scope

def outer():
    x = 100

    def inner():
        print(x)

    inner()
outer()

# 3. Global Scope

x = 10

def display():
    print(x)

display()
print(x)

# 4. Global keyword

x = 100

def change():
    global x
    x = 50
change()
print(x)

## 5. Built-in Scope
# print()
# len()
# max()
# min()
# sum()
# type()


#### LGEB Rule
## Python searches for a variable in the following order:
# L - Local (Inside the current function)
#              
# E - Enclosing (Inside the outer function)
#
# G - Global (Outside all functions)
#
# B - Built-in (Predefined python names)