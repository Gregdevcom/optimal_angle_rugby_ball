import math

#constants
m=20 #mass
v=18 #initial velocity
k=0.5 #air resistance constant
g=9.81 #gravity acceleration
print()
print("=====================")
print("Current parameters:")
print()
print("Mass:", m, "kg")
print("Initial velocity:", v,"m/s")
print("Air resistance:", k, "kg/s")
print("Acceleration due to gravity:", g, "m/s^2")
print("=====================")
print()

choice = input("Use default parameters (y/n)? ")

if choice == "n" or choice == "N" or choice == "no" or choice == "No" or choice == "NO":
   print()
   print("OK. Enter your parameters below.")
   print()
   m = float(input("Mass (kg): "))
   v = float(input("Initial velocity (m/s): "))
   k = float(input("Air resistance (kg/s): "))
   g = float(input("Acceleration due to gravity (m/s^2): "))

#variables
bestAngle=0
maxDistance=0

#functions
def get_y(t, a):
    return (m/k)*(1-(math.exp(-k*t/m)))*(v*math.sin(a) + m*g/k) - (m*g*t/k)

def get_v(t, a):
    return (v*math.sin(a) + m*g/k)*math.exp(-t*k/m) - (m*g/k)

def get_x(t, a):
    return (m*v*math.cos(a))/k*(1-(math.exp(-k*t/m)))

#layer 1 (scan 0-90deg)
for i in range(90):
  a=math.radians(i+1)
  t=(2*v*math.sin(a)/g)
  while abs(get_y(t, a)) > 0.0001:
    t=t - (get_y(t, a)/ get_v(t, a))

  if get_x(t, a) > maxDistance:
     maxDistance = get_x(t, a)
     bestAngle=(i+1)

#layer 2 (scan ±1deg of previous found optimal angle)
centralAngle=bestAngle
for i in range(200):
  a=math.radians(centralAngle-1+i/100)
  t=(2*v*math.sin(a)/g)
  while abs(get_y(t, a)) > 0.0001:
    t=t - (get_y(t, a)/ get_v(t, a))

  if get_x(t, a) > maxDistance:
     maxDistance = get_x(t, a)
     bestAngle=(math.degrees(a))

#layer 3 (scan ±0.1deg of previous found optimal angle)
centralAngle=bestAngle
for i in range(200):
  a=math.radians(centralAngle-0.1+i/1000)
  t=(2*v*math.sin(a)/g)
  while abs(get_y(t, a)) > 0.0001:
    t=t - (get_y(t, a)/ get_v(t, a))

  if get_x(t, a) > maxDistance:
     maxDistance = get_x(t, a)
     bestAngle=(math.degrees(a))

print()
print("=====================")
print("OPTIMIZATION COMPLETE")
print("=====================")
print()
print("Optimal Launch Angle:", round(bestAngle, 3), "degrees")
print("Maximum Range:", round(maxDistance, 2), "meters")
print()