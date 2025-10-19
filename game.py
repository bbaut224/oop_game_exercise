import tkinter as tk
import random
from oop_classes import Player, SlimeEnemy, BatEnemy, GolemEnemy, HealPowerUp, ManaPowerUp, SpeedPowerUp

# Проверяем классы
try:
    p = Player("Hero", hp=100, mana=50, speed=10)
    enemies = [SlimeEnemy("Slime", 30, 0, 5),
               BatEnemy("Bat", 20, 0, 10),
               GolemEnemy("Golem", 50, 0, 15)]
    powerups = [HealPowerUp(20), ManaPowerUp(15), SpeedPowerUp(3)]
except Exception as e:
    print("❌ Ошибка в oop_classes.py:", e)
    exit()

print("✅ Классы найдены, запускаем игру!\n")

root = tk.Tk()
root.title("Мини-игра: ООП проверка")
root.geometry("600x400")

canvas = tk.Canvas(root, bg="#aee1f9", width=600, height=400)
canvas.pack()

# Игрок
player_shape = canvas.create_oval(280, 180, 320, 220, fill="green")
player_text = canvas.create_text(300, 20, text=f"{p.name} ❤️ {p.hp} 🔮 {p.mana}", font=("Arial", 12))

# Враги и бонусы
enemy_shapes = []
for e in enemies:
    x, y = random.randint(50, 550), random.randint(80, 350)
    shape = canvas.create_oval(x, y, x+30, y+30, fill="red")
    enemy_shapes.append((shape, e))

powerup_shapes = []
for pu in powerups:
    x, y = random.randint(50, 550), random.randint(80, 350)
    shape = canvas.create_rectangle(x, y, x+20, y+20, fill="yellow")
    powerup_shapes.append((shape, pu))

def update_ui():
    canvas.itemconfig(player_text, text=f"{p.name} ❤️ {p.hp} 🔮 {p.mana} 🏃 {p.speed}")
    if not p.is_alive():
        canvas.itemconfig(player_text, text=f"{p.name} 💀")

def move(dx, dy):
    canvas.move(player_shape, dx, dy)
    check_collisions()
    update_ui()

def key_press(event):
    if event.keysym == "Up": move(0, -p.speed)
    elif event.keysym == "Down": move(0, p.speed)
    elif event.keysym == "Left": move(-p.speed, 0)
    elif event.keysym == "Right": move(p.speed, 0)

def check_collisions():
    px1, py1, px2, py2 = canvas.coords(player_shape)

    # Проверка врагов
    for shape, enemy in enemy_shapes:
        x1, y1, x2, y2 = canvas.coords(shape)
        if (x1 < px2 and x2 > px1 and y1 < py2 and y2 > py1):
            enemy.attack(p)
            update_ui()

    # Проверка бонусов
    for shape, pu in powerup_shapes.copy():
        x1, y1, x2, y2 = canvas.coords(shape)
        if (x1 < px2 and x2 > px1 and y1 < py2 and y2 > py1):
            pu.apply(p)
            canvas.delete(shape)
            powerup_shapes.remove((shape, pu))
            update_ui()

root.bind("<KeyPress>", key_press)
root.mainloop()
