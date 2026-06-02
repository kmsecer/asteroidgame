from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
import pygame 
from logger import log_event
import random



class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x=x
        self.y=y
        self.radius=radius


    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position+=self.velocity*dt
    

        
    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            
            return
        else:
            
            log_event("asteroid_split")
            angle=random.uniform(20,50)
            
            newvector1=self.velocity.rotate(angle)
            newvector2=self.velocity.rotate(-1*angle)
            
            newradius=self.radius-ASTEROID_MIN_RADIUS

            newasteroid1=Asteroid(self.position.x,self.position.y,newradius)
            newasteroid2=Asteroid(self.position.x,self.position.y,newradius)
            newasteroid1.velocity=newvector1*1.2
            newasteroid2.velocity=newvector2*1.2

            print(newasteroid1.x,newasteroid1.y,newasteroid2.x,newasteroid2.y,newvector1,newvector2)

