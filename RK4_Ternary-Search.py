import math
import matplotlib.pyplot as plt

#variables

m=20 #mass
v=18 #initial velocity
di=1 #sphere diameter
g=9.81 #gravity acceleration
dt=0.001 #step size
w="0" #wind function
d="1.225*math.exp(-0.00012*y)" #air density

bestAngle=0
maxDistance=0
t=0
x=0
y=0
vx=0
vy=0
cD=0

#ask user

print()
print("=====================")
print("Current parameters:")
print()
print("Mass:", m, "kg")
print("Initial velocity:", v,"m/s")
print("Sphere diameter:", di, "m")
print("Acceleration due to gravity:", g, "m/s^2")
print("Step size:", dt)
print("Air density function d(y) =", d)
print("Wind function: w(t) =", w)
print("=====================")
print()
wind_func = eval("lambda t: " + w, {"math": math})
d_func = eval("lambda y: " + d, {"math": math})

graphChoice=input("Graph result's trajectory (y/n)? ")

choice = input("Use default parameters (y/n)? ")

if choice == "n" or choice == "N" or choice == "no" or choice == "No" or choice == "NO":
   print()
   print("OK. Enter your parameters below.")
   print()
   m = float(input("Mass (kg): "))
   v = float(input("Initial velocity (m/s): "))
   di = float(input("Sphere diameter (m): "))
   g = float(input("Acceleration due to gravity (m/s^2): "))
   dt = float(input("Step size: "))
   d = input("Air density function d(y) = ")
   w = input("Wind function w(t) = ")
   wind_func = eval("lambda t: " + w, {"math": math})
   d_func = eval("lambda y: " + d, {"math": math})

#velocity functions

def get_vx(a, v):
    return math.cos(a)*v

def get_vy(a, v):
    return math.sin(a)*v

def get_v(vx, vy, t):
    return math.sqrt((vx-get_wind(t))**2 + vy**2)

#calculate air resistance
def get_k(y, vx, vy, t):
    radius = di / 2
    A = math.pi * (radius**2)
    k = 0.5 * d_func(y) * get_cd(vx, vy, y, t) * A
    return k

#acceleration functions

def get_ax(vx, vy, t, y): 
    v = math.sqrt((vx-get_wind(t))**2 + vy**2)
    return -((vx-get_wind(t)) * get_k(y, vx, vy, t) * v / m)

def get_ay(vx, vy, t, y):
    v = math.sqrt((vx-get_wind(t))**2 + vy**2)
    return - (vy * get_k(y, vx, vy, t) * v / m) - g

#wind function

def get_wind(t):
    return wind_func(t)

#drag coefficient function

def get_cd(vx, vy, y, t):
   v = math.sqrt((vx-get_wind(t))**2 + vy**2)
   Re = (d_func(y) * v * di) / 1.81e-5
   cD = 0.1 + 0.37 / (1 + math.exp((Re - 2e5) / 2e4))
   return cD

#k1

def get_k1x(vx):
    return vx * dt

def get_k1y(vy):
    return vy * dt

def get_k1vx(vx, vy, t, y):
    return get_ax(vx, vy, t, y) * dt

def get_k1vy(vx, vy, t, y):
    return get_ay(vx, vy, t, y) * dt

#k2

def get_k2x(vx, k1vx):
    return (vx + k1vx/2) * dt

def get_k2y(vy, k1vy):
    return (vy + k1vy/2) * dt

def get_k2vx(vx, k1vx, vy, k1vy, t, y, k1y):
    return get_ax(vx+k1vx/2, vy+k1vy/2, t+dt/2, y+k1y/2)*dt

def get_k2vy(vx, k1vx, vy, k1vy, t, y, k1y):
    return get_ay(vx+k1vx/2, vy+k1vy/2, t+dt/2, y+k1y/2)*dt

#k3

def get_k3x(vx, k2vx):
    return (vx + k2vx/2) * dt

def get_k3y(vy, k2vy):
    return (vy + k2vy/2) * dt

def get_k3vx(vx, k2vx, vy, k2vy, t, y, k2y):
    return get_ax(vx+k2vx/2, vy+k2vy/2, t+dt/2, y+k2y/2)*dt

def get_k3vy(vx, k2vx, vy, k2vy, t, y, k2y):
    return get_ay(vx+k2vx/2, vy+k2vy/2, t+dt/2, y+k2y/2)*dt

#k4

def get_k4x(vx, k3vx):
    return (vx + k3vx) * dt

def get_k4y(vy, k3vy):
    return (vy + k3vy) * dt

def get_k4vx(vx, k3vx, vy, k3vy, t, y, k3y):
    return get_ax(vx+k3vx, vy+k3vy, t+dt, y+k3y)*dt

def get_k4vy(vx, k3vx, vy, k3vy, t, y, k3y):
    return get_ay(vx+k3vx, vy+k3vy, t+dt,y+k3y)*dt

#main RK4 function to render and find distance for a specific angle

def get_distance_for_angle(angle):
  x=0
  y=0
  vx=0
  vy=0
  t=0

  a=math.radians(angle)
  vx=get_vx(a,v)
  vy=get_vy(a,v)

  while y >= 0:

      k1x=get_k1x(vx)
      k1y=get_k1y(vy)
      k1vx=get_k1vx(vx, vy, t, y)
      k1vy=get_k1vy(vx, vy, t, y)

      k2x=get_k2x(vx, k1vx)
      k2y=get_k2y(vy, k1vy)
      k2vx=get_k2vx(vx, k1vx, vy, k1vy, t, y, k1y )
      k2vy=get_k2vy(vx, k1vx, vy, k1vy, t, y, k1y)

      k3x=get_k3x(vx, k2vx)
      k3y=get_k3y(vy, k2vy)
      k3vx=get_k3vx(vx, k2vx, vy, k2vy, t, y, k2y)
      k3vy=get_k3vy(vx, k2vx, vy, k2vy, t, y, k2y)

      k4x=get_k4x(vx, k3vx)
      k4y=get_k4y(vy, k3vy)
      k4vx=get_k4vx(vx, k3vx, vy, k3vy, t, y, k3y)
      k4vy=get_k4vy(vx, k3vx, vy, k3vy, t, y, k3y)

      #lastly update
      x = x + (k1x + 2*k2x + 2*k3x + k4x) / 6
      y = y + (k1y + 2*k2y + 2*k3y + k4y) / 6
      vx = vx + (k1vx + 2*k2vx + 2*k3vx + k4vx) / 6
      vy = vy + (k1vy + 2*k2vy + 2*k3vy + k4vy) / 6
      t+=dt
      
  return x

def plot_trajectory(angle):
  x=0
  y=0
  vx=0
  vy=0
  t=0

  a=math.radians(angle)
  vx=get_vx(a,v)
  vy=get_vy(a,v)
  x_history = []
  y_history = []

  while y >= 0:

      k1x=get_k1x(vx)
      k1y=get_k1y(vy)
      k1vx=get_k1vx(vx, vy, t, y)
      k1vy=get_k1vy(vx, vy, t, y)

      k2x=get_k2x(vx, k1vx)
      k2y=get_k2y(vy, k1vy)
      k2vx=get_k2vx(vx, k1vx, vy, k1vy, t, y, k1y )
      k2vy=get_k2vy(vx, k1vx, vy, k1vy, t, y, k1y)

      k3x=get_k3x(vx, k2vx)
      k3y=get_k3y(vy, k2vy)
      k3vx=get_k3vx(vx, k2vx, vy, k2vy, t, y, k2y)
      k3vy=get_k3vy(vx, k2vx, vy, k2vy, t, y, k2y)

      k4x=get_k4x(vx, k3vx)
      k4y=get_k4y(vy, k3vy)
      k4vx=get_k4vx(vx, k3vx, vy, k3vy, t, y, k3y)
      k4vy=get_k4vy(vx, k3vx, vy, k3vy, t, y, k3y)

      #lastly update
      x = x + (k1x + 2*k2x + 2*k3x + k4x) / 6
      y = y + (k1y + 2*k2y + 2*k3y + k4y) / 6
      vx = vx + (k1vx + 2*k2vx + 2*k3vx + k4vx) / 6
      vy = vy + (k1vy + 2*k2vy + 2*k3vy + k4vy) / 6
      t+=dt

      x_history.append(x)
      y_history.append(y)
      
  #mathplotlib
  plt.plot(x_history, y_history)
  plt.title(f"Optimal Trajectory (Angle: {round(angle, 6)}°)")
  plt.xlabel("Distance (m)")
  plt.ylabel("Height (m)")
  plt.ylim(bottom=0)
  plt.show()

#ternary

left=0
right=90

while right-left > 0.000001:
    m1=left+(right-left)/3
    m2=right-(right-left)/3

    if get_distance_for_angle(m1) > get_distance_for_angle(m2):
        right=m2
    elif get_distance_for_angle(m1) < get_distance_for_angle(m2):
        left=m1

bestAngle=(left+right)/2
maxDistance=get_distance_for_angle(bestAngle)

#print

print()
print("=====================")
print("OPTIMIZATION COMPLETE")
print()
print("Optimal Launch Angle:", round(bestAngle, 6), "degrees")
print("Maximum Range:", round(maxDistance, 2), "meters")
print("=====================")
print()

if graphChoice == "y" or graphChoice == "Y" or graphChoice == "yes" or graphChoice == "Yes" or graphChoice == "YES":
    plot_trajectory(bestAngle)