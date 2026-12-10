# ===== Soal 1: Cek ganjil atau genap =====
print("=== Soal 1: Cek Ganjil atau Genap ===")
angka = int(input("Masukkan sebuah angka: "))

if angka % 2 == 0:
    print(f"{angka} adalah bilangan genap.")
else:
    print(f"{angka} adalah bilangan ganjil.")

# ===== Soal 2: Penentu nilai =====
print("\n=== Soal 2: Penentu Nilai ===")
nilai = float(input("Masukkan nilai (0-100): "))

if nilai >= 85:
    grade = "A"
elif nilai >= 70:
    grade = "B"
elif nilai >= 55:
    grade = "C"
elif nilai >= 40:
    grade = "D"
else:
    grade = "E"

print(f"Grade kamu: {grade}")

# ===== Soal 3: Cek login sederhana =====
print("\n=== Soal 3: Cek Login Sederhana ===")
password_benar = "rahasia123"
password = input("Masukkan password: ")

if password == password_benar:
    print("Berhasil")
else:
    print("Salah")