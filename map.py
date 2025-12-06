# This file contains all code to do with the map, its handling, and the player's representation.

import pygame.rect, math

class Wall():

    def __init__(self, pos1, pos2):
        self.__pos1 = pos1
        self.__pos2 = pos2

    def getPoint1(self):
        return self.__pos1
    def getPoint2(self):
        return self.__pos2

    def hasCollide(self, player):
        return pygame.rect.Rect.clipline(pygame.rect.Rect(player.getPos()[0], player.getPos()[1], player.getSize(), player.getSize()), self.__pos1, self.__pos2)

    def drawWall(self, window):
        pygame.draw.line(window, "black", self.__pos1, self.__pos2, 3)

# DO NOT USE THIS! USE PLAYER OR (MOST LIKELY) ENEMY INSTEAD
class Character():
    def __init__(self, pos, size, speed):
        self.__pos = pos
        self.__size = size
        self.__speed = speed

    def setPos(self, pos):
        self.__pos[0] = pos[0]
        self.__pos[1] = pos[1]

    def getPos(self):
        return self.__pos
    def getCentrePos(self):
        return (self.__pos[0] + (self.__size / 2), self.__pos[1] + (self.__size / 2))

    def getSize(self):
        return self.__size

    def calcAngle(self, target):
        angle = math.atan2(target[1]-self.__pos[1], target[0]-self.__pos[0])+(math.pi/2)
        return abs(angle)

    def setSpeed(self, speed):
        self.__speed = speed
    def getspeed(self):
        return self.__speed

    def move(self, deltatime, target):
        angle = self.calcAngle(target)
        if angle == 0:
            xmod = self.__speed *deltatime
            ymod = 0
        else:
            xmod = self.__speed *deltatime * (self.__pos[1]-target[1]) * math.tan(self.calcAngle(target))
            ymod = self.__speed *deltatime * (self.__pos[0]-target[0]) / math.tan(self.calcAngle(target))

        if target[0] < self.__pos[0] and target[1] < self.__pos[1]:
            xmod *= -1
            ymod *= -1

        self.__pos[0] += xmod
        self.__pos[1] += ymod

        print(xmod, ymod, self.__pos)

        skip = False
        for wall in WALLS:
            if wall.hasCollide(self) and not skip:
                skip = True
                self.__pos[0] -= xmod
                self.__pos[1] -= ymod


class Enemy(Character):
    def __init__(self, pos, size, speed):
        super().__init__(pos, size, speed)
        self.dead = False

    def move(self, deltatime):
        if not self.dead:
            print("WIP")

class Player(Character):

    def __init__(self):
        super().__init__([200, 50], 25, 0.05)
        self.shoot_cooldown = 2 # Seconds
        #self.__images = [pygame.image.load(f"assets//player//player{i}") for i in range(16)]

    #def getImage(self, mouse_pos):
        #return self.__images[int(math.degrees(self.calcAngle(mouse_pos))/22.5)



WALLS = (

    Wall((100, 0), (2460, 0)),
    Wall((100, 100), (2460, 100)),
    Wall((150, 10), (2360, 10)),
    Wall((150, 90), (2360, 90))

)
N = 0
NNE = 1
NE = 2
NEE = 3
E = 4
SEE = 5
SE = 6
SSE = 7
S = 8
SSW = 9
SW = 10
SWW = 11
W = 12
NWW = 13
NW = 14
NNW = 15
