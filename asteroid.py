import constants

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self):
        pygame.draw.circle(screen, "white", (self.x, self.y), self.radius, LINE_WIDTH)


    def update(self, dt):
        x += (self.velocity * dt)
        y += (self.velocity * dt)
