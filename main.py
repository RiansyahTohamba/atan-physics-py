import pygame
import sys
import time
from car import Car, AICar
from track import Track
from ui import Button
from audio import AudioManager
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BG_COLOR, TEXT_COLOR
from utils import draw_text
import math
def main():
    # Initialization
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("2D Racing Velocity Simulation")
    clock = pygame.time.Clock()

    # Create the Track
    track = Track()

    # Create the Cars (behind the start line)
    car = Car(450, 180)
    ai_car = AICar(450, 220, track.waypoints)

    # Audio Engine
    audio_mgr = AudioManager()

    # Fonts
    try:
        font = pygame.font.SysFont("comicsansms", 24)
        large_font = pygame.font.SysFont("comicsansms", 36, bold=True)
    except Exception:
        font = pygame.font.Font(None, 24)
        large_font = pygame.font.Font(None, 36)

    # UI Buttons
    btn_start = Button(10, 250, 100, 40, "Start", (50, 200, 50), (255, 255, 255), font)
    btn_stop = Button(120, 250, 100, 40, "Stop", (200, 50, 50), (255, 255, 255), font)

    # Race State
    race_active = False
    start_time = 0.0
    current_time = 0.0
    lap_times = []
    player_highest_seg = 0
    num_segments = len(track.waypoints)

    # Main Loop
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    # Reset game
                    car = Car(450, 180)
                    ai_car = AICar(450, 220, track.waypoints)
                    race_active = False
                    lap_times.clear()
                    player_highest_seg = 0
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click
                    if btn_start.is_clicked(event.pos) and not race_active:
                        race_active = True
                        start_time = time.time()
                        player_highest_seg = 0
                    elif btn_stop.is_clicked(event.pos) and race_active:
                        race_active = False

        keys = pygame.key.get_pressed()
        
        # Physics Update
        # 1. Update Player
        on_grass = not track.is_on_track(car.x, car.y)
        car.update(dt, keys, on_grass=on_grass, audio=audio_mgr)
        
        # 2. Update AI
        ai_on_grass = not track.is_on_track(ai_car.x, ai_car.y)
        ai_car.update_ai(dt, on_grass=ai_on_grass)
        
        # 3. Handle Car Collisions (Crash)
        dist = math.hypot(car.x - ai_car.x, car.y - ai_car.y)
        if dist < 35: # Approx radius of car
            # Bounce off
            car.vx *= -1
            car.vy *= -1
            ai_car.vx *= -1
            ai_car.vy *= -1
            # Move apart physically to prevent getting stuck
            car.x += car.vx * dt * 2
            car.y += car.vy * dt * 2
            ai_car.x += ai_car.vx * dt * 2
            ai_car.y += ai_car.vy * dt * 2
            audio_mgr.play_crash()

        # Race Timer Logic
        if race_active:
            current_time = time.time() - start_time
            
            # Checkpoint system
            current_seg = track.get_progress_segment(car.x, car.y)
            
            # If moving forward, update highest segment
            # Allow progress if current seg is up to 2 segments ahead (to avoid cheating)
            if current_seg > player_highest_seg and current_seg - player_highest_seg < 3:
                player_highest_seg = current_seg
            
            # Lap completed condition: Reach segment 0 after passing at least half the track
            # Segment 0 is between WP 0 and WP 1.
            # But waypoint 0 is at x=500. Let's make sure car is past it (moving right)
            if current_seg == 0 and player_highest_seg > num_segments // 2:
                if car.x > track.waypoints[0][0]:
                    lap_times.append(current_time)
                    start_time = time.time() # Reset for next lap
                    current_time = 0.0
                    player_highest_seg = 0 # reset lap tracker
                    audio_mgr.play_finish()

        # Render
        screen.fill(BG_COLOR)
        
        # Draw track
        track.draw(screen)
        
        # Draw AI and Player
        ai_car.draw(screen)
        car.draw_vectors(screen)
        car.draw(screen)
        
        # Draw HUD overlays
        draw_text(screen, f"Speed: {car.get_speed():.1f} px/s", large_font, TEXT_COLOR, 10, 10)
        draw_text(screen, f"Time: {current_time:.2f}s", large_font, TEXT_COLOR, 10, 50)
        draw_text(screen, f"Laps: {len(lap_times)}", large_font, (100, 200, 255), 10, 90)
        
        # Draw Laps
        for i, lap in enumerate(lap_times):
            draw_text(screen, f"Lap {i+1}: {lap:.2f}s", font, (255, 255, 0), 10, 140 + (len(lap_times)-1 - i) * 30)
            if i > 5: break # limit rendered laps to the most recent ones if needed, or reverse order it
            
        # Draw status text if grass
        if on_grass:
            draw_text(screen, "OFF TRACK! (Friction)", font, (255, 100, 100), 10, 200)

        # Draw Buttons
        btn_start.draw(screen)
        btn_stop.draw(screen)
        
        # Instructions
        draw_text(screen, "Controls: UP, DOWN, L/R | R to Reset", font, (200, 200, 200), 10, SCREEN_HEIGHT - 40)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
