import matplotlib.pyplot as plt
import math
g=-9.8
dt=0.01
balls=[]
class ball:
      r=0.1
      def __init__(self,n,xt,yt,vx,vy,e,x=None,y=None):
          self.xt=xt
          self.yt=yt
          self.vx=vx
          self.vy=vy
          self.e=e
          self.n=n
          self.x=x if x is not None else [xt]
          self.y=y if y is not None else [yt]
      def simulate(self,t):
          time=0
          while time<=t:
             self.xt+=self.vx*dt
             self.yt+=self.vy*dt
             self.vy+=g*dt
             if self.yt<0:
                self.yt=0
                self.vy=-e*self.vy
                if self.vy<math.sqrt(2* abs(g)*r):
                   break
             time+=dt
             self.x.append(self.xt)
             self.y.append(self.yt)
          return self.x,self.y
n = int(input('No. of balls: ', ))
for bleh in range(n):
   y_0 = float(input('What height is the ball at (m) ', ))
   v = float(input('What is its speed (m/s) ', ))
   theta = float(input('What angle does it make with the horizontal ',))
   e=float(input('Elasticity ',))
   r = 0.1
   theta = math.radians(theta)
   vx = v*math.cos(theta)
   vy = v*math.sin(theta)
   x_0=float(0)
   xt=x_0
   yt=y_0
   b=ball(bleh,x_0,y_0,vx,vy,e)
   balls.append(b)
for b in balls:
    b.simulate(10)
    plt.plot(b.x,b.y)
plt.savefig('trajectories.png')
