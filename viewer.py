import pygame
import math

pygame.init()
screen = pygame.display.set_mode((800, 600))   # width, height
clock = pygame.time.Clock()

from robot import Robot
robot = Robot(1, 1, 0, 0.15)
SCALE = 200

target_x = 2
target_y = 2

obstacle_x = 3
obstacle_y = 1
obstacle_radius = 0.2

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    robot.step(0.2,0.2,1 / 60)
    obstacle_distance = math.sqrt((obstacle_x-robot.x)**2+(obstacle_y-robot.y)**2)
    if obstacle_distance<0.1 + obstacle_radius:
        print("crashed")
        running=False
    if robot.x >3.9 or robot.x <0.1 or robot.y>2.9 or robot.y<0.1:
        print("crashed")
        running= False
    distance= math.sqrt((target_x-robot.x)**2+(target_y-robot.y)**2)
    
    if distance <0.2:
        print("reached")
        running = False
    screen_y = 600 - robot.y * SCALE

    screen.fill((255, 255, 255)) 
    pygame.draw.circle(screen,(128,128,128),(obstacle_x*SCALE,600-obstacle_y*SCALE),obstacle_radius*SCALE)
    pygame.draw.circle(screen, (0, 255, 0), (target_x*SCALE,600-target_y*SCALE), 15)
    pygame.draw.circle(screen, (0, 0, 255), (robot.x*SCALE, screen_y), 20)  
    end_x= robot.x * SCALE + 30*math.cos(robot.theta)
    end_y = screen_y - 30* math.sin(robot.theta)
    pygame.draw.line(screen,(255, 0, 0) , (robot.x*SCALE, screen_y),(end_x, end_y) , 2)
    pygame.display.flip()          
    clock.tick(60)                  

pygame.quit()