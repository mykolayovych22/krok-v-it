import random
import time

W, H = 60, 18
rows = [" " * W] * H
drops = [0] * W

print("\033[2J\033[32m")
while True:
    line = ""
    for i in range(W):
        if drops[i] == 0:
            if random.random() < 0.04:
                drops[i] = random.randint(4, 14)
        if drops[i] > 0:
            line += random.choice("01КРОК")
            drops[i] -= 1
        else:
            line += " "
    rows = [line] + rows[:-1]
    print("\033[H" + "\n".join(rows))
    time.sleep(0.08)
