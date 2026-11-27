# 2. MATERI PERCABANGAN IF-ELIF-ELSE

# input nilai ujian
nilai = int(input("Masukkan nilai ujian: "))

if nilai >= 80:
    print("SELAMAT, kamu LULUS!!")
elif nilai >= 60:
    print("Kamu lulus bersyarat, tingkatkan lagi!")
else:
    print("Maaf, kamu tidak LULUS")