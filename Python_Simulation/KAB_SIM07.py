# Python Simulation 07
# String Methods (Part 1)

#capitalizing the 1st letter and transforming the rest into lowercase
print()
input1 = input("Enter a sentence: ")
first_name = "kitChie"
last_name = "BerSabal"

print()
print(f"Original User Input: {input1}")
print(f"Capitalized User Input: {input1.capitalize()}")
print(f"Original Name: {first_name} {last_name}")
print(f"Formatted Name: {first_name.capitalize()} {last_name.capitalize()}")
print()


#converting strings into lowercase with casefold() method
print()
foldsen1 = input1.casefold()
foldsen2 = first_name.casefold()
foldsen3 = last_name.casefold()
print("Lowercase inputted sentences: ", foldsen1)
print("Lowercase first name:", foldsen2)
print("Lowercase last name: ", foldsen3)

#returns a new centered-aligned string within a particular width
print()
sentence = "  Jenalyn ytac is 20 years old, she was born in nov 29, 2003, her middle name is perez."
print(f"Original Sentence: '{sentence}'")
print()
print(f"Centered in width 80:\n'{sentence.center(80)}'\n\n")
print(f"Centered in width 100:\n'{sentence.center(100)}'\n\n")
print(f"Centered in width 120:\n'{sentence.center(120)}'\n\n")
print(f"Centered in width 80 with '*':\n'{sentence.center(80, '*')}'\n\n")
print(f"Centered in width 100 with '-':\n'{sentence.center(100, '-')}'\n\n")
print(f"Centered in width 120 with '=':\n'{sentence.center(120, '=')}'\n\n")
print()

#counting substring
print()
substring1 = "Jenalyn"
substring2 = "Ytac"
substring3 = "is"
substring4 = "she"
substring5 = "e"
count1= sentence.count(substring1)
count2= sentence.count(substring2)
count3= sentence.count(substring3)
count4= sentence.count(substring4)
count5= sentence.count(substring5)
print(f"Original Sentence: '{sentence}'")
print(f"Count of '{substring1}': {count1}")
print(f"Count of '{substring2}': {count2}")
print(f"Count of '{substring3}': {count3}")
print(f"Count of '{substring4}': {count4}")
print(f"Count of '{substring5}': {count5}")
print()


#identifying the end string
print()
Kitsi = "Identifying the end string"
message = "Hello World!"
Sentence = "Python is fun"
statement = "Let's learn Python."


print(f"""Original String:
{Kitsi}
{message}
{Sentence}
{statement}
""")
print(Kitsi.endswith("string"))  
print(message.endswith("!")) 
print(Sentence.endswith("fun"))  
print(statement.endswith("."))  
print()

print("Identifying the end string".endswith("string")) 
print("Hello World!".endswith("!"))  
print("Python is fun".endswith("fun"))  
print( "Let's learn Python.".endswith("."))
print()

text = "kitchie bersabal BSIT CEIT"
print(f"Original String: '{text}'")
print("Does the string end with 'CEIT'?")
print(f"Result: {text.endswith('CEIT')}")
print("\nDoes the string end with 'T'?")
print(f"Result: {text.endswith('T')}") 

print("\nDoes the substring from index 0 to 20 end with 'CEIT'?")
print(f"Substring (0 to 20): '{text[0:20]}'")
print(f"Result: {text.endswith('CEIT', 0, 20)}")
print("Does the substring from index 0 to 24 end with 'BSIT CEIT'?")
print(f"Substring (0 to 24): '{text[0:24]}'")
print(f"Result: {text.endswith('BSIT CEIT', 0, 24)}")

#defining the tab size for \t
print()
print("Original Text:")
print("Kitchie\tAwitan\tBersabal\t19\tBSIT")  
print("\nText after expandtabs() with default tab size:")
print("Kitchie\tAwitan\tBersabal\t19\tBSIT".expandtabs()) 
print("\nText after expandtabs(4):")
print("Kitchie\tAwitan\tBersabal\t19\tBSIT".expandtabs(4)) 
print("\nText after expandtabs(10):")
print("Kitchie\tAwitan\tBersabal\t19\tBSIT".expandtabs(10))  
print("\nText after expandtabs(20):")
print("Kitchie\tAwitan\tBersabal\t19\tBSIT".expandtabs(20))  
print("\nText with tabs to align columns and expandtabs(8):")

info = "Kitchie\tAwitan\tBersabal\t19\tBSIT"
print(f"Original Text: '{info}'")
print(f"After expandtabs(8): '{info.expandtabs(8)}'") 
print()

# Finding the index of a string
print()
info = "Kitchie Awitan Bersabal"
print(f"Info: {info}")
print("Index of K:", info.find('K'))
print("Index of a:", info.find('a'))
print(f"Index of 'B': {info.find('B')}")
print(f"Index of 'Bersabal': {info.find('Bersabal')}")
print("Index of 'a' after index 5:", info.find('a', 5))
print("Index of 'X':", info.find('X'))  
print()

# Returns the index of the first substring occurrence
print()
NameInitial = "KABKAB"
print(f"Index of 'K': {NameInitial.index('K')}\n")
print(f"Index of 'A': {NameInitial.index('A')}\n")
print(f"Index of 'B': {NameInitial.index('B')}\n\n")

# Checking if all characters in a string are alphanumeric (letters and digits)
print()
string1 = "Kitchie19"
string2 = "123456"
string3 = "KitchieAwitan"

print(f"""
String1: {string1}
String2: {string2}
String3: {string3}
""")

print(string1, string1.isalnum(), sep=" is ")
print(string2, string2.isalnum(), sep=" is ")
print(string3, string3.isalnum(), sep=" is ")
print()

str4 = "Kitchie Awitan"
str5 = "Kitchie#1"
str6 = "Hello\tWorld"
print(str4, str4.isalnum(), sep=" is ")
print(str5, str5.isalnum(), sep=" is ")
print(str6, str6.isalnum(), sep=" is ")

# Checking if all characters in a string are alphabetic (letters)
print()
print(string1, string1.isalpha(), sep=" is ")
print(string2, string2.isalpha(), sep=" is ")
print(string3, string3.isalpha(), sep=" is ")
print(str4, str4.isalpha(), sep=" is ")
print(str5, str5.isalpha(), sep=" is ")
print(str6, str6.isalpha(), sep=" is ")

# Identifying ASCII characters with isascii()
print()
ascii1 = "Kitchie"
ascii2 = "酸素"  
print(f"{ascii1} is ASCII? {ascii1.isascii()}")
print(f"{ascii2} is ASCII? {ascii2.isascii()}")

# Check if all characters in a string are decimal digits (0-9)
print()
nstr1 = "2024"
nstr2 = "2024.50"
nstr3 = "2024abc"
nstr4 = "Python2024"
print(nstr1, nstr1.isdecimal(), sep="\t")
print(nstr2, nstr2.isdecimal(), sep="\t")
print(nstr3, nstr3.isdecimal(), sep="\t")
print(nstr4, nstr4.isdecimal(), sep="\t")

# Checks if string consists only of characters representing numerical digits (0-9)
print()
d1 = "2024"
d2 = "abc"
d3 = "2024abc"
print(f"{d1} is digit? {d1.isdigit()}")
print(f"{d2} is digit? {d2.isdigit()}")
print(f"{d3} is digit? {d3.isdigit()}")

# Checks if string is a valid identifier or a variable name
print()
id1 = "2024Kitchie"
id2 = "Kitchie_Awitan"
id3 = "KitchieAwitan"
id4 = "_Kitchie"
print(f"Is {id1} a valid identifier? {id1.isidentifier()}")
print(f"Is {id2} a valid identifier? {id2.isidentifier()}")
print(f"Is {id3} a valid identifier? {id3.isidentifier()}")
print(f"Is {id4} a valid identifier? {id4.isidentifier()}")

# Checking if all substrings are in lowercase
print()
il1 = "kitchie"
il2 = "AWITAN"
il3 = "kitchie2024"
print(f"{il1} is lower? {il1.islower()}")
print(f"{il2} is lower? {il2.islower()}")
print(f"{il3} is lower? {il3.islower()}")

# Checks if all string is numeric or not
print()
in1 = "12345"
in2 = "12345abc"
in3 = "123 45"
print(f"{in1} is a numeric string? {in1.isnumeric()}")
print(f"{in2} is a numeric string? {in2.isnumeric()}")
print(f"{in3} is a numeric string? {in3.isnumeric()}")

# Checking if all characters in a string are printable (i.e., they can be displayed as-is, and they don't represent control characters)
print()
s1 = "Kitchie Awitan"
s2 = "Kitchie Awitan!"
s3 = "Kitchie\tAwitan"
s4 = "\"Kitchie Awitan\""
s5 = "Kitchie Awitan\n"
s6 = "Kitchie\
Awitan"
print(f"{s1} ==>", s1.isprintable())
print(f"{s2} ==>", s2.isprintable())
print(f"{s3} ==>", s3.isprintable())
print(f"{s4} ==>", s4.isprintable())
print(f"{s5} ==>", s5.isprintable())
print(f"{s6} ==>", s6.isprintable())

