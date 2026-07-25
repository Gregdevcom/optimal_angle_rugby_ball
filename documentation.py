import math #we import the math module to be able to use functions like math.sin later

#constants
m=20 #mass
v=18 #initial velocity
k=0.5 #air resistance constant
g=9.81 #gravity acceleration

#this is where we ask if the user wants to test out our algorithm or actually use it with intent :)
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
   g = float(input("Acceleration due to gravity (m/s^2): ")) #wrap the input in float otherwise we will get text in our equations instead

#variables
bestAngle=0 #variable where the best angle-so-far will be saved
maxDistance=0 #the corresponding range length for the throw of the bestAngle

#functions
def get_y(t, a):
    return (m/k)*(1-(math.exp(-k*t/m)))*(v*math.sin(a) + m*g/k) - (m*g*t/k) #our y(t) function as shown in the derivation in Appendix A

def get_v(t, a): 
    return (v*math.sin(a) + m*g/k)*math.exp(-t*k/m) - (m*g/k) #derivative of y(t) (vertical velocity) from Appendix A - needed for Newton's method

def get_x(t, a):
    return (m*v*math.cos(a))/k*(1-(math.exp(-k*t/m))) # our x(t) function - the horizontal component to calculate the actual distance


#explanation of the method:

#we had a problem earlier where we got a transcendental equation
#this does not change however how we approach the problem
#we will do the exact same steps just with a numerical approach
#first we need to numerically find t=0 and the second t solution which is for how long it takes for the ball to end
#so how?!
#we will use the found Newton-Raphson method which will allow us to approach the solution ("slide to it")
# the method was taken from the web: t_new = t - f(x)/f'(x)

#IMPORTANT NOTICE: I do not consider myself fluent in understanding this method. I just googled this and realized this method will do the job
#IMPORTANT NOTICE: I do have experience with logistic regression in ML and the concept of Gradient Descent so I can fairly understand why this works

#anyways after we get the second t solution we will plug in the angle the the t. This info. will then allows to calculate x(t)


#layer 1 (scan 0-90deg) - increments of 1deg. We just want to find the general region first where the solution lies in, before zooming into the decimal places!
for i in range(90):


  a=math.radians(i+1) #we are using degrees (MYP norm) so we need to convert it internally to radians for the Py math lib to understand
  t=(2*v*math.sin(a)/g) #this is the genius part. We previously hard coded this to t=1. It backfired at high angles and the Newton's method just slid to the first solution t=0
  #in the presentation we have already established the linear projectile motion equation (the part without air resistance). Think about this: the solution with air resistance MUST give
  #a smaller time compared to without it. This is genius because it means we are literally overshooting the actual solution so if Newton's method
  #is gonna slide, its gonna slide to the second solution because its closer!!!
  #I just wanted to emphasize how crucial this is


  while abs(get_y(t, a)) > 0.0001: #use absolute value because we may be sliding from the bottom, and we want absolute error (distance from 0)
    t=t - (get_y(t, a)/ get_v(t, a)) #here comes the the actual Newton-Raphson computation/formula
  if get_x(t, a) > maxDistance: #should we overwrite maxDistance and bestAngle? In other words, is this a better result than the best we got so far?
     maxDistance = get_x(t, a)
     bestAngle=(i+1) #+1 because the loop starts from i=0

#layer 2 (scan ±1deg of previous found optimal angle)
centralAngle=bestAngle # we must first remember the angle that we started with, otherwise we will overwrite it and the whole thing will get messed up (it will be adding i/100 to the wrong angle, and count will be lost)
for i in range(200): #why 200? Because think about the decimals! we are doing ±1deg and there is 100 decimals for each deg
  a=math.radians(centralAngle-1+i/100) #another piece of smart stuff :), we divide by 100 because we want to move ahead by decimals not whole numbers that "i" originally is
  t=(2*v*math.sin(a)/g) 
  while abs(get_y(t, a)) > 0.0001:
    t=t - (get_y(t, a)/ get_v(t, a))

  if get_x(t, a) > maxDistance:
     maxDistance = get_x(t, a)
     bestAngle=(math.degrees(a))

#and the same thing over again but i/1000 to move to the next layer of precision (the next decimal place)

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


#print the result and take the win

print()
print("=====================")
print("OPTIMIZATION COMPLETE")
print("=====================")
print()
print("Optimal Launch Angle:", round(bestAngle, 3), "degrees")
print("Maximum Range:", round(maxDistance, 2), "meters")
print()