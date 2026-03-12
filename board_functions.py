## FUNCTIONS IN THIS FILE SHOULD NOT BE DEPENDANT ON PYGAME

## Finds all moving blocks (All nonzero values under 10)
## and returns an array that includes the index
def findMoving(board):
    pos = []
    for A in range(200):
        if(board[A] != 0 and board[A] < 10):
            pos.append(A)
    return pos

## Checks if the game is over.
## Called right after a new piece is spawned onto the board.
## The spawn zone is rows 0-1 (indices 0-19). If any solidified block
## (value > 10) exists there it means the stack has filled up to the top
## and the game is lost.
def isGameOver(board):
    for i in range(20):        ## rows 0 and 1, all 10 columns
        if board[i] > 10:
            return True
    return False

## Takes board as input outputs boards with movements applied
def applyMovement(board, H):
    tboard = []

    for A in range(200):
        tboard.append(board[A])
    

    pos = findMoving(board)
    rightFlag = 0
    leftFlag = 0 ## If leftFlag = 1 movement is no
    
    for i in pos:
        noIndex = 0
        if(i == 0 or (i-10) % 10 == 0):
            leftFlag = 1
            noIndex = 1
        if( (i - 9) % 10 == 0):
            rightFlag = 1
            noIndex = 1
        if(noIndex == 1):
            continue

        if(board[i + 1] > 10):
            rightFlag = 1
        if(board[i - 1] > 10):
            leftFlag = 1

    MOVE = 0
    ## H is positive, rightward movement
    if H > 0 and rightFlag == 0:
        MOVE = 1
    ## H is negative, Leftward Movement
    if H < 0 and leftFlag == 0:
        MOVE = -1
    
    
        
    if( MOVE != 0):
        for i in pos:
            #if i - MOVE < 0 or i - MOVE >= 200:
            #    continue
            #if i + MOVE >= 200 or i + MOVE < 0:
            #    continue

      
            if( i - MOVE > 0 and i - MOVE < 200 and board[i-MOVE] < 10):
                tboard[i] = board[i-MOVE]
            else:
                tboard[i] = 0
            if(i + MOVE < 200 and i + MOVE >= 0):
                tboard[i+MOVE] = board[i]
            #else:
            #   tboard[i+MOVE] = 0
    


    return tboard
   

#### FIX THE PROBLEM THAT YOU FIXED THAT WAS IN THE MOVEMENT FUNCTION
def drop(board):
    tboard = []
    for A in range(200):
        tboard.append(board[A])
    
    pos = findMoving(board)
    flag = 0 ## If flag = 1 movement is no
    ## and if flag 1 then solid block is yes
    
    for i in pos:
        if i + 10 >= 200:
            flag = 1
            break
        if board[i + 10] > 10:
            flag = 1
            break 
    
    MOVE = 0


    if flag == 0:
        MOVE = 10
        issue = 0
        for i in pos:
            if(i + MOVE < 200):
                tboard[i+MOVE] = board[i]
            else:
                tboard[i+MOVE] = 0
            if(i - MOVE >= 0) and board[i-MOVE] < 10:
                tboard[i] = board[i-MOVE]
            else:
                tboard[i] = 0
    

    return tboard
    

def solidify(ddboard):
    board = []
    pos = []
    pos = findMoving(ddboard)


    for i in range(200):
        board.append(ddboard[i])

    solidify = 0

    for i in pos:
        if i+10 >= 200:
            solidify = 1
            break
        if board[i+10] > 10:
            solidify = 1
            break
    if solidify == 1:
        for i in pos:
            board[i] = ddboard[i] + 10

    return board

    ### Yay 4 in a row yuippee
    ### Function should be ran directly after solidify
def tetra(board):
    ## Only clears rows where every cell is solidified (value > 10).
    ## Cleared rows are removed and new empty rows are added at the top,
    ## so everything above shifts down naturally.

    ## Collect the rows that are NOT full (they survive)
    surviving_rows = []
    cleared_count = 0

    for A in range(20):
        full = True
        for B in range(10):
            if board[A*10 + B] <= 10:   ## not solidified -> row is not full
                full = False
                break
        if full:
            cleared_count += 1          ## this row gets wiped
        else:
            surviving_rows.append(A)    ## keep track of row index

    ## If nothing was cleared, return a plain copy and we're done
    if cleared_count == 0:
        return list(board)

    ## Build the new board: empty rows on top, then surviving rows in order
    tboard = [0] * 200

    ## surviving rows are written starting at the row AFTER the empty padding
    dest_row = cleared_count
    for src_row in surviving_rows:
        for B in range(10):
            tboard[dest_row*10 + B] = board[src_row*10 + B]
        dest_row += 1

    return tboard

### Structure of Rotate function:
### find moving pieces of board
### Find position pieces will be rotated too
### Systematic rotation so it works for all shape
### See if those positions are filled
### Reject Movement and return original board (board) 
### or Accept movement and return tboard

### Rotation process
### Take moving pieces make separate 3x3 grid with shape of moving piece


def rotate(board):
    ## Strategy:
    ##   1. Find all moving cells and their bounding box on the real board.
    ##   2. Copy just those cells into a small local 2-D grid.
    ##   3. Rotate the local grid 90 degrees clockwise.
    ##   4. Map the rotated cells back onto the board, anchored at the same
    ##      top-left corner as the original bounding box.
    ##   5. Validate every new position – reject (return original) if anything
    ##      lands out-of-bounds or on top of a solidified block (value > 10).
    ##   6. If valid, clear the old cells and stamp the rotated cells in.

    pos = findMoving(board)
    if not pos:
        return board

    ## --- Step 1: bounding box ---
    cell_rows = [i // 10 for i in pos]
    cell_cols = [i %  10 for i in pos]
    minRow, maxRow = min(cell_rows), max(cell_rows)
    minCol, maxCol = min(cell_cols), max(cell_cols)
    height = maxRow - minRow + 1   ## rows in bounding box
    width  = maxCol - minCol + 1   ## cols in bounding box

    ## --- Step 2: fill local grid (height rows x width cols) ---
    ## local[r][c] holds the piece value, 0 if empty
    local = []
    for r in range(height):
        local.append([0] * width)
    for i in pos:
        r = i // 10 - minRow
        c = i %  10 - minCol
        local[r][c] = board[i]

    ## --- Step 3: 90-degree clockwise rotation ---
    ## Rule: rotated[c][height-1-r] = local[r][c]
    ## The new grid has dimensions: width rows x height cols
    rotated = []
    for r in range(width):
        rotated.append([0] * height)
    for r in range(height):
        for c in range(width):
            rotated[c][height - 1 - r] = local[r][c]

    ## --- Step 4: map rotated cells back to board coordinates ---
    ## Anchor: keep the same top-left corner (minRow, minCol)
    new_cells = []   ## list of (board_index, value)
    for r in range(width):
        for c in range(height):
            if rotated[r][c] != 0:
                new_r = minRow + r
                new_c = minCol + c
                new_cells.append((new_r, new_c, rotated[r][c]))

    ## --- Step 5: validate ---
    ## IMPORTANT: check new_r and new_c directly here, NOT idx % 10.
    ## If we computed idx = new_r*10 + new_c first and then derived the column
    ## back with idx % 10, an out-of-bounds new_c (e.g. 10) would silently wrap
    ## to column 0 and pass the check — causing the piece to clip to the left wall.
    for (new_r, new_c, val) in new_cells:
        if new_r < 0 or new_r >= 20 or new_c < 0 or new_c >= 10:
            return board   ## would land outside the board
        if board[new_r * 10 + new_c] > 10:
            return board   ## would overlap a solidified block

    ## --- Step 6: apply ---
    tboard = list(board)
    for i in pos:              ## clear old positions first
        tboard[i] = 0
    for (new_r, new_c, val) in new_cells:
        tboard[new_r * 10 + new_c] = val

    return tboard
    
def isolate(board):
    pos = []
    tboard = []
    ##Horizontal Exclusion
    for i in range(200):
        tboard.append(board[i])

    for A in range(20):
        mflag = 0
        for B in range(10):
            i = A*10+B
            if board[i] > 0 and board[i] < 10:
                mflag = 1
        if mflag == 0:
            for B in range(10):
                i = A*10+B
                tboard[i] = -1

     ## Vertical Exclusion
    for B in range(10):
        mflag = 0
        for A in range(20):
            i = A*10+B
            if board[i] > 0 and board[i] < 10:
                mflag = 1
        if mflag == 0:
            for A in range(20):
                i = A*10+B
                tboard[i] = -1

    ## The result after this point can either be a 2x3 or a 3x2
    ## We want to turn either option into 3x3 sample
    g = []
    for A in range(20):
        for B in range(10):
            i = A*10+B
            




