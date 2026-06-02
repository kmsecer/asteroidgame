from circleshape import CircleShape
import pygame
from constants import SHOT_RADIUS



class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y,SHOT_RADIUS)
        self.radius=1
        self.x=x
        self.y=y


    def draw(self,screen):
        self.screen=screen
        pygame.draw.circle(self.screen,"pink",self.position,SHOT_RADIUS)

    def update(self, dt: float) -> None:
        self.position+=self.velocity*dt