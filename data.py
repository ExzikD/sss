import pygame

pygame.init()

game = True
WIDTH = 1000
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
BLACK = (0, 0, 0)
YELLOW = (255, 128, 0)
ORANGE = (255, 255, 0)
font = pygame.font.SysFont("Arial", 32)
score = 0
multiplier = 1  
upgrade_cost = 50 
image = pygame.image.load("sss.png").convert_alpha()
image = pygame.transform.smoothscale(image, (250, 350))
image_rect = image.get_rect(center=(WIDTH // 2, HEIGHT // 2))
button_rect = pygame.Rect(WIDTH - 160, 20, 140, 60)
clock = pygame.time.Clock()
FPS = 60
Cost = 50
dmg = 1
passive_dmg = 0
TIME = pygame.USEREVENT + 1
pygame.time.set_timer(TIME, 1000)