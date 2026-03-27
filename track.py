import pygame
import math
from settings import TRACK_COLOR, FINISH_LINE_COLOR, TRACK_WIDTH

class Track:
    def __init__(self):
        # A simple kidney-bean or oval track that fits 1900x1000
        # Waypoints for the center of the track
        # Start at top left straight, go right, curve down, straight left, curve up
        self.waypoints = [
            (500, 200),   # 0: Start/Finish line area (Moving right)
            (1400, 200),  # 1: Top Right before curve
            (1650, 450),  # 2: Outer curve Right
            (1400, 800),  # 3: Bottom Right after curve
            (500, 800),   # 4: Bottom Left
            (250, 500)    # 5: Left middle curve
        ]

    def draw(self, surface):
        num = len(self.waypoints)
        for i in range(num):
            p1 = self.waypoints[i]
            p2 = self.waypoints[(i + 1) % num]
            
            # Draw thick line segment for the road
            pygame.draw.line(surface, TRACK_COLOR, p1, p2, TRACK_WIDTH)
            # Draw circle connector to round corners smoothly
            pygame.draw.circle(surface, TRACK_COLOR, p1, TRACK_WIDTH // 2)

        # Draw Finish Line exactly at waypoint 0
        p1 = self.waypoints[0]
        start_y = p1[1] - (TRACK_WIDTH // 2)
        end_y = p1[1] + (TRACK_WIDTH // 2)
        
        # Draw a solid white thick line representing Finish Line
        pygame.draw.line(surface, FINISH_LINE_COLOR, (p1[0], start_y), (p1[0], end_y), 15)

    def is_on_track(self, x, y):
        """ Returns True if the (x, y) coordinates fall within the road """
        point = (x, y)
        num = len(self.waypoints)
        for i in range(num):
            p1 = self.waypoints[i]
            p2 = self.waypoints[(i + 1) % num]
            dist = self._point_to_line_dist(point, p1, p2)
            if dist <= TRACK_WIDTH / 2:
                return True
        return False
        
    def _point_to_line_dist(self, pt, start, end):
        """ Find shortest distance from a coordinate point to a line segment """
        px, py = pt
        sx, sy = start
        ex, ey = end
        
        line_mag2 = (ex - sx)**2 + (ey - sy)**2
        if line_mag2 == 0:
            return math.hypot(px - sx, py - sy)
            
        u = ((px - sx) * (ex - sx) + (py - sy) * (ey - sy)) / line_mag2
        u = max(0, min(1, u))
        
        ix = sx + u * (ex - sx)
        iy = sy + u * (ey - sy)
        
        return math.hypot(px - ix, py - iy)

    def get_progress_segment(self, x, y):
        """ Finds which track segment index the car is currently positioned on. """
        min_dist = float('inf')
        closest_seg = 0
        num = len(self.waypoints)
        for i in range(num):
            p1 = self.waypoints[i]
            p2 = self.waypoints[(i + 1) % num]
            d = self._point_to_line_dist((x, y), p1, p2)
            if d < min_dist:
                min_dist = d
                closest_seg = i
        return closest_seg
