#呛一下你lol
print("已\n更\n新\n!")

#import
import pgzero.game
#插入
pgzero.game.DEFAULT_ICON = None

import pgzrun
import random
import tkinter as tk
from pgzero.actor import Actor
from pgzero.builtins import sounds, keyboard
import pygame
from pgzero.builtins import sounds, keyboard, mouse

#开始菜单状态
start = False

#开始菜单素材
stbt = Actor("start_bt1", (65, 240))

#窗口设置
WIDTH = 480
HEIGHT = 360
TITLE = "贪吃Hornet(贵贵制造)"

#all the 素材（开始游戏后）
playerr = Actor("player0", (400, -200))
board1 = Actor("board1", (130, 260))
board2 = Actor("board2", (290, 180))
board2_1 = Actor("board21", (140, 200))
board3_1 = Actor("board31", (300, 220))
board3_2 = Actor("board32", (230, 170))
board3_3 = Actor("board33", (100, 130))
apple = Actor("apple", (random.randint(35, 435), random.randint(30, 300)))
uwin = Actor("uwin", (240, 170))

#动画变量
frame_time = 8
frame_photo = 0
frame_count = 0

#关卡
level = 1
maked_level = 3

#苹果变量
hma = 0
goal = 10

#重力变量
gravity = 0.2
yyy = 0
fall = False

#播放音乐
sounds.hajimi1.play(-1)

#绘画
def draw():
    global start, level
    screen.clear()

    # 如果没开始 -> 显示菜单
    if not start:
        screen.blit("menu", (0, 0))
        stbt.draw()
        return

    # 否则是游戏画面
    if level > maked_level:
        screen.blit("updating", (0, 0))

    # 第一关
    if level == 1:
        screen.blit("back round1", (0, 0))
        playerr.draw()
        screen.draw.text(f"you already get {hma} rosary !", (30, 30), color="red")
        screen.draw.text("goal: 10 rosary", (240, 30), color="black")
        board2.draw()
        board1.draw()

    # 第二关
    if level == 2:
        screen.blit("back round2", (0, 0))
        playerr.draw()
        screen.draw.text(f"you already get {hma} rosary !", (30, 30), color="red")
        screen.draw.text("goal: 30 rosary", (240, 30), color="blue")
        board2_1.draw()

    # 第三关
    if level == 3:
        screen.blit("back round3", (0, 0))
        playerr.draw()
        board3_1.draw()
        board3_2.draw()
        board3_3.draw()
        screen.draw.text(f"you already get {hma} rosary !", (30, 30), color="red")
        screen.draw.text(f"goal: {goal} rosary", (240, 30), color="blue")

    apple.draw()

troll = 0

def update():
    global troll, start

    # 如果还没开始游戏，就只检测鼠标悬停
    if not start:
        mouse_pos = pygame.mouse.get_pos()
        if stbt.collidepoint(mouse_pos):
            stbt.image = "start_bt2"
        else:
            stbt.image = "start_bt1"
        return  # 不更新游戏逻辑

    # 以下是游戏逻辑 ↓↓↓

    if keyboard.escape:
        troll = 1
    if troll == 1:
        playerr.angle += 100
        playerr.scale = 19000

    global fall, yyy
    if yyy > 0:
        fall = False
    else:
        fall = True

    global frame_time, frame_count, frame_photo, gravity, hma, level, goal
    frame_count += 1
    if frame_count >= frame_time:
        frame_count = 0
        frame_photo = (frame_photo + 1) % 4

    #过关逻辑   
    if hma >= goal:
        goal += 20
        hma = 0
        level += 1

    #第一关逻辑
    if level == 1:
        goal = 10
        if playerr.colliderect(board1) and not fall:
            yyy = 0
            playerr.y = board1.y - 34
        if playerr.colliderect(board2) and not fall:
            yyy = 0
            playerr.y = board2.y - 34
        if playerr.colliderect(apple):
            apple.x = random.randint(35, 435)
            apple.y = random.randint(30, 300)
            hma += 1
        if playerr.y >= 300:
            yyy = 0
            playerr.y = 300
        if keyboard.left or keyboard.a:
            playerr.x -= 4
            playerr.image = f"player_left{frame_photo}"
        else:
            playerr.image = "player0"
        if keyboard.right or keyboard.D:
            playerr.x += 4
            playerr.image = f"player_right{frame_photo}"
        if (keyboard.up or keyboard.w) and yyy == 0:
            yyy = -6
            playerr.y += yyy
            sounds.mambo.play()
        if keyboard.l:
            playerr.angle += 10

    #第二关逻辑        
    if level == 2:
        if playerr.y >= 320:
            playerr.y = 320
            yyy = 0
        if playerr.colliderect(apple):
            apple.x = random.randint(35, 435)
            apple.y = random.randint(30, 300)
            hma += 1
        if playerr.colliderect(board2_1) and not fall:
            playerr.y = board2_1.y - 35
            yyy = 0
        if keyboard.left or keyboard.a:
            playerr.x -= 4
            playerr.image = f"player_left{frame_photo}"
        else:
            playerr.image = "player0"
        if keyboard.right or keyboard.D:
            playerr.x += 4
            playerr.image = f"player_right{frame_photo}"
        if (keyboard.up or keyboard.w) and yyy == 0:
            yyy = -8
            playerr.y += yyy
            sounds.mambo.play()

    #第三关逻辑
    if level == 3:
        if playerr.y > 269:
            playerr.y = 269
            yyy = 0
        if playerr.colliderect(apple):
            apple.x = random.randint(35, 435)
            apple.y = random.randint(30, 300)
            hma += 1
        if playerr.colliderect(board3_1) and not fall:
            yyy = 0
            playerr.y = board3_1.y - 34
        if playerr.colliderect(board3_2) and not fall:
            yyy = 0
            playerr.y = board3_2.y - 34
        if playerr.colliderect(board3_3) and not fall:
            yyy = 0
            playerr.y = board3_3.y - 34
        if keyboard.left or keyboard.a:
            playerr.x -= 4
            playerr.image = f"player_left{frame_photo}"
        else:
            playerr.image = "player0"
        if keyboard.right or keyboard.D:
            playerr.x += 4
            playerr.image = f"player_right{frame_photo}"
        if (keyboard.up or keyboard.w) and yyy == 0:
            yyy = -5
            playerr.y += yyy
            sounds.mambo.play()

    yyy += gravity
    playerr.y += yyy

    if playerr.x >= 445:
        playerr.x = 444
    if playerr.x <= 35:
        playerr.x = 36


# ✅ 正确的鼠标点击事件函数，放在最外面！
def on_mouse_down(pos):
    global start
    if not start and stbt.collidepoint(pos):
        start = True
        sounds.mambo.play()

#运行
pgzrun.go()
