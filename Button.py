class Button:
    def __init__(self, actor, pos):
        self._actor = actor
        self._actor.pos = pos
        
        self._pressed = False
  
    def draw(self):
        self._actor.draw()
        
    def is_clicked(self, pos):
        # Verifica se o clique foi dentro dos limites do botão
        return self._actor.collidepoint(pos)