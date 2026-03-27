import pygame

class Button:
    def __init__(self, x, y, width, height, text, bg_color, text_color, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.bg_color = bg_color
        self.text_color = text_color
        self.font = font
        
    def draw(self, surface):
        # Draw background and border
        pygame.draw.rect(surface, self.bg_color, self.rect)
        pygame.draw.rect(surface, (200, 200, 200), self.rect, 2)
        
        # Render text properly centered
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
    def is_clicked(self, pos):
        """ Returns true if pos (mouse coordinate) collides with the button """
        return self.rect.collidepoint(pos)
