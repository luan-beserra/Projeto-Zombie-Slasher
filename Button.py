class Button:
    def __init__(self, actor):
        self._actor = actor
  
    def draw(self):
        self._actor.draw()