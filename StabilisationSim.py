import math
import numpy as np
import matplotlib.pyplot as plt
import random

motorthrust = 10
inertia = 0.1

def motorCmd(cmd): 
  thrust = math.exp((cmd - 180) / 90 + random.random() / 5) * motorthrust
  if thrust >= 10:
    thrust = 10
  elif thrust <= 0:
    thrust = 0
  return thrust

motorCmd(120)

angle = 0
angularV = 0
dt = 0.01
target = 0
errorO = 0
errorsum = 0
t = 0

Kp = 9
Kd = 2
Ki = 10

time = []
theta = []
thetadot = []

t = 0
for i in range(1000):

  if t >= 3:
    target = 10

  L = 50.1
  R = 50

  error = target - angle + random.random() / 2
  errordot = (error - errorO) / dt
  errorO = error

  errorsum += error * dt
  if errorsum >= 10:
    errorsum = 10
  elif errorsum <= -10:
    errorsum = -10

  signal = Kp * error + Kd * errordot + Ki * errorsum
  L += signal
  R -= signal

  if L <= 0:
    L = 0
  if R <= 0:
    R = 0
  if L >= 125:
    L = 125
  if R >= 125:
    R = 125
  
  print(L, R, errorsum, error)
  

  motorL = motorCmd(L) + 2
  motorR = motorCmd(R)

  #don't touch anything after this

  torque = (motorL - motorR) * 0.2
  alpha = torque / inertia
  alpha = alpha * 180/math.pi

  angularV += alpha * dt 
  angle += angularV * dt

  time.append(t)
  theta.append(angle)
  thetadot.append(angularV)

  t += dt



plt.figure(figsize= (10, 10))
plt.plot(time, theta)
plt.ylim(-50, 50)
plt.title("Angle / Time")
plt.xlabel("Time")
plt.ylabel("Angle")
plt.yticks(np.linspace(-40, 40, 17))
plt.grid()
