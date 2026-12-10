# ===== Soal 1: Hitung umur =====
print("=== Soal 1: Hitung Umur ===")
nama = input("Masukkan nama: ")
tahun_lahir = int(input("Masukkan tahun lahir: "))

tahun_sekarang = 2026
umur = tahun_sekarang - tahun_lahir

print(f"Halo, {nama}! Umurmu sekarang {umur} tahun.")

# ===== Soal 2: Kalkulator dua angka =====
print("\n=== Soal 2: Kalkulator Dua Angka ===")
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

print("Hasil tambah :", angka1 + angka2)
print("Hasil kurang :", angka1 - angka2)
print("Hasil kali   :", angka1 * angka2)

if angka2 != 0:
    print("Hasil bagi   :", angka1 / angka2)
else:
    print("Hasil bagi   : tidak bisa dibagi dengan nol")

# ===== Soal 3: Luas persegi panjang =====
print("\n=== Soal 3: Luas Persegi Panjang ===")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))

luas = panjang * lebar

print(f"Luas persegi panjang = {luas}")