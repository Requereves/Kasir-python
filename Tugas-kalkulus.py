import math

print("=== PROGRAM KASIR TOKO ===")

nama = input("Masukkan nama pembeli: ")
barang = input("Masukkan nama barang: ")
harga = float(input("Masukkan harga barang (Rp): "))
jumlah = int(input("Masukkan jumlah barang: "))

# Hitung total belanja
total = harga * jumlah
print(f"\n{nama} membeli {jumlah} {barang} dengan total Rp{total}")

# Diskon berdasarkan total belanja
if total >= 500000:
    diskon = 0.2  # 20%
elif total >= 200000:
    diskon = 0.1  # 10%
else:
    diskon = 0

potongan = total * diskon
setelah_diskon = total - potongan

# Pajak 11%
pajak = math.ceil(setelah_diskon * 0.11)
total_akhir = setelah_diskon + pajak
print("=================================================")
print(f"Diskon: Rp{potongan}")
print(f"Pajak (11%): Rp{pajak}")
print(f"Total yang harus dibayar: Rp{total_akhir}")
print("=================================================")

# Konversi tipe data
# str_total = str(total_akhir)
# print("Total akhir dalam bentuk string:", str_total)
# print("Panjang string total:", len(str_total))