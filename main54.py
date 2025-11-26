import pygame
import random

pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Player and Enemy Sprites Collision")

white = (255, 255, 255)
player_color = (0, 128, 255)
enemy_color = (255, 0, 0)

sprite_size = 50
player_pos = [width // 2, height // 2]
player_speed = 5

enemy_sprites = []
for _ in range(7):
    x = random.randint(0, width - sprite_size)
    y = random.randint(0, height - sprite_size)
enemy_sprites.append(pygame.Rect(x, y, sprite_size, sprite_size))

player_rect = pygame.Rect(player_pos[0], player_pos[1], sprite_size, sprite_size)

score = 0
font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_rect.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_rect.x += player_speed
        if keys[pygame.K_UP]:
            player_rect.y -= player_speed
        if keys[pygame.K_DOWN]:
            player_rect.y += player_speed



player_rect.x = max(0, min(player_rect.x, width - sprite_size))
player_rect.y = max(0, min(player_rect.y, height - sprite_size))
for enemy in enemy_sprites:
    if player_rect.colliderect(enemy):
        score += 1
        enemy.x = random.randint(0, width - sprite_size)
        enemy.y = random.randint(0, height - sprite_size)


screen.fill(white)
pygame.draw.rect(screen, player_color, player_rect)
for enemy in enemy_sprites:
    pygame.draw.rect(screen, enemy_color, enemy)


score_text = font.render(f"Score: {score}", True, (0, 0, 0))
screen.blit(score_text, (10, 10))


pygame.display.flip()

pygame. quit()