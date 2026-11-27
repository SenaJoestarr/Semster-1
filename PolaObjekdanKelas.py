#4 Pola Objek dan Kelas

class Karyawan:
    def __init__(self, nama, jabatan, gaji):
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

def cek_karyawan(k):
    match k:
        # 1. Mencocokkan jabatan "Manager" DAN gaji di atas 10 juta (menggunakan Guard 'if')
        case Karyawan(jabatan="Manager", gaji=g) if g > 10000000:
            print(f"Manager Senior: {k.nama} dengan gaji Rp {g:,}")
        
        # 2. Mencocokkan jabatan "Manager" berapapun gajinya
        case Karyawan(jabatan="Manager"):
            print(f"Manager Regular: {k.nama}")
        
        # 3. Mencocokkan jabatan "Staff" dan mengambil variabel nama ke dalam 'n'
        case Karyawan(jabatan="Staff", nama=n):
            print(f"Staff Operasional: {n}")
        
        # 4. Default case jika tidak ada kondisi di atas yang terpenuhi
        case _:
            print(f"Karyawan lain: {k.nama}")

# --- Uji Coba Objek ---
k1 = Karyawan("Andru", "Manager", 15000000)
k2 = Karyawan("Rafi", "Staff", 5000000)
k3 = Karyawan("Basudara", "Manager", 8000000)

print("--- Hasil Eksekusi ---")
cek_karyawan(k1)
cek_karyawan(k2)
cek_karyawan(k3)