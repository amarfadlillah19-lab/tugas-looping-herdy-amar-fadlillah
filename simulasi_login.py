#simulasi_Login
username = "admin"
password = "python"
#max percobaan login
max_percobaan = 3
percobaan = 0  
sukses = False
#looping selama percobaan kurang dari max_percobaan
while percobaan < max_percobaan:
    input_username = input("Masukkan username: ")
    input_password = input("Masukkan password: ")
    
    if input_username == username and input_password == password:
        print("Login berhasil! Selamat datang,", username)
        sukses = True
        break
    else:
        percobaan += 1
        print("Login gagal! Silakan coba lagi.")
        print(f"Sisa percobaan: {max_percobaan - percobaan}")