import pgzrun

from MainCharacter import MainCharacter
from Enemy import Enemy
from Button import Button

WIDTH = 800
HEIGHT = 600

white = (255, 255, 255)
red = (255, 0, 0)

# variaveis para controle de fluxo
sound_on = True
damage_cooldown_counter = 0
damage_cooldown_max = 45
mc1_dead = False
game_state = 'menu'
mc_kills = 0
restart = False

if sound_on:
    music.play('game_background') 
    music.set_volume(0.4)


# Creating ground and platforms
ground = Actor('ground2.0', (400, 680))

#dicionario de plataforma correspondentes ao nível
plataforms_level_one = {
    'platform1': Actor('plataform3.0', (300, 520)),  
    'platform2': Actor('plataform3.0', (460, 405)),
    'platform3': Actor('plataform3.0', (300, 290)),
}

# Listas de colisão
all_solid_surfaces = [ground] + list(plataforms_level_one.values())

# Setting the x and y default values for the mc
mc_x_default_position = 100
mc_y_default_position = 600
mc = Actor('mc0', (mc_x_default_position, mc_y_default_position))
mc1 = MainCharacter(mc)
mc1_previous_y = mc1.actor.y

#buttons
button_sound_actor = Actor('button-sound', (200, 400))
button_sound = Button(button_sound_actor, button_sound_actor.pos)

button_play_actor = Actor('button-play', (400, 400))
button_play = Button(button_play_actor, button_play_actor.pos)

button_close_actor = Actor('button-close', (600, 400))
button_close = Button(button_close_actor, button_close_actor.pos)

#enemies
en1_actor = Actor('enemy0', (430, 395))
en1 = Enemy(en1_actor)
en1_previous_y = en1.actor.y

en2_actor = Actor('enemy0', (325, 280))
en2 = Enemy(en2_actor)
en2_previous_y = en2.actor.y

def update():
    global game_state, mc_kills, mc1_dead
    global damage_cooldown_counter, damage_cooldown_max

    if not mc1_dead and game_state == 'game':
        # movimento do personagem
        mc1.move(keyboard)

        #sstema de colisão
        mc1_colission = handle_collision(mc1, all_solid_surfaces)
        en1_collision = handle_collision(en1, all_solid_surfaces)
        en2_collision = handle_collision(en2, all_solid_surfaces)


        #sistema de animacao
        if mc1._state == 'attack':
            mc1.animate_attack()
        elif keyboard.space and mc1.attack_done:
            if mc1.actor.colliderect(en1_actor) and en1._alive:
                mc1.animate_attack()
                if sound_on:
                    sounds.mc_hit.play()
                en1._health_points -= 1
                if en1._health_points < 1:
                    en1.kill()
                    mc_kills += 1
            elif mc1.actor.colliderect(en2_actor) and en2._alive:
                mc1.animate_attack()
                if sound_on:
                    sounds.mc_hit.play()
                en2._health_points -= 1
                if en2._health_points < 1:
                    en2.kill()
                    mc_kills += 1
            else:
                mc1.animate_attack()
        else:
            mc1.animate_standard()

        # Atualiza ground_level
        if mc1_colission == "top":
            mc1._ground_level = mc1.actor.y
        if en1_collision == "top":
            en1._ground_level = en1.actor.y
        if en2_collision == "top":
            en2._ground_level = en2.actor.y
            
        # MOVIMENTO DOS INIMIGOS
        if en1._alive and abs(en1._ground_level - mc1._ground_level) < 10:
            move_towards_target_horizontal(en1, mc1, speed=1.5)

        if en2._alive and abs(en2._ground_level - mc1._ground_level) < 10:
            move_towards_target_horizontal(en2, mc1, speed=1.5)
            

        # SISTEMA DE DANO DO INIMIGO COM COOLDOWN
        can_take_damage = damage_cooldown_counter <= 0

        if en1._alive and en1.actor.colliderect(mc1.actor) and can_take_damage:
            mc1._health_points -= 1
            if sound_on:
                sounds.damage.play()
            damage_cooldown_counter = damage_cooldown_max  # Inicia cooldown
            if mc1._health_points < 1:
                mc1_dead = True

        if en2._alive and en2.actor.colliderect(mc1.actor) and can_take_damage:
            mc1._health_points -= 1
            if sound_on:
                sounds.damage.play()
            damage_cooldown_counter = damage_cooldown_max  # Inicia cooldown
            if mc1._health_points < 1:
                mc1_dead = True
                
        # Reduz o contador de cooldown a cada frame
        if damage_cooldown_counter > 0:
            damage_cooldown_counter -= 1

        # Animações dos inimigos
        if en1._alive:
            en1.animate_standard()
        if en2._alive:
            en2.animate_standard()
            
        if mc_kills == 2:
            game_state = 'done'
            

def draw():
    global game_state, mc_kills, mc1_dead
    
    if game_state == 'menu':
        screen.clear()
        screen.blit('game_bg', (0, 0))
        screen.draw.text('ZOMBIE SLAYER', centerx=380, centery=180, color=(red), fontname=('creepster'), fontsize=60)
        button_play.draw()
        button_close.draw()
        button_sound.draw()
        
    if game_state == 'game' and mc1_dead:
        screen.clear()
        screen.draw.text('GAME OVER', centerx=380, centery=250, color=(white), fontname=('creepster'), fontsize=60)
        screen.draw.text('PRESSIONE R PARA JOGAR DE NOVO', centerx=400, centery=340, color=(white), fontname=('creepster'), fontsize=60)
        if keyboard.r:
                mc1_dead = False
                mc_kills = 0
                en1.reset()
                en2.reset()
                mc1.reset()
                game_state = 'game'
    else:
        if game_state == 'game' and mc1_dead == False:
            screen.clear()
            screen.blit('game_bg', (0, 0))
            # Chao
            ground.draw()
            
            for platform in plataforms_level_one.values():
                platform.draw()
            # Personagens
            mc1.draw()
            if en1._alive:
                en1.draw()
            if en2._alive:
                en2.draw()
                
        elif game_state == 'done' and mc1_dead == False:
            screen.clear()
            screen.draw.text('JOGO CONCLUIDO', centerx=380, centery=250, color=(white), fontname=('creepster'), fontsize=60)
            screen.draw.text('PRESSIONE M PARA VOLTAR AO MENU', centerx=400, centery=340, color=(white), fontname=('creepster'), fontsize=60)
            if keyboard.m:
                mc_kills = 0
                en1.reset()
                en2.reset()
                mc1.reset()
                game_state = 'menu'
        

def handle_collision(character, surfaces):
    collision_type = None

    for surface in surfaces:
        if character.actor.colliderect(surface):
            actor_rect = character.actor._rect
            surf_rect = surface._rect
            
            overlap_top = actor_rect.bottom - surf_rect.top
            overlap_bottom = surf_rect.bottom - actor_rect.top
            overlap_left = actor_rect.right - surf_rect.left
            overlap_right = surf_rect.right - actor_rect.left
            
            min_overlap = min(overlap_top, overlap_bottom, overlap_left, overlap_right)

            if min_overlap == overlap_top:
                character.actor.y = surf_rect.top - character.actor.height / 2
                collision_type = 'top'
                break
            elif min_overlap == overlap_bottom:
                if character.actor.y >= surf_rect.bottom:
                    character.actor.y = surf_rect.bottom + character.actor.height / 2
                    try:
                        character._velocity_y = 0
                    except AttributeError:
                        # continua se o personagem não tiver a variável
                        pass 
                    collision_type = 'bottom'
                    break
            elif min_overlap == overlap_left:
                character.actor.x = surf_rect.left - character.actor.width / 2
                collision_type = 'left'
                break
            elif min_overlap == overlap_right:
                character.actor.x = surf_rect.right + character.actor.width / 2
                collision_type = 'right'
                break
    
    # Aplica a lógica de pulo e gravidade
    try:
        if collision_type == 'top':
            character._is_jumping = False
            character._velocity_y = 0
            character._jump_count = 0
            character._ground_level = character.actor.y
        
        if collision_type != 'top' and character.actor.y < mc_y_default_position:
            character._velocity_y += 1
            character.actor.y += character._velocity_y
        
        if character.actor.y >= mc_y_default_position:
            character.actor.y = mc_y_default_position
            character._is_jumping = False
            character._velocity_y = 0
            character._jump_count = 0
            character._ground_level = mc_y_default_position

    except AttributeError:
        pass
    
    return collision_type

def move_towards_target_horizontal(enemy, target, speed=2.0):
    if target.actor.x > enemy.actor.x:
        enemy.actor.x += speed
    elif target.actor.x < enemy.actor.x:
        enemy.actor.x -= speed
        
        
def on_mouse_down(pos):
    global game_state, sound_on
    
    if game_state == 'menu':
        if button_play._actor.collidepoint(pos):
            if sound_on:
                sounds.seleciona_opcao.play()
                game_state = 'game'
                print("Jogo iniciado")
            else:
                game_state = 'game'
                print("Jogo iniciado")
            
        elif button_close._actor.collidepoint(pos):
            if sound_on:
                sounds.seleciona_opcao.play()
                print("Saindo do jogo")
                raise SystemExit
            else: 
                print("Saindo do jogo")
                raise SystemExit
            
        elif button_sound._actor.collidepoint(pos):
            if sound_on:
                sounds.seleciona_opcao.play()
                sound_on = False
                music.stop()
                print("Som alterado")
            else:
                sound_on = True
                music.play('game_background')
                music.set_volume(0.4)
                print("Som alterado")
                
pgzrun.go()