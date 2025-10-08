import pygame
import random
import numpy as np

# ------------------------
# CONFIGURATION
# ------------------------
WIDTH, HEIGHT = 800, 600
NUM_ZONES = 5
NUM_ROBOTS = 3
TRASH_TYPES = ['Organic', 'Plastic', 'Metal']

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mars Waste Management Simulation")
clock = pygame.time.Clock()

# ------------------------
# CREATE HABITAT ZONES
# ------------------------
zones = []
for i in range(NUM_ZONES):
    x = random.randint(50, WIDTH - 100)
    y = random.randint(50, HEIGHT - 100)
    zones.append({'pos': (x, y), 'trash': []})

# ------------------------
# CREATE ROBOTS
# ------------------------
robots = []
for i in range(NUM_ROBOTS):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    robots.append({'pos': np.array([x, y], dtype=float), 'carrying': None})

# ------------------------
# SIMULATION FUNCTIONS
# ------------------------
def generate_trash():
    """Randomly generate trash in zones"""
    for zone in zones:
        if random.random() < 0.3:  # 30% chance per tick
            trash_type = random.choice(TRASH_TYPES)
            zone['trash'].append(trash_type)

def move_robot(robot):
    """Move robot towards nearest trash"""
    nearest_zone = None
    min_dist = float('inf')
    for zone in zones:
        if len(zone['trash']) > 0:
            dist = np.linalg.norm(robot['pos'] - np.array(zone['pos'], dtype=float))
            if dist < min_dist:
                min_dist = dist
                nearest_zone = zone
    if nearest_zone:
        direction = np.array(nearest_zone['pos'], dtype=float) - robot['pos']
        if np.linalg.norm(direction) > 0:
            direction = direction / np.linalg.norm(direction) * 2  # speed
        robot['pos'] += direction

        # If reached trash, pick it up
        if np.linalg.norm(robot['pos'] - np.array(nearest_zone['pos'], dtype=float)) < 5:
            robot['carrying'] = nearest_zone['trash'].pop(0)

def process_trash(robot):
    """Simulate recycling process"""
    if robot['carrying']:
        # Process trash into resources
        robot['carrying'] = None

# ------------------------
# DRAW FUNCTIONS
# ------------------------
def draw():
    screen.fill((10, 10, 30))  # Mars surface color

    # Draw zones
    for zone in zones:
        pygame.draw.circle(screen, (200, 100, 50), zone['pos'], 30)
        # Show trash count
        font = pygame.font.SysFont(None, 20)
        txt = font.render(str(len(zone['trash'])), True, (255, 255, 255))
        screen.blit(txt, (zone['pos'][0] - 10, zone['pos'][1] - 10))

    # Draw robots
    for robot in robots:
        color = (0, 255, 0) if robot['carrying'] is None else (255, 0, 0)
        pygame.draw.rect(screen, color, (*robot['pos'], 10, 10))

    pygame.display.flip()

# ------------------------
# MAIN LOOP
# ------------------------
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    generate_trash()

    for robot in robots:
        move_robot(robot)
        process_trash(robot)

    draw()
    clock.tick(30)

pygame.quit()
