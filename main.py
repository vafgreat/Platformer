import pygame as pg
from animation_scripts import *

pg.init()
pg.font.init()
clock = pg.time.Clock()
FPS = 60

# SCREEN SETTINGS
SCREEN_HEIGHT = 1000
SCREEN_WIDTH = 1600
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

font = pg.font.SysFont("arial", 32, True, True)

# SOUNDS
pg.mixer.init()
soldier_attack_sound = pg.mixer.Sound("sounds/sword_attack.mp3")
soldier_range_attack_sound = pg.mixer.Sound("sounds/range_attack.mp3")
orc_attack_sound = pg.mixer.Sound("sounds/axe_swing.mp3")
background_music_mix = [pg.mixer.Sound("sounds/backgroud_music_0.mp3")]

# SOLDIER ANIMATIONS
soldier_animation_dict = {0: soldier_idle, 1: soldier_walk, 2: soldier_attack_01,
                          3: soldier_range_attack, 4: soldier_death}
orc_animation_dict = {0: orc_idle, 1: orc_walk, 2: orc_attack, 3: None, 4: orc_death}

heart_image = pg.transform.scale(pg.image.load("images/heart.png"), (25, 25)).convert_alpha()


# VARIABLES
hero_speed = 8
orc_speed = 1.5
jump_power = 12
arrow_speed = 20
gravity = 5

# DEBUG
rectangles_visible = False


class Mob(pg.sprite.Sprite):
    def __init__(self, image, pos, animation_dict, lower_rect_pos):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(center=pos)

        self.hit_box = pg.Surface((30, 50))
        self.hit_box.fill("blue")
        self.hit_box.set_alpha(60)
        self.hit_box_rect = self.hit_box.get_rect(center=(self.rect.x, self.rect.y))
        self.lower_rect_image = pg.Surface((30, 5))
        self.lower_rect_image.fill((15, 15, 15))
        self.lower_rect_image.set_alpha(15)
        self.lower_rect_pos = lower_rect_pos
        self.lower_rect = self.lower_rect_image.get_rect(center=(self.rect.x, self.rect.y))
        self.attack_rect_image = pg.Surface((50, 60))
        self.attack_rect_image.fill("gold")
        self.attack_rect_image.set_alpha(70)
        self.attack_rect = self.attack_rect_image.get_rect(center=pos)

        self.hp = 5
        self.speed_x = 0
        self.speed_y = 0
        self.grounded = False
        self.attacking = False
        self.melee_attacking = False
        self.alive = True

        self.looking_left = False

        self.animation_state = 0
        self.animation_dict = animation_dict
        self.animation_timer = 0
        self.animation_time = 27        # ANIMATION DURATION

    def animation(self):
        if self.animation_timer >= self.animation_time - 1:
            self.animation_timer = 0
            self.attacking, self.melee_attacking = False, False
        current_animation = self.animation_dict[self.animation_state]
        self.image = pg.transform.flip(current_animation[int(self.animation_timer//(self.animation_time/len(current_animation)))], self.looking_left, False)

    def update(self, *args, **kwargs):
        self.add_update()
        screen.blit(self.image, self.rect)
        if rectangles_visible:          # DEBUG HIT_BOXES
            screen.blit(self.lower_rect_image, self.lower_rect)
            screen.blit(self.hit_box, self.hit_box_rect)
            screen.blit(self.attack_rect_image, self.attack_rect)
        # RECTANGLES CALCULATION
        self.lower_rect.x, self.lower_rect.y = self.rect.x + self.lower_rect_pos[0], self.rect.y + self.lower_rect_pos[1]
        self.hit_box_rect.x, self.hit_box_rect.y = self.rect.x + self.lower_rect_pos[0], self.rect.y + self.lower_rect_pos[1] - 50
        self.attack_rect.x, self.attack_rect.y = self.rect.x + 125 + 30 - 60 * self.looking_left, self.rect.y + self.lower_rect_pos[1] - 50

        self.animation_timer += 1
        self.animation()
        self.collision()
        self.controls()
        self.movement()
        self.gravity()
        self.get_hurt()
        self.death()

    def add_update(self):
        pass

    def death(self):
        if self.hp <= 0:
            self.hp = 0
            self.animation_state = 4
            self.alive = False
            self.attacking, self.melee_attacking = False, False
            self.speed_x = 0
        if self.alive is False and self.animation_timer >= self.animation_time - 2:
            self.kill()

    def controls(self):
        pass

    def get_hurt(self):
        pass

    def collision(self):
        if self.lower_rect.collidelist([o.rect for o in objects]) != -1:
            self.grounded = True
        else:
            self.grounded = False
        if self.grounded is True: self.speed_y = 0

    def movement(self):
        self.rect.x += self.speed_x
        self.rect.y -= self.speed_y
        if self.speed_x == 0 and self.attacking is False:
            self.animation_state = 0
        if self.speed_x != 0 and self.attacking is False:
            self.animation_state = 1

    def gravity(self):
        if self.grounded is False:
            self.speed_y -= gravity/10


class Hero(Mob):
    def __init__(self, image, pos, animation_dict, lower_rect_pos):
        super().__init__(image, pos, animation_dict, lower_rect_pos)
        self.speed_x = 0
        self.speed_y = 0

    def controls(self):
        if self.speed_x > 0: self.looking_left = False
        if self.speed_x < 0: self.looking_left = True
        for event in events:
            if event.type == pg.KEYDOWN:
                # RUNNING
                if event.key == pg.K_RIGHT:
                    self.speed_x += hero_speed
                    self.looking_left = False
                if event.key == pg.K_LEFT:
                    self.speed_x -= hero_speed
                    self.looking_left = True
                # JUMPING
                if event.key == pg.K_SPACE and self.grounded is True:
                    self.grounded = False
                    self.speed_y = jump_power
                # ATTACKING
                if event.key == pg.K_f and self.attacking is False:
                    self.animation_state = 2
                    self.attacking, self.melee_attacking = True, True
                    soldier_attack_sound.play()
                    self.animation_timer = 0

                # SHOOTING
                if event.key == pg.K_v and self.attacking is False:
                    self.animation_state = 3
                    self.attacking = True
                    arrows.add(Projectile((self.rect.x + 110 + 10 - 20*self.looking_left , self.rect.y+150), self.looking_left))
                    soldier_range_attack_sound.play()
                    self.animation_timer = 0
            if event.type == pg.KEYUP:
                # STOPPING
                if event.key == pg.K_RIGHT:
                    self.speed_x -= hero_speed
                if event.key == pg.K_LEFT:
                    self.speed_x += hero_speed
        if self.melee_attacking and self.animation_timer == self.animation_time - 10:        # HIT READ
            en = self.attack_rect.collidelist([e.hit_box_rect for e in enemies])
            if self.attack_rect.collidelist([e.hit_box_rect for e in enemies]) != -1:
                for i in range(len([e for e in enemies])):
                    if i == en:
                        [e for e in enemies][i].hp -= 2
                        if [e for e in enemies][i].hp <= 0: [e for e in enemies][i].animation_timer = 0


class Orc(Mob):
    def __init__(self, image, pos, animation_dict, lower_rect_pos=(140, 168), orc_speed=orc_speed):
        super().__init__(image, pos, animation_dict, lower_rect_pos)
        self.hp = 5
        self.speed = orc_speed

        self.animation_time = 70

        self.health_bar = pg.surface.Surface((20*self.hp, 5))
        self.health_bar.fill("red")
        self.health_bar_rect = self.health_bar.get_rect(center=(self.rect.centerx, self.rect.centery-45))

        self.vision_range = pg.surface.Surface((300, 100))
        self.vision_range.fill("purple")
        self.vision_range.set_alpha(40)
        self.vision_range_rect = self.vision_range.get_rect(center=(self.rect.centerx-155, self.rect.centery - 45))

    def add_update(self):
        if self.hp > 0:
            self.health_bar = pg.surface.Surface((20*self.hp, 5))
            self.health_bar.fill("red")
            screen.blit(self.health_bar, self.health_bar_rect)
        self.health_bar_rect.x, self.health_bar_rect.y = self.rect.centerx - 45, self.rect.centery-45
        self.vision_range_rect.x, self.vision_range_rect.y = self.rect.centerx - 140, self.rect.centery - 45
        if rectangles_visible: screen.blit(self.vision_range, self.vision_range_rect)

        self.player_detection()
        self.attack_player()

    def get_hurt(self):
        if self.hp < 0: self.hp = 0
        ar = self.hit_box_rect.collidelist([a.hit_box_rect for a in arrows])
        if self.hit_box_rect.collidelist([a.hit_box_rect for a in arrows]) != -1:
            self.hp -= 1
            if self.hp <= 0: self.animation_timer = 0
            for i in range(len([a for a in arrows])):
                if i == ar:
                    [a for a in arrows][i].kill()

    def player_detection(self):
        if self.vision_range_rect.colliderect(hero.hit_box_rect) and self.alive and self.attacking is False:
            print("HERO DETECTED")
            dist = (self.rect.centerx-hero.rect.centerx)
            if dist < 0:
                self.speed_x = self.speed
                self.looking_left = False
            elif dist > 0:
                self.speed_x = (-1.2)*self.speed
                self.looking_left = True
        else:
            self.speed_x = 0

    def attack_player(self):
        if self.attack_rect.colliderect(hero.hit_box_rect) and self.alive and self.attacking is False:
            self.animation_timer = 0
            self.attacking = True
            self.animation_state = 2
            orc_attack_sound.play()
        if self.attacking and self.animation_timer == self.animation_time - 24:  # HIT READ
            if self.attack_rect.colliderect(hero.hit_box_rect):
                hero.hp -= 2
                print("GOTCHA!!")




class Projectile(pg.sprite.Sprite):
    def __init__(self, pos, looking_left):
        super().__init__()
        self.image = pg.transform.flip(pg.transform.scale(pg.image.load("images/arrow.png"), (150, 120)),
                                       looking_left, False)
        self.rect = self.image.get_rect(center=pos)
        self.hit_box = pg.Surface((10, 5))
        self.hit_box.fill("blue")
        self.hit_box_rect = self.hit_box.get_rect(center=(self.rect.x, self.rect.y))

        self.looking_left = looking_left
        self.speed = arrow_speed - 2*arrow_speed*self.looking_left

    def update(self, *args, **kwargs):
        screen.blit(self.image, self.rect)
        if rectangles_visible: screen.blit(self.hit_box, self.hit_box_rect)
        self.hit_box_rect.x, self.hit_box_rect.y = self.rect.x + 80, self.rect.y + 60

        self.rect.x += self.speed
        if self.rect.x > 3000 or self.rect.y < -3000:
            self.kill()


class Object(pg.sprite.Sprite):
    def __init__(self, width, height, color, pos):
        super().__init__()
        self.image = pg.Surface((width, height))
        self.image.fill(color=color)
        self.rect = self.image.get_rect(center=pos)

    def update(self, *args, **kwargs):
        screen.blit(self.image, self.rect)


class UI:
    pass


class UserInterfaceInstance(pg.sprite.Sprite):
    def __init__(self, image, pos, data, color):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(center=pos)
        self.color = color
        self.data = data
        self.data_text = font.render(f"{hero.hp}", True, self.color)

    def update(self):
        self.data_text = font.render(f"{hero.hp}", True, self.color)
        screen.blit(self.image, self.rect)
        if self.data:
            screen.blit(self.data_text, self.rect.center)


hero = Hero(image=upload("animation/soldier_walk_animation/soldier-walk00.png"), pos=(500, 500),
            animation_dict=soldier_animation_dict, lower_rect_pos=(140, 168))

hero_hp = UserInterfaceInstance(heart_image, (100, 100), hero.hp, "black")

objects = pg.sprite.Group()
obj_1 = Object(200, 8, "green", (500, 700))
obj_2 = Object(200, 8, "green", (800, 700))
obj_3 = Object(200, 8, "green", (1050, 650))
obj_4 = Object(200, 8, "green", (1250, 650))
obj_5 = Object(1800, 20, "red", (800, 800))
obj_6 = Object(200, 8, "green", (200, 650))
obj_7 = Object(200, 8, "green", (300, 500))
obj_8 = Object(200, 8, "green", (800, 500))
obj_9 = Object(200, 8, "green", (1050, 375))
obj_10 = Object(200, 8, "green", (1250, 320))
obj_11 = Object(1000, 20, "green", (800, 200))
obj_12 = Object(200, 8, "green", (200, 650))

objects.add(obj_1, obj_2, obj_3, obj_4, obj_5, obj_6,
            obj_7, obj_8, obj_9, obj_10, obj_11, obj_12)

arrows = pg.sprite.Group()
enemies = pg.sprite.Group()
orc_image = upload("animation/orc_idle/orc-idle00.png")
enemies.add(Orc(orc_image, (800, 700), orc_animation_dict),Orc(orc_image, (800, 500), orc_animation_dict),
            Orc(orc_image, (1000, 500), orc_animation_dict), Orc(orc_image, (1200, 500), orc_animation_dict),
            Orc(orc_image, (1000, 200), orc_animation_dict), Orc(orc_image, (1000, 700), orc_animation_dict),
            Orc(orc_image, (400, 700), orc_animation_dict), Orc(orc_image, (400, 100), orc_animation_dict),
            )

background_music_mix[0].set_volume(0.5)
background_music_mix[0].play(50)

while True:
    screen.fill("white")
    events = pg.event.get()
    for event in events:
        if event.type == pg.QUIT:
            pg.quit()
            exit()
        if event.type == pg.KEYDOWN and event.key == pg.K_h:
            rectangles_visible = not rectangles_visible

    for obj in objects:
        obj.update()
    for enemy in enemies:
        enemy.update()
    for arrow in arrows:
        arrow.update()
    hero.update()
    hero_hp.update()
    clock.tick(FPS)
    pg.display.update()
