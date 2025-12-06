# Objects file
from typing import overload
from enum import Enum
import pygame.transform
import pygamejam
import time

class NPCType(Enum):
    FRIENDLY = 0
    PISTOL_ENEMY = 1
    RIFLE_ENEMY = 2
    MELEE_ENEMY = 3


class Vector:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __iter__(self):
        yield from [self.x, self.y]


class Bullet:
    def __init__(self, start_pos, end_pos, velocity):
        self.velocity = velocity
        self.position = start_pos
        self.target = end_pos

class Terminal:

    def __init__(self, font_size):
        self.colour = "white"
        #self.max_line_length = 60
        self.current_height = 0
        self.font_size = font_size

        self.__textLines = (
            # Typed line, delay to next line
            ["OPERATING SYSTEM -B [Version 31.12.9999]", 0],
            ["", 0],
            ["(c) E.P. / W.J.S / J.T. All rights reserved.", 0],
            ["", 0],
            ["C:\\users\\auto>", 0],
            ["", 2],
            ["", 2],
            ["!!CRITICAL WARNING!!", 1],
            ["", 0.5],
            ["-> Engine 1 : ...", 0],
            ["", 1],
            ["-> Engine 1 : FAILURE", 0],
            ["", 0.5],
            ["-> Engine 2 : ...", 0],
            ["", 1],
            ["-> Engine 2 : FAILURE", 0],
            ["", 0.5],
            ["-> Engine 3 : ...", 0],
            ["", 1],
            ["-> Engine 3 : FAILURE", 0],
            ["", 0.5],
            ["-> Engine 4 : ...", 1],
            ["", 1],
            ["-> Engine 4 : FAILURE", 0],
            ["", 0.5],
            ["...", 1],
            ["", 0.5],
            ["", 0.5],
            ["**EMERGENCY LANDING PROCEDURE INITIATION**", 1],
            ["", 0.5],
            ["...", 1],
            ["", 0.5],
            ["-> FAILED", 1],
            ["", 0.5],
            ["", 0.5],
            ["**DISTRESS SIGNAL ACTIVATION**", 1],
            ["", 0.5],
            ["...", 1],
            ["", 0.5],
            ["-> FAILED", 0.5],
            ["", 0.5],
            ["", 0.5],
            ["**SOULS ON BOARD**", 1],
            ["", 0.5],
            ["...", 1],
            ["", 0.5],
            ["<?/_#__?>", 0.5],
            ["", 0.5],
            ["", 0.5],
            ["!!MOTION SENSOR TRIGGERED IN <main_deck>!!", 0],
            ["", 0],
            ["!!MOTION SENSOR TRIGGERED IN <vent_5>!!", 1.5],
            ["", 0.5],
            ["", 0.5],
            ["DEADLOCK : ACTIVATED", 1],
            ["", 0.5],
            ["STATUS : SAFE", 2],
            ["", 1],
            ["", 1],
            ["!!MANUAL OVERRIDE DETECTED!!", 4],
            ["", 0.5],
            ["", 0.5],
            ["DEADLOCK : DEACTIVATED", 3],
            ["", 0.5],
            ["STATUS : ---", 2],
            ["", 0.5],
            ["", 0.5],
            ["INITIATING S.o.S. MESSAGE", 1],
            ["", 0.5],
            ["...", 2],
            ["", 0.5],
            ["-> MISSION : SURVIVE", 5],
            ["END", 0]
        )
        self.__completed_textlines = [False for _ in self.__textLines]

    def write(self, window, text, xpos, ypos):
        window.drawText(text, self.font_size, xpos, ypos)
    def new_line(self):
        self.current_height += self.font_size

    def death(self):
        self.current_height = 0
        self.write(self.window, "C:\\users\\auto> **ON BOARD**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "<?#_?__>", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "**SCANNING...**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: 1252", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: CALCULATING...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: 713", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: CALCULATING...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: 208", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: CALCULATING...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> height: ---", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "C:\\users\\auto> **ON BOARD**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "0", 0, self.current_height)
        self.new_line()
        self.write(self.window, "TOTAL_SYSTEM_FAILURE", 0, self.current_height)
        self.new_line()
        self.write(self.window, "POWERING DOWN", 0, self.current_height)

    def start(self, start_time, window):
        dt = time.time() - start_time
        finished = False

        sum_time = 0
        for i in range(len(self.__completed_textlines)):
            if (not self.__completed_textlines[i]) and dt > sum_time:
                self.__completed_textlines[i] = True
                match self.__textLines[i][0]:
                    case "":
                        self.new_line()
                    case "END":
                        finished = True
                    case _:
                        self.write(window, self.__textLines[i][0], 0, self.current_height)
            sum_time += self.__textLines[i][1]

        return finished

"""        self.write(self.window, "OPERATING SYSTEM -B [Version 31.12.9999]", 0, self.current_height)
        self.new_line()
        self.write(self.window, "(c) E.P. / W.J.S. / J.T. All rights reserved.", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "C:\\users\\auto>", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "!!CRITICAL WARNING!!", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 1 : ...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 1 : FAILURE", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 2 : ...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 2 : FAILURE", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 3 : ...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 3 : FAILURE", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 4 : ...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> Engine 4 : FAILURE", 0, self.current_height)
        self.new_line()
        self.write(self.window, "...", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "**EMERGENCY LANDING PROCEDURE INITIATION**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> ...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> FAILED", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "**DISTRESS SIGNAL ACTIVATION**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> ...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> FAILED", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "**SOULS ON BOARD**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "...", 0, self.current_height)
        self.new_line()
        self.write(self.window, "<?#_?__>", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "!!MOTION SENSOR TRIGGERED IN <main_deck>!!", 0, self.current_height)
        self.new_line()
        self.write(self.window, "DEADLOCK : ACTIVATED", 0, self.current_height)
        self.new_line()
        self.write(self.window, "STATUS : SAFE", 0, self.current_height)
        self.new_line()
        self.write(self.window, "!!MANUAL OVERRIDE DETECTED!!", 0, self.current_height)
        self.new_line()
        self.write(self.window, "DEADLOCK : DEACTIVATED", 0, self.current_height)
        self.new_line()
        self.write(self.window, "STATUS : ---", 0, self.current_height)
        self.new_line()
        self.new_line()
        self.write(self.window, "**INITIATING S.o.S. MESSAGE**", 0, self.current_height)
        self.new_line()
        self.write(self.window, "-> new_task : survive", 0, self.current_height)
        finished = True

        return finished"""

class NPC:
    def __init__(self, npc_type: NPCType, position: Vector = Vector(0, 0), life: int = 1, velocity: int = 1,
                 angle: int = 0) -> None:
        self.npc_type = npc_type
        self.position = position
        self.life = life
        self.velocity = velocity
        self.angle = angle
        self.__triggered = 0

    def behaviour(self) -> NPCType:
        # Triggered enemies cannot become untriggered
        self.__triggered = 1

        # Behaviour depends on NPC type
        match self.npc_type:
            case NPCType.FRIENDLY:
                return NPCType.FRIENDLY

            case NPCType.MELEE_ENEMY:
                return NPCType.MELEE_ENEMY

            case NPCType.RIFLE_ENEMY:
                return NPCType.RIFLE_ENEMY

            case NPCType.PISTOL_ENEMY:
                return NPCType.PISTOL_ENEMY


class Player:
    def __init__(self, window: pygamejam.pygamejam, position: Vector = Vector(0, 0), life: int = 1, velocity: int = 1, score: int = 0):
        self.window = window
        self.position = position
        self.life = life
        self.velocity = velocity
        self.score = score
        self.image = pygame.image.load("assets/player/player.png").convert_alpha()
        self.show_player = 0
        self.rect = pygame.draw.rect

    def draw(self) -> None:
        self.window.drawImage(self.image, self.position.x, self.position.y, 100, 100)

    def add_score(self, score) -> None:
        self.score += score

    def subtract_score(self, score) -> None:
        self.score -= score

    def move_up(self) -> None:
        self.position.y -= self.velocity

    def move_down(self) -> None:
        self.position.y += self.velocity

    def move_left(self) -> None:
        self.position.x -= self.velocity

    def move_right(self) -> None:
        self.position.x += self.velocity
