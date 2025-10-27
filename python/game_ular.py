import turtle
import time
import random

# pengaturan dasar game
delay = 0.1 # kecepatan game (semakin kecil, semakin cepat)
score = 0
high_score = 0

# setup layar game
wn = turtle.Screen()
wn.setup(width=600, height=600)
wn.bgcolor("black")
wn.title("Game ular makan titik")
wn.tracer(0) # mematikan update layar otomatis (untuk pergerakan yang lebih mulus)

# kepala ular
head = turtle.Turtle() 
head.speed(0) # kecepatan animasi pembuatan turtle (0 = tercepat)
head.shape("square")
head.color("lime green")
head.penup() # agar tidak menggambar garis saat bergerak
head.goto(0, 0)
head.direction = "stop" # arah awal

# makanan
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# pen score
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle() # menyembunyikan ikon pen
pen.goto(0, 260)
pen.write("Score: 0 High Score: 0", align="center", font=("Courier", 24, "normal"))

# list untuk badan ular
segments = []

# fungsi pergerakan
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    elif head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    elif head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    elif head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# keyboard bindings
wn.listen()
wn.onkeypress(go_up, "Up") # tombol panah atas
wn.onkeypress(go_down, "Down") # tombol panah bawah
wn.onkeypress(go_left, "Left") # tombol panah kiri
wn.onkeypress(go_right, "Right") # tombol panah kanan

# main game loop
while True:
    wn.update() # update layar secara manual setelah semua pergerakan

    # cek tabrakan dinding
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1) # beri jeda sejenak
        head.goto(0, 0)
        head.direction = "stop"

        # sembunyikan segmen
        for segment in segments:
            segment.goto(1000, 1000) # pindahkan ke luar layar
        segments.clear() # hapus sema segmen

        # reset score
        score = 0
        delay = 0.1 # reset kecepatan
        pen.clear()
        pen.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 24, "normal"))
    time.sleep(delay)
    
    # cek makan makanan
    if head.distance(food) <20: # jika jarak kepala ular dan makanan kurang dari 20 pixel (ukuran kotak)
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # tambahkan segmen baru ke ular
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("forest green") # warna badan ular
        new_segment.penup()
        segments.append(new_segment)

        # tambah kecepatan (oposional, hati-hati membuat game terlalu cepat)
        delay -= 0.001
        if delay < 0.05: # batasi kecepatan maksimal
            delay = 0.05

        # tambah score
        score += 10
        if score > high_score:
            high_score = score
        pen.clear() # hapus tulisan lama
        pen.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 24, "normal"))

    # pindahkan segmen badan ular
    # mulai dari segmen terakhir hingga hingga ke-0
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x,y)

    # pindahkan segmen pertama ke posisi kepala
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move () # pindahkan kepala ular

    # cek tabrakan dengan badan sendiri
    for segment in segments:
        if segment.distance(head) < 20 and head.direction != "stop": # tambahkan cek agar tidak game over saat start
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"

            # sembunyikan segmen
            for seg in segments:
                seg.goto(1000, 1000)
            segments.clear()

            # reset score
            score = 0
            delay = 0.1 # reset kecepatan
            pen.clear()



        
