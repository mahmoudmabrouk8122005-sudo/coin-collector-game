import tkinter as tk
import random

WIDTH, HEIGHT = 600, 400
root = tk.Tk()
root.title("Coin Collector")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#14141e")
canvas.pack()

player = canvas.create_rectangle(300, 200, 330, 230, fill="#3278ff")
coin = canvas.create_oval(100, 100, 120, 120, fill="#ffdc00")
enemy = canvas.create_rectangle(50, 50, 80, 80, fill="#e62828")
score_text = canvas.create_text(10, 10, anchor="nw", text="Score: 0",
                                fill="white", font=("Arial", 18))

state = {"score": 0, "dx": 3, "dy": 3, "over": False}
keys = set()

root.bind("<KeyPress>", lambda e: keys.add(e.keysym))
root.bind("<KeyRelease>", lambda e: keys.discard(e.keysym))

def touching(a, b):
    ax1, ay1, ax2, ay2 = canvas.coords(a)
    bx1, by1, bx2, by2 = canvas.coords(b)
    return ax1 < bx2 and ax2 > bx1 and ay1 < by2 and ay2 > by1

def move_coin():
    x = random.randint(0, WIDTH - 20)
    y = random.randint(40, HEIGHT - 20)
    canvas.coords(coin, x, y, x + 20, y + 20)

def update():
    if not state["over"]:
        x1, y1, x2, y2 = canvas.coords(player)
        if "Left" in keys and x1 > 0:
            canvas.move(player, -5, 0)
        if "Right" in keys and x2 < WIDTH:
            canvas.move(player, 5, 0)
        if "Up" in keys and y1 > 0:
            canvas.move(player, 0, -5)
        if "Down" in keys and y2 < HEIGHT:
            canvas.move(player, 0, 5)

        canvas.move(enemy, state["dx"], state["dy"])
        ex1, ey1, ex2, ey2 = canvas.coords(enemy)
        if ex1 < 0 or ex2 > WIDTH:
            state["dx"] = -state["dx"]
        if ey1 < 0 or ey2 > HEIGHT:
            state["dy"] = -state["dy"]

        if touching(player, coin):
            state["score"] += 1
            canvas.itemconfig(score_text, text="Score: " + str(state["score"]))
            move_coin()
        if touching(player, enemy):
            state["over"] = True
            canvas.create_text(WIDTH // 2, HEIGHT // 2, text="Game Over!",
                               fill="white", font=("Arial", 28))
    root.after(16, update)

update()
root.mainloop()