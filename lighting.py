"""
    Lighting will be defined using two components: the Overlay and the Alpha, where the Alpha "cuts away" a portion of
    the opaque overlay.

    TODO: Write introductory documentation [COMPLETE]
    TODO: Code the Overlay. [COMPLETE]
    TODO: Code the Alpha cookie-cutter. [COMPLETE]
    TODO: Join the two together. [COMPLETE]
    TODO: Write an algorithm to alter the alpha channel value of the cookie-cutter to create lighting (maybe even
        some simple reflections ...? [BYPASSED]
    TODO: Write a "lighting" class which has interfaces for controlling the Overlay, Alpha and Alpha Fade algorithm. [X]
    TODO: Create a rudimentary ray-casting engine to have reflective rays (dynamic lighting implementation) [BYPASSED]
"""
import pygame.draw
from pygame import Color, Surface, SRCALPHA, draw
from pygamejam import pygamejam
from objects import Vector
from main import Settings



class CookieCutter:
    def __init__(self, color: tuple, radius: int):
        self.color = color
        self.radius = radius
        self.area = Surface((radius*2, radius*2), SRCALPHA)
        self.area.fill(color)

class Overlay:
    ALPHA_POSITION = 3

    def __init__(self, color: tuple, py_game_jam: pygamejam,
                 alpha_cutter: CookieCutter = CookieCutter((0, 0, 0, 0), 0)) -> None:
        self.surface = Surface((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT))
        self.surface.set_alpha(color[self.ALPHA_POSITION])
        self.surface.fill(color[:self.ALPHA_POSITION])
        self.py_game_jam = py_game_jam
        self.alpha_cutter = alpha_cutter

    def draw(self) -> None:
        # Draw overlay
        pygame.draw.circle(self.alpha_cutter.area, (0, 0, 0, 0),
                           (self.alpha_cutter.radius, self.alpha_cutter.radius),  self.alpha_cutter.radius)
        self.py_game_jam.blit(self.surface, 0, 0)



