# Python Simulation 06
# Python Operators

#using the operator module and its methods for arithmetic operation
print()
import operator

FNum = float(input("Enter First number: "))
SNum = float(input("Enter second number: "))

print()
print("SUM:", operator.add(FNum, SNum))
print("DIFFERENCE:", operator.sub(FNum, SNum))
print("PRODUCT:", operator.mul(FNum, SNum))
print("POWER:", operator.pow(FNum, SNum))
print("QOUTIENT:", operator.truediv(FNum, SNum))
print("FLOOR DIVISION RESULT:", operator.floordiv(FNum, SNum))
print()
print()


K = 2024
B = 2005
A = 2030

print("I am ", operator.sub(K,B), "years old.")
print("After 6 years, I am ",operator.sub(A,B),"years old.")

#exploring the assignment operators
print()
ka, ba = 20, 7
x, y = 8.5, 2.5
a = operator.iadd(ka, ba)   
b = operator.isub(ka, ba)
c = operator.imul(ka, ba) 
d = operator.itruediv(ka, ba)
e = operator.imod(ka, ba)  
f = operator.ipow(ka, 2)  
g = operator.ifloordiv(ka, 5)
h = operator.iadd(x, y)
i = operator.isub(x, 3.0)  
j = operator.imul(x, 2) 
k = operator.itruediv(x, 4)



print("ADDITION += : ", a)       
print("SUBTRACTION -= : ", b)   
print("MULTIPLICATION *= : ", c)    
print("DIVISION /= : ", d)  
print("MODULO %= : ", e)    
print("EXPONENTATION **= : ", f)     
print("FLOOR DIVISION //= : ", g) 
print()
print("SUM += : ", h)      
print("DIFFERENCE -= : ", i)     
print("PRODUCT *= : ", j)
print("QOUTIENT /= : ", k)

#working with comparison operators
print()

l = float(input("Enter the first number: "))
m = float(input("Enter the second number: "))

print("a == b:", operator.eq(l, m))  
print("a != b:", operator.ne(l, m)) 
print("a > b:  ", operator.gt(l, m)) 
print("a < b:  ", operator.lt(l, m)) 
print("a >= b:", operator.ge(l, m))  
print("a <= b:", operator.le(l, m))
print()

#exploring the logical operators
print()

n = bool(input("Enter the first boolean value (True/False): "))
o = bool(input("Enter the second boolean value (True/False): "))

print("a and b:   ", operator.and_(n, o))  
print("a or b:    ", operator.or_(n, o))
print("not a:     ", operator.not_(n))    
print("not b:     ", operator.not_(o))
print()


#checking for similar id value with identity operator
print()

a = 10
b = 10
c = [1, 2, 3]
d = [1, 2, 3]
e = c
f = 'hello'
g = 'hello'


print(f"a = {a}, ID = {id(a)}")
print(f"b = {b}, ID = {id(b)}")
print(f"a and b have similar ID value: {a is b}")
print(f"c = {c}, ID = {id(c)}")
print(f"d = {d}, ID = {id(d)}")
print(f"e = {e}, ID = {id(e)}")
print(f"c and d have similar ID value: {c is d}")
print(f"c and e have similar ID value: {c is e}")
print(f"f = {f}, ID = {id(f)}")
print(f"g = {g}, ID = {id(g)}")
print(f"f and g have similar ID value: {f is g}")

x = 5 * 2
y = 10
z = x ** 2
w = 100

print(f"x = {x}, ID = {id(x)}")
print(f"y = {y}, ID = {id(y)}")
print(f"x and y have similar ID value: {x is y}")
print(f"z = {z}, ID = {id(z)}")
print(f"w = {w}, ID = {id(w)}")
print(f"z and w have similar ID value: {z is w}")


#working with membership operator
print()
bers = [1, 2, 3, 4, 5]
kitz = 3
tzy = 6
abal = (10, 20, 30)
kit = 20
chie = 40

print()
print(f"{kitz} in {bers} ---> {kitz in bers}")
print(f"{tzy} in {bers} ---> {tzy in bers}")
print(f"{kit} in {abal} ---> {kit in abal}")
print(f"{chie} not in {abal} ---> {chie not in abal}")
print()

#working with bitwise operator

Jenalyn1 = int(input("Enter the first number: ")) 
Jenalyn2 = int(input("Enter the second number: ")) 
Jenalyn3, Jenalyn4 = 7, 14
print(f"{Jenalyn1} & {Jenalyn2} = {operator.and_(Jenalyn1, Jenalyn2)}")
print(f"{Jenalyn1} | {Jenalyn2} = {operator.or_(Jenalyn1, Jenalyn2)}")
print(f"{Jenalyn1} ^ {Jenalyn2} = {operator.xor(Jenalyn1, Jenalyn2)}")
print(f"~{Jenalyn1} = {~Jenalyn1}")
print()
print(f"{Jenalyn3} & {Jenalyn4} = {operator.and_(Jenalyn3, Jenalyn4)}")
print(f"{Jenalyn3} | {Jenalyn4} = {operator.or_(Jenalyn3, Jenalyn4)}")
print(f"{Jenalyn3} ^ {Jenalyn4} = {operator.xor(Jenalyn3, Jenalyn4)}")
print(f"~{Jenalyn4} = {~Jenalyn4}")
print()


