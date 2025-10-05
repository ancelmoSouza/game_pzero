import pgzrun
import random

WIDTH = 800
HEIGHT = 400

PLAYER_CURRENT_MAX_HEALTH = 3
PLAYER_CURRENT_ATK = 1
PLAYER_RUN_SPEED = 6
PLAYER_ATTACK_SPEED = 20
ENEMY_WALK_SPEED = 30
ENEMY_ATTACK_SPEED = 50
ENEMY_DEAD_SPEED = 100
ENEMY_IDLE_SPEED = 50
ENEMY_RETURN_SPEED = 20
PLAYER_DEAD_SPEED = 50

ENEMY_HEALTH_BASE = 3
ENEMY_ATK_BASE = 1
# #Hero sprites
run_sprites = ["hero_run_1","hero_run_2", "hero_run_3", "hero_run_4", "hero_run_5", "hero_run_6", "hero_run_7", "hero_run_8"]
run_sprites_left = ["hero_run_1_left","hero_run_2_left", "hero_run_3_left", "hero_run_4_left", "hero_run_5_left", "hero_run_6_left", "hero_run_7_left", "hero_run_8_left"]

attack_sprites = ["hero_attack_1", "hero_attack"]
attack_sprites_l = ["hero_attack_1_left", "hero_attack_left"]

dead_sprites  = ["player_dead_1", "player_dead_2", "player_dead_3"]
dead_sprites_l = ["player_dead_1_left", "player_dead_2_left", "player_dead_3_left"]
index_sprite = 0
speed = 6
# hero_attack_done = True
speed_attack = 100
run = False

gravity = 1
jump_y = 0
# player_mc.in_floor = True
ground_y = 310

direction = False # por padrão defino False = Direção a direita e True = direção a esquerda

# qual fase está ativa

current_level = "level1"
last_state = "idle"

# dicionário com todas as fases
levels = {
    "level1": {
        "background": "forest_background",
        "platforms": [],
        "enemies": [
            {
                "type": "samurai",
                "x": 700, "y": 310,
                "sprites": {
                    "idle": ["enemy_001_idle_left", "enemy_001_idle"],
                    "attack": ["enemy_001_atack_1_left", "enemy_001_atack_2_left", "enemy_001_idle_left"],
                    "walk": ["enemy_001_walk_1_left", "enemy_001_walk_2_left", "enemy_001_idle_left"],
                    "walk_r": ["enemy_001_walk_1", "enemy_001_walk_2", "enemy_001_idle"],
                    "dead_l": ["enemy_001_deth_1_left", "enemy_001_deth_2_left", "enemy_001_deth_3_left"]
                }
            }
        ]
    },
    
    "level2": {
        "background": "forest_background",
        "platforms": [Rect((240, 210), (100, 30)), Rect((400, 160), (200, 30))],
        "enemies": [
            {
                "type": "werewolf",
                "x": 700, "y": 310,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            {
                "type": "samurai",
                "x": 400 + 200 , "y": 160,
                "sprites": {
                    "idle": ["enemy_001_idle_left", "enemy_001_idle"],
                    "attack": ["enemy_001_atack_1_left", "enemy_001_atack_2_left","enemy_001_idle_left"],
                    "walk": ["enemy_001_walk_1_left", "enemy_001_walk_2_left", "enemy_001_idle_left"],
                    "walk_r": ["enemy_001_walk_1", "enemy_001_walk_2", "enemy_001_idle"],
                    "dead_l": ["enemy_001_deth_1_left", "enemy_001_deth_2_left", "enemy_001_deth_3_left"]
                }
            }
        ]
    },

    "level3": {
        "background": "forest_background",
        "platforms": [Rect((350, 210), (30, 30)), Rect((440, 140), (215, 30))],
        "enemies": [
            {
                "type": "werewolf",
                "x": 300, "y": 310,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            {
                "type": "werewolf",
                "x": 650, "y": 140,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            {
                "type": "werewolf",
                "x": 700, "y": 310,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            
        ]
    },
  
    "level4": {
        "background": "forest_background",
        "platforms": [Rect((60, 155), (180, 30)), 
                        Rect((250, 180), (50, 30)), 
                        Rect((350, 225), (140, 30)),
                        Rect((490, 180), (50, 30)),
                        Rect((560, 145), (180, 30))],
                        
                        
        "enemies": [
            {
                "type": "samurai",
                "x": 100, "y": 150,
                "sprites": {
                    "idle": ["enemy_001_idle", "enemy_001_idle_left"],
                    "attack": ["enemy_001_atack_1", "enemy_001_atack_2", "enemy_001_idle"],
                    "walk": ["enemy_001_walk_1", "enemy_001_walk_2", "enemy_001_idle"],
                    "walk_r": ["enemy_001_walk_1_left", "enemy_001_walk_2_left", "enemy_001_idle_left"],
                    "dead_l": ["enemy_001_deth_1_left", "enemy_001_deth_2_left", "enemy_001_deth_3_left"]
                },
            },
            {
                "type": "werewolf",
                "x": 240, "y": 310,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            {
                "type": "werewolf",
                "x": 745, "y": 140,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            {
                "type": "werewolf",
                "x": 700, "y": 310,
                "sprites": {
                    "idle": ["enemy_002_idle_l", "enemy_002_idle"],
                    "attack": ["enemy_002_attack_1_l",
                                "enemy_002_attack_3_l", "enemy_002_attack_4_l"],
                    "walk": ["enemy_002_walk_1_l", "enemy_002_walk_2_l", "enemy_002_walk_3_l"],
                    "walk_r": ["enemy_002_walk_1", "enemy_002_walk_2", "enemy_002_walk_3"],
                    "dead_l": ["enemy_002_dead_1_l", "enemy_002_dead_2_l", "enemy_002_dead_3"]
                }
            },
            
        ]
    },
    
    "Boss": {
    "background": "forest_background",
    "platforms": [Rect((60, 125), (180, 30)), 
                        Rect((250, 195), (100, 30)), 
                        # Rect((350, 225), (140, 30)),
                        Rect((450, 195), (98, 30)),
                        Rect((560, 125), (180, 30))],
    "enemies": []
    },
        
}

enemies = []

class Enemy:
    def __init__(self, max_health, actor, x, y, type,atk):
        self.max_health = max_health
        self.enemy = Actor(actor)
        self.enemy.pos = (float(x),float(y))
        self.type = type
        self.health = max_health
        self.spawn_x = x
        self.spawn_y = y
        self.state = "idle"
        self.frame = 0               
        self.counter = 0             
        self.attack_done = True
        self.data = {}
        self.base_hitbox = None
        self.idle_sprites = []
        self.walk_sprites = []
        self.attack_sprites = []
        self.atk = atk
        self.invincible = False
        self.invincible_timer = 0
        self.invincible_duration = 60
        
    def take_damage(self, amount):
        if not self.invincible:
            self.health = self.health - amount
            self.invincible = True
            self.invincible_timer = 0
        if self.health <= 0:
            self.state = "dead"
    def draw(self):
        self.enemy.draw()

class Player:
    def __init__(self, max_health):
        self.player = Actor('hero_attack')
        self.player.pos = (20, 310)
        self.spawn_x = 20
        self.spawn_y = 310
        self.max_health = max_health
        self.health = max_health
        self.atk = 1
        self.state = "idle"
        self.direction = False
        self.in_floor = True 
        self.attack_done = True
        self.frame = 0
        self.counter = 0

        self.invincible = False
        self.invincible_timer = 0
        self.invincible_duration = 60
    def draw(self):
        if not self.invincible or (self.invincible and self.invincible_timer % 10 < 5):
            self.player.draw()

    def take_damage(self, amount = 1):
        if not self.invincible:
            self.health -= amount
            if self.health < 0:
                self.health = 0

            self.invincible = True
            self.invincible_timer = 0
        if self.health <= 0 and self.state != "dead":
            self.state = "dead"
            self.frame = 0
            self.counter = 0
            if not self.direction:
                self.player.image = dead_sprites[0]
            else:
                self.player.image = dead_sprites_l[0]

    def increased_atk(self, value):
        self.atk = self.atk + value

player_mc = Player(3)

def load_level(level_name):
    global platforms, enemies, current_level
    current_level = level_name
    platforms = levels[level_name]["platforms"]
    enemies = []

    if current_level != "Boss":

        for enemy_data in levels[level_name]["enemies"]:
            # enemy_damage = 0


            # enemy_damage = ENEMY_ATK_BASE + 5 * current_level_index

            # print(enemy_damage)
            enemy_idle = Actor(enemy_data["sprites"]["idle"][0])
            enemy = Enemy(ENEMY_HEALTH_BASE + 5 * current_level_index, enemy_data["sprites"]["idle"][0], 
                        enemy_data["x"] - enemy_idle.width / 2, enemy_data["y"] - enemy_idle.height / 2 + 4,
                        enemy_data["type"], 1) 

            enemy.data = enemy_data

            enemy.base_hitbox = Rect(enemy.spawn_x - enemy.enemy.width / 2,
                                enemy.spawn_y - enemy.enemy.height / 2, 45, 80)
            
            enemies.append(enemy)


def enemy_update(enemy: Enemy):
    global ENEMY_ATTACK_SPEED
    distance = abs(player_mc.player.x - enemy.enemy.x)
    if enemy.invincible:
        enemy.invincible_timer += 1
        if enemy.invincible_timer >= enemy.invincible_duration:
            enemy.invincible = False
            enemy.invincible_timer = 0 
    
    if enemy.state == "idle":
        enemy.counter += 1
        if enemy.counter >= ENEMY_IDLE_SPEED:
            enemy.counter = 0
            enemy.frame = (enemy.frame + 1) % len(enemy.data["sprites"]["idle"])
            enemy.enemy.image = enemy.data["sprites"]["idle"][enemy.frame] 
        
        if distance <= 150 and abs(player_mc.player.y - enemy.enemy.y) <= 30:
            enemy.state = "walk"
            enemy.frame = 0
            enemy.counter = 0
   
    elif enemy.state == "walk":
        enemy.counter += 1
        if enemy.counter >= ENEMY_WALK_SPEED:
            enemy.counter = 0
            enemy.frame = (enemy.frame + 1) % len(enemy.data["sprites"]["walk"])
            enemy.enemy.image = enemy.data["sprites"]["walk"][enemy.frame]
        if player_mc.player.x < enemy.enemy.x:
            enemy.enemy.x -= 1
        elif player_mc.player.x > enemy.enemy.x:
            enemy.enemy.x += 1

        if distance <= 70 and enemy.attack_done and abs(player_mc.player.y - enemy.enemy.y) <= 20: 
            enemy.state = "attack"
            enemy.attack_done = False
            enemy.frame = 0
            enemy.enemy.image = enemy.data["sprites"]["attack"][enemy.frame]
        elif abs(enemy.enemy.x - enemy.spawn_x) >= 100:
            enemy.state = "losted"
            enemy.frame = 0
            enemy.counter = 0
    
    elif enemy.state == "losted":
        enemy.counter += 1
        if enemy.counter >= ENEMY_RETURN_SPEED:
            enemy.counter = 0
            enemy.frame = (enemy.frame + 1) % len(enemy.data["sprites"]["walk"])
            enemy.enemy.image = enemy.data["sprites"]["walk_r"][enemy.frame]

        # retorna até a posição inicial
        if enemy.enemy.x < enemy.spawn_x:
            enemy.enemy.x += 1
        elif enemy.enemy.x > enemy.spawn_x:
            enemy.enemy.x -= 1

        if abs(enemy.enemy.x - enemy.spawn_x) <= 2:
            enemy.enemy.x = enemy.spawn_x
            enemy.state = "idle"
            enemy.frame = 0
            enemy.counter = 0
    
    elif enemy.state == "attack":
        enemy.counter += 1
        if enemy.type == "werewolf":
            ENEMY_ATTACK_SPEED = 30
        if enemy.counter >= ENEMY_ATTACK_SPEED:
            enemy.counter = 0
            enemy.frame += 1
            if enemy.frame < len(enemy.data["sprites"]["attack"]):
                if enemy.frame ==  len(enemy.data["sprites"]["attack"]) - 2:
                    if game_state == "game" and music_on and current_level != "Boss":
                        if enemy.type == "samurai":
                            sounds.sword_slice.play()
                            sounds.sword_slice.set_volume(0.5)
                        else:
                            sounds.bite.play()
                            sounds.bite.set_volume(0.5)

                enemy.enemy.image = enemy.data["sprites"]["attack"][enemy.frame]
            else:
                enemy.frame = 0
                enemy.state = "idle"
                enemy.attack_done = True
   
    elif enemy.state == "dead":
        enemy.counter += 1
        if enemy.counter >= ENEMY_DEAD_SPEED:
            enemy.counter = 0
            enemy.frame += 1
            
            # Troca a imagem do inimigo para o próximo sprite de morte
            if enemy.frame < len(enemy.data["sprites"]["dead_l"]):
                enemy.enemy.image = enemy.data["sprites"]["dead_l"][enemy.frame]
            else:
                # Se a animação terminou, remove o inimigo da lista
                if enemy in enemies:
                    enemies.remove(enemy)
    
    if enemy.health > 0 and enemy.state != "dead" and distance <= 70 and enemy.attack_done:
        enemy.state = "attack"
        enemy.attack_done = False
        enemy.frame = 0
        enemy.enemy.image = enemy.data["sprites"]["attack"][enemy.frame]


def update():
    update_player()
    boss.update(player_mc)

    if current_level != "Boss":
        for enemy in enemies:
            enemy_update(enemy)
        check_collision_damage()
        observer_player_attack()
        observer_enemy_attack()
    else:
        check_damage_collision_on_boss()
        onserver_player_damage_on_boss()
        observer_boss_damage()

    check_level_complete()

def update_player():
    # global index_sprite, run, player_mc.counter, direction, jump_y, player_mc.in_floor, player_mc.state
    global platforms, jump_y, run, speed, speed_attack, last_state, music_on, game_state
    prev_bottom = player_mc.player.y + (player_mc.player.height / 2)
    if(player_mc.player.x < 15):
        player_mc.player.x = 20
    if(player_mc.player.x > 790):
        player_mc.player.x = 790     

    if player_mc.invincible:
        player_mc.invincible_timer += 1
        if player_mc.invincible_timer >= player_mc.invincible_duration:
            player_mc.invincible = False
            player_mc.invincible_timer = 0 

    if player_mc.state == "dead":
        player_mc.counter += 1
        if player_mc.counter >= PLAYER_DEAD_SPEED:
            player_mc.counter = 0
            player_mc.frame += 1
            
            if not player_mc.direction:
                if player_mc.frame < len(dead_sprites):
                    player_mc.player.image = dead_sprites[player_mc.frame]
                else:
                    game_state = "lose"
            else:
                if player_mc.frame < len(dead_sprites_l):
                    player_mc.player.image = dead_sprites_l[player_mc.frame]
                else:
                    game_state = "lose"
        return
   
    if keyboard.d and player_mc.state != "attack":
        player_mc.state = "walk"
        run = True
        player_mc.direction = False    
        player_mc.player.x += 2

        #Ajusta a taxa de atualização para uma sincronização dos sprites
        player_mc.counter += 1
        if player_mc.counter >= PLAYER_RUN_SPEED:
            player_mc.counter = 0
            player_mc.frame = (player_mc.frame + 1) % len(run_sprites)
            player_mc.player.image = run_sprites[player_mc.frame]
    elif keyboard.a and  player_mc.state != "attack":
        player_mc.state = "walk"
        run = True  
        player_mc.direction = True      
        player_mc.player.x -= 2

        player_mc.counter += 1
        if player_mc.counter >= PLAYER_RUN_SPEED:
            player_mc.counter = 0
            player_mc.frame = (player_mc.frame + 1) % len(run_sprites_left)
            player_mc.player.image = run_sprites_left[player_mc.frame]
    
    elif not keyboard.d and not keyboard.a and player_mc.in_floor and player_mc.state != "attack":
        player_mc.state = "idle"

    if keyboard.space and player_mc.in_floor and player_mc.state != "attack":
        player_mc.state = "jump"
        
        if game_state == "game" and music_on:
            sounds.jump_1.play()
            sounds.jump_1.set_volume(0.4)
        jump_y = -17
        player_mc.in_floor = False

    if player_mc.state != "attack":
        jump_y += gravity
        player_mc.player.y += jump_y

    new_bottom = player_mc.player.y + (player_mc.player.height / 2)

    player_mc.in_floor = False

    if new_bottom >= ground_y:
        player_mc.player.y = ground_y - (player_mc.player.height / 2)
        jump_y = 0
        player_mc.in_floor = True

    
    player_mc.player_left = player_mc.player.x - (player_mc.player.width / 2)
    player_mc.player_right = player_mc.player.x + (player_mc.player.width / 2)

    for p in platforms:
        plat_top = p.top
        plat_left = p.left
        plat_right = p.right

        EPS = 3

        if (prev_bottom <= plat_top + EPS and new_bottom >= plat_top - EPS
        and player_mc.player_right > plat_left and player_mc.player_left < plat_right
        and jump_y >= 0):
            player_mc.player.y = plat_top - (player_mc.player.height / 2)
            jump_y = 0
            player_mc.in_floor = True

    if not keyboard.d and not keyboard.a and player_mc.in_floor and player_mc.state != "attack":
        run = False
        player_mc.player.image = "hero" if not player_mc.direction else "hero_left"
        player_mc.frame = 0
        player_mc.counter = 0
        player_mc.state = "idle"
    
    if player_mc.state != last_state:
        if player_mc.state == "walk":
            if game_state == "game" and music_on:
                sounds.run.play(-1)
                sounds.run.set_volume(0.5)  # -1 = tocar em loop enquanto anda
        else:
            sounds.run.stop()
        last_state = player_mc.state
    
    update_hero()
    # enemy_001_update()
    # check_damage()

def update_hero():
    global speed_attack
    
    if player_mc.state == "attack":
        player_mc.counter += 1
        if player_mc.counter >= PLAYER_ATTACK_SPEED:
            player_mc.counter = 0
            player_mc.frame += 1

            if player_mc.frame < len(attack_sprites):
                if not player_mc.direction:
                    player_mc.player.image = attack_sprites[player_mc.frame]
                    if player_mc.player.x <= 20:
                        player_mc.player.x += 40
                    player_mc.player.y -= 10
                else:
                    player_mc.player.image = attack_sprites_l[player_mc.frame]
                    if player_mc.player.x <= 20:
                        player_mc.player.x += 40
                    player_mc.player.y -= 10
                if player_mc.frame == len(attack_sprites) - 1:
                    if game_state == "game" and music_on:
                        sounds.hit_attack.play()
            else:
                player_mc.frame = 0
                player_mc.attack_done = True
                player_mc.state = "idle"
                player_mc.player.image = "hero" if not player_mc.direction else "hero_left"
    else: player_mc.state = "idle"

def handle_game_click(button):

    if button == mouse.LEFT and player_mc.attack_done:
        player_mc.state = "attack"
        player_mc.attack_done = False
        player_mc.frame = 0
        player_mc.player.image = attack_sprites[0] if not player_mc.direction else attack_sprites_l[0]

def observer_player_attack():
    for enemy in enemies:
        if player_mc.state == "attack" and player_mc.frame == 1:
            enemy_hitbox = Rect(enemy.enemy.x - enemy.enemy.width/2,
                            enemy.enemy.y - enemy.enemy.height/2, 
                            enemy.enemy.width, enemy.enemy.height)
            if not player_mc.direction:
                player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2 - 3, 
                                    player_mc.player.y - player_mc.player.height / 2, 
                                    player_mc.player.width + 3, player_mc.player.height)
                
                if player_hitbox.colliderect(enemy_hitbox):
                    enemy.take_damage(player_mc.atk)
            else:
                player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2 - 3, 
                                    player_mc.player.y - player_mc.player.height / 2, 
                                    player_mc.player.width + 3, player_mc.player.height)
        
                if player_hitbox.colliderect(enemy_hitbox):
                    enemy.take_damage(player_mc.atk)
        else:
            if not player_mc.direction:
                player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2 - 3, player_mc.player.y - player_mc.player.height / 2, player_mc.player.width, player_mc.player.height)
            else:
                player_hitbox = Rect(player_mc.player.x - 40, player_mc.player.y - 20, 40, 40)

def observer_enemy_attack():
    for enemy in enemies:

        if enemy.state == "attack" and enemy.frame == len(enemy.data["sprites"]["attack"]) - 1:
            enemy_001_hitbox = Rect(enemy.enemy.x - enemy.enemy.width / 2, 
                                    enemy.enemy.y - enemy.enemy.height / 2, 
                                    enemy.enemy.width, enemy.enemy.height)
            
            player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2, 
                                player_mc.player.y - player_mc.player.height / 2, 
                                player_mc.player.width, player_mc.player.height)
            if enemy_001_hitbox.colliderect(player_hitbox):
                player_mc.take_damage(1)
                

def observer_boss_damage():
    if (boss.state == "attack" or boss.state == "special")and boss.frame == len(boss.animations["attack1"]) - 1:
        enemy_001_hitbox = Rect(boss.x - boss.width / 2, 
                                boss.y - boss.height / 2, 
                                boss.width, boss.height)
        
        player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2, 
                            player_mc.player.y - player_mc.player.height / 2, 
                            player_mc.player.width, player_mc.player.height)
        if enemy_001_hitbox.colliderect(player_hitbox):
            player_mc.take_damage(1)   

def onserver_player_damage_on_boss():
    if player_mc.state == "attack" and player_mc.frame == 1:
        enemy_hitbox = Rect(boss.x - boss.width/2,
                        boss.y - boss.height/2, 
                        boss.width, boss.height)
        if not player_mc.direction:
            player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2 - 3, 
                                player_mc.player.y - player_mc.player.height / 2, 
                                player_mc.player.width + 3, player_mc.player.height)
            
            if player_hitbox.colliderect(enemy_hitbox):
                boss.take_damage(player_mc.atk)
        else:
            player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2 - 3, 
                                player_mc.player.y - player_mc.player.height / 2, 
                                player_mc.player.width + 3, player_mc.player.height)
    
            if player_hitbox.colliderect(enemy_hitbox):
                boss.take_damage(player_mc.atk)
    else:
        if not player_mc.direction:
            player_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2 - 3, player_mc.player.y - player_mc.player.height / 2, player_mc.player.width, player_mc.player.height)
        else:
            player_hitbox = Rect(player_mc.player.x - 40, player_mc.player.y - 20, 40, 40)

def check_damage_collision_on_boss():
    player_base_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2, player_mc.player.y - player_mc.player.height / 2, 
                            player_mc.player.width, player_mc.player.height)
    boss_hitbox = Rect(boss.x - boss.width/2,
                        boss.y - boss.height/2, 
                        boss.width, boss.height)
    if boss_hitbox.colliderect(player_base_hitbox) and player_mc.state != "attack":
        player_mc.take_damage(1)
        

def check_collision_damage():
    for enemy in enemies:
        player_base_hitbox = Rect(player_mc.player.x - player_mc.player.width / 2, player_mc.player.y - player_mc.player.height / 2, 
                            player_mc.player.width, player_mc.player.height)
        if enemy.base_hitbox.colliderect(player_base_hitbox) and player_mc.state != "attack":
          player_mc.take_damage(1)
          

class HudLife:
    hud_x = 0
    hud_y = 0
    image = "hud_life"

    def set_position(self, x, y):
        self.hud_x = x
        self.hud_y = y
    def get_image(self):
        return self.image

level_order = ["level1", "level2", "level3", "level4", "Boss"]
current_level_index = 0


def check_level_complete():
    global game_state
    if current_level == "Boss":
        if boss.health <= 0:
            game_state = "win"
        return
    if len(enemies) == 0 and current_level != "Boss":
        player_mc.player.x = player_mc.spawn_x

        next_level()

def next_level():
    global current_level_index, PLAYER_CURRENT_ATK, PLAYER_CURRENT_MAX_HEALTH
    player_mc.max_health += 1
    player_mc.health = player_mc.max_health
    player_mc.increased_atk(2)
    
    PLAYER_CURRENT_MAX_HEALTH = player_mc.max_health
    PLAYER_CURRENT_ATK = player_mc.atk
    
    current_level_index += 1
    if current_level_index < len(level_order):
        load_level(level_order[current_level_index])


load_level(current_level)

# ESTADOS DO JOGO
game_state = "menu"  # Pode ser "menu" ou "game"
music_on = True

# BOTÕES DO MENU
buttons = {
    "start": Rect((WIDTH//2 - 100, 150), (200, 50)),
    "sound": Rect((WIDTH//2 - 100, 220), (200, 50)),
    "quit": Rect((WIDTH//2 - 100, 290), (200, 50))
}

button_win_lose = {
    "back_to_menu" : Rect((300, 320), (200, 50))
}

def draw_win_lose(background):
    screen.clear()
    screen.blit(background, (0, 0))  # Usa seu background existente
    # screen.draw.text("Voltar ao menu", center=(WIDTH//2, 80), fontsize=50, color="white")

    # Logica de botões
    for key, rect in button_win_lose.items():
        screen.draw.filled_rect(rect, "red")
        screen.draw.rect(rect, "blue")

    screen.draw.text("Voltar ao Menu", center=button_win_lose["back_to_menu"].center, fontsize=30, color="black")
    

#Função que desenha o Menu Principal
def draw_menu():
    screen.clear()
    screen.blit("forest_background", (0, 0))  # Usa seu background existente
    screen.draw.text("MENU PRINCIPAL", center=(WIDTH//2, 80), fontsize=50, color="white")

    # Logica de botões
    for key, rect in buttons.items():
        screen.draw.filled_rect(rect, "gray")
        screen.draw.rect(rect, "black")

    screen.draw.text("Começar o Jogo", center=buttons["start"].center, fontsize=30, color="black")
    screen.draw.text(f"Música: {'Ligada' if music_on else 'Desligada'}", center=buttons["sound"].center, fontsize=30, color="black")
    screen.draw.text("Sair", center=buttons["quit"].center, fontsize=30, color="black")


def on_mouse_down(pos, button):
    global game_state, music_on

    if game_state == "menu":
        if buttons["start"].collidepoint(pos):
            print("Iniciando jogo...")
            game_state = "game"
            # opcional: começar música ou efeitos
        elif buttons["sound"].collidepoint(pos):
            music_on = not music_on
            if music_on:
                print("Música ligada")
            else:
                print("Música desligada")
        elif buttons["quit"].collidepoint(pos):
            quit()
    elif game_state == "lose":
        if button_win_lose["back_to_menu"].collidepoint(pos):
            game_state = "menu"
            reset_lose()
    elif game_state == "win":
        if button_win_lose["back_to_menu"].collidepoint(pos):
            game_state = "menu"
            reset_win()
    

    else:
        # Aqui você chama sua lógica normal do jogo
        handle_game_click(button)


def reset_lose():
    global player_mc, boss, current_level, current_level_index, game_state
    
    player_mc = Player(PLAYER_CURRENT_MAX_HEALTH)
    player_mc.atk = PLAYER_CURRENT_ATK
    boss = Boss((400, 250))
    load_level(current_level)

def reset_win():
    global player_mc, boss, current_level, current_level_index, game_state

    player_mc = Player(3)
    boss = Boss((400, 250))
    load_level("level1")

class Boss(Actor):
    def __init__(self, pos):
        super().__init__('boss_idle', pos)
        self.max_health = 100
        self.health = self.max_health
        self.speed = 100
        self.spawn_x = self.x
        self.spawn_y = self.y
        self.state = 'idle'
        self.counter = 0  
        self.frame = 0
        self.invincible_timer = 0
        self.anim_timer = 0
        self.hp = 100
        self.attack_range = 100
        self.move_range = 300
        self.attack_done =  True
        self.invincible = False
        # dicionário com animações
        self.animations = {
            'walk': ['boss_walk_1', 'boss_walk_2', 'boss_walk_3'],
            'walk_l': ['boss_walk_1_l', 'boss_walk_2_l', 'boss_walk_3_l'],
            'attack1': ['boss_atk_1', 'boss_atk_2', 'boss_atk_3_n'],
            'attack1_l': ['boss_atk_1_l', 'boss_atk_2_l', 'boss_atk_3_n'],
            'attack2': ['boss_attack_001_1', 'boss_attack_001_2', 'boss_attack_001_3'],
            'idle': ['boss_idle', 'boss_idle_l'],
        }

    def take_damage(self, amount):
        if not self.invincible:
            self.health = self.health - amount
            self.invincible = True
            self.invincible_timer = 0
        if self.health <= 0:
            self.state = "dead"

    def update(self, player: Player):
        distance = abs(player.player.x - self.x)
        global music_on, game_state
        
        # if distance < self.attack_range:
        #     self.state = random.choice(['attack1_l', 'attack2'])
        # elif distance < self.move_range:
        #     self.state = 'walk'

        if self.state == 'idle':
            self.counter += 1
            if self.counter >= 70:
                self.counter = 0
                self.frame = (self.frame + 1) % len(self.animations["idle"])
                self.image = self.animations["idle"][self.frame]

            if distance <= 220:
                self.state = "walk"
                self.frame = 0
                self.counter = 0
        elif self.state == "walk":
            self.counter += 1
            if self.counter >= 75:
                self.counter = 0
                self.frame = (self.frame + 1) % len(self.animations["walk_l"])
            if player_mc.player.x < self.x:
                self.image = self.animations["walk_l"][self.frame]
                self.x -= 1
            elif player_mc.player.x > self.x:
                self.image = self.animations["walk"][self.frame]
                self.x += 1

            if distance <= 90 and self.attack_done:
                self.state = random.choice(['attack', 'special'])
                self.attack_done = False
                self.frame = 0
                self.image = self.animations["idle"][self.frame]
        elif self.state == 'attack':
            if self.frame == len(self.animations["attack1"]) - 1:
                if game_state == "game" and music_on and current_level == "Boss":
                    sounds.sword_hit.play()
                    sounds.sword_hit.set_volume(0.5)
            self.counter += 1
            if self.counter >= 60:
                self.counter = 0
                self.frame += 1
                if self.frame < len(self.animations["attack1"]):
                    if self.x < player.player.x:
                       self.image = self.animations["attack1"][self.frame]
                    else:
                        self.image = self.animations["attack1_l"][self.frame]
                else:
                    self.frame = 0
                    self.state = "idle"
                    self.attack_done = True
        elif  self.state == 'special':
            if self.frame == len(self.animations["attack2"]) - 1:
                if game_state == "game" and music_on and current_level == "Boss":
                    sounds.explosion.play()
                    sounds.explosion.set_volume(0.6)
            self.counter += 1
            if self.counter >= 70:
                self.counter = 0
                self.frame += 1
                if self.frame < len(self.animations["attack2"]):
                    self.image = self.animations["attack2"][self.frame]
                else:
                    self.frame = 0
                    self.state = "idle"
                    self.attack_done = True

    # def animate(self):
    #     self.anim_timer += 1
    #     if self.anim_timer % 10 == 0:
    #         self.frame = (self.frame + 1) % len(self.animations[self.state])
    #         self.image = self.animations[self.state][self.frame]


boss = Boss((400, 250))

sounds.epic_battle.play(-1)
sounds.epic_battle.set_volume(0.8)
def draw():
    if game_state == "menu":
        draw_menu()
    elif game_state == "lose":
        draw_win_lose("lose")
    elif game_state == "win":
        draw_win_lose("you_win")
    elif game_state == "game":
        draw_game()


def draw_game():
    global platforms, enemies, current_level, game_state

    life_bar = HudLife()
    life_bar.set_position(10, 10)

    screen.clear()

    screen.blit(levels[current_level]["background"], (0, 0))

    for p in platforms:
        screen.draw.filled_rect(p, "green")

    if current_level != "Boss":

        for e in enemies:
            e.draw()
    else:
        if boss.state != "dead":
            boss.draw()
        
    player_mc.player.draw()

    screen.blit(life_bar.get_image(), (life_bar.hud_x, life_bar.hud_y))

    for i in range(player_mc.health):
        pos_x = life_bar.hud_x + 55 + i * 20
        pos_y = life_bar.hud_y + 20
        screen.blit("life_sprite", (pos_x, pos_y))

pgzrun.go()