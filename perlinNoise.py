from perlin_noise import PerlinNoise

# A FILE SOLELY FOR PERLIN NOISE GENERATION

class perlinNoise():

    def __init__(self, size_x, size_y):
        self.__noise = PerlinNoise(octaves=1, seed=1)
        self.__board = []

        self.__xpos = 0
        self.__ypos = 0

        self.__xsize = size_x
        self.__ysize = size_y

        self.__xptr = 0
        self.__yptr = 0

    def recalculateBoard(self):
        self.__board = [[self.__noise.noise([(x+self.__xpos)/self.__xsize, (y+self.__ypos)/self.__ysize]) for y in range(self.__ysize)] for x in range(self.__xsize)]
        self.__xptr = 0
        self.__yptr = 0

    def getWholeBoard(self):
        xptr = self.__xptr
        yptr = self.__yptr

        for x in range(self.__xsize):
            for y in range(self.__ysize):

                #

                yptr += 1
                if yptr == self.__ysize:
                    yptr = 0
            xptr += 1
            if xptr == self.__xsize:
                xptr = 0

    def shiftBoardUp(self):
        self.__ypos -= 1
        for x in range(self.__xsize):
            self.__board[x][self.__yptr] = self.__noise(self.__xpos+x, self.__ypos)

        self.__yptr = self.__ysize-1 if self.__yptr == 0 else self.__yptr -1

    def shiftBoardDown(self):
        self.__ypos += 1
        for x in range(self.__xsize):
            self.__board[x][self.__yptr] = self.__noise(self.__xpos+x, self.__ypos)

        self.__yptr = 0 if self.__yptr == self.__ysize-1 else self.__yptr +1

    def shiftBoardLeft(self):
        self.__xpos -= 1
        for y in range(self.__ysize):
            self.__board[self.__xptr][y] = self.__noise(self.__xpos, self.__ypos+y)

        self.__xptr = self.__xsize-1 if self.__xptr == 0 else self.__xptr -1

    def shiftBoardRight(self):
        self.__xpos += 1
        for y in range(self.__ysize):
            self.__board[self.__xptr][y] = self.__noise(self.__xpos, self.__ypos + y)

        self.__xptr = 0 if self.__xptr == self.__xsize-1 else self.__xptr +1
