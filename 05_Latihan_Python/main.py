from Modul_Matematika.Bilangan_Cacah import bilangan_cacah
from Modul_Matematika.Bilangan_Prima import bilangan_prima
from Modul_Matematika.Ganjil_Genap import ganjil_genap
from Modul_Matematika.Database import login, register


print("=== PROGRAM LOGIN ===")
print("1. Login")
print("2. Register")

pilihan = input("Pilih menu: ")

if pilihan == "1":
    username = input("Username: ")
    password = input("Password: ")

    if login(username, password):
        print("\nLogin berhasil!")

        angka = int(input("\nMasukkan angka: "))

        print("\nHasil:")
        ganjil_genap(angka)
        bilangan_cacah(angka)
        bilangan_prima(angka)

    else:
        print("Username atau password salah!")

elif pilihan == "2":
    username = input("Buat username: ")
    password = input("Buat password: ")

    if register(username, password):
        print("Register berhasil!")
    else:
        print("Username sudah digunakan!")

else:
    print("Pilihan tidak tersedia.")