import matplotlib.pyplot as plt
import math

y_0 = float(input('What height is the ball at (m) ', ))
v = float(input('What is its speed (m/s) ', ))
theta = float(input('What angle does it make with the horizontal ',))
theta = math.radians(theta)
vx = v*math.cos(theta)
vy = v*math.sin(theta)
x_0=float(0)
t=0
g=-9.8
x = [x_0]
y=[y_0]
xt=x_0
yt=y_0
dt = 0.01
for i in range(1000):
   xt += vx*dt
   yt += vy*dt
   vy += g*dt
   if yt < 0:
       break
   x.append(xt)
   y.append(yt)
plt.plot(x,y)
plt.savefig("trajectory.png")

