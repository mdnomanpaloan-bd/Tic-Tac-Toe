
import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen and game settings
SCREEN_SIZE = 300  # Size of the game board (square)
CELL_SIZE = SCREEN_SIZE // 3  # Size of each cell in the grid
WHITE = (255, 255, 222)  # Background color
WHITE2 = (255, 255, 255)  # Overlay color for game end
BLACK = (0, 0, 0)  # Color for grid lines
RED = (255, 0, 0)  # Color for victory message
BLUE = (0, 0, 255)  # Color for draw message
GREEN = (135, 222, 135)  # Color for the replay button

# Create the screen
screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE + 100))
pygame.display.set_caption("Tic-Tac-Toe")

# Game variables
board = [["" for _ in range(3)] for _ in range(3)]  # 3x3 board
current_player = "snow"
winner = None

# Fonts for text rendering
font = pygame.font.Font(None, 48)  # Regular font
small_font = pygame.font.Font(None, 24)
large_font = pygame.font.Font(None, 72)


def draw_board():
    """Draw the game grid, player marks, and UI elements."""
    screen.fill(WHITE)  # Fill the background

    # Draw the grid lines
    for i in range(1, 3):
        pygame.draw.line(screen, BLACK, (0, i * CELL_SIZE), (SCREEN_SIZE, i * CELL_SIZE), 2)  # Horizontal lines
        pygame.draw.line(screen, BLACK, (i * CELL_SIZE, 0), (i * CELL_SIZE, SCREEN_SIZE), 2)  # Vertical lines

    # Draw player marks on the board
    for row in range(3):
        for col in range(3):
            x_center = col * CELL_SIZE + CELL_SIZE // 2
            y_center = row * CELL_SIZE + CELL_SIZE // 2
            if board[row][col] == "snow":
                snow_image = pygame.image.load("snow.png")
                snow_image = pygame.transform.scale(snow_image, (CELL_SIZE - 25, CELL_SIZE - 25))
                screen.blit(snow_image, (x_center - 30, y_center - 30))
            elif board[row][col] == "sun":
                sun_image = pygame.image.load("sun.png")
                sun_image = pygame.transform.scale(sun_image, (CELL_SIZE - 25, CELL_SIZE - 25))
                screen.blit(sun_image, (x_center - 30, y_center - 30))

    # Draw the replay button
    pygame.draw.rect(screen, GREEN, (SCREEN_SIZE // 2 - 60, SCREEN_SIZE + 50, 120, 40))
    button_text = small_font.render("Replay", True, BLACK)
    screen.blit(button_text, (SCREEN_SIZE // 2 - button_text.get_width() // 2, SCREEN_SIZE + 60))

    # Display the result overlay if the game ends
    if winner:
        overlay = pygame.Surface((SCREEN_SIZE, SCREEN_SIZE))
        overlay.set_alpha(180)  # Semi-transparent overlay
        overlay.fill(WHITE2)
        screen.blit(overlay, (0, 0))

        # Display the result message
        result_text = f"{winner} Wins!" if winner != "Draw" else "It's a Draw!"
        text_color = RED if winner != "Draw" else BLUE
        text = large_font.render(result_text, True, text_color)
        text_rect = text.get_rect(center=(SCREEN_SIZE // 2, SCREEN_SIZE // 2 - 20))
        screen.blit(text, text_rect)


def check_winner():
    """Check the board for a winner or draw."""
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != "":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != "":
            return board[0][i]
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
        return board[0][2]
    # Check for a draw (all cells filled)
    if all(cell != "" for row in board for cell in row):
        return "Draw"
    return None  # No winner yet


def reset_game():
    """Reset the game."""
    global board, current_player, winner
    board = [["" for _ in range(3)] for _ in range(3)]  # Clear the board
    current_player = "snow"  # Reset to the starting player
    winner = None  # Clear the winner


def main():
    """Main game loop."""
    global current_player, winner
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # Quit the game
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:  # Handle mouse clicks
                x, y = event.pos

                # Check if the replay button is clicked
                if SCREEN_SIZE + 50 < y < SCREEN_SIZE + 90 and SCREEN_SIZE // 2 - 60 < x < SCREEN_SIZE // 2 + 60:
                    reset_game()

                # Handle clicks on the board
                if winner is None and y < SCREEN_SIZE:
                    col, row = x // CELL_SIZE, y // CELL_SIZE
                    if board[row][col] == "":  # Only update if the cell is empty
                        board[row][col] = current_player
                        winner = check_winner()
                        if not winner:
                            current_player = "sun" if current_player == "snow" else "snow"  # Toggle player

        draw_board()  # Update the display
        pygame.display.flip()  # Refresh the screen


if __name__ == "__main__":
    main()
