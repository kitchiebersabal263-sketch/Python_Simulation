#PROBLEM SET [06] - Physics Problem-Solving Application
#Write a physics-problem solving application for the following or any other preferred physics formula

import operator
#Average Speed of a moving body [as = distance / time]
distance =float(input("Input Distance: "))
time = float(input("Input time: "))
AverageSpeed = operator.truediv(distance,time)
ASdatatype = type(AverageSpeed)
print(f"The Average Speed of a moving body is {AverageSpeed} m/s.")
print(f"Average Speed Data Type is ==> {ASdatatype}\n")

#Acceleration [a = (fvelocity - ivelocity) / time]
fvelocity =float(input("Input fvelocity: "))
ivelocity = float(input("Input ivelocity: "))
Acceleration = operator.sub(distance,time)
Adatatype = type(Acceleration)
print(f"The Acceleration is {Acceleration} m/s².")
print(f"Acceleration Data Type is ==> {Adatatype}\n")

#Density of a material [density = mass / volume]
mass = float(input("Enter mass: "))
volume = float(input("Enter volume: "))
density = operator.truediv(mass,volume)
Densitytype = type(density)
print(f"Density: {density}kg/m³ ==> Density Data Type:{Densitytype} ")

# [force = mass * acceleration]
force = operator.mul(mass,Acceleration)
forcetype = type(force)
print("Force: ", force, "Force Data Type: ", forcetype)

#Kinetic Energy [ke = 1/2 [(mass)*(velocity)2]]
velocity = float(input("Enter Velocity: "))
squaredvel = operator.pow(velocity, 2)
KinEnergy = operator.mul(mass,squaredvel)
Kinetic_Energy = operator.mul(1/2, KinEnergy)
VelocityDtype = type(Kinetic_Energy)
print("Kinetic Energy: ", Kinetic_Energy, "Density Data Type: ", VelocityDtype)

