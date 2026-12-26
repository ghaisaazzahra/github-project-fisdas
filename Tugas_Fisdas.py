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
  
