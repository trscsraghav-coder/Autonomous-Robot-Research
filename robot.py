import math

class Robot:
    def __init__(self, x, y, theta, wheel_base):
        self.x = x
        self.y = y
        self.theta = theta
        self.wheel_base = wheel_base

    def step(self, v_left, v_right, dt):
         v = (v_left + v_right) / 2
           
         omega = (v_right - v_left) / self.wheel_base
         self.theta += omega*dt
         self.x += dt*math.cos(self.theta)*v
         self.y += dt*math.sin(self.theta)*v
        