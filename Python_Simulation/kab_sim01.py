#Python Simulation 01
#Basics of Python

#print() display text or values to console terminal with comma separated objects
print("Hello World")
print("Student ID:", 281)
print("First Name:", "Kitchie")
print("Last Name:", "Bersabal")

#calling argument-less print() resulting in a blank line output
print()

#Splitting a long line of code into multiple lines treated as a single statement 
print("I am learning python programming!!! \
Python is fun and easy to learn.")

#breaking code statement into multiple code lines for readability using \
print()
if (100>99) and \
   (200<=500) and \
   (True!=False):
    print("That's nice!!!")
    
#using semicolon ; to separate statements in a single code line
print()
print("num1 =", 2); print("num2 =", 53); print("num3 =", 18)

#populating data collection over multiple lines for readability
print()
myNumList = [1, 2, 3,
             4, 5, 6,
             7, 8, 9,
             10]
print(myNumList)

print()
myItems = ("Hp probook",
           "Infinix Hot40i",
           "Bags", "Umbrella")
print(myItems)

#python indentation with if statement
print()
if (10>5):
    print("10 is greater than 5.")
    print("Checking if 20 is greater than 10.")
    if (20>10):
        print("That is correct!!!")
else:
    print("10 is less than 5.")
    print("This seems wrong!!!")
    
#python indentation with function statement
print()
def your_name(name):
    print("Hello", name)
    print("Welcome to python programming!!!\n")

your_name("Kitchie")
your_name("Jenalyn")
your_name("Roselle")

#working with comments
print()
print("Comments are use to label code statements or blocks.")
print("Use the # to denote a comment.") #this here is a comment

#working with multi-line comments
#This is a multi-line comments
#A multi-line comments
#This is a multi-line comments
"""
In python, there is no provision to write multi-line
comments, or a block comment. A triple quoted multi-line string
is also treated as a comment if it is not a docstring of the
function or the class.
"""

print()#this is an inline comment
"""
this is a type of spanning multi-line
comment enclosed in a tripled pairing
of double quotes
"""

'''
this is another type of spanning multi-line
comment enclosed of a tripled pairing of
single quotes
'''

#docstrings stored as an attribute accessed programmatically
print()
def myDocFunction():
    """this is an example of a docstrings."""
    return
#accessing docstring using the __doc__ attribute
print(myDocFunction.__doc__)

#more on the docstring
print()
def message(name, greetings="Welcome to python"):
    """
        printing of greetings to the user names
        the greetings here has an initial string data.
    """
    print("{} {}.".format(greetings, name))

message("Kitchie")
print(message.__doc__)

#documentation with docstring
print()
def myName(name):
    #docstring quotes should be in indented level
    """
greet someone,
printing of a greeting Hello to the name given.
    """
    print("Hello", name)

print(myName.__doc__)
myName("Jenalyn")

print()
class Greetings:
    """An object used to greet people.
    It contains multiple greeting function
    for several languages and times of the day."""

print(Greetings.__doc__)
#docstring syntax conventions
def num(n):
    """This function prints a number."""
    print(f"The number is {n}.")

print()
print(num.__doc__)
num(7)
num(81)

print()
def learning(name, message):
    """This function prints the name and a message.

    Arguments:
    name: the name of the person
    message: text message for the person
    """
    print(f"Hello {name}, {message}.")

print(learning.__doc__)
learning("Kitchie", "you are learning python")
learning("Jenalyn", "python is fun to learn")

#Sphinx formatting of a docstring
print()
def favFruits(name, fruits, quantity):
    """This function prints a person's favorite fruit.

    :param name: the name of the person
    :type name: str
    :param fruit: the favorite fruit of the person
    :type fruit: str
    :param quantiry: the number of fruits eaten by the person
    :type quantity: int
    """
    print(f"{name} likes to eat {quantity} {fruits}.")

print(favFruits.__doc__)
favFruits("Ricamae", "Apple", 3)
favFruits("Jelyn", "Orange", 2)

#Google Python Style Guide formatting of a docstring
print()
def myBDay(name, month, day, year):
    """This function prints the birthday details of a person

    Args:
        name: the name of the person
        month: the birthday month
        day: the day of birth
        year: the birth year

    Returns:
        A birthday details.
    """
    birth = f"{name}'s birthdate is on {day}:{month}:{year}."
    return birth

print(myBDay.__doc__)
print(myBDay("Kitchie", 7,2,2005))

#the print() function for display and more...
print()
name = "Kitchie"
print(name)         #calling the name variable to display its data
age = 19
print(name, age)    #calling multiple variable to display data
print("\nName:", name, "\nAge:", age)
print(f"My name is {name} and I am {age} years old.")

#content control display under the print() function
print("\nI am learning python programming basics.")
print("\nI \nam \nlearning \npython \nprogramming basics.\n")
print("A text apart?")
print("A \ttext \tapart\t?")

#treating escape sequences as literal characters
print()
print("c:\some_file\name")
print(r"c:\some_file\name")

#workgin with other parameters under the print() function
print()
print("I am", name, "python is new to me.")
print("I am", name, "python is new to me.", sep="\t", end="\n\n")
print("I am", name, "python is new to me.", sep="_____", end="\n\n")

#multiple varaible data calls to be printed
print("", "PERSONAL PROFILE", sep="\t", end="\n\n")
c_name = "Kitchie A. Bersabal"
gender = "Female"
age = 19
mob_num = +639993943783
print("Name:", c_name, sep="\t\t", end="\n\n")
print("Gender", gender, sep="\t\t", end="\n\n")
print("Age:", age, sep="\t\t", end="\n\n")
print("Mobile Number:", mob_num, sep="\t", end="\n\n")

#displaying output data into a text file with the print() function
text_print = open("sample.txt", "w")        #opens file in write mode
print("Good morning everyone!, KAHILOM MAN!!!", file=text_print)
text_print.close()

content = "I am learning python programming."
text_print2 = open("sample2.txt", "w")
print("Hi, I am", c_name, "and I am", \
      age, "years old.", content, sep=" ",\
      file=text_print2)
text_print2.close()

"""
It's a good practice to explicitly close files when you're done with them to
prevent resource issues, ensure data consistency, and maintain proper file handling.
"""

