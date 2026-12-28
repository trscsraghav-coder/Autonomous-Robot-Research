from robot import Robot

robot = Robot(0, 0, 0, 0.15)
print(robot.x, robot.y, robot.theta)
for i in range(100):
   robot.step(0,0.15,0.01)

print(robot.x, robot.y)