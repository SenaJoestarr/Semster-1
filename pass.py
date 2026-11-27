#11 PASS

#PASS -> dia berfungsi sebagai dummy, tidak akan dieksekusi, hanya sebagai pengganti statement yang kosong.

angka = 0 

while angka < 5:
    angka += 1
    if angka == 3:
        pass
    print(f"Nilai angka = {angka}")