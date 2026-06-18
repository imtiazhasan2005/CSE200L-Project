import pygame
import time
import math
import random
import sys

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 700
GRID_SIZE = 500
GRID_TOP_LEFT = (SCREEN_WIDTH // 2 - GRID_SIZE // 2, 180)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
NAVY = (0, 0, 128)
LIGHT_BLUE = (173, 216, 230)
DEEP_NAVY = (10, 20, 50)
ORANGE = (255, 165, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
YELLOW = (255, 255, 0)

# Game variables
player = 1
volume = 70
spx_enabled = True
music_enabled = True
game_mode = None
player_one_choice = None
player_two_choice = None
current_round = 1

# Fonts
title_font = pygame.font.Font("freesansbold.ttf", 48)
large_font = pygame.font.Font("freesansbold.ttf", 36)
medium_font = pygame.font.Font("freesansbold.ttf", 28)
small_font = pygame.font.Font("freesansbold.ttf", 20)

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("TIC TAC TOE")

# Sound effects
try:
    click_sound = pygame.mixer.Sound("mixkit-modern-technology-select-3124.wav")
    victory_sound = pygame.mixer.Sound("brass-fanfare-with-timpani-and-winchimes-reverberated-146260.mp3")
except:
    print("Sound files not found. Game will run without sound.")
    spx_enabled = False

# Game positions
first_position_x = [
    GRID_TOP_LEFT[0] + (GRID_SIZE // 6),
    GRID_TOP_LEFT[0] + (GRID_SIZE // 2),
    GRID_TOP_LEFT[0] + (5 * GRID_SIZE // 6)
]

first_position_y = [
    GRID_TOP_LEFT[1] + (GRID_SIZE // 6),
    GRID_TOP_LEFT[1] + (GRID_SIZE // 2),
    GRID_TOP_LEFT[1] + (5 * GRID_SIZE // 6)
]

first_position_check_cross = []
first_position_check_circle = []

# Stars for background
stars = [{'x': random.randint(0, SCREEN_WIDTH),
          'y': random.randint(0, SCREEN_HEIGHT),
          'size': random.randint(1, 3),
          'speed': random.uniform(0.5, 2)} for _ in range(100)]

def play_click_sound():
    if spx_enabled:
        click_sound.play()

def draw_starfield(surface):
    for star in stars:
        star['y'] += star['speed']
        if star['y'] > SCREEN_HEIGHT:
            star['y'] = 0
            star['x'] = random.randint(0, SCREEN_WIDTH)
            star['speed'] = random.uniform(0.5, 2)
            star['size'] = random.randint(1, 3)
        pygame.draw.circle(surface, WHITE, (int(star['x']), int(star['y'])), star['size'])

def draw_gradient_background(surface, color1=DEEP_NAVY, color2=NAVY):
    for y in range(SCREEN_HEIGHT):
        ratio = y / SCREEN_HEIGHT
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
        pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))

def draw_button(text, rect, color, hover_color, text_color=WHITE, font=medium_font, radius=10):
    mouse_pos = pygame.mouse.get_pos()
    is_hovered = rect.collidepoint(mouse_pos)
    
    # Draw button background
    button_color = hover_color if is_hovered else color
    pygame.draw.rect(screen, button_color, rect, border_radius=radius)
    
    # Draw button text
    text_surf = font.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)
    
    return is_hovered

def show_opening_screen():
    draw_gradient_background(screen)
    draw_starfield(screen)
    
    # Title
    title = title_font.render("TIC TAC TOE", True, WHITE)
    title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
    screen.blit(title, title_rect)
    
    # Instructions
    instruction = medium_font.render("Press any key or click to start", True, LIGHT_BLUE)
    instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT*2//3))
    screen.blit(instruction, instruction_rect)
    
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                waiting = False

def mode_selection_screen():
    global game_mode
    
    while True:
        draw_gradient_background(screen)
        draw_starfield(screen)
        
        # Title
        title = title_font.render("SELECT GAME MODE", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 100))
        screen.blit(title, title_rect)
        
        # Button dimensions
        button_width = 400
        button_height = 80
        button_x = SCREEN_WIDTH // 2 - button_width // 2
        button_spacing = 30
        
        # Single Player button
        single_rect = pygame.Rect(button_x, 200, button_width, button_height)
        single_hover = draw_button("SINGLE PLAYER", single_rect, 
                                 (50, 150, 50), (70, 200, 70), font=large_font)
        
        # Multiplayer button
        multi_rect = pygame.Rect(button_x, 200 + button_height + button_spacing, 
                                button_width, button_height)
        multi_hover = draw_button("MULTIPLAYER", multi_rect, 
                                 (50, 50, 150), (70, 70, 200), font=large_font)
        
        # Settings button
        settings_rect = pygame.Rect(button_x, 200 + 2*(button_height + button_spacing), 
                                   button_width, button_height)
        settings_hover = draw_button("SETTINGS", settings_rect, 
                                    (150, 50, 50), (200, 70, 70), font=large_font)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if single_rect.collidepoint(event.pos):
                    play_click_sound()
                    game_mode = 'single'
                    choose_character_screen()
                    return
                elif multi_rect.collidepoint(event.pos):
                    play_click_sound()
                    game_mode = 'multi'
                    choose_character_screen()
                    return
                elif settings_rect.collidepoint(event.pos):
                    play_click_sound()
                    settings_screen()

def choose_character_screen():
    global player_one_choice, player_two_choice
    
    while True:
        draw_gradient_background(screen)
        draw_starfield(screen)
        
        # Title
        title = title_font.render("CHOOSE YOUR CHARACTER", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 100))
        screen.blit(title, title_rect)
        
        # Button dimensions
        button_width = 300
        button_height = 100
        button_x = SCREEN_WIDTH // 2 - button_width // 2
        button_spacing = 30
        
        # Circle button
        circle_rect = pygame.Rect(button_x, 200, button_width, button_height)
        circle_hover = draw_button("CIRCLE", circle_rect, 
                                 (50, 150, 50), (70, 200, 70), font=large_font)
        
        # Cross button
        cross_rect = pygame.Rect(button_x, 200 + button_height + button_spacing, 
                                button_width, button_height)
        cross_hover = draw_button("CROSS", cross_rect, 
                                 (150, 50, 50), (200, 70, 70), font=large_font)
        
        # Back button
        back_rect = pygame.Rect(30, 30, 120, 50)
        back_hover = draw_button("BACK", back_rect, 
                                (100, 100, 100), (150, 150, 150), font=small_font)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if circle_rect.collidepoint(event.pos):
                    play_click_sound()
                    player_one_choice = "Circle"
                    player_two_choice = "Cross"
                    round_selection_screen()
                    return
                elif cross_rect.collidepoint(event.pos):
                    play_click_sound()
                    player_one_choice = "Cross"
                    player_two_choice = "Circle"
                    round_selection_screen()
                    return
                elif back_rect.collidepoint(event.pos):
                    play_click_sound()
                    mode_selection_screen()
                    return

def round_selection_screen():
    input_text = ""
    input_active = True
    
    while True:
        draw_gradient_background(screen)
        draw_starfield(screen)
        
        # Title
        title = title_font.render("SELECT NUMBER OF ROUNDS", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 100))
        screen.blit(title, title_rect)
        
        # Input box
        input_box = pygame.Rect(SCREEN_WIDTH//2 - 100, 200, 200, 60)
        pygame.draw.rect(screen, WHITE, input_box, border_radius=10)
        
        # Input text
        input_surface = large_font.render(input_text, True, BLACK)
        screen.blit(input_surface, (input_box.x + 20, input_box.y + 15))
        
        # Prompt
        prompt = medium_font.render("Enter number of rounds (1-9):", True, WHITE)
        screen.blit(prompt, (SCREEN_WIDTH//2 - prompt.get_width()//2, 160))
        
        # Start button
        start_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, 300, 200, 60)
        start_hover = draw_button("START GAME", start_rect, 
                                 (50, 150, 50), (70, 200, 70), font=medium_font)
        
        # Back button
        back_rect = pygame.Rect(30, 30, 120, 50)
        back_hover = draw_button("BACK", back_rect, 
                                (100, 100, 100), (150, 150, 150), font=small_font)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_box.collidepoint(event.pos):
                    input_active = True
                else:
                    input_active = False
                    
                if start_rect.collidepoint(event.pos) and input_text.isdigit():
                    play_click_sound()
                    rounds = int(input_text)
                    if 1 <= rounds <= 9:
                        show_round_start_screen(rounds)
                        start_game(rounds)
                        return
                    
                if back_rect.collidepoint(event.pos):
                    play_click_sound()
                    choose_character_screen()
                    return
                    
            if event.type == pygame.KEYDOWN and input_active:
                if event.key == pygame.K_RETURN and input_text.isdigit():
                    rounds = int(input_text)
                    if 1 <= rounds <= 9:
                        show_round_start_screen(rounds)
                        start_game(rounds)
                        return
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                elif event.unicode.isdigit() and len(input_text) < 1:
                    input_text += event.unicode

def show_round_start_screen(rounds):
    draw_gradient_background(screen)
    draw_starfield(screen)
    
    # Title
    title = title_font.render(f"ROUND {rounds}", True, WHITE)
    title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
    screen.blit(title, title_rect)
    
    # Instructions
    instruction = medium_font.render("Get ready! The game is about to start...", True, LIGHT_BLUE)
    instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT*2//3))
    screen.blit(instruction, instruction_rect)
    
    pygame.display.flip()
    pygame.time.delay(2000)  # Show for 2 seconds

def draw_grid():
    # Draw background
    draw_gradient_background(screen)
    draw_starfield(screen)
    
    # Draw grid background
    grid_rect = pygame.Rect(GRID_TOP_LEFT[0], GRID_TOP_LEFT[1], GRID_SIZE, GRID_SIZE)
    pygame.draw.rect(screen, LIGHT_BLUE, grid_rect, border_radius=20)
    
    # Draw grid lines
    cell_size = GRID_SIZE // 3
    for i in range(1, 3):
        # Vertical lines
        pygame.draw.line(screen, DEEP_NAVY, 
                         (GRID_TOP_LEFT[0] + i * cell_size, GRID_TOP_LEFT[1]), 
                         (GRID_TOP_LEFT[0] + i * cell_size, GRID_TOP_LEFT[1] + GRID_SIZE), 5)
        # Horizontal lines
        pygame.draw.line(screen, DEEP_NAVY, 
                         (GRID_TOP_LEFT[0], GRID_TOP_LEFT[1] + i * cell_size), 
                         (GRID_TOP_LEFT[0] + GRID_SIZE, GRID_TOP_LEFT[1] + i * cell_size), 5)
    
    # Draw player info
    draw_player_info()

def draw_player_info():
    # Player 1 info
    p1_rect = pygame.Rect(50, 50, 200, 80)
    p1_color = GREEN if player == 1 else DARK_GRAY
    pygame.draw.rect(screen, p1_color, p1_rect, border_radius=10)
    
    p1_text = medium_font.render("Player 1", True, WHITE)
    screen.blit(p1_text, (p1_rect.x + 20, p1_rect.y + 10))
    
    # Player 2 info
    p2_rect = pygame.Rect(SCREEN_WIDTH - 250, 50, 200, 80)
    p2_color = GREEN if player == 2 else DARK_GRAY
    pygame.draw.rect(screen, p2_color, p2_rect, border_radius=10)
    
    p2_text = medium_font.render("Computer" if game_mode == 'single' else "Player 2", True, WHITE)
    screen.blit(p2_text, (p2_rect.x + 20, p2_rect.y + 10))
    
    # Round info
    round_text = medium_font.render(f"Round {current_round}", True, WHITE)
    screen.blit(round_text, (SCREEN_WIDTH//2 - round_text.get_width()//2, 20))

def draw_cross(x, y):
    pygame.draw.line(screen, RED, (x - 40, y - 40), (x + 40, y + 40), 10)
    pygame.draw.line(screen, RED, (x - 40, y + 40), (x + 40, y - 40), 10)

def draw_circle(x, y):
    pygame.draw.circle(screen, BLUE, (x, y), 45, 10)

def get_grid_coordinates(pos):
    x, y = pos
    gx, gy = GRID_TOP_LEFT
    
    if not (gx <= x <= gx + GRID_SIZE and gy <= y <= gy + GRID_SIZE):
        return None  # Clicked outside grid
    
    col = (x - gx) // (GRID_SIZE // 3)
    row = (y - gy) // (GRID_SIZE // 3)
    
    return first_position_x[int(col)], first_position_y[int(row)]

def winning_line(x, y, check_list):
    wins = [
        [(first_position_x[i], y) for i in range(3)],  # Horizontal
        [(x, first_position_y[i]) for i in range(3)],  # Vertical
        [(first_position_x[i], first_position_y[i]) for i in range(3)],  # Diagonal \
        [(first_position_x[i], first_position_y[2 - i]) for i in range(3)]  # Diagonal /
    ]
    
    for line in wins:
        if all(pos in check_list for pos in line):
            return line
    return None

def computer_move():
    empty_positions = [(x, y) for x in first_position_x for y in first_position_y
                      if (x, y) not in first_position_check_cross + first_position_check_circle]
    
    if not empty_positions:
        return None
    
    # Check for winning move
    for pos in empty_positions:
        temp = first_position_check_cross.copy() if player_two_choice == "Cross" else first_position_check_circle.copy()
        temp.append(pos)
        if winning_line(pos[0], pos[1], temp):
            return pos
    
    # Block opponent's winning move
    for pos in empty_positions:
        temp = first_position_check_circle.copy() if player_two_choice == "Cross" else first_position_check_cross.copy()
        temp.append(pos)
        if winning_line(pos[0], pos[1], temp):
            return pos
    
    # Take center if available
    center = (first_position_x[1], first_position_y[1])
    if center in empty_positions:
        return center
    
    # Take a corner
    corners = [(first_position_x[i], first_position_y[j]) for i in [0, 2] for j in [0, 2]]
    available_corners = [c for c in corners if c in empty_positions]
    if available_corners:
        return random.choice(available_corners)
    
    # Take any available position
    return random.choice(empty_positions)

def show_round_result(result, score1, score2):
    draw_gradient_background(screen)
    draw_starfield(screen)
    
    # Result text
    result_text = title_font.render(result, True, WHITE)
    screen.blit(result_text, (SCREEN_WIDTH//2 - result_text.get_width()//2, 150))
    
    # Score text
    score_text = large_font.render(f"Player 1: {score1}  -  Player 2: {score2}", True, WHITE)
    screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, 250))
    
    # Continue button
    continue_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, 350, 300, 80)
    draw_button("CONTINUE", continue_rect, (50, 150, 50), (70, 200, 70), font=large_font)
    
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if continue_rect.collidepoint(event.pos):
                    play_click_sound()
                    waiting = False

def start_game(rounds):
    global player, current_round, first_position_check_cross, first_position_check_circle
    
    score = {1: 0, 2: 0}
    
    for current_round in range(1, rounds + 1):
        player = 1
        first_position_check_cross = []
        first_position_check_circle = []
        
        round_over = False
        start_time = time.time()
        
        while not round_over:
            draw_grid()
            
            # Draw all marks
            for pos in first_position_check_cross:
                draw_cross(pos[0], pos[1])
            for pos in first_position_check_circle:
                draw_circle(pos[0], pos[1])
            
            # Computer move in single player mode
            if game_mode == 'single' and player == 2:
                pygame.time.delay(500)  # Small delay for better UX
                pos = computer_move()
                if pos:
                    x, y = pos
                    if player_two_choice == "Cross":
                        first_position_check_cross.append((x, y))
                        check_list = first_position_check_cross
                    else:
                        first_position_check_circle.append((x, y))
                        check_list = first_position_check_circle
                    
                    # Check for win
                    win_line = winning_line(x, y, check_list)
                    if win_line:
                        pygame.draw.line(screen, YELLOW, win_line[0], win_line[2], 10)
                        pygame.display.flip()
                        
                        if spx_enabled:
                            victory_sound.play()
                        pygame.time.delay(1500)
                        
                        score[2] += 1
                        show_round_result("Computer Wins!" if game_mode == 'single' else "Player 2 Wins!", 
                                         score[1], score[2])
                        round_over = True
                    elif len(first_position_check_cross) + len(first_position_check_circle) == 9:
                        show_round_result("It's a Tie!", score[1], score[2])
                        round_over = True
                    else:
                        player = 1
                else:
                    show_round_result("It's a Tie!", score[1], score[2])
                    round_over = True
            
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == pygame.MOUSEBUTTONDOWN and (game_mode == 'multi' or player == 1):
                    pos = get_grid_coordinates(event.pos)
                    if not pos:
                        continue  # Clicked outside grid
                    
                    x, y = pos
                    
                    # Check if position is already taken
                    if (x, y) in first_position_check_cross + first_position_check_circle:
                        continue
                    
                    # Add to appropriate list
                    if (player == 1 and player_one_choice == "Cross") or (player == 2 and player_two_choice == "Cross"):
                        first_position_check_cross.append((x, y))
                        check_list = first_position_check_cross
                    else:
                        first_position_check_circle.append((x, y))
                        check_list = first_position_check_circle
                    
                    # Check for win
                    win_line = winning_line(x, y, check_list)
                    if win_line:
                        pygame.draw.line(screen, YELLOW, win_line[0], win_line[2], 10)
                        pygame.display.flip()
                        
                        if spx_enabled:
                            victory_sound.play()
                        pygame.time.delay(1500)
                        
                        winner = 1 if (player == 1 and player_one_choice == "Cross") or (player == 2 and player_two_choice == "Cross") else 2
                        score[winner] += 1
                        show_round_result("Player 1 Wins!" if winner == 1 else 
                                          "Computer Wins!" if game_mode == 'single' else "Player 2 Wins!", 
                                          score[1], score[2])
                        round_over = True
                    elif len(first_position_check_cross) + len(first_position_check_circle) == 9:
                        show_round_result("It's a Tie!", score[1], score[2])
                        round_over = True
                    else:
                        player = 2 if player == 1 else 1
            
            pygame.display.flip()
    
    # Game over - show final results
    show_final_results(score)

def show_final_results(score):
    while True:
        draw_gradient_background(screen)
        draw_starfield(screen)
        
        # Title
        if score[1] > score[2]:
            result = "PLAYER 1 WINS!"
        elif score[2] > score[1]:
            result = "COMPUTER WINS!" if game_mode == 'single' else "PLAYER 2 WINS!"
        else:
            result = "IT'S A TIE!"
        
        title = title_font.render(result, True, WHITE)
        screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 150))
        
        # Final score
        score_text = large_font.render(f"Final Score: {score[1]} - {score[2]}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, 250))
        
        # Buttons
        play_again_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, 350, 300, 80)
        play_hover = draw_button("PLAY AGAIN", play_again_rect, 
                               (50, 150, 50), (70, 200, 70), font=large_font)
        
        menu_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, 450, 300, 80)
        menu_hover = draw_button("MAIN MENU", menu_rect, 
                                (150, 50, 50), (200, 70, 70), font=large_font)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_again_rect.collidepoint(event.pos):
                    play_click_sound()
                    choose_character_screen()
                    return
                elif menu_rect.collidepoint(event.pos):
                    play_click_sound()
                    mode_selection_screen()
                    return

def settings_screen():
    global volume, spx_enabled, music_enabled
    
    # Toggle switches
    spx_switch = ToggleSwitch(SCREEN_WIDTH//2 + 50, 200, 100, 40, spx_enabled, "Sound Effects")
    music_switch = ToggleSwitch(SCREEN_WIDTH//2 + 50, 300, 100, 40, music_enabled, "Music")
    
    while True:
        draw_gradient_background(screen)
        draw_starfield(screen)
        
        # Title
        title = title_font.render("SETTINGS", True, WHITE)
        screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 80))
        
        # Sound Effects
        spx_label = medium_font.render("Sound Effects:", True, WHITE)
        screen.blit(spx_label, (SCREEN_WIDTH//2 - 200, 200))
        spx_switch.draw(screen)
        
        # Music
        music_label = medium_font.render("Music:", True, WHITE)
        screen.blit(music_label, (SCREEN_WIDTH//2 - 200, 300))
        music_switch.draw(screen)
        
        # Volume controls
        vol_label = medium_font.render(f"Volume: {volume}%", True, WHITE)
        screen.blit(vol_label, (SCREEN_WIDTH//2 - 200, 400))
        
        vol_down = pygame.Rect(SCREEN_WIDTH//2 + 50, 400, 50, 50)
        vol_up = pygame.Rect(SCREEN_WIDTH//2 + 150, 400, 50, 50)
        
        draw_button("-", vol_down, (100, 100, 100), (150, 150, 150), font=large_font)
        draw_button("+", vol_up, (100, 100, 100), (150, 150, 150), font=large_font)
        
        # Back button
        back_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, 500, 200, 60)
        draw_button("BACK", back_rect, (100, 100, 100), (150, 150, 150), font=medium_font)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if spx_switch.rect.collidepoint(event.pos):
                    play_click_sound()
                    spx_switch.toggle()
                    spx_enabled = spx_switch.is_on
                    click_sound.set_volume(1.0 if spx_enabled else 0.0)
                
                elif music_switch.rect.collidepoint(event.pos):
                    play_click_sound()
                    music_switch.toggle()
                    music_enabled = music_switch.is_on
                    if music_enabled:
                        pygame.mixer.music.set_volume(volume / 100.0)
                        pygame.mixer.music.unpause()
                    else:
                        pygame.mixer.music.pause()
                
                elif vol_down.collidepoint(event.pos):
                    play_click_sound()
                    if volume > 0:
                        volume = max(0, volume - 10)
                        pygame.mixer.music.set_volume(volume / 100.0)
                
                elif vol_up.collidepoint(event.pos):
                    play_click_sound()
                    if volume < 100:
                        volume = min(100, volume + 10)
                        pygame.mixer.music.set_volume(volume / 100.0)
                
                elif back_rect.collidepoint(event.pos):
                    play_click_sound()
                    return

class ToggleSwitch:
    def __init__(self, x, y, width, height, is_on=True, label=""):
        self.rect = pygame.Rect(x, y, width, height)
        self.is_on = is_on
        self.label = label
    
    def draw(self, surface):
        # Background
        bg_color = (100, 100, 100)
        pygame.draw.rect(surface, bg_color, self.rect, border_radius=20)
        
        # Knob
        knob_color = GREEN if self.is_on else RED
        knob_x = self.rect.right - 30 if self.is_on else self.rect.left + 30
        pygame.draw.circle(surface, knob_color, (knob_x, self.rect.centery), 15)
        
        # Label
        if self.label:
            label_surf = medium_font.render(self.label, True, WHITE)
            surface.blit(label_surf, (self.rect.x - 200, self.rect.y))
    
    def toggle(self):
        self.is_on = not self.is_on
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            self.toggle()
            return True
        return False

# Main game loop
def main():
    show_opening_screen()
    mode_selection_screen()

if __name__ == "__main__":
    main()