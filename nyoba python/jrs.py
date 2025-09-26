
from Games import python  
def jrs():
    welcome_message = "Welcome to the JRS Games!"

    print("=============================")
    print(f"= {welcome_message} =")
    print("=============================")

    nama_user = input("Masukkan nama Anda: ")
    while not nama_user:
        nama_user = input("Nama tidak boleh kosong. Masukkan nama Anda: ")
    print(f"Selamat datang {nama_user}!")
    python.start_game()

if __name__ == "__main__":
    jrs()

          
    
            
            
            
            
            
    
    






# Game Tebak Huruf
import string
import random

print("==================================")
print("= Selamat datang di Tebak huruf! =")
print("==================================")

huruf_rahasia = random.choice(string.ascii_lowercase)
tebakan = input("Tebak huruf antara a sampai z (huruf kecil): ")
while not huruf_rahasia.isalpha() or len(tebakan) != 1:
    tebakan = input("Input tidak valid. Masukkan satu huruf antara a sampai z: ")

if tebakan == huruf_rahasia:
    print("Selamat! Tebakan kamu benar.")
else:
    print(f"Salah! Huruf yang benar adalah {huruf_rahasia}")
        
