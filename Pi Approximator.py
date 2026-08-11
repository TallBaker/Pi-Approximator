# Pi Approximator

# Importing necessary libraries
import pygame
pygame.init()

import sys

import random

# Settting up display window
Screen_Width = 1024
Screen_Height = 576

screen = pygame.display.set_mode((Screen_Width, Screen_Height))
pygame.display.set_caption("Pi Approximator")

# Defining colours
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

# Button constants
Button_Width = 100
Button_Height = 40
Rounded = 20
Gap = 10

# Position calculations
pause_x = Screen_Width - Rounded - Button_Width
play_x = pause_x - Gap - Button_Width

# Defining the button rectangles
play_rect = pygame.Rect(play_x, Rounded, Button_Width, Button_Height)
pause_rect = pygame.Rect(pause_x, Rounded, Button_Width, Button_Height)

# Play and pause button variables
play = False
pause = False

# Font used
font = pygame.font.Font(None, 28)
pi_font = pygame.font.Font(None, 36)
dot_font = pygame.font.Font(None, 36)

# Working out each of the corners of the 4 squares and the center of the circle
top_left = [20, 20]
bottom_left = [20, Screen_Height - 20]
square_side_length = int((bottom_left[1] - top_left[1])/2)

top_mid = [top_left[0] + square_side_length, top_left[1]]

mid_left = [top_left[0], top_left[1] + square_side_length]
mid_mid = [top_mid[0], top_mid[1] + square_side_length]

circle_center = [top_left[0] + (square_side_length/2), top_left[1] + (square_side_length/2)]

# Main game loop
run = True
num_circle = 0
num_rect = 0
current_pi = 0.0
pixels_per_frame = 1

# Drawing the 4 squares
pygame.draw.rect(screen, RED, (top_left[0], top_left[1], square_side_length, square_side_length), 1)
pygame.draw.rect(screen, RED, (mid_left[0], mid_left[1], square_side_length, square_side_length), 1)
pygame.draw.rect(screen, RED, (top_mid[0], top_mid[1], square_side_length, square_side_length), 1)
pygame.draw.rect(screen, RED, (mid_mid[0], mid_mid[1], square_side_length, square_side_length), 1)
    
# Drawing the circle in the top left
pygame.draw.circle(screen, BLUE, (circle_center[0], circle_center[1]), (square_side_length / 2), 2)

# Drawing the button rectangles
pygame.draw.rect(screen, GREEN, play_rect, border_radius=8)
pygame.draw.rect(screen, RED, pause_rect, border_radius=8)

while run:
    for event in pygame.event.get():
        # If the window is closed
        if event.type == pygame.QUIT:
            run = False
        # If the mouse is clicked
        if event.type == pygame.MOUSEBUTTONDOWN:
            # If the LMB is pressed
            if event.button == 1:
                # If the play button is pressed
                if play_rect.collidepoint(event.pos):
                    play = True
                    pause = False
                    print(f"Playing simulation")
                # If the pause button is pressed    
                elif pause_rect.collidepoint(event.pos):
                    pause = True
                    play = False
                    print(f"Pausing Simulation")

    # Pi visualiser
    pi_string = f"Pi: {current_pi: .20f}"
    pi_surface = pi_font.render(pi_string, True, WHITE)

    pi_text_x = play_rect.x - 200
    pi_text_y = play_rect.bottom + 210

    pi_text_rect = pi_surface.get_rect(topleft=(pi_text_x, pi_text_y))
    pygame.draw.rect(screen, BLACK, (pi_text_rect.x, pi_text_rect.y, pi_text_rect.width + 50, pi_text_rect.height))

    screen.blit(pi_surface, (pi_text_x, pi_text_y))
    
    # Num of pixels visualiser
    pixel_string = f"Pixels: {num_rect}"
    pixel_surface = dot_font.render(pixel_string, True, WHITE)

    pixel_text_x = play_rect.x - 200
    pixel_text_y = play_rect.y + 100

    pixel_text_rect = pixel_surface.get_rect(topleft=(pixel_text_x, pixel_text_y))
    pygame.draw.rect(screen, BLACK, (pixel_text_rect.x, pixel_text_rect.y, pixel_text_rect.width + 50, pixel_text_rect.height))

    screen.blit(pixel_surface, (pixel_text_x, pixel_text_y))

    # Making the text for the buttons
    play_text = font.render("Play", True, BLACK)
    green_rect = play_text.get_rect(center=play_rect.center)
    screen.blit(play_text, green_rect)

    pause_text = font.render("Pause", True, BLACK)
    red_rect = pause_text.get_rect(center=pause_rect.center)
    screen.blit(pause_text, red_rect)

    # If the play button is pressed
    if play and not pause:
        # Create a random coordinate
        for count in range(0,pixels_per_frame):
            random_x = random.randint(20, mid_mid[0] + square_side_length)
            random_y = random.randint(20, mid_mid[0] + square_side_length)
            random_coordinate = (random_x, random_y)
            num_rect += 1

            # If the random coordinate is within the circle
            if ((random_x - circle_center[0]) ** 2 + (random_y - circle_center[1]) ** 2) <= (square_side_length / 2) ** 2:
                num_circle += 1
            # Colour the pixels
                screen.set_at((random_x, random_y), BLUE)
            else:
                screen.set_at((random_x, random_y), RED)

    # Pi calculation
    if num_rect > 0:
        current_pi = float((num_circle / num_rect) * 16)
    


    # Put the drawings on the screen
    pygame.display.flip()

pygame.quit()

print(f"Quitting Simulation")