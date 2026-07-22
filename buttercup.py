import turtle

# Setup Layar
screen = turtle.Screen()
screen.title("Buttercup - Powerpuff Girls (Updated Hair)")
screen.bgcolor("white")
screen.setup(width=600, height=600)

# Setup Turtle
t = turtle.Turtle()
t.speed(0)          # Kecepatan maksimal
t.hideturtle()      # Sembunyikan kursor
t.pensize(2)

# --- FUNGSI BANTUAN ---

def go_to(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def draw_circle(x, y, radius, fill_color):
    go_to(x, y - radius)
    t.fillcolor(fill_color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# --- MULAI MENGGAMBAR ---

# 1. Badan / Baju Hijau (Digambar paling belakang)
t.fillcolor("#32CD32")
t.begin_fill()
go_to(-50, -90)
t.goto(50, -90)
t.goto(70, -200)
t.goto(-70, -200)
t.goto(-50, -90)
t.end_fill()

# 2. Sabuk Hitam
t.fillcolor("black")
t.begin_fill()
go_to(-60, -130)
t.goto(60, -130)
t.goto(65, -160)
t.goto(-65, -160)
t.goto(-60, -130)
t.end_fill()

# 3. Rambut Belakang (Bentuk dasar kepala)
draw_circle(0, 60, 150, "black")

# 4. Wajah
draw_circle(0, 45, 135, "#FFDAB9") 

# 5. Mata Kiri
draw_circle(-55, 35, 45, "white")      
draw_circle(-55, 40, 35, "#32CD32")    
draw_circle(-55, 45, 20, "black")      
draw_circle(-63, 55, 6, "white")       

# 6. Mata Kanan
draw_circle(55, 35, 45, "white")
draw_circle(55, 40, 35, "#32CD32")
draw_circle(55, 45, 20, "black")
draw_circle(47, 55, 6, "white")

# 7. Alis Marah (Digambar tebal menutupi atas mata)
t.pensize(30)
t.pencolor("black")
# Alis Kiri
go_to(-120, 100)
t.goto(-5, 60)
# Alis Kanan
go_to(120, 100)
t.goto(5, 60)
t.pensize(2) 
t.pencolor("black")

# 8. Poni Tengah (Lebih tajam dan presisi)
t.fillcolor("black")
t.begin_fill()
go_to(-70, 175)
t.goto(70, 175)
t.goto(0, 80)
t.goto(-70, 175)
t.end_fill()

# 9. Poni Samping Kiri (Melengkung menutup sisi wajah)
t.fillcolor("black")
t.begin_fill()
go_to(-130, 100)
t.goto(-145, 45)
t.goto(-30, 100)
t.goto(-30, 100)
t.end_fill()

# 10. Poni Samping Kanan
t.fillcolor("black")
t.begin_fill()
go_to(130, 100)
t.goto(145, 45)
t.goto(30, 100)
t.goto(30, 100)
t.end_fill()

# 11. Ujung Rambut Keluar (Flip khas Buttercup)
# Kiri
t.fillcolor("black")
t.begin_fill()
go_to(-120, 10)
t.goto(-180, 40)
t.goto(-100, -50)
t.goto(-120, 10)
t.end_fill()

# Kanan
t.fillcolor("black")
t.begin_fill()
go_to(120, 10)
t.goto(180, 40)
t.goto(100, -50)
t.goto(120, 10)
t.end_fill()

# 12. Mulut Cemberut
t.pensize(4)
go_to(-15, -25)
t.goto(0, -15)
t.goto(15, -25)

# Tahan layar
turtle.done()