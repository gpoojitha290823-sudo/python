# ## String methods ###

# 1. Case conversion methods

# upper() -> Converts to uppercase
# lower() -> Converts to lowercase
# capitalize() -> First letter uppercase
# title() -> First letter of each word uppercase
# swapcase() -> Changes upper to lower and vice versa

### Example:

name = "poojitha"
print(name.upper())                    #POOJITHA
print(name.lower())                    #poojitha
print(name.capitalize())               #Poojitha
print(name.title())                    #Poojitha
                                       #POoJiTHa
name_2 = "poOjIthA"
print(name_2.swapcase())


# 2. Searching methods

# find() -> Returns the position of a character or word
# Index() -> Returns the position; gives an error if not found
# count() -> Counts occurrences
# startswith() -> Checks whether a string starts with given text
# endswith() -> Checks whether a string ends with given text

## Example:

_name_ = "programming language"
print(_name_.find("l"))                          #12
print(_name_.count("m"))                         #2
print(_name_.startswith("python"))               #False
print(_name_.endswith("age"))                    #True

# 3. Removing spaces methods

# strip() -> Removes spaces from both sides
# lstrip() -> Removes spaces from left side
# rstrip() -> Removes spaces from right side

## Example:

language = "    java    "

print(language.strip())                     #java
print(language.lstrip())                    #java
print(language.rstrip())                    #    java



# 4. Replacing and splitting methods

# replace() -> Replaces old text with new text
# split() -> Splits a string into a list
# join() -> joins elements into a string


## Example:

name = "I love Python"                                

print(name.replace("Python", "Java"))             # I Love Lava 

print(name.split())                               # ["I', 'love', 'Python']

words = ["I", "Love", "Java"]
print(" ".join(words))                            # I Love Java

# 5. Checking methods

# isalpha() -> Checks whether all characters are alphabets
# isdigit() -> Checks whether all characters are digits
# isalnum() -> Checks whether all characters are letters or digits
# isspace() -> Checks whether all characters are spaces
# islower() -> Checks whether all letters are lowercase
# isupper() -> Checks whether all letters are uppercase
# istitle() -> Checks whether the string follows title case

## Example: 

print("Lambuu".isalpha())                # True
print("0329".isdigit())                  # True
print("Pooja29".isalnum())               # True
print("salam".islower())                 # True
print("PRAMOD".isupper())                # True

#  6. Other useful methods

# len() -> Returns the length of a string (built-in function, not a method)
# center() -> Places string in the center
# ljust() -> Aligns string to left
# rjust() -> Aligns string to right
# zfill() -> Adds zeros to the beginning
