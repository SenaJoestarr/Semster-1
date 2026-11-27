#3 # MATERI PERCABANGAN MATCH-CASE

Nama = input("sebutkan nama mahasiswa/i: ")

match Nama:
    case "Niki":
        print("Psikologi")
    case "Sena"|"Diwa"|"Keyla":
        print("Teknik Informatika")
    case "Windah"|"Lutfi"|"Apip":
        print("Bisnis Manajemen")
    case "nugi"|"beben"|"Ose":
        print("Teknik Industri")
    case _:
        print("Tidak ada nama mahasiswa/i tersebut di universitas ini")