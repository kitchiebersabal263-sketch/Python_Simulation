# Python Simulation 04
# Python String

#valid string literals in python
print()
print("Hello, Jena!")
print('I am Kitchie, you can call me "kitz". ')
print("I'm Ardie's daughter.")
print('''My favorite song is "Oksihina" by: Dionela.''')
print("""Dionela's songs is nice to hear. These are some of his popular songs:"Sining","Musika", and "Oksihina". """)
print("kitsi")
print('Msg1: \'Hello, Jena!\'')
print("Msg2: \"Ytac\"")
print('''Ako:
Si Me, Myself\\I.''')

#assigning string literal value to a variable
print()
Kitchie = "Kitsi"
Jenalyn = "ehehehe"
Molar = "moira"
cami = "angry"
student_name = "Kitchie"
course, year, school = "BSIT", "2nd year", "Caraga State University"
msg3 = "is learning Python coding"
msg4 = Kitchie + " is " + cami
full_msg = f"{student_name}, {msg3}"

print(f"I am {Kitchie}, I always {Jenalyn} even if I am {cami}. I'll listen {Molar} songs to calm down. ")
print(full_msg)
print(msg4)
print(f"{student_name} is an {course} student in {year} at {school}.")
print()

#multi-line string wrapped with triple quotes
msg4 = '''Do not
stop.'''
msg5 = """Continue
learning."""
print(msg4, msg5, sep="\n\n", end = "\n\n")
print(msg4)
print(msg5)

#embedding quotes into a string literal
print()
msg6 = 'The song "Oksihina" is the best song of Dionela.'
msg7 = "Kung ito na ang huling minuto sa mundo, mga segundo'y uubusin sa tabi mo"
msg8 = """Kulang ang habang buhay sa'tin, Bitin ang "habang buhay sa'tin"""
msg9 = '''At kung ipipinta ko ang pag-ibig sa'yo, Ito ay kulay na """hindi pa nakita ng mata mo""" '''
msg10 = """Tila magbibilang 
ng hangin, 
balor mo'y 'di kayang sukatin"""
msg11 = '''Dionela said: 'Kahit lahat ay mawala na, handa akong masaktan,
kung kapalit nama'y malaya kang nahahagkan'.'''


print(msg6)
print(msg7)
print(msg7)
print(msg8)
print(msg9)
print(msg10)
print(msg11)

#indentifying the length of a string
print()
msg12 = len(msg6)
msg13 = len(msg7)
msg14 = len(msg8)
msg15 = len(msg9)
msg16 = len(msg10)
msg17 = len(msg11)
print(f"""The string '{msg6}' has {msg12} characters. """)
print(f'''The string "{msg7}" has {msg13} characters''')
print(f"The string '{msg8}' has {msg14} characters")
print(f'"{msg9}" has {msg15}')
print(f"The string'{msg10}' has {msg16}")
print(f"""The string '{msg11}' has {msg17}""")


#fetching a character from a string with its index, starts at 0
print()
Input = input("Enter a text that has 10 characters:" )
Text = student_name
print("The first letter of an inputted text is", Input[0])
print("The second letter of an inputted text is", Input[1])
print("The third letter of an inputted text is", Input[2])
print("The fourth letter of an inputted text is", Input[3])
print("The fifth letter of an inputted text is", Input[4])
print("The sixth letter of an inputted text is", Input[5])
print("The seventh letter of an inputted text is", Input[6])
print("The eight letter of an inputted text is", Input[7])
print("The nineth letter of an inputted text is", Input[8])
print("The tenth letter of an inputted text is", Input[9], end="\n\n")
print("You inputted", Input[0:9], end="\n\n")
print("I am", Text[0:9], "you can call me", Text[0:3], "or you can call me", Text[3:7],"!", end = "\n\n")
print("My name starts with letter",Text[0], "and ends with letter", Text[6])

#negative indexing of string, starts -1
print("Last letter of inputted text is", Input[-1])
print("Middle text of inputted text is", Input[-5])
print("Kit",Text[3:7])
print()

#casting into a string
print()
Bday=722005
IDnumber=2023.0281
Total= Bday+IDnumber
print(f"{Bday} Its Data type is {type(Bday)}")
print(f"{IDnumber} Its Data type is {type(IDnumber)}")
print(Total, type(Total))
print()

K = str(Bday); A = str(IDnumber); B = str(Total)
total = K+A+B
print(K,A,B, sep="\t\t", end = "\n\n")
print(type(Bday), type(IDnumber), type(Total), sep="\t")

print(f"String Total = {total}\t{type(total)}")

#using escape character to include quotes similar to its outer wrap
print()
MSG1 = "He said:\"Kahit lahat ay mawala na, handa akong masaktan, kung kapalit nama'y malaya kang nahahagkan\""
MSG2 = "\"Oksihina\" is m favorite song."
MSG3 = 'She\'s beautiful!'
print(MSG1,MSG2, "I saw Jenalyn", MSG3, sep = "\n\n", end = "\n\n")

#backspace character control
print("Kitchie\b\b\b\b")
print("cause youuu\b\b are the onee\b")

#working with string operators
print()
first_name = "Kitchie"
last_name = "Bersabal"
full_name = first_name + " " + last_name
texts = "Hello, I am learning Python programming."
message = "Hello"
text = "Python Programming"

print(full_name)
print("Python" in texts)  
print("Jenalyn" not in texts) 
print(message[0]) 
print(message[-1])
print(text[0:6])
print(text[7:])  

#more on string indexing and slicing
print()
word = "Oxygen"
print(word[0])  
print(word[1])  
print(word[5])
print(word[-1]) 
print(word[-2])  
print(word[-6])  
print(word[:3]) 
print(word[3:])
print(f"The first letter is: {word[0]}")  
print(f"The last letter is: {word[-1]}") 
print(f"The first three letters are: {word[:3]}") 
print(f"The last three letters are: {word[-3:]}") 



slice_result = word[2:5]

print(f"Original String: {word}")
print(f"Sliced String: {slice_result}")
print(f"Is 'y' in Sliced String? {'y' in slice_result}")
print(f"Is 'e' in Sliced String? {'e' in slice_result}")
print(f"Is 'o' in Sliced String? {'o' in slice_result}")
print(f"Is 'x' in Sliced String? {'x' in slice_result}")
print(f"Is 'n' in Sliced String? {'n' in slice_result}")
print("Range :3 =", word[:3])           
print("Range 4: =", word[4:])           
print(word[:3] + word[3:])             
print(word[:4] + word[2:])            
print(word[2:4] + word[-3:])          
print(f"Bukya {word[-2:-4]}")  
print(word[-4:-1])     
print(word[-3:])        
print(word[-4:-3])      

#checking for the existence of specific character or sequence within a string
print(f"Is 'o' in the string? {'o' in word}")      
print(f"Is 'x' in the string? {'x' in word}")      
print(f"Is 'gen' in the string? {'gen' in word}")  
print(f"Is 'oxy' in the string? {'oxy' in word}")  
print(f"Is 'z' in the string? {'z' in word}")      
