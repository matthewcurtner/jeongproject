import pygame
import random
import board_functions as bfun

random.seed()

### COLORS
BACKGROUND = (81,81,81)

REFRESH_RATE = 30
### screen is 480x320
HEIGHT = 320
WIDTH = 480

CELL = 15

#Tetraminos will live in a 150x300 grid WxH and will be 15x15 
# 10 cells wide by 20 cells high
###### The goal of the dboard is to allow creation of the rectangle coordinate grid from any boolean 10x20 grid 
### Possibly for multiplayer??? 
dboard = []

for A in range(20):
    for B in range(10):
        if(B == 0):
            dboard.append(0)
        else:
            dboard.append(0)
    


# EXAMPLE OF HOW TO INDEX THE BOARD
#for A in range(20):
#    for B in range(10):
#        print(dboard[10*A+B],end='')
#    print("")






pygame.init()
frameTotal = 0
frameCounter = 0
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0

## Game over state flag — when True all game logic is skipped and the
## Game Over screen is drawn instead. Any key press resets everything.
gameOver = False

## Font for the Game Over screen, rendered inside the w1 surface (150x300)
pygame.font.init()
fontBig   = pygame.font.SysFont("Arial", 22, bold=True)
fontSmall = pygame.font.SysFont("Arial", 12)

## Tracks whether UP was held last frame so rotation only fires once per press
prevUpKey = False

## Counts how many frames the active piece has been resting on the ground.
## Solidify only happens after SOLIDIFY_DELAY frames, giving the player time
## to slide a block into position before it locks in place.
solidifyTimer = 0
SOLIDIFY_DELAY = 20  ## 20 frames @ 30fps = ~0.67 seconds of wiggle room
w1 = pygame.Surface((150,300))
w2 = pygame.Surface((150,300))

w1.fill((128,128,128))
w2.fill((128,128,128))



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        ## Any key press while game over resets the game
        if event.type == pygame.KEYDOWN and gameOver:
            dboard      = [0] * 200
            frameTotal  = 0
            frameCounter = 0
            solidifyTimer = 0
            prevUpKey   = False
            gameOver    = False

    screen.fill(BACKGROUND)

    ## ------------------------------------------------------------------ ##
    ## GAME OVER SCREEN                                                     ##
    ## Drawn inside w1 to stay within the player 1 board area.             ##
    ## All game logic below is skipped until the player restarts.          ##
    ## ------------------------------------------------------------------ ##
    if gameOver:
        w1.fill((30, 30, 30))   ## dark background on the game board

        ## "GAME" on one line, "OVER" on the next — big and centred
        textGame = fontBig.render("GAME", True, (220, 50, 50))
        textOver = fontBig.render("OVER", True, (220, 50, 50))
        textPrompt = fontSmall.render("press any key to restart", True, (200, 200, 200))

        w1.blit(textGame,   (75 - textGame.get_width()  // 2, 110))
        w1.blit(textOver,   (75 - textOver.get_width()  // 2, 138))
        w1.blit(textPrompt, (75 - textPrompt.get_width() // 2, 175))

        screen.blit(w1, (50, 10))
        screen.blit(w2, (270, 10))
        pygame.display.flip()
        dt = clock.tick(REFRESH_RATE) / 1000
        continue   ## skip all game logic this frame

    ## ------------------------------------------------------------------ ##
    ## NORMAL GAME LOGIC                                                    ##
    ## ------------------------------------------------------------------ ##

    frameCounter += 1
    frameTotal   += 1

    #Player 1 rectangles
    for A in range(20):
        for B in range(10):
            i = 10*A + B
            if ( dboard[i] == 0):
                rcolor = "White"
            elif dboard[i] == 1 or dboard[i] == 11:
                rcolor = "Blue"
            elif dboard[i] == 2 or dboard[i] == 12:
                rcolor = "Red"
            elif dboard[i] == 3 or dboard[i] == 13:
                rcolor = "Purple"
            r = pygame.Rect(B*15, A*15, 15, 15)
            pygame.draw.rect(w1, rcolor , r)


    ## Controls ##
    H = 0 # - for left + for right
    V = 0 # - for up + for down
    keys = pygame.key.get_pressed()
        
    if keys[pygame.K_DOWN]:
        V = V+1
    if keys[pygame.K_LEFT]:
        H = -1
    if keys[pygame.K_RIGHT]:
        H = 1

    ## Only rotate on the frame the key transitions from unpressed -> pressed.
    ## prevUpKey being False means the key was UP last frame, so this is a
    ## fresh press rather than a hold.
    if keys[pygame.K_UP] and not prevUpKey:
        dboard = bfun.rotate(dboard)
    prevUpKey = keys[pygame.K_UP]


    #Game Logic with dboard array




    spawn = [] ## Array holds the spawning tetramino.
    randy = random.randint(0,6)
    
    
    col = random.randint(1,3)
    
    for A in range(200):
        spawn.append(0)


    pos = []
    pos = bfun.findMoving(dboard)
    if len(pos) != 0:
        randy = 99

    ######### This entire section was replaced by 4 lines^^^
    #for A in range(20):
    #    escape = 0
    #    for B in range(10):
    #        if dboard[A*10+B] != 0 and dboard[A*10+B] < 10:
    #            randy = 99
    #            escape = 1
    #            break
    #    if escape != 0:
    #        break
    ### #### #### SHAPES Definitions ### #### ###

    if(randy == 0): ## I
        spawn[1:5] = [col,col,col,col]
    elif(randy == 1): ## O
        spawn[2:4] = [col,col]
        spawn[12:14] = [col,col]
    elif(randy == 2): ## T
        spawn[2:5] = [col,col,col]
        spawn[13] = col
    elif(randy == 3): ## S
        spawn[3:5] = [col,col]
        spawn[12:14] = [col,col]
    elif(randy == 4): ## Z
        spawn[2:4] = [col,col]
        spawn[13:15] = [col,col]
    elif(randy == 5): ## J
        spawn[2:5] = [col,col,col]
        spawn[14] = col
    elif(randy == 6): ## L
        spawn[4] = col
        spawn[12:15] = [col,col,col]

    #### SHAPES DEFINITIONS END ###

    ### Add Spawning Shape
    
    #for A in range(20):
    #    for B in range(10):
    #        i = A*10+B ## more convenient index
    #        dboard[i] = dboard[i] + spawn[i]
    
    if(randy != 99):
        for i in range(200):
            dboard[i] = dboard[i] + spawn[i]
        dt = clock.tick(REFRESH_RATE) / 1000

        ## Check for game over immediately after spawning a new piece.
        ## If any solidified block now exists in the spawn zone (rows 0-1)
        ## the stack has reached the top and the player has lost.
        if bfun.isGameOver(dboard):
            gameOver = True

    ### End Spawning Shape

 


    ### Apply Movement to Shape
    

    ### END Apply Movemen to Shape
    
    ## MAKE SHAPE FALL


    
    #if frameCounter >= 5:
    #    frameCounter = 0
    #    flag = 0
    #    if frameTotal % 2 == 0:
    #        tboard = bfun.solidify(dboard)
    #    else:
    #        tboard = bfun.drop(dboard)
    #    for A in range(200):
    #        dboard[A] = tboard[A]

    if frameCounter >= 10:
        drop = 0
        tboard = []
        frameCounter = 0
        tboard = bfun.drop(dboard)
        for i in range(200):
            dboard[i] = tboard[i]


    ## Check if the active piece is resting on something (can't drop further).
    ## We do this by seeing if drop() would actually move anything.
    ## If the piece is grounded, count up. Once the timer hits SOLIDIFY_DELAY,
    ## lock it in place. Moving horizontally resets the timer so the player
    ## has a chance to slide the piece into a gap.
    pos = bfun.findMoving(dboard)
    pieceIsGrounded = False
    for i in pos:
        if i + 10 >= 200 or dboard[i + 10] > 10:
            pieceIsGrounded = True
            break

    if pieceIsGrounded and len(pos) > 0:
        if H != 0:
            solidifyTimer = 0   ## reset timer when player moves horizontally
        else:
            solidifyTimer += 1
    else:
        solidifyTimer = 0       ## piece is still falling, keep timer at zero

    if solidifyTimer >= SOLIDIFY_DELAY:
        solidifyTimer = 0
        tboard = bfun.solidify(dboard)
        for i in range(200):
            dboard[i] = tboard[i]
        tboard = bfun.tetra(dboard)
        for i in range(200):
            dboard[i] = tboard[i]


#
#    tboard = []
#    for A in range(200):
#        tboard.append(0)
#
#    for A in range(20):
#        for B in range(10):
#            i = A*10+B
#            tboard[i] = dboard[i]
#
#    
#
#    if frameCounter >= 10:
#        frameCounter = 0
#        flag = 0
#        for A in range(19,-1,-1):
#            for B in range(9,-1,-1):
#                index = A*10 + B
#                if( dboard[index] > 10 or dboard[index] == 0):
#                    continue
#                if dboard[index] < 4:
#                    if index+10 >= 200 or dboard[index+10] > 10 or flag == 1:
#                        tboard[index] = dboard[index]+10
#                        flag = 1
#                        continue
#                    tboard[index+10] = dboard[index]
#                    tboard[index] = 0
#    
#
#    for A in range(200):
#        dboard[A] = tboard[A]
#

    tboard = []
    tboard = bfun.applyMovement(dboard, H)
    for A in range(200):
        dboard[A] = tboard[A]


    ### Shape Falling END

    ### END Apply Movemen to Shape
    
    for A in range(20):
        for B in range(10):
            print(dboard[10*A+B],end='')
        print("")
    print("")
    screen.blit(w1, (50,10) )
    screen.blit(w2, (270,10) )
    pygame.display.flip()

    
    dt = clock.tick(REFRESH_RATE) / 1000
    
            

pygame.quit()