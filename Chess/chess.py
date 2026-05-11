
import pygame, sys
import time

clock = pygame.time.Clock()

from pygame.locals import *
pygame.init()

WINDOW_SIZE = (1200,1200)

BROWN = (150,75,0)
TAN = (222,184,135)
# BLACK = (220, 220, 127)
BLACK = (0,0,0)

color = BROWN

screen = pygame.display.set_mode(WINDOW_SIZE)

mousePos = pygame.mouse.get_pos()
mouseRect = pygame.Rect(mousePos[0],mousePos[1],10,10)
capturingRect = pygame.Rect(0,0,0,0)

round = 0

TURN_CHANGE = pygame.event.custom_type()
GAME_OVER = pygame.event.custom_type()

invalidMove = False

class Pawn:
    
    def __init__(self,pos,color,movePiece):
        self.capturing = False
        self.capturingRect = capturingRect
        self.blocked = False
        self.blockerPiece = pygame.Rect(0,0,0,0)
        self.capturing1Rect = capturingRect
        self.alive = False
        if color == "WHITE":
            pawn_image = pygame.image.load("WhitePawn.png")
            pawn_image = pygame.transform.scale(pawn_image,(150,150))
        elif color == "BLACK":
            pawn_image = pygame.image.load("DarkPawn.png")
            pawn_image = pygame.transform.scale(pawn_image,(150,150))
        pos = str(pos).strip("(")
        pos = str(pos).strip(")")
        x,y = str(pos).split(",")
        x,y = int(x),int(y)
        pos = (x,y)
        self.pos = pos
        self.round = 0
        self.color = color
        self.movePiece = movePiece
        self.movableSpot = pygame.Rect(0,0,0,0)
        self.promote = False
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
    
    def collision(self,mouseRect):
        global turn
        global invalidMove
        if self.color == turn:
            global movableSpot
            movableSpot = pygame.Rect(0,0,0,0)
            global movableSpot1
            movableSpot1 = pygame.Rect(0,0,0,0)
            global mousePos
            mousePos = pygame.mouse.get_pos()
            self.movableSpot = movableSpot
            pos = self.pos
            self.rect = pygame.Rect(pos[0],pos[1],150,150)
            if self.rect.colliderect(mouseRect) and pygame.mouse.get_pressed()[0] and self.color == turn:
                for x in pieces:
                    if x.movePiece == True:
                        x.movePiece = False
                self.movePiece = True
            if self.movePiece:
                if self.color == "WHITE":
                    if self.round == 0:
                        movableSpot = pygame.Rect(pos[0],pos[1]-300,150,300)
                        dotPos = (pos[0]+75,pos[1]-225)
                        self.movableSpot = movableSpot
                    else:
                        movableSpot = pygame.Rect(pos[0],pos[1]-150,150,150)
                        dotPos = (pos[0]+75,pos[1]-75)
                        self.movableSpot = movableSpot
                if self.color == "BLACK":
                    if self.round == 0:
                        movableSpot = pygame.Rect(pos[0],pos[1]+150,150,300)
                        dotPos = (pos[0]+75,pos[1]+375)
                        self.movableSpot = movableSpot
                    else:
                        movableSpot = pygame.Rect(pos[0],pos[1]+150,150,150)
                        dotPos = (pos[0]+75,pos[1]+225)
                        self.movableSpot = movableSpot
                if y.blocked == False:
                    # pygame.draw.circle(screen,BLACK,dotPos,30)
                    pygame.draw.rect(screen,BLACK,self.movableSpot)
                        
                if self.capturing == True:
                    pygame.draw.rect(screen,BLACK,self.capturingRect)
                    pygame.draw.rect(screen,BLACK,self.capturing1Rect)
            if self.movePiece == True and pygame.mouse.get_pressed()[0] and (((mouseRect.colliderect(movableSpot) and y.blocked == False) or mouseRect.colliderect(self.capturingRect) or mouseRect.colliderect(self.capturing1Rect))):
                if self.color == "WHITE" and turn == "WHITE":
                    self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
                    # with open("movesGame.txt","w") as file:
                    #     file.write(self.color,type(self))
                    turn = 'BLACK'
                    self.capturingRect = pygame.Rect(0,0,0,0)
                    self.capturing1Rect = pygame.Rect(0,0,0,0)
                    self.capturing = False
                    self.movePiece = False
                    self.round += 1
                elif self.color == "BLACK" and turn == "BLACK":
                    self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
                    turn = 'WHITE'
                    self.capturingRect = pygame.Rect(0,0,0,0)
                    self.capturing1Rect = pygame.Rect(0,0,0,0)
                    self.movePiece = False
                    self.capturing = False
                    self.round += 1
            
            if self.pos[1] == 0 and self.color == "WHITE":
                self.promote = True
            if self.pos[1] == WINDOW_SIZE[1]-150 and self.color == "BLACK":
                self.promote = True
    
    def drawSelf(self):
        if self.color == "WHITE":
            self.image = pygame.image.load("WhitePawn.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        else:
            self.image = pygame.image.load("DarkPawn.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        screen.blit(self.image,self.pos)

class Rook:
    def __init__(self,pos,color,movePiece):
        pos = str(pos).strip("(")
        pos = str(pos).strip(")")
        x,y = str(pos).split(",")
        x,y = int(x),int(y)
        pos = (x,y)
        self.pos = pos
        self.round = 0
        self.color = color
        self.movePiece = movePiece
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
        self.ogPos = pos
    
    def collision(self,mouseRect):
        global turn
        global invalidMove
        movableSpotX = pygame.Rect(0,0,0,0)
        movableSpotY = pygame.Rect(0,0,0,0)
        global mousePos
        mousePos = pygame.mouse.get_pos()
        pos = self.pos
        self.ogPos = pos
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
        if self.rect.colliderect(mouseRect) and pygame.mouse.get_pressed()[0] and self.color == turn:
            for x in pieces:
                if x.movePiece == True:
                    x.movePiece = False
            self.movePiece = True
        if self.movePiece:
            movableSpotX = pygame.Rect(0,pos[1],2000,150)
            pygame.draw.rect(screen,BLACK,movableSpotX)
            movableSpotY = pygame.Rect(pos[0],0,150,2000)
            pygame.draw.rect(screen,BLACK,movableSpotY)
        if self.movePiece == True and pygame.mouse.get_pressed()[0] and (mouseRect.colliderect(movableSpotX) or mouseRect.colliderect(movableSpotY)) and mouseRect.colliderect(self.rect) == False:
            if self.color == 'WHITE':
                for x in whitePieces:
                    if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                        # invalidMove = True
                        pass
            else:
                for x in blackPieces:
                    if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                        # invalidMove = True
                        pass
            if invalidMove == False:
                self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
                self.movePiece = False
                self.round += 1
                if turn == "WHITE":
                    turn = "BLACK"
                elif turn == "BLACK":
                    turn = "WHITE"
            else:
                self.movePiece = False
    
    def drawSelf(self):
        if self.color == "WHITE":
            self.image = pygame.image.load("WhiteRook.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        else:
            self.image = pygame.image.load("DarkRook.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        screen.blit(self.image,self.pos)

class Knight:
    def __init__(self,pos,color,movePiece):
        pos = str(pos).strip("(")
        pos = str(pos).strip(")")
        x,y = str(pos).split(",")
        x,y = int(x),int(y)
        pos = (x,y)
        self.pos = pos
        self.round = 0
        self.color = color
        self.movePiece = movePiece
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
    
    def collision(self,mouseRect):
        global turn
        global invalidMove
        movableSpot1 = pygame.Rect(0,0,0,0)
        movableSpot2 = pygame.Rect(0,0,0,0)
        movableSpot3 = pygame.Rect(0,0,0,0)
        movableSpot4 = pygame.Rect(0,0,0,0)
        movableSpaces = [movableSpot1,movableSpot2,movableSpot3,movableSpot4]
        global mousePos
        mousePos = pygame.mouse.get_pos()
        pos = self.pos
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
        if self.rect.colliderect(mouseRect) and pygame.mouse.get_pressed()[0] and self.color == turn:
            for x in pieces:
                if x.movePiece == True:
                    x.movePiece = False
            self.movePiece = True
        if self.movePiece:
            movableSpot1 = pygame.Rect(pos[0]+150,pos[1]+300,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot1)
            movableSpot2 = pygame.Rect(pos[0]-150,pos[1]+300,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot2)
            movableSpot3 = pygame.Rect(pos[0]+150,pos[1]-300,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot3)
            movableSpot4 = pygame.Rect(pos[0]-150,pos[1]-300,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot4)
            movableSpot5 = pygame.Rect(pos[0]+300,pos[1]+150,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot5)
            movableSpot6 = pygame.Rect(pos[0]+300,pos[1]-150,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot6)
            movableSpot7 = pygame.Rect(pos[0]-300,pos[1]-150,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot7)
            movableSpot8 = pygame.Rect(pos[0]-300,pos[1]+150,150,150)
            pygame.draw.rect(screen,BLACK,movableSpot8)
            movableSpaces = [movableSpot1,movableSpot2,movableSpot3,movableSpot4,movableSpot5,movableSpot6,movableSpot7,movableSpot8]
        for x in movableSpaces:
            if self.movePiece == True and pygame.mouse.get_pressed()[0] and mouseRect.colliderect(x) and mouseRect.colliderect(self.rect) == False:
                if self.color == 'WHITE':
                    for x in whitePieces:
                        if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                            print("NO")
                            # invalidMove = True
                else:
                    for x in blackPieces:
                        if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                            print("NOBB")
                            # invalidMove = True
                if invalidMove == False:
                    self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
                    self.movePiece = False
                    self.round += 1
                    if turn == "WHITE":
                        turn = "BLACK"
                    elif turn == "BLACK":
                        turn = "WHITE"
                else:
                    self.movePiece = False
    
    def drawSelf(self):
        if self.color == "WHITE":
            self.image = pygame.image.load("WhiteKnight.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        else:
            self.image = pygame.image.load("DarkKnight.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        screen.blit(self.image,self.pos)

class Bishop:
    def __init__(self,pos,color,movePiece):
        pos = str(pos).strip("(")
        pos = str(pos).strip(")")
        x,y = str(pos).split(",")
        x,y = int(x),int(y)
        pos = (x,y)
        self.pos = pos
        self.round = 0
        self.color = color
        self.movePiece = movePiece
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
    
    def collision(self,mouseRect):
        global turn
        global invalidMove
        movableSpot1 = pygame.Rect(0,0,0,0)
        movableSpot2 = pygame.Rect(0,0,0,0)
        movableSpot3 = pygame.Rect(0,0,0,0)
        movableSpot4 = pygame.Rect(0,0,0,0)
        movableSpaces = [movableSpot1,movableSpot2,movableSpot3,movableSpot4]
        global mousePos
        mousePos = pygame.mouse.get_pos()
        pos = self.pos
        # invalidMove = False
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
        if self.rect.colliderect(mouseRect) and pygame.mouse.get_pressed()[0] and self.color == turn:
            for x in pieces:
                if x.movePiece == True:
                    x.movePiece = False
            self.movePiece = True
        if self.movePiece:
            movableSpaces = []
            for x in range(0,2000,150):
                movableSpaces.append(pygame.Rect(pos[0]+x,pos[1]+x,150,150))
                movableSpaces.append(pygame.Rect(pos[0]-x,pos[1]+x,150,150))
                movableSpaces.append(pygame.Rect(pos[0]+x,pos[1]-x,150,150))
                movableSpaces.append(pygame.Rect(pos[0]-x,pos[1]-x,150,150))
            for x in movableSpaces:
                pygame.draw.rect(screen,BLACK,x)
        for x in movableSpaces:
            if self.movePiece == True and pygame.mouse.get_pressed()[0] and mouseRect.colliderect(x) and mouseRect.colliderect(self.rect) == False:
                if self.color == 'WHITE':
                    for x in whitePieces:
                        if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                            # invalidMove = True
                            pass
                else:
                    for x in blackPieces:
                        if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                            # invalidMove = True
                            pass
                if invalidMove == False:
                    self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
                    self.movePiece = False
                    self.round += 1
                    if turn == "WHITE":
                        turn = "BLACK"
                    elif turn == "BLACK":
                        turn = "WHITE"
                else:
                    self.movePiece = False
    
    def drawSelf(self):
        if self.color == "WHITE":
            self.image = pygame.image.load("WhiteBishop.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        else:
            self.image = pygame.image.load("DarkBishop.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        screen.blit(self.image,self.pos)

class Queen:
    def __init__(self,pos,color,movePiece):
        pos = str(pos).strip("(")
        pos = str(pos).strip(")")
        x,y = str(pos).split(",")
        x,y = int(x),int(y)
        pos = (x,y)
        self.pos = pos
        self.round = 0
        self.color = color
        self.movePiece = movePiece
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
    
    def collision(self,mouseRect):
        global turn
        global invalidMove
        if self.color == turn:
            movableSpot1 = pygame.Rect(0,0,0,0)
            movableSpot2 = pygame.Rect(0,0,0,0)
            movableSpot3 = pygame.Rect(0,0,0,0)
            movableSpot4 = pygame.Rect(0,0,0,0)
            movableSpaces = [movableSpot1,movableSpot2,movableSpot3,movableSpot4]
            global mousePos
            mousePos = pygame.mouse.get_pos()
            pos = self.pos
            self.rect = pygame.Rect(pos[0],pos[1],150,150)
            if self.rect.colliderect(mouseRect) and pygame.mouse.get_pressed()[0] and self.color == turn:
                for x in pieces:
                    if x.movePiece == True:
                        x.movePiece = False
                self.movePiece = True
            if self.movePiece:
                movableSpaces = []
                for x in range(0,2000,150):
                    movableSpaces.append(pygame.Rect(pos[0]+x,pos[1]+x,150,150))
                    movableSpaces.append(pygame.Rect(pos[0]-x,pos[1]+x,150,150))
                    movableSpaces.append(pygame.Rect(pos[0]+x,pos[1]-x,150,150))
                    movableSpaces.append(pygame.Rect(pos[0]-x,pos[1]-x,150,150))
                movableSpaces.append(pygame.Rect(0,pos[1],2000,150))
                movableSpaces.append(pygame.Rect(pos[0],0,150,2000))
                for x in movableSpaces:
                    pygame.draw.rect(screen,BLACK,x)
            for x in movableSpaces:
                if self.movePiece == True and pygame.mouse.get_pressed()[0] and mouseRect.colliderect(x) and mouseRect.colliderect(self.rect) == False and self.color == turn:
                    if self.color == 'WHITE':
                        for x in whitePieces:
                            if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                                # invalidMove = True
                                pass
                    else:
                        for x in blackPieces:
                            if ((mousePos[0]//150)*150,(mousePos[1]//150)*150) == x.pos:
                                # invalidMove = True
                                pass
                    if invalidMove == False:
                        self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
                        self.movePiece = False
                        self.round += 1
                        if turn == "WHITE":
                            turn = "BLACK"
                        elif turn == "BLACK":
                            turn = "WHITE"
                    else:
                        self.movePiece = False
    
    def drawSelf(self):
        if self.color == "WHITE":
            self.image = pygame.image.load("WhiteQueen.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        else:
            self.image = pygame.image.load("DarkQueen.png")
            self.image = pygame.transform.scale(self.image,(150,150))
        screen.blit(self.image,self.pos)

class King:
    def __init__(self,pos,color,movePiece):
        pos = str(pos).strip("(")
        pos = str(pos).strip(")")
        x,y = str(pos).split(",")
        x,y = int(x),int(y)
        pos = (x,y)
        self.pos = pos
        self.round = 0
        self.color = color
        self.movePiece = movePiece
        global invalidMove
        self.castlingLeft = False
        self.castlingRight = False
        self.castlingRect = pygame.Rect(0,0,0,0)
        self.castling1Rect = pygame.Rect(0,0,0,0)
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
        self.castledLeft = False
        self.castledRight = False
    
    def collision(self,mouseRect):
        global turn
        movableSpace = pygame.Rect(0,0,0,0)
        global mousePos
        mousePos = pygame.mouse.get_pos()
        pos = self.pos
        self.rect = pygame.Rect(pos[0],pos[1],150,150)
        if self.rect.colliderect(mouseRect) and pygame.mouse.get_pressed()[0] and self.color == turn:
            for x in pieces:
                if x.movePiece == True:
                    x.movePiece = False
            self.movePiece = True
        if self.movePiece:
            movableSpace = pygame.Rect(pos[0]-150,pos[1]-150,450,450)
            pygame.draw.rect(screen,BLACK,movableSpace)
        if self.castlingLeft == True and self.movePiece == True:
            pygame.draw.rect(screen,BLACK,self.castlingRect)
        if self.castlingRight == True and self.movePiece == True:
            pygame.draw.rect(screen,BLACK,self.castling1Rect)
        if self.movePiece == True and pygame.mouse.get_pressed()[0] and (mouseRect.colliderect(movableSpace) or mouseRect.colliderect(self.castlingRect) or mouseRect.colliderect(self.castling1Rect)) and mouseRect.colliderect(self.rect) == False and self.color == turn:
            self.pos = ((mousePos[0]//150)*150,(mousePos[1]//150)*150)
            if mouseRect.colliderect(self.castlingRect):
                self.castledRight = True
            if mouseRect.colliderect(self.castling1Rect):
                self.castledLeft = True
            # print(self.castledLeft,self.castledRight)
            self.movePiece = False
            self.round += 1
            if turn == "WHITE":
                turn = "BLACK"
            elif turn == "BLACK":
                turn = "WHITE"
    
    def drawSelf(self):
        if self.color == "WHITE":
            self.image = pygame.image.load("WhiteKing.png")
            self.image = pygame.transform.scale(self.image,(149,149))
        else:
            self.image = pygame.image.load("DarkKing.png")
            self.image = pygame.transform.scale(self.image,(149,149))
        screen.blit(self.image,self.pos)

whitePawnA = Pawn((0,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnB = Pawn((150,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnC = Pawn((300,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnD = Pawn((450,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnE = Pawn((600,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnF = Pawn((750,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnG = Pawn((900,WINDOW_SIZE[1]-300),"WHITE",False)
whitePawnH = Pawn((1050,WINDOW_SIZE[1]-300),"WHITE",False)

blackPawnA = Pawn((0,0+150),"BLACK",False)
blackPawnB = Pawn((150,0+150),"BLACK",False)
blackPawnC = Pawn((300,0+150),"BLACK",False)
blackPawnD = Pawn((450,0+150),"BLACK",False)
blackPawnE = Pawn((600,0+150),"BLACK",False)
blackPawnF = Pawn((750,0+150),"BLACK",False)
blackPawnG = Pawn((900,0+150),"BLACK",False)
blackPawnH = Pawn((1050,0+150),"BLACK",False)

whiteRookA = Rook((0,WINDOW_SIZE[1]-150),"WHITE",False)
whiteRookH = Rook((1050,WINDOW_SIZE[1]-150),"WHITE",False)

blackRookA = Rook((0,0),"BLACK",False)
blackRookH = Rook((1050,0),"BLACK",False)

whiteKnightA = Knight((150,WINDOW_SIZE[1]-150),"WHITE",False)
whiteKnightB = Knight((900,WINDOW_SIZE[1]-150),"WHITE",False)

blackKnightA = Knight((150,0),"BLACK",False)
blackKnightB = Knight((900,0),"BLACK",False)

whiteBishopA = Bishop((300,WINDOW_SIZE[1]-150),"WHITE",False)
whiteBishopB = Bishop((750,WINDOW_SIZE[1]-150),"WHITE",False)

blackBishopA = Bishop((300,0),"BLACK",False)
blackBishopB = Bishop((750,0),"BLACK",False)

whiteQueen = Queen((450,WINDOW_SIZE[1]-150),"WHITE",False)

blackQueen = Queen((450,0),"BLACK",False)

whiteKing = King((600,WINDOW_SIZE[1]-150),"WHITE",False)
blackKing = King((600,0),"BLACK",False)

whitePieces = [whitePawnA,whitePawnB,whitePawnC,whitePawnD,whitePawnE,whitePawnF,whitePawnG,whitePawnH,whiteRookA,whiteRookH,whiteKnightB,whiteKnightA,whiteBishopA,whiteBishopB,whiteQueen,whiteKing]

blackPieces = [blackPawnA,blackPawnB,blackPawnC,blackPawnD,blackPawnE,blackPawnF,blackPawnG,blackPawnH,blackRookA,blackRookH,blackKnightA,blackKnightB,blackBishopA,blackBishopB,blackQueen,blackKing]

pieces = whitePieces+blackPieces

turn = "WHITE"
deadpiece = 0

running = True

while running:
    # if turn == "WHITE":
    #     whiteTime = ((600-(pygame.time.get_ticks()/1000))/60)
    #     whiteTime = f"{whiteTime:.2f}"
    #     whiteTime = whiteTime[0]+":"+str(60*(int(whiteTime[-2:])/100))
    #     whiteTime = whiteTime[:4]
    #     pygame.display.set_caption(turn + ("  " * 80) + whiteTime)
    # else:
    #     blackTime = ((600-(pygame.time.get_ticks()/1000))/60)
    #     blackTime = f"{blackTime:.2f}"
    #     blackTime = blackTime[0]+":"+str(60*(int(blackTime[-2:])/100))
    #     blackTime = blackTime[:4]
    #     pygame.display.set_caption(turn + ("  " * 80) + blackTime)
    mousePos = pygame.mouse.get_pos()
    mouseRect = pygame.Rect(mousePos[0],mousePos[1],1,1)
    
    pygame.display.set_caption(turn)
    
    for y in range(0,WINDOW_SIZE[1],WINDOW_SIZE[1]//8):
        y += 150
        for x in range(0,WINDOW_SIZE[0],WINDOW_SIZE[0]//8):
            pygame.draw.rect(screen,color,(x,(WINDOW_SIZE[1]-y),(WINDOW_SIZE[0]//8),150))
            if color == TAN:
                color = BROWN
            elif color == BROWN:
                color = TAN
        if color == TAN:
            color = BROWN
        elif color == BROWN:
            color = TAN
            
    for y in pieces:
        y.drawSelf()
        # pygame.event.post(pygame.event.Event(TURN_CHANGE))
        if type(y) == Pawn:
            for x in pieces:
                if y.color == 'BLACK':
                    capturingRect = pygame.Rect(y.pos[0] + 150,y.pos[1] + 150,150,150)
                    capturing1Rect = pygame.Rect(y.pos[0] - 150,y.pos[1] + 150,150,150)
                    if x.rect.colliderect(capturingRect) and x.color != y.color:
                        y.capturingRect = capturingRect
                        y.capturing = True
                    elif x.rect.colliderect(capturing1Rect) and x.color != y.color:
                        y.capturing1Rect = capturing1Rect
                        y.capturing = True
                else:
                    capturingRect = pygame.Rect(y.pos[0] + 150,y.pos[1] - 150,150,150)
                    capturing1Rect = pygame.Rect(y.pos[0] - 150,y.pos[1] - 150,150,150)
                    if x.rect.colliderect(capturingRect) and x.color != y.color:
                        y.capturingRect = capturingRect
                        y.capturing = True
                    elif x.rect.colliderect(capturing1Rect) and x.color != y.color:
                        y.capturing1Rect = capturing1Rect
                        y.capturing = True
            #if y.movableSpot.collidelist([x.rect for x in pieces if x != y]):
            for x in [x.rect for x in pieces if x != y]:
                if y.movableSpot.colliderect(x) and y.blocked == False:
                # print("AMONG USSSS")
                    colliding = True
                    y.blocked = True
                    y.blockerPiece = x
                
            if y.movableSpot.colliderect(y.blockerPiece) == False and y.blocked == True:
                colliding = False
                y.blocked = False
        if type(y) == King:
            castlingLeft = pygame.Rect(y.pos[0] - 600,y.pos[1],150,150)
            castlingRight = pygame.Rect(y.pos[0] + 450,y.pos[1],150,150)
            emptyblackCheckLeft = pygame.Rect(0,0,0,0)
            emptyWhiteCheckLeft = emptyblackCheckLeft
            emptyblackCheckRight = pygame.Rect(0,0,0,0)
            emptyWhiteCheckRight = emptyblackCheckLeft
            if y == whiteKing:
                emptyWhiteCheckLeft = pygame.Rect(y.pos[0] - 450 ,y.pos[1],450,150)
            else:
                emptyblackCheckLeft = pygame.Rect(y.pos[0] - 450 ,y.pos[1],450,150)
            if y == blackKing:
                emptyblackCheckRight = pygame.Rect(y.pos[0] + 150 ,y.pos[1],300,150)
            else:
                emptyWhiteCheckRight = pygame.Rect(y.pos[0] + 150 ,y.pos[1],300,150)
            for x in [whiteRookA,whiteRookH,blackRookA,blackRookH]:
                for z in [whiteBishopA,whiteQueen,whiteKnightA,blackBishopA,blackQueen,blackKnightA]:
                    if emptyWhiteCheckLeft.colliderect(whiteBishopA.rect) or emptyWhiteCheckLeft.colliderect(whiteKnightA.rect) or emptyWhiteCheckLeft.colliderect(whiteQueen.rect):
                        canCastleRight = False
                    elif emptyblackCheckLeft.colliderect(blackBishopA.rect) or emptyblackCheckLeft.colliderect(blackKnightA.rect) or emptyblackCheckLeft.colliderect(blackQueen.rect):
                        canCastleRight = False
                    else:
                        canCastleRight = True
                        
                    if emptyWhiteCheckRight.colliderect(whiteBishopB.rect) or emptyWhiteCheckRight.colliderect(whiteKnightB.rect):
                        canCastleLeft = False
                    elif emptyblackCheckRight.colliderect(blackBishopB.rect) or emptyblackCheckRight.colliderect(blackKnightB.rect):
                        canCastleLeft = False
                    else:
                        canCastleLeft = True
                    if castlingLeft.colliderect(x.rect) and x.round == 0 and y.round == 0 and canCastleLeft == True:
                        y.castlingRect = pygame.Rect(y.pos[0] + 300,y.pos[1],150,150)
                        y.castlingLeft = True
                        # pygame.draw.rect(screen, BLACK, y.castlingRect)
                    if castlingRight.colliderect(x.rect) and x.round == 0 and y.round == 0 and canCastleRight == True:
                        y.castling1Rect = pygame.Rect(y.pos[0] - 300,y.pos[1],150,150)
                        y.castlingRight = True
                        # pygame.draw.rect(screen, BLACK, y.castlingRect)
    for y in pieces:
        for x in pieces:
            y.collision(mouseRect)
            if type(y) == Pawn and y.movePiece == True:
                pygame.time.set_timer(TURN_CHANGE,200,2)
            if whiteKing.castledLeft:
                whiteRookA.pos = [whiteRookA.pos[0] + 450, whiteRookA.pos[1]] 
                y.castledLeft = False    
            if whiteKing.castledRight:
                whiteRookH.pos = [whiteRookH.pos[0] - 300, whiteRookH.pos[1]]
                y.castledRight = False     
            if blackKing.castledLeft:
                blackRookA.pos = [blackRookA.pos[0] + 450, blackRookA.pos[1]]
                y.castledLeft = False    
            if blackKing.castledRight:
                blackRookH.pos = [blackRookH.pos[0] - 300, blackRookH.pos[1]]
                y.castledRight = False         
            if (x.pos == y.pos) and x.color != y.color:
                deadpiece = x
                x.pos = (-100,-100)
                pieces.remove(x)
    
    # if whiteKing not in pieces:
    #     pygame.display.set_caption("BLACK WINS!")
    #     pygame.event.post(pygame.event.Event(GAME_OVER))
    # if blackKing not in pieces:
    #     pygame.display.set_caption("WHITE WINS!")
    #     pygame.event.post(pygame.event.Event(GAME_OVER))

    
    for event in pygame.event.get():
        if event.type == QUIT:
            print('LEBRONNNNN')
            pygame.quit()
            sys.exit()
        if event.type == GAME_OVER:
            time.sleep(3)
            print("END")
            running = False
        if event.type == KEYDOWN:
            if event.key == K_RIGHT:
                print("OK!")
                if turn == "WHITE":
                    turn = "BLACK"
                else:
                    turn = "WHITE" 
            if event.key == K_LEFT:
                pygame.time.set_timer(TURN_CHANGE,50,2)
            if event.key == K_q:
                for y in pieces:
                    if type(y) == Pawn:
                        if y.promote == True:
                            print("WHAT")
                            a = Queen(y.pos,y.color,False)
                            del pieces[pieces.index(y)]
                            pieces.append(a)
            if event.key == K_k:
                for y in pieces:
                    if type(y) == Pawn:
                        if y.promote == True:
                            print("WHAT")
                            a = Knight(y.pos,y.color,False)
                            del pieces[pieces.index(y)]
                            pieces.append(a)
            if event.key == K_r:
                for y in pieces:
                    if type(y) == Pawn:
                        if y.promote == True:
                            print("WHAT")
                            a = Rook(y.pos,y.color,False)
                            del pieces[pieces.index(y)]
                            pieces.append(a)
            if event.key == K_b:
                for y in pieces:
                    if type(y) == Pawn:
                        if y.promote == True:
                            print("WHAT")
                            a = Bishop(y.pos,y.color,False)
                            del pieces[pieces.index(y)]
                            pieces.append(a)
        if event.type == TURN_CHANGE:
            # print("ughhhhhhhhhh")
            for x in pieces:
                x.movePiece = False
            if turn == "WHITE":
                turn = "BLACK"
            else:
                turn = "WHITE"     
     

    pygame.display.update()
    clock.tick(13)