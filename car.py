import pygame
import math
from utils import draw_arrow
from settings import (
    CAR_WIDTH, CAR_HEIGHT, MAX_SPEED, ACCELERATION,
    BRAKING, FRICTION, TURN_SPEED, VECTOR_COLOR, ACCEL_VEC_COLOR,
    SCREEN_WIDTH, SCREEN_HEIGHT, CAR_COLOR, OFF_TRACK_FRICTION, AI_SPEED_LIMIT
)

class Car:
    def __init__(self, x, y):
        # Physics state
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.ay = 0.0
        self.angle = 0.0   # 0 degrees points right
        
        # Original untransformed image/rect
        self.image = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        self.image.fill(CAR_COLOR)
        
        # Visual cues for front of the car
        pygame.draw.rect(self.image, (255, 255, 0), (CAR_WIDTH - 6, 2, 6, CAR_HEIGHT - 4))
        
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def update(self, dt, keys, on_grass=False, audio=None):
        # 1. Update Angle
        if keys[pygame.K_LEFT]:
            self.angle -= TURN_SPEED * dt
        if keys[pygame.K_RIGHT]:
            self.angle += TURN_SPEED * dt

        # Direction vector based on angle
        rad = math.radians(self.angle)
        dir_x = math.cos(rad)
        dir_y = math.sin(rad)

        # 2. Acceleration
        self.ax = self.ay = 0.0
        is_accelerating = False

        if keys[pygame.K_UP]:
            self.ax = dir_x * ACCELERATION
            self.ay = dir_y * ACCELERATION
            is_accelerating = True
            if audio: audio.play_gas()
        elif keys[pygame.K_DOWN]:
            # Braking / Reverse
            self.ax = -dir_x * BRAKING
            self.ay = -dir_y * BRAKING
            is_accelerating = True
            if audio: audio.play_brake()

        # Apply Acceleration to Velocity
        self.vx += self.ax * dt
        self.vy += self.ay * dt

        # 3. Friction
        if on_grass:
            drag = math.pow(OFF_TRACK_FRICTION, dt * 60)
            self.vx *= drag
            self.vy *= drag
        elif not is_accelerating:
            drag = math.pow(FRICTION, dt * 60) # Normalized to 60fps
            self.vx *= drag
            self.vy *= drag
            
            # Stop completely if very slow
            if abs(self.vx) < 1 and abs(self.vy) < 1:
                self.vx = 0
                self.vy = 0

        # Cap Max Speed
        speed = math.hypot(self.vx, self.vy)
        if speed > MAX_SPEED:
            factor = MAX_SPEED / speed
            self.vx *= factor
            self.vy *= factor

        # 4. Position Update (Euler Integration)
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Boundary collisions
        if self.x < 0:
            self.x = 0
            self.vx *= -0.5  # Bounce effect
        elif self.x > SCREEN_WIDTH:
            self.x = SCREEN_WIDTH
            self.vx *= -0.5
            
        if self.y < 0:
            self.y = 0
            self.vy *= -0.5
        elif self.y > SCREEN_HEIGHT:
            self.y = SCREEN_HEIGHT
            self.vy *= -0.5

    def draw(self, surface):
        # Rotate car image
        rotated_image = pygame.transform.rotate(self.image, -self.angle)
        self.rect = rotated_image.get_rect(center=(int(self.x), int(self.y)))
        surface.blit(rotated_image, self.rect)

    def draw_vectors(self, surface):
        # Velocity Vector
        if abs(self.vx) > 0.1 or abs(self.vy) > 0.1:
            end_pos_v = (self.x + self.vx, self.y + self.vy)
            draw_arrow(surface, VECTOR_COLOR, (self.x, self.y), end_pos_v, trirad=8, thickness=3)
            
        # Acceleration Vector
        if abs(self.ax) > 0.1 or abs(self.ay) > 0.1:
            end_pos_a = (self.x + self.ax, self.y + self.ay)
            draw_arrow(surface, ACCEL_VEC_COLOR, (self.x, self.y), end_pos_a, trirad=6, thickness=2)

    def get_speed(self):
        return math.hypot(self.vx, self.vy)

class AICar(Car):
    def __init__(self, x, y, waypoints):
        super().__init__(x, y)
        self.waypoints = waypoints
        self.current_wp = 1 # Head to next waypoint immediately
        
        # Re-color AI to Blue
        self.image.fill((50, 50, 200))
        pygame.draw.rect(self.image, (255, 255, 0), (CAR_WIDTH - 6, 2, 6, CAR_HEIGHT - 4))
        
    def update_ai(self, dt, on_grass=False):
        # 1. Steer towards next waypoint
        target = self.waypoints[self.current_wp]
        dx = target[0] - self.x
        dy = target[1] - self.y
        dist = math.hypot(dx, dy)
        
        if dist < 150: # Trigger distance for next waypoint
            self.current_wp = (self.current_wp + 1) % len(self.waypoints)
            target = self.waypoints[self.current_wp]
            dx = target[0] - self.x
            dy = target[1] - self.y
            
        target_angle_deg = math.degrees(math.atan2(dy, dx))
        
        # Turn towards angle
        diff = (target_angle_deg - self.angle) % 360
        if diff > 180: diff -= 360
            
        if diff > 5:
            self.angle += TURN_SPEED * dt
        elif diff < -5:
            self.angle -= TURN_SPEED * dt
            
        # 2. Accelerate up to speed limit
        rad = math.radians(self.angle)
        
        speed = self.get_speed()
        self.ax = self.ay = 0.0
        if speed < AI_SPEED_LIMIT:
            self.ax = math.cos(rad) * ACCELERATION * 0.4
            self.ay = math.sin(rad) * ACCELERATION * 0.4
            
        self.vx += self.ax * dt
        self.vy += self.ay * dt
        
        # 3. Handle Friction
        if on_grass:
            drag = math.pow(OFF_TRACK_FRICTION, dt * 60)
        else:
            drag = math.pow(FRICTION, dt * 60)
            
        self.vx *= drag
        self.vy *= drag
        
        if not on_grass and abs(self.vx) < 1 and abs(self.vy) < 1:
            self.vx = self.vy = 0
            
        # 4. Update Pos
        self.x += self.vx * dt
        self.y += self.vy * dt

