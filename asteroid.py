from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x: float, y: float, radius: float) -> None:
		super().__init__(x, y, radius)

	def draw(self, screen: pygame.Surface) -> None:
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt: float) -> None:
		self.position += self.velocity * dt

	def split(self) -> None:
		self.kill()
		if (self.radius <= ASTEROID_MIN_RADIUS):
			return
		else:
			log_event("asteroid_split")
			randRotation = random.uniform(20, 50)
			ast1Velocity = self.velocity.rotate(randRotation)
			ast2Velocity = -(self.velocity.rotate(randRotation))
			newRadius = self.radius - ASTEROID_MIN_RADIUS

			ast1 = Asteroid(self.position, self.position, newRadius)
			ast1.velocity = ast1Velocity * 1.2

			ast2 = Asteroid(self.position, self.position, newRadius)
			ast2.velocity = ast2Velocity * 1.2
