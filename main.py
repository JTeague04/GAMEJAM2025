import pygame.key

import objects, pygamejam, math, time, lighting
import map as game_map


class Settings:
    SCREEN_WIDTH: int = 2560
    SCREEN_HEIGHT: int = 1440
    MAP_HEIGHT: int = 8
    MAP_WIDTH: int = 8
    WINDOW_TITLE: str = "Jack, Will and Edward game"
    FOV = math.pi / 3
    HALF_FOV = FOV / 2
    CASTED_RAYS = 20
    SHOW_TITLE_CARD = False

def main():

    start_time = time.time()

    window = pygamejam.pygamejam()
    terminal = objects.Terminal(20)

    player = game_map.Player()

    # INTRO SCENE
    if Settings.SHOW_TITLE_CARD:

        id1 = window.loadSound("assets//sounds//startup.wav")
        window.playSound(id1, 0)

        while not terminal.start(start_time, window) and not pygame.key.get_pressed()[pygame.K_TAB] and window.isRunning():
            window.stopWindowsHavingAPanicAttack()
            window.showFrame()
            
    overlay_rect = lighting.Overlay((0, 0, 0, 255), window, alpha_cutter=lighting.CookieCutter((255, 255, 255, 255), 50))
    window.drawRect("black", (0, 0), window.getScreenWidth(), window.getScreenHeight())
    light = pygame.image.load("assets//images//lighting//circle.png")

    # MAIN GAME LOOP
    while window.isRunning():
        #overlay_rect.draw()

        window.showFrame()

        if window.getFrameCount() % 60 == 0:
            print(window.lastFrameTime())

        window.stopWindowsHavingAPanicAttack()

        window.drawRect((100, 100, 100), (0, 0), window.getScreenWidth(), window.getScreenHeight())

        if pygame.key.get_pressed()[pygame.K_UP]:

            if pygame.key.get_pressed()[pygame.K_LEFT]: player.look(True)
            if pygame.key.get_pressed()[pygame.K_RIGHT]: player.look(False)

            player.move(window.lastFrameTime(), window.getMousePos())

        for wall in game_map.WALLS:
            window.drawLine(wall.getPoint1(), wall.getPoint2(), 3, "red")

        window_filter = pygame.surface.Surface((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT))
        window_filter.fill(pygame.color.Color(255, 255, 255))
        window_filter.blit(light, (player.getCentrePos()[0] - light.get_size()[0] // 2, player.getCentrePos()[1] - light.get_size()[1] // 2))
        window.blit_source_to_dest(window_filter, (0, 0), special_flags=pygame.BLEND_RGB_SUB)

        window.drawRect("blue", player.getPos(), player.getSize(), player.getSize())



if __name__ == "__main__":
    main()

