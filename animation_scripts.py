import pygame as pg

screen = pg.display.set_mode((1400, 1000))
clock = pg.time.Clock()


def upload(file):
    return pg.transform.scale_by(pg.image.load(file), 3).convert_alpha()


soldier_idle = [upload("animation/soldier_idle/soldier-idle00.png"), upload(
    "animation/soldier_idle/soldier-idle01.png"),
                upload("animation/soldier_idle/soldier-idle02.png"), upload(
        "animation/soldier_idle/soldier-idle03.png"),
                upload("animation/soldier_idle/soldier-idle04.png"), upload(
        "animation/soldier_idle/soldier-idle05.png")]

soldier_walk = [upload("animation/soldier_walk_animation/soldier-walk00.png"), upload(
    "animation/soldier_walk_animation/soldier-walk01.png"),
                upload("animation/soldier_walk_animation/soldier-walk02.png"), upload(
        "animation/soldier_walk_animation/soldier-walk03.png"),
                upload("animation/soldier_walk_animation/soldier-walk04.png"), upload(
        "animation/soldier_walk_animation/soldier-walk05.png"),
                upload("animation/soldier_walk_animation/soldier-walk06.png"), upload(
        "animation/soldier_walk_animation/soldier-walk07.png"), ]
# for i in range(len(soldier_walk)):
#     soldier_walk[i] = (pg.transform.scale_by(soldier_walk[i], 3))

soldier_attack_01 = [upload("animation/soldier_attack_01/soldier-attack-01_00.png"),
                     upload("animation/soldier_attack_01/soldier-attack-01_01.png"),
                     upload("animation/soldier_attack_01/soldier-attack-01_02.png"),
                     upload("animation/soldier_attack_01/soldier-attack-01_03.png"),
                     upload("animation/soldier_attack_01/soldier-attack-01_04.png"),
                     upload("animation/soldier_attack_01/soldier-attack-01_05.png"), ]
soldier_range_attack = [upload("animation/soldier_range_attack/soldier-range-attack00.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack01.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack02.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack03.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack04.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack05.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack06.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack07.png"),
                        upload("animation/soldier_range_attack/soldier-range-attack08.png"),]
soldier_death = [upload("animation/soldier_death/soldier-death00.png"), upload("animation/soldier_death/soldier-death01.png"),
             upload("animation/soldier_death/soldier-death02.png"), upload("animation/soldier_death/soldier-death03.png"),]
orc_idle = [upload("animation/orc_idle/orc-idle00.png"), upload("animation/orc_idle/orc-idle01.png"),
            upload("animation/orc_idle/orc-idle02.png"), upload("animation/orc_idle/orc-idle03.png"),
            upload("animation/orc_idle/orc-idle04.png"), upload("animation/orc_idle/orc-idle05.png"),]
orc_attack = [upload("animation/orc_attack_01/orc-attack00.png"), upload("animation/orc_attack_01/orc-attack01.png"),
              upload("animation/orc_attack_01/orc-attack02.png"), upload("animation/orc_attack_01/orc-attack03.png"),
              upload("animation/orc_attack_01/orc-attack04.png"), upload("animation/orc_attack_01/orc-attack05.png"),]
orc_death = [upload("animation/orc_death/orc-death00.png"), upload("animation/orc_death/orc-death01.png"),
             upload("animation/orc_death/orc-death02.png"), upload("animation/orc_death/orc-death03.png"),]
orc_walk = [upload("animation/orc_walk/orc-walk00.png"), upload("animation/orc_walk/orc-walk01.png"),
            upload("animation/orc_walk/orc-walk02.png"), upload("animation/orc_walk/orc-walk03.png"),
            upload("animation/orc_walk/orc-walk04.png"), upload("animation/orc_walk/orc-walk05.png"),
            upload("animation/orc_walk/orc-walk06.png"), upload("animation/orc_walk/orc-walk07.png")]


# for i in range(len(soldier_attack_01)):
#     soldier_attack_01[i] = (pg.transform.scale_by(soldier_attack_01[i], 3))

# def animation(images_array, pos, timer, time):
#     screen.blit(images_array[int(timer//(time/len(images_array)))], pos)


hero = pg.sprite.Sprite()
# hero.image = upload("animation/soldier_walk_animation/soldier-walk00.png")
# hero.rect = hero.image.get_rect()

time = 30
timer = 0

state_number = 0
state = ["walk", "attack_01"]

# while True:
#     screen.fill("white")
#
#     for event in pg.event.get():
#         if event.type == pg.QUIT:
#             pg.quit()
#             exit()
#         if event.type == pg.KEYDOWN:
#             if event.key == pg.K_SPACE:
#                 timer = 0
#                 state_number = 1
#     # screen.blit(hero.image, (200, 200))
#     if state_number == 0:
#         animation(soldier_walk, (0, 0), timer, time)
#     elif state_number == 1:
#         animation(soldier_attack_01, (0, 0), timer, time)
#
#
#     timer += 1
#     if timer > time - 1:
#         timer = 0
#         state_number = 0
#     clock.tick(60)
#     pg.display.update()
