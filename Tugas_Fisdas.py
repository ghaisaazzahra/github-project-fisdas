import turtle
import time

g = 9.8
skala = 6.4

def angka(teks, boleh_nol):
    while True:
        try:
            x = float(input(teks).replace(",", "."))
            if x > 0 or (x == 0 and boleh_nol):
                return x
        except ValueError:
            pass
        print("Masukkan angka yang benar!")

def buat_benda(bentuk, warna):
    t = turtle.Turtle()
    t.shape(bentuk)
    t.shapesize(2)
    t.color(warna)
    t.penup()
    t.hideturtle()
    return t

def garis(x1, y1, x2, y2):
    pena.penup()
    pena.goto(x1, y1)
    pena.pendown()
    pena.goto(x2, y2)
    pena.penup()
  
def tulis(t, y, teks):
    t.goto(0, y)
    t.write(teks, align="center", font=("Arial", 12, "bold"))

def arena(judul):
    pena.clear()
    pena.pensize(12)
    pena.color("brown")
    garis(-346, -26, -346, 80)    
    garis(346, -26, 346, 80)      
    pena.color("gray")
    garis(-346, -26, 346, -26)    
    pena.color("black")
    tulis(pena, 150, judul)

turtle.setup(800, 500)
turtle.title("Simulasi Hukum Newton")
turtle.tracer(0)

pena = buat_benda("classic", "black")
info = buat_benda("classic", "black")
benda1 = buat_benda("square", "blue")
benda2 = buat_benda("circle", "orange")

while True:
    print("\n=== SIMULASI HUKUM NEWTON ===")
    print("1. Hukum I  (benda meluncur)")
    print("2. Hukum II (benda didorong)")
    print("3. Hukum III (aksi-reaksi)")
    print("0. Keluar")
    pilih = input("Pilih: ")
