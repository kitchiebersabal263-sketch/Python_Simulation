# Python Simulation 08
# String Methods (Part 2)

#checks if strings has all whitespace
print()
fname = "K I T C H I E"
mname = "   AWITAN   "
lname = "BERSABAL"
comment = "     "
school = "Caraga State University Cabadbaran Campus"
program = "bachelor of information technology "
course = " \"Ite13\" "
if fname.isspace():
    print(" String is all whitespace.\n")
else:
    print(" The string contains character.\n")
if mname.isspace():
    print(" String is all whitespace.\n")
else:
    print(" The string contains character.\n")
if lname.isspace():
    print(" String is all whitespace.\n")
else:
    print(" The string contains character.\n")
if comment.isspace():
    print(" String is all whitespace.\n")
else:
    print(" The string contains character.\n")    
    
#checks whether the 1st character of a string is in uppercased
print()
if fname.istitle():
    print(" The first character of a string is in uppercased.\n")
else:
    print(" The first character of a string is in lowercase.\n")
if school.istitle():
    print(" The first character of a string is in uppercased.\n")
else:
    print(" The first character of a string is in lowercase.\n")
if program.istitle():
    print(" The first character of a string is in uppercased.\n")
else:
    print(" The first character of a string is in lowercase.\n")
if course.istitle():
    print(" The first character of a string is in uppercased.\n")
else:
    print(" The first character of a string is in lowercase.\n")
   
#checks if all characters are in uppercased or not
print()
if fname.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n")   
if mname.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n") 
if lname.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n")   
if comment.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n")   
if school.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n")   
if program.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n")   
if course.isupper():
    print(" All characters are in uppercased.\n")
else:
    print(" String has lowercased characters.\n")   

#iterable concatenation of a string
print()
print(fname.join(mname))
print(comment.join(lname))


#left-justify a string within a specific width by padding it
#with spaces or any specified character.
print()
leftj1 = fname.ljust(15, '♥')
leftj2 = mname.ljust(16, '♪')
leftj3 = lname.ljust(17, '★')
print(leftj1)
print(leftj2)
print(leftj3)

#converting string into lowercase
print()
print(f"Original string: {fname}\n")
print(f"Original string: {mname}\n")
print(f"Original string: {lname}\n")
lc1 = fname.lower()
lc2 = mname.lower()
lc3 = lname.lower()
print(f"Lowercased First Name: ", lc1, end = "\n")
print(f"Lowercased Middle Name: ", lc2, end = "\n")
print(f"Lowercased Last Name: ", lc3, end = "\n")

#removing the leading characters of a string
print()
print(fname, fname.lstrip(" "), sep="\n")
print(mname, mname.lstrip(" "), sep="\n")
print(course, course.lstrip(' "'), sep="\n")
print(comment, comment.lstrip(" "), sep="\n")

#mapping substring for data manipulation
print()
dataman = str.maketrans("BCDFGHJKLMNPQRSTVWXYZ", "bcdfghjklmnpqrstvwxyz")
trans1 = fname.translate(dataman)
trans2 = mname.translate(dataman)
trans3 = lname.translate(dataman)
trans4 = school.translate(dataman)
trans5 = program.translate(dataman)

print(f"Original Data: {fname}\nTranslated Data: {trans1}\n\n")
print(f"Original Data: {mname}\nTranslated Data: {trans2}\n\n")
print(f"Original Data: {lname}\nTranslated Data: {trans3}\n\n")
print(f"Original Data: {school}\nTranslated Data: {trans4}\n\n")
print(f"Original Data: {program}\nTranslated Data: {trans5}\n\n")

#spliting a string and returning a tuple
print()
print(f"String: {fname}", fname.partition("I"))
print(f"String: {lname}", lname.partition("E"))

#replacing a substring
print()
print("Original String: ", fname, "Replaced String:", fname.replace("K I T C H I E", "kitsi"), end="\n\n")
print("Original String: ", school, "Replaced String:", school.replace("Campus", "City"), end="\n\n")

#returns the highest index of a specified string
print()

print("Index of E:", fname.rfind('E'), sep = "\t\t", end = "\n")
print("Index of T:", fname.rfind('T'), sep = "\t\t", end = "\n")
print("Index of C:", fname.rfind('C'), sep = "\t\t", end = "\n")

#Accessing the index of the last occurence of a substring in the given string
print()
print(f"The index of the last occurence of 'E'in the string {fname} is: {fname.rindex('E')}\n")
print(f"The index of the last occurence of 'y'in the string {program} is: {program.rindex('y')}\n\n")

#right-justify a string within a specific width by padding it
#with spaces or any specified character.
print()
pt1 = fname.rjust(20)
pt2 = lname.rjust(30)
pt3 = course.rjust(40)
print(f"Original Text: {fname}\n")
print(f"Padded Text: {pt1}\n")
print(f"Original Text: {lname}\n")
print(f"Padded Text: {pt2}\n")
print(f"Original Text: {course}\n")
print(f"Padded Text: {pt3}\n")

#last occurrence of the specified separator in the string and then
#splits the string into three parts; string before separator, separator, and
#the last string after the separator
print()
sep = fname.rpartition("I")  
sep1 = "Si Jenalyn is jena Si Jenalyn is jena"
adesir, separator, human = sep1.rpartition("Jenalyn")

print(f"Output: {sep}\nType: {type(sep)}")
print("Before:", adesir)
print("Separator:", separator)
print("After:", human)
print(f"Output: {separator}\nType: {type(separator)}")

#finds the last occurrence of a separator in the string and then splits the
#string into specified number of parts based on that separator. 
print()
spenum = sep1.rsplit("Jenalyn", 3)
adesirAngSep, AngSeparator, humanSaSep = sep1.rsplit("Jenalyn", 3)

print(f"Output: {spenum} ==> Type: {type(spenum)}")
print(f"Output: {sep} ==> Type: {type(sep)}")
print("Before:", adesirAngSep)
print("Separator:", AngSeparator)
print("After:", humanSaSep)

#removing the trailing characters
print()
char1 = "@kitchie@"
char2 = "Itsjust_kitchie>>>"
removing1 = char1.rstrip("@")
removing2 = char2.rstrip(">")
print(f"From {char1} to {removing1}")
print(f"From {char2} to {removing2}")

#Splits the string from the specified separator and returns a
#list object with string elements
print()
splitstring1 = fname.split('I')
splitstring2 = lname.split('A')

print(f"Original String: {fname}\n")
print(f"Splitted Sentence: {splitstring1} --> Type: {type(splitstring1)}\n")
print(f"Original String: {lname}\n")
print(f"Splitted Sentence: {splitstring2} --> Type: {type(splitstring2)}\n")

#splitting a string into a list of lines
print()
sen1 = """
I am Kitchie Bersabal.
I am Learning Python.
I want to master programming but the laziness in my soul is lazinessing BWAHAAHHAHA.
I am still learning.
I won't stop learning."""
print(sen1)
print(sen1.splitlines())

#checking if a string starts with a specific substring
print()
print("The String:", program)
print(program.startswith('b'))
print(program.startswith('a', 1))
print(program.startswith("h", 2))
print(program.startswith("l", 6))
print(program.startswith("info", 12,17 ))

#stripping specified substring or the leading and trailing substring
print()
strip1 = "______I am Kitchie_________"
strip2 = "......I am Kitchie,,,,"
stripping1 = strip1.strip('______')
stripping2 = strip2.strip(' .,')
if stripping1 == "I am Kitchie":
    print(f"This is original string: {strip1}\n")
    print(f"This is stripped string: {stripping1}\n")
    if stripping2 == "I am Kitchie":
      print(f"This is original string: {strip2}\n")
      print(f"This is stripped string: {stripping2}\n")
else:
    print("Strip the string.")

#swapping of substring cases
print()
substring = "Learn, LEARNING, LearnED"
if substring == "Learn, LEARNING, LearnED":
    SwapCT = substring.swapcase()
    print("Original Text is", substring)
    print('Swappedcase Text is', SwapCT)
    
#returning the uppercase of 1st letter of the string
print()
Txt = input("Input a text: ")
if Txt:
    Ttext = Txt.title()
    print("Titled Text:",Ttext)
else:
    print("Invalid Input")

#translate() use with maketrans()
translationtable = str.maketrans('bcdfghjklmnpqrstvwxyz', '123456789!@#$%^&*()_+')
translatedtxt = Txt.translate(translationtable)
print("Translated Text:", translatedtxt)

#returns a string in uppercase
Text = Txt.upper()
print(f"Uppercase text:{Text}", end="\n\n")

# Filling zeroes in a string under a specified length
StudentID = 281
InputNum = input("Input your 10 digit php contact number: ")
print(f"Student ID Number: {StudentID}")
print(f"Complete student ID Number: {str(StudentID).zfill(4)}")
print(f"11 digit php mobile Number: {str(InputNum).zfill(11)}")
