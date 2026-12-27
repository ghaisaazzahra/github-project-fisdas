# Simulasi Animasi Hukum Newton I, II, dan III Menggunakan Python Turtle

Program sederhana untuk memvisualisasikan tiga hukum gerak Newton. Nilai dimasukkan lewat terminal, lalu animasinya tampil di jendela Turtle.

## Fitur

| Menu | Simulasi | Input | Yang ditampilkan |
|---|---|---|---|
| 1 | Hukum I (benda meluncur) | kecepatan awal, koefisien gesek | gerak benda, waktu dan jarak berhenti |
| 2 | Hukum II (benda didorong) | massa, gaya, koefisien gesek, lama dorongan | gaya gesek, percepatan, kecepatan akhir, jarak |
| 3 | Hukum III (aksi-reaksi) | massa A, massa B, gaya, lama dorongan | dua benda saling mendorong ke arah berlawanan |

## Kebutuhan

- Python 3
- Modul `turtle` dan `time` (bawaan Python)
- Tkinter (di sebagian Linux perlu dipasang: `sudo apt install python3-tk`)

## Cara Menjalankan

Unduh atau clone repositori ini, buka terminal di foldernya, lalu jalankan:

```bash
python koding_animasi_fisika.py
```

Pilih menu `1`, `2`, atau `3`, atau `0` untuk keluar. Angka desimal boleh memakai titik atau koma.

## Contoh

```
Pilih: 2
Massa (kg): 10
Gaya dorong (N): 50
Koefisien gesek: 0,2
Lama didorong (s): 5
Gaya gesek = 19.6 N
Percepatan = 3.04 m/s2
Kecepatan akhir = 15.2 m/s
Jarak = 38.0 m
```

## Rumus

- Gaya gesek: `f = μ × m × g`, dengan `g = 9,8 m/s²`
- Percepatan: `a = (F − f) / m`
- Kecepatan: `v = v₀ + a × t`
- Jarak: `s = v₀ × t + ½ × a × t²`
- Aksi-reaksi: `F(A→B) = −F(B→A)`

## Batasan

- Lintasan pada Hukum I dan II sepanjang 100 m. Benda berhenti jika menabrak dinding. Angka yang dicetak di terminal dihitung tanpa memperhitungkan dinding.
- Pada Hukum II, simulasi berakhir saat dorongan selesai.
- Hukum III mengabaikan gesekan, dan posisi benda di layar dibatasi agar tidak keluar arena.
