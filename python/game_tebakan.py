import random  # Mengimpor modul random untuk menghasilkan angka acak

def main():
    print("Selamat datang di game tebak angka!")
    angka_rahasia = random.randint(1, 100)  # Menghasilkan angka acak antara 1 dan 100
    tebakan = None  # Inisialisasi variabel tebakan dengan None
    jumlah_tebakan = 0  # Menghitung jumlah tebakan yang dilakukan

    while tebakan != angka_rahasia:  # Selama tebakan tidak sama dengan angka rahasia
        tebakan = int(input("Tebak angka antara 1 dan 100: "))  # Meminta input dari pemain
        jumlah_tebakan += 1  # Menambah jumlah tebakan

        if tebakan < angka_rahasia:  # Jika tebakan kurang dari angka rahasia
            print("Tebakan Anda terlalu rendah. Coba lagi!")
        elif tebakan > angka_rahasia:  # Jika tebakan lebih dari angka rahasia
            print("Tebakan Anda terlalu tinggi. Coba lagi!")
        else:  # Jika tebakan benar
            print(f"Selamat! Anda telah menebak angka {angka_rahasia} dengan {jumlah_tebakan} tebakan.")

if __name__ == "__main__":  # Memastikan bahwa main() hanya dijalankan jika file ini dieksekusi langsung
    main()  # Memanggil fungsi main
