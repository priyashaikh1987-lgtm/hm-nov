import math
try:
    r = int(input("enter the radius of the circle: "))
except ValueError:
    print("invalid input plese enter a numerical value for the radius")
    exit()
c = 2* math.pi*r
print("the circumference of a circle with ",r" radius is ", c)