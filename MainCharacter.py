class MainCharacter:
    #constructer function, object actor is a parameter, actor x position and y position are the next parameters, variable image is not required as a parameter and frame_delay has a default value 
    def __init__(self, actor, images=None, frame_delay=5):
        self.actor = actor
        #sets the default sprite frames to the variable
        self.images = ['mc0', 'mc1', 'mc2']
        self.frame_delay = frame_delay

        #control and flag variables
        self._health_points = 10
        self._velocity_y = 0
        self._is_jumping = False
        self._ground_level = self.actor.y - 40
        self._jump_count = 0
        self._state = 'standard'
        self.attack_done = True
        self._frame = 0
        self._counter = 0
        #sets the default attack sprite frames to the variable
        self.attack_images = ['mc_attack0', 'mc_attack1', 'mc_attack2', 'mc_attack3', 'mc_attack4']
        #backup of the default sprite frames
        self.original_images = self.images.copy()

        #sets the first image of the images array to the actor
        self.actor.image = self.images[self._frame]

    def draw(self):
        self.actor.draw()

    #animation method, must be called on the update function on index.py
    def animate_standard(self):
        if self._state == 'standard':

            #each frame increments the variable
            self._counter += 1        
            # delay variable controls the time between the start of an animation, the counter must be greater so the animation sprites would not happen at every single frame
            if self._counter >= self.frame_delay:
                #sets the frame variable to be used as the images index number
                self._frame = (self._frame + 1) % len(self.images)
                self.actor.image = self.images[self._frame]
                self._counter = 0

    #animation method, must be called on the update function on index.py
    def animate_attack(self):
        # only starts when a current attack is not happening and 
        if self.attack_done and self._state != 'attack':
            self._state = 'attack'
            self._frame = 0
            self._counter = 0
            self.attack_done = False
            #sets the attack sprite frames to the variavle images
            self.images = self.attack_images.copy()
            return

        # execution of the animation
        if self._state == 'attack':
            self._counter += 1
            if self._counter >= self.frame_delay:
                self._counter = 0
                self._frame += 1
                
                #checks if the animation is over and sets back the standard and default values
                if self._frame >= len(self.attack_images):
                    self._state = 'standard'
                    self.attack_done = True
                    self._frame = 0
                    #sets default sprite frames back to the image variable
                    self.images = self.original_images.copy()  
                else:
                    #animation not over
                    self.actor.image = self.attack_images[self._frame]

    #diminuir gravity para pular mais alto
    def move(self, keyboard, velocity=6, gravity=0.2, jump_strength=-14):
        # sovimento horizontal
        if keyboard.right and self.actor.x < 780:
            self.actor.x += velocity
        if keyboard.left and self.actor.x > 15:
            self.actor.x -= velocity
        
        # sistema de pulo e gravidade
        self.actor.y += self._velocity_y
        self._velocity_y += gravity
        
        # inicia pulo apenas se não estiver pulando e estiver no chão
        if keyboard.up and not self._is_jumping and self._jump_count == 0:
            self._is_jumping = True
            self._velocity_y = jump_strength
            self._jump_count = 1