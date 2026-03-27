import pygame

# Screen Settings
SCREEN_WIDTH = 1900
SCREEN_HEIGHT = 1000
FPS = 60

# Colors
BG_COLOR = (34, 139, 34)  # GRASS_COLOR
TRACK_COLOR = (80, 80, 80)
FINISH_LINE_COLOR = (255, 255, 255)
CAR_COLOR = (200, 50, 50)
TEXT_COLOR = (255, 255, 255)
VECTOR_COLOR = (0, 255, 0)
ACCEL_VEC_COLOR = (255, 100, 0)

# Car Physics Constants
CAR_WIDTH = 40
CAR_HEIGHT = 20
MAX_SPEED = 400.0          # Max speed in pixels per second
ACCELERATION = 200.0       # Acceleration rate (pixels/sec^2)
BRAKING = 300.0            # Braking/Reverse rate
FRICTION = 0.98            # Friction applied over time (per frame or tuned for dt)
OFF_TRACK_FRICTION = 0.85  # Heavy grass friction penalty
TURN_SPEED = 180.0         # Rotation speed in degrees per second

# Track & AI Settings
TRACK_WIDTH = 180
AI_SPEED_LIMIT = 150.0
