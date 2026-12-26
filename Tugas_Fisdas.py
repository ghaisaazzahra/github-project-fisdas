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

    if pilih == "0":
        break

    if pilih == "1" or pilih == "2":
        if pilih == "1":
            v0 = angka("Kecepatan awal (m/s): ", True)
            mu = angka("Koefisien gesek (0 = licin): ", True)
            a = -mu * g
            if v0 == 0:
                a = 0
                T = 3
                print("Benda diam tetap diam")
            elif mu == 0:
                T = 100 / v0
                print("Kecepatan tetap", v0, "m/s sampai ada gaya dari dinding")
            else:
                T = v0 / (mu * g)
                print("Perlambatan =", round(-a, 2), "m/s2")
                print("Waktu berhenti =", round(T, 2), "s")
                print("Jarak berhenti =", round(v0 * v0 / (2 * -a), 2), "m")
            judul = "HUKUM I: benda mempertahankan keadaannya"
        else:
            m = angka("Massa (kg): ", False)
            F = angka("Gaya dorong (N): ", True)
            mu = angka("Koefisien gesek: ", True)
            T = angka("Lama didorong (s): ", False)
            v0 = 0
            gesek = min(F, mu * m * g)
            a = (F - gesek) / m
            print("Gaya gesek =", round(gesek, 2), "N")
            print("Percepatan =", round(a, 2), "m/s2")
            print("Kecepatan akhir =", round(a * T, 2), "m/s")
            print("Jarak =", round(0.5 * a * T * T, 2), "m")
            judul = "HUKUM II: F total = m x a"

        arena(judul)
        benda2.hideturtle()
        benda1.showturtle()
        waktu = 0
        langkah = max(0.05, T / 150)
        while True:
            jarak = v0 * waktu + 0.5 * a * waktu * waktu
            v = v0 + a * waktu
            nabrak = jarak >= 100
            if nabrak:
                jarak = 100
                v = 0
            benda1.goto(-320 + jarak * skala, 0)
            info.clear()
            tulis(info, 110, f"t = {waktu:.2f} s   v = {v:.2f} m/s   s = {jarak:.2f} m")
            turtle.update()
            if nabrak or waktu >= T:
                break
            time.sleep(0.05)
            waktu = min(T, waktu + langkah)

        if nabrak:
            tulis(info, -80, "Menabrak dinding! Dinding memberi gaya sehingga benda berhenti")

    elif pilih == "3":
        m1 = angka("Massa benda A (kg): ", False)
        m2 = angka("Massa benda B (kg): ", False)
        F = angka("Gaya dorong (N): ", False)
        td = angka("Lama dorongan (s): ", False)
        a1 = F / m1
        a2 = F / m2
        print("Gaya pada A =", -F, "N, gaya pada B =", F, "N")
        print("Kecepatan A =", round(a1 * td, 2), "m/s ke kiri")
        print("Kecepatan B =", round(a2 * td, 2), "m/s ke kanan")

        arena("HUKUM III: gaya aksi = gaya reaksi")
        benda1.showturtle()
        benda2.showturtle()
        for i in range(201):
            waktu = i * (td + 5) / 200
            dorong = min(waktu, td)
            sisa = waktu - dorong
            s1 = 0.5 * a1 * dorong * dorong + a1 * dorong * sisa
            s2 = 0.5 * a2 * dorong * dorong + a2 * dorong * sisa
            benda1.goto(-20 - min(s1 * skala, 300), 0)
            benda2.goto(20 + min(s2 * skala, 300), 0)
            info.clear()
            if waktu <= td:
                tulis(info, 110, "<== REAKSI    saling dorong    AKSI ==>")
            else:
                tulis(info, 110, f"A: {m1} kg (biru)     B: {m2} kg (oranye)")
            turtle.update()
            time.sleep(0.03)
    else:
        print("Pilihan tidak ada")
        continue

    input("Tekan Enter untuk kembali ke menu...")
    info.clear()

turtle.bye()
