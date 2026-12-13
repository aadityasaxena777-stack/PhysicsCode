x = int(input("Enter Mass Of the Truck in Kg: "))
#Asks for the mass
v = int(input("Enter Initial Speed of truck in M/s: "))
#Asks for u
u = float(input("Enter Final Speed of truck in M/s: "))
#Ask for v
l = float(input("Enter length of Ramp in M: "))
#Ask for length
inc = float(input("Enter Incline of the Ramp:"))
#Ask for incline
import math 
#Maths module imported
h = l * math.sin(inc * math.pi /180)
#Calculates hight 
ke = 0.5*x*(v*v - u*u) 
#Calculates Ke
fric = (ke-(x*10*h))/l 
#friction is calculated
fric = round(fric,3) 
#Rounds of the answer
print("The frictional force is",fric,"N")
