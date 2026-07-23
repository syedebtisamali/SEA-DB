import pygame
import requests
import threading
import time
import json
import ast # Safer way to turn a string that looks like a dict into a real dict

# --- Configuration ---
BASE_URL = "https://ebtisam.pythonanywhere.com"
PLAYER = 'A'  # Change to 'B' for the other player
pos_a = [0, 0] # Start at 0, will be updated by server immediately
pos_b = [0, 0]
target_a = [0, 0]
target_b = [0, 0]
running = True
session = requests.Session()

# --- 1. THE INITIAL FETCH (Fixes the "Reopen" Jump) ---
def fetch_initial_positions():
    global pos_a, pos_b, target_a, target_b
    try:
        # We use the 'fetch' route you created in your original Flask app
        r = session.get(f"{BASE_URL}/fetch", timeout=5.0)
        # Use ast.literal_eval because your server returns a string like "{'A': (x,y)}"
        data = ast.literal_eval(r.text)
        
        # Set both current and target positions so there is no "slide" at the start
        pos_a = list(data.get('A', [100, 100]))
        target_a = list(pos_a)
        pos_b = list(data.get('B', [300, 300]))
        target_b = list(pos_b)
        print("Successfully synced with server starting positions.")
    except Exception as e:
        print(f"Could not connect to server for initial positions: {e}")
        # Default fallbacks
        pos_a, pos_b = [100, 100], [300, 300]

# --- 2. The Network Worker ---
def network_loop():
    global target_a, target_b, running
    while running:
        try:
            my_current_pos = pos_a if PLAYER == 'A' else pos_b
            # We send our data as a string since your server expects raw data
            # but we use json.dumps to keep the format clean
            r = session.post(f"{BASE_URL}/store", data=json.dumps({PLAYER: my_current_pos}), timeout=2.0)
            
            if r.status_code == 200:
                # Convert the server's string response back into a dictionary
                # Using ast.literal_eval because your server uses f.write(str(data))
                data = ast.literal_eval(r.text)
                if PLAYER == 'A':
                    target_b = list(data.get('B', target_b))
                else:
                    target_a = list(data.get('A', target_a))
        except:
            pass
        time.sleep(0.4)

# --- 3. Execute Initial Sync ---
fetch_initial_positions()

# Start the background thread
threading.Thread(target=network_loop, daemon=True).start()

# --- 4. Pygame Setup & Loop ---
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False

    # Movement (Local Only)
    # 2. Local Movement Logic (Instant response)
    keys = pygame.key.get_pressed()
    speed = 5
    
    if PLAYER == 'A':
        # WASD or Arrow Keys for Player A
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:  pos_a[0] -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: pos_a[0] += speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:    pos_a[1] -= speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:  pos_a[1] += speed
    else:
        # WASD or Arrow Keys for Player B
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:  pos_b[0] -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: pos_b[0] += speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:    pos_b[1] -= speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:  pos_b[1] += speed

    # Interpolation (Smooth the OTHER player)
    # This prevents the "unbalanced" snapping feel
    if PLAYER == 'A':
        pos_b[0] += (target_b[0] - pos_b[0]) * 0.15
        pos_b[1] += (target_b[1] - pos_b[1]) * 0.15
    else:
        pos_a[0] += (target_a[0] - pos_a[0]) * 0.15
        pos_a[1] += (target_a[1] - pos_a[1]) * 0.15

    # Drawing
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (200, 50, 50), (int(pos_a[0]), int(pos_a[1]), 50, 50))
    pygame.draw.rect(screen, (50, 50, 200), (int(pos_b[0]), int(pos_b[1]), 50, 50))
    pygame.display.flip()

pygame.quit()