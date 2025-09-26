import random

def start_game():
    while True:
        bentuk_goa = "|_|"
        goa_kosong = [bentuk_goa] * 5
        posisi_python = random.randint(1, 5)
        goa = goa_kosong.copy()
        goa[posisi_python - 1] = "|0_0|"
        goa = ' '.join(goa)
        print("===============================================================")
        print(f'''Selamat datang di game Tebak python! coba perhatikan goa ini
            ''')
        print(" ".join(             goa_kosong))
        print('''
        menurutmu ada di mana python itu bersembunyi?(angka 1-5)''')
        print("===============================================================")

        pitlihan_user = int(input("Coba Tebak: "))
        confirm_tebakan = input(f"Apakah kamu yakin python ada di goa nomor {pitlihan_user}? (tekan 'y' untuk ya, 'n' untuk tidak): ")

        if confirm_tebakan == "n":
            print("program dihentikan.")
            exit()
        elif confirm_tebakan == "y":
            if pitlihan_user == posisi_python:
                print(f"\n{goa}\n\nSelamat! kamu benar ✨🏆✨ ") 
            else :
                print(f'''Salah!❌ Python ada di goa nomor {posisi_python}. Coba lagi 
                    \n{goa}\n\n''')   
        else:
            print("Input tidak valid. Program dihentikan.")  
            exit()    
        next_game = input("\n\nMau coba lagi atau ingin ke game lain? [y untuk next/n coba lagi]: ")
        if next_game == "y":
            break
        elif next_game == "n":
            
            continue
if __name__ == "__main__":
    start_game()
    