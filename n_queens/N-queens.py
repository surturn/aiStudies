import pygame
import random
WIDTH = 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

def draw_board(screen,state):
    n = len(state)
    cell_sz = WIDTH // n
    for row in range(n):
        for col in range(n):
            color = WHITE if (row + col) % 2 == 0 else BLACK
            pygame.draw.rect(screen, color, (col * cell_sz, row * cell_sz, cell_sz, cell_sz))

    for col,row in enumerate(state):
        pygame.draw.circle(
            screen,
            (255, 0, 0),
            (col * cell_sz + cell_sz // 2, row * cell_sz + cell_sz // 2),
            cell_sz // 4
        )

state = [1,3,0,2] #Index = column while value = row of queen

#Heuristic function
def conflicts(state):
    n = len(state)
    count = 0
    for i in range(n):
        for j in range(i+1,n):
            if (state[i] == state[j]): #Same row
                count += 1
            elif abs(state[i] - state[j]) == abs(i - j): #Diagonal
                count += 1
    return count

#Generate Neighbours
def get_neighbours(state):
    neighbours = []
    n = len(state)
    for col in range(n):
        for row in range(n):
            if row != state[col]:
                new_state = state.copy()
                new_state[col] = row
                neighbours.append(new_state)

    return neighbours

#Hill climbing
def hill_climbing(n):
    state = [random.randint(0,n-1) for _ in range(n)]
    while True:
        current_conflicts = conflicts(state)
        if current_conflicts == 0:
            return state
        neighbours = get_neighbours(state)
        next_state = min(neighbours, key=conflicts)
        if conflicts(next_state) >= current_conflicts:
            return None #Thus it's stuck
        state = next_state

#Random Restart
def solve_n_queens(n):
    while True:
        result = hill_climbing(n)
        if result:
            return result

#Main loop function
def __main__():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, WIDTH))
    pygame.display.set_caption("N-Queens Hill Climbing")
    n=4
    solution = solve_n_queens(n)
    running = True

    while running:
        screen.fill(BLACK)
        draw_board(screen, solution)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit()

if __name__ == "__main__":
        __main__()