class Enemy:
    #constructer function, object actor is a parameter, actor x position and y position are the next parameters, variable image is not required as a parameter and frame_delay has a default value 
    def __init__(self, actor, images=None, frame_delay=5):
        self.actor = actor
        self._pos = self.actor.pos
        #sets the default sprite frames to the variable
        self.images = ['enemy0', 'enemy1', 'enemy2']
        self.frame_delay = frame_delay

        #control and flag variables
        self._ground_level = 0
        self._health_points = 3
        self._alive = True
        self._state = 'standard'
        self.attack_done = True
        self._frame = 0
        self._counter = 0
        self.original_images = self.images.copy()

        #sets the first image of the images array to the actor
        self.actor.image = self.images[self._frame]

    def draw(self):
        if self._alive:
            self.actor.draw()

    def kill(self):
        self._alive = False
        self.actor.x = -1000
        self.actor.y = -1000
        
    def reset(self):
        self.actor.pos = self._pos
        self._health_points = 3
        self._alive = True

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