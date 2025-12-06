# A FILE DEDICATED SOLELY FOR THE GUI AND SOUND.

import pygame, tkinter, time

LOOP_FOREVER = -1
FONT_FILE_PATH = "assets//fonts//perfect_dos_vga//Perfect DOS VGA 437.ttf"

class pygamejam():

    def __init__(self):
        self.__running = True

        pygame.mixer.init()
        self.__sounds = []

        pygame.font.init()

        root = tkinter.Tk()
        self.__displayx, self.__displayy = root.winfo_screenwidth(), root.winfo_screenheight()
        root.destroy()
        self.__screen = pygame.display.set_mode((self.__displayx, self.__displayy), pygame.NOFRAME)

        self.__frame_count = 0
        self.__delta_ref = time.time()
        self.__deltatime = 0

    def lastFrameTime(self):
        return self.__deltatime

    def getFrameCount(self):
        return self.__frame_count

    def getGraphicsContext(self):
        return self.__screen

    def getMousePos(self):
        return pygame.mouse.get_pos()

    def getScreenWidth(self):
        return self.__displayx
    def getScreenHeight(self):
        return self.__displayy

    def stopWindowsHavingAPanicAttack(self):
        self.__events = pygame.event.get()
        for event in self.__events:
            if event.type == pygame.QUIT or pygame.key.get_pressed()[pygame.K_ESCAPE]:
                self.quit()

    def quit(self):
        pygame.quit()
        self.__running = False

    def fill(self, x: int, y: int, z: int):
        self.__screen.fill((x, y, z))

    def isRunning(self):
        return self.__running

    def drawImage(self, image, x, y, sx, sy):
        self.__screen.blit(pygame.transform.scale(image, (sx, sy)), (x, y))

    def drawPixel(self, colour, x, y):
        self.__screen.set_at((x, y), colour)

    def blit_source_to_dest(self, source, dest, special_flags = 0):
        self.__screen.blit(source, dest, special_flags=special_flags)

    def blit(self, image, x, y):
        self.__screen.blit(image, (x, y))

    def set_clip(self, clip: pygame.Rect) -> None:
        self.__screen.set_clip(clip)

    def drawCircle(self, colour: pygame.Color, center_x: int, center_y: int, radius: int) -> None:
        pygame.draw.circle(self.__screen, colour, (center_x, center_y), radius)

    def drawRect(self, colour, pos, sx, sy, border_radius=0):
        pygame.draw.rect(self.__screen, colour, (pos[0], pos[1], sx, sy), border_radius=border_radius)

    def drawText(self, text, font_size, xpos, ypos):
        self.__screen.blit(pygame.font.Font(FONT_FILE_PATH, font_size).render(text, False, "white"), (xpos, ypos))

    def drawLine(self, pos1, pos2, thickness, colour):
        pygame.draw.line(self.__screen, colour, pos1, pos2, thickness)

    def showFrame(self):
        self.__deltatime = time.time() - self.__delta_ref
        delta_ref = time.time()
        self.__frame_count += 1
        pygame.display.flip()

    # RETURNS SOUND ID FOR USAGE LATER
    def loadSound(self, sound_filepath):
        self.__sounds.append(pygame.mixer.Sound(sound_filepath))
        return len(self.__sounds)-1

    def playSound(self, sound_id, loop_count):
        pygame.mixer.Channel(sound_id).play(self.__sounds[sound_id], loop_count)

    def stopSound(self, sound_id):
        pygame.mixer.Channel(sound_id).stop()

    def pauseSound(self, sound_id):
        pygame.mixer.Channel(sound_id).pause()

    def unpauseSound(self, sound_id):
        pygame.mixer.Channel(sound_id).unpause()

"""    def titleScreen(self):
        splash_text = ["Game Jam 2024", "Jack, Ed, Will", "GAME_TITLE"] # TODO Game title
        images = [pygame.image.load(f"assets//titlescreen//img{i}") for i in range(len(splash_text))]

        fade_time = 0.25
        hold_time = 1

        for index in range(len(images)):
            start_time = time.time()

            while time.time() < start_time+fade_time:
                self.drawRect("black", 0, 0, self.__displayx, self.__displayy)

            self.drawImage(images[index], 0, 0, self.__displayx, self.__displayy)
            text_surface = pygame.font.SysFont("fixedsys", 30).render(splash_text[index], False, "black")
            self.__screen.blit(text_surface)

            self.showFrame()
            time.sleep(hold_time)"""

