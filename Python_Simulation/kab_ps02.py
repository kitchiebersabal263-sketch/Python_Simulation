#Problem set 02
#Progressive Arithmetic Application

print()
num1 = 2 #Bersabal
num2 = int(input("Enter the second number: "))

print()
print("Addition")
sum = num1 + num2
print(f"{num1} + {num2} = {sum}")
print(sum, id(sum), sep=" ==> ")

print()
print("Subtraction")
sub = sum - 1
print(f"{sum} - {1} = {sub} ")
print(sub, id(sub), sep=" ==> ")

print()
print("Multiplication")
mul = sub * 1
print(f"{sub} * {1} = {mul} ")
print(mul, id(mul), sep=" ==> ")

print()
print("Division")
div = mul / 1
print(f"{mul} / {1} = {div}")
print(div, id(div), sep=" ==> ")

print()
print("Modulo")
mod = div % 1
print(f"{div} % {1} = {mod} ")
print(mod, id(mod), sep=" ==> ")

print()
print("Exponentiation")
exp = mod ** 1
print(f"{mod} ** {1} = {exp}")
print(exp, id(exp), sep=" ==> ")
