import math

t=0

#constants
m=20 #mass
v=18 #initial velocity
d=1.225 #air density
cD=0.47 #sphere drag coefficient
di=1 #sphere diameter
g=9.81 #gravity acceleration
dt=0.001 #step size
w="100*t" #wind function

print()
print("=====================")
print("Current parameters:")
print()
print("Mass:", m, "kg")
print("Initial velocity:", v,"m/s")
print("Air density:", d, "kg/m^3")
print("Sphere drag coefficient:", cD)
print("Sphere diameter:", di, "m")
print("Acceleration due to gravity:", g, "m/s^2")
print("Step size:", dt)
print("Wind function: w(t)=", w)
print("=====================")
print()
wind_func = eval("lambda t: " + w, {"math": math})

choice = input("Use default parameters (y/n)? ")

if choice == "n" or choice == "N" or choice == "no" or choice == "No" or choice == "NO":
   print()
   print("OK. Enter your parameters below.")
   print()
   m = float(input("Mass (kg): "))
   v = float(input("Initial velocity (m/s): "))
   d = float(input("Air density (kg/m^3): "))
   cD = float(input("Sphere drag coefficient: "))
   di = float(input("Sphere diameter (m): "))
   g = float(input("Acceleration due to gravity (m/s^2): "))
   dt = float(input("Step size: "))
   w = input("Wind function w(t): ")
   wind_func = eval("lambda t: " + w, {"math": math})

#calculate k
radius = di / 2
A = math.pi * (radius**2)
k = 0.5 * d * cD * A 

#variables
bestAngle=0
maxDistance=0
x=0
y=0
vx=0
vy=0

#core functions

def get_vx(a, v):
    return math.cos(a)*v

def get_vy(a, v):
    return math.sin(a)*v

def get_v(vx, vy, t):
    return math.sqrt((vx-get_wind(t))**2 + vy**2)

def get_ax(vx, vy, t): 
    v = math.sqrt((vx-get_wind(t))**2 + vy**2)
    return -((vx-get_wind(t)) * k * v / m)

def get_ay(vx, vy, t):
    v = math.sqrt((vx-get_wind(t))**2 + vy**2)
    return - (vy * k * v / m) - g

def get_wind(t):
    return wind_func(t)

#k1

def get_k1x(vx):
    return vx * dt

def get_k1y(vy):
    return vy * dt

def get_k1vx(vx, vy, t):
    return get_ax(vx, vy, t) * dt

def get_k1vy(vx, vy, t):
    return get_ay(vx, vy, t) * dt

#k2

def get_k2x(vx, k1vx):
    return (vx + k1vx/2) * dt

def get_k2y(vy, k1vy):
    return (vy + k1vy/2) * dt

def get_k2vx(vx, k1vx, vy, k1vy, t):
    return get_ax(vx+k1vx/2, vy+k1vy/2, t+dt/2)*dt

def get_k2vy(vx, k1vx, vy, k1vy, t):
    return get_ay(vx+k1vx/2, vy+k1vy/2, t+dt/2)*dt

#k3

def get_k3x(vx, k2vx):
    return (vx + k2vx/2) * dt

def get_k3y(vy, k2vy):
    return (vy + k2vy/2) * dt

def get_k3vx(vx, k2vx, vy, k2vy, t):
    return get_ax(vx+k2vx/2, vy+k2vy/2, t+dt/2)*dt

def get_k3vy(vx, k2vx, vy, k2vy, t):
    return get_ay(vx+k2vx/2, vy+k2vy/2, t+dt/2)*dt

#k4

def get_k4x(vx, k3vx):
    return (vx + k3vx) * dt

def get_k4y(vy, k3vy):
    return (vy + k3vy) * dt

def get_k4vx(vx, k3vx, vy, k3vy, t):
    return get_ax(vx+k3vx, vy+k3vy, t+dt)*dt

def get_k4vy(vx, k3vx, vy, k3vy, t):
    return get_ay(vx+k3vx, vy+k3vy, t+dt)*dt

#layer 1 (scan 0-90deg)
for i in range(90):
  x=0
  y=0
  vx=0
  vy=0
  t=0

  a=math.radians(i+1)
  vx=get_vx(a,v)
  vy=get_vy(a,v)

  while y >= 0:

      k1x=get_k1x(vx)
      k1y=get_k1y(vy)
      k1vx=get_k1vx(vx, vy, t)
      k1vy=get_k1vy(vx, vy, t)

      k2x=get_k2x(vx, k1vx)
      k2y=get_k2y(vy, k1vy)
      k2vx=get_k2vx(vx, k1vx, vy, k1vy, t)
      k2vy=get_k2vy(vx, k1vx, vy, k1vy, t)

      k3x=get_k3x(vx, k2vx)
      k3y=get_k3y(vy, k2vy)
      k3vx=get_k3vx(vx, k2vx, vy, k2vy, t)
      k3vy=get_k3vy(vx, k2vx, vy, k2vy, t)

      k4x=get_k4x(vx, k3vx)
      k4y=get_k4y(vy, k3vy)
      k4vx=get_k4vx(vx, k3vx, vy, k3vy, t)
      k4vy=get_k4vy(vx, k3vx, vy, k3vy, t)

      #lastly update
      x = x + (k1x + 2*k2x + 2*k3x + k4x) / 6
      y = y + (k1y + 2*k2y + 2*k3y + k4y) / 6
      vx = vx + (k1vx + 2*k2vx + 2*k3vx + k4vx) / 6
      vy = vy + (k1vy + 2*k2vy + 2*k3vy + k4vy) / 6
      t+=dt
      
  if x > maxDistance:
     maxDistance = x
     bestAngle=(i+1)

centralAngle=bestAngle
#layer 2 (scan ±1deg of previous found optimal angle)
for i in range(200):
  x=0
  y=0
  vx=0
  vy=0
  t=0

  a=math.radians(centralAngle-1+i/100)
  vx=get_vx(a,v)
  vy=get_vy(a,v)

  while y >= 0:
      k1x=get_k1x(vx)
      k1y=get_k1y(vy)
      k1vx=get_k1vx(vx, vy, t)
      k1vy=get_k1vy(vx, vy, t)

      k2x=get_k2x(vx, k1vx)
      k2y=get_k2y(vy, k1vy)
      k2vx=get_k2vx(vx, k1vx, vy, k1vy, t)
      k2vy=get_k2vy(vx, k1vx, vy, k1vy, t)

      k3x=get_k3x(vx, k2vx)
      k3y=get_k3y(vy, k2vy)
      k3vx=get_k3vx(vx, k2vx, vy, k2vy, t)
      k3vy=get_k3vy(vx, k2vx, vy, k2vy, t)

      k4x=get_k4x(vx, k3vx)
      k4y=get_k4y(vy, k3vy)
      k4vx=get_k4vx(vx, k3vx, vy, k3vy, t)
      k4vy=get_k4vy(vx, k3vx, vy, k3vy, t)

      #lastly update
      x = x + (k1x + 2*k2x + 2*k3x + k4x) / 6
      y = y + (k1y + 2*k2y + 2*k3y + k4y) / 6
      vx = vx + (k1vx + 2*k2vx + 2*k3vx + k4vx) / 6
      vy = vy + (k1vy + 2*k2vy + 2*k3vy + k4vy) / 6
      t+=dt
      
  if x > maxDistance:
     maxDistance = x
     bestAngle = math.degrees(a)

#layer 3 (scan ±0.1deg of previous found optimal angle)
centralAngle=bestAngle
for i in range(200):
  x=0
  y=0
  vx=0
  vy=0
  t=0

  a=math.radians(centralAngle-0.1+i/1000)
  vx=get_vx(a,v)
  vy=get_vy(a,v)

  while y >= 0:
      k1x=get_k1x(vx)
      k1y=get_k1y(vy)
      k1vx=get_k1vx(vx, vy, t)
      k1vy=get_k1vy(vx, vy, t)

      k2x=get_k2x(vx, k1vx)
      k2y=get_k2y(vy, k1vy)
      k2vx=get_k2vx(vx, k1vx, vy, k1vy, t)
      k2vy=get_k2vy(vx, k1vx, vy, k1vy, t)

      k3x=get_k3x(vx, k2vx)
      k3y=get_k3y(vy, k2vy)
      k3vx=get_k3vx(vx, k2vx, vy, k2vy, t)
      k3vy=get_k3vy(vx, k2vx, vy, k2vy, t)

      k4x=get_k4x(vx, k3vx)
      k4y=get_k4y(vy, k3vy)
      k4vx=get_k4vx(vx, k3vx, vy, k3vy, t)
      k4vy=get_k4vy(vx, k3vx, vy, k3vy, t)

      #lastly update
      x = x + (k1x + 2*k2x + 2*k3x + k4x) / 6
      y = y + (k1y + 2*k2y + 2*k3y + k4y) / 6
      vx = vx + (k1vx + 2*k2vx + 2*k3vx + k4vx) / 6
      vy = vy + (k1vy + 2*k2vy + 2*k3vy + k4vy) / 6
      t+=dt
      
  if x > maxDistance:
     maxDistance = x
     bestAngle = math.degrees(a)

print()
print("=====================")
print("OPTIMIZATION COMPLETE")
print("=====================")
print()
print("Optimal Launch Angle:", round(bestAngle, 3), "degrees")
print("Maximum Range:", round(maxDistance, 2), "meters")
print()