import circleshape as cs
import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot

class Player(cs.CircleShape):
	def __init__(self, x, y) -> None:
		super().__init__(x, y, PLAYER_RADIUS)
		self.rotation = 0
		self.shootTimer = 0

	def triangle(self) -> list[pygame.Vector2]:
		forward = pygame.Vector2(0, 1).rotate(self.rotation)
		right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
		a = self.position + forward * self.radius
		b = self.position - forward * self.radius - right
		c = self.position - forward * self.radius + right
		
		return [a, b, c]

	def draw(self, screen: pygame.Surface) -> None:
		pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

	def rotate(self, dt: float) -> None:
		self.rotation += PLAYER_TURN_SPEED * dt

	def move(self, dt: float) -> None:
		unitVector = pygame.Vector2(0, 1) #Initial rotation
		rotateVector = unitVector.rotate(self.rotation) #Face where player should be going
		rotateWithSpeed = rotateVector * PLAYER_SPEED * dt #Where player is heading towards
		self.position += rotateWithSpeed #Apply the movement onto the player

	def update(self, dt: float) -> None:
		self.shootTimer -= dt

		keys = pygame.key.get_pressed()

		if keys[pygame.K_a]:
			self.rotate(-dt)
		if keys[pygame.K_d]:
			self.rotate(dt)
		if (keys[pygame.K_w]):
			self.move(dt)
		if (keys[pygame.K_s]):
			self.move(-dt)
		if (keys[pygame.K_SPACE]):
			self.shoot()

	def shoot(self) -> None:
		if (self.shootTimer > 0):
			return
		else:
			self.shootTimer = PLAYER_SHOOT_COOLDOWN_SECONDS

		blast = Shot(self.position, self.position)
		unitVector = pygame.Vector2(0, 1)
		rotateVector = unitVector.rotate(self.rotation)
		rotateWithSpeed = rotateVector * PLAYER_SHOOT_SPEED

		blast.velocity += rotateWithSpeed
