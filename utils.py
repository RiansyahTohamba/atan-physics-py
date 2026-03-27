import pygame
import math

def draw_arrow(surface, color, start_pos, end_pos, trirad=5, thickness=2):
    """
    Draws an arrow on a pygame surface.
    """
    pygame.draw.line(surface, color, start_pos, end_pos, thickness)
    
    rotation = math.atan2(end_pos[1] - start_pos[1], end_pos[0] - start_pos[0])
    
    # Calculate the points for the arrowhead
    p1 = (
        end_pos[0] + trirad * math.cos(rotation + math.pi * 0.8),
        end_pos[1] + trirad * math.sin(rotation + math.pi * 0.8)
    )
    p2 = (
        end_pos[0] + trirad * math.cos(rotation - math.pi * 0.8),
        end_pos[1] + trirad * math.sin(rotation - math.pi * 0.8)
    )
    
    pygame.draw.polygon(surface, color, [end_pos, p1, p2])

def draw_text(surface, text, font, color, x, y):
    """
    Helper to quickly draw text on the screen.
    """
    img = font.render(text, True, color)
    surface.blit(img, (x, y))
