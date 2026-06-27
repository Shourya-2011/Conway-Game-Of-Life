# =============================================================
# LIBRARY
# =============================================================

import pygame #The main visualization library

# =============================================================
# LIBRARY AND VARIABLE INITIALIZATION
# =============================================================

# Dimension of the game
Grid_size = 50 
cell_size = 20

# The main board
global Grid

Blank = False #If True starts the game with all cells dead , for the user to draw shapes else uses random states

# Generates the board
if Blank:
    Grid = [[0 for i in range(Grid_size)] for j in range(Grid_size)]
else:
    import random #To generate the initial cell conditions (if selected)
    from sys import maxsize #Used to get random entropy from system files

    random.seed(random.SystemRandom().randrange(maxsize))
    prob = [0,0,0,0,1] #To set the amount of alive and dead cells during initialization
    Grid = [[prob[random.randint(0,len(prob)-1)] for i in range(Grid_size)] for j in range(Grid_size)]


#Pygame initialization
pygame.init() 
screen = pygame.display.set_mode((Grid_size*cell_size,Grid_size*cell_size))

# Cell colors
Living_cell_color = (255,255,255)
Dead_cell_color = (0,0,0)

# =============================================================
# HELPER FUNCTIONS
# =============================================================

# Draw the board with cell states
def draw_board():
    for row in range(len(Grid)):
        for col in range(len(Grid[0])):

            color = Living_cell_color if Grid[row][col] else Dead_cell_color
            pygame.draw.rect(screen,color,(row*cell_size, col*cell_size, cell_size, cell_size))

# Gives the live neighbours count
def get_neighbours(cell):
    result = 0

    for row in range(cell[0]-1, cell[0]+2):
        for col in range(cell[1]-1, cell[1]+2):

            if row == cell[0] and col == cell[1]:
                continue
            if 0>row or Grid_size <= row or 0>col or Grid_size <= col:
                continue
            if Grid[row][col]:
                result += 1

    return result

# Moves the game one cycle forward
def cycle():
    global Grid

    temp_board = [[0 for i in range(Grid_size)] for j in range(Grid_size)]
    
    for row in range(len(Grid)):
        for col in range(len(Grid[0])):

            neighbours = get_neighbours((row,col))

            if Grid[row][col]:
                if neighbours < 2:
                    temp_board[row][col] = 0
                elif neighbours == 2 or neighbours == 3:
                    temp_board[row][col] = 1
                else:
                    temp_board[row][col] = 0
            else:
                if neighbours == 3:
                    temp_board[row][col] = 1
    
    Grid = temp_board

# Check for inputs 
def check_event(event):
    if event.type == pygame.QUIT:
        return False
    
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_c:
            cycle()
        if event.key == pygame.K_p:
            continuous = not(continuous)
    
    if event.type == pygame.MOUSEBUTTONDOWN:
        x,y = event.pos
        if x > Grid_size*cell_size or y >Grid_size*cell_size:
            pass
        else:
            x = int(x/cell_size)
            y = int(y/cell_size)
            Grid[x][y] = not(Grid[x][y])
    
    if event.type == pygame.MOUSEMOTION:
        if event.buttons[0]:
            x,y = event.pos
            if x > Grid_size*cell_size or y >Grid_size*cell_size:
                pass
            else:
                x = int(x/cell_size)
                y = int(y/cell_size)
                Grid[x][y] = not(Grid[x][y])

# =============================================================
# MAIN LOOP
# =============================================================

# loop conditions
running = True
continuous = False

while running:
    # Uses the helper function to check for inputs and exit the game
    for event in pygame.event.get():
        if check_event(event) == False:
            running = False
            break
    
    # Automatically cycles through the simulation if flagged
    if continuous:
        cycle()
        pygame.time.delay(int(1000/10))
    
    # Draws and shows the board
    draw_board()
    pygame.display.flip()