import pygame
import player as pl
import asteroid as ad
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
	pygame.init()

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt: float = 0.0

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	pl.Player.containers = (updatable, drawable)
	player = pl.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

	asteroids = pygame.sprite.Group()
	ad.Asteroid.containers = (asteroids, updatable, drawable)

	AsteroidField.containers = (updatable)
	asteroidField = AsteroidField()

	shots = pygame.sprite.Group()
	Shot.containers = (shots, drawable, updatable)

	while True:
		log_state()

		for event in pygame.event.get():
			if (event.type == pygame.QUIT):
				return

		updatable.update(dt)
		for sprite in asteroids:
			if (sprite.collides_with(player)):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
		for sprite in asteroids:
			for bullet in shots:
				if (sprite.collides_with(bullet)):
					log_event("asteroid_shot")
					bullet.kill()
					sprite.split()

		screen.fill("black")
		for sprite in drawable:
			sprite.draw(screen)

		pygame.display.flip()
		dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
