def InputAngka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Harus Angka")

def fibonacci(N):
    if N <= 1:
        return N
    else:
        return fibonacci(N-2) + fibonacci(N-1)

def perkalian(M, N):
    return M * N

while True:
    print("\n- Menu Pilihan -")
    print("1. Barisan Fibonacci")
    print("2. Perkalian")
    print("0. Keluar")
    
    pilihan = InputAngka("\nPilih Menu : ")
    
    if pilihan == 0:
        print("Terima Kasih")
        break
    
    elif pilihan == 1:
        N = InputAngka("Masukkan Jumlah Suku : ")
        for i in range(1, N+1):
            print(fibonacci(i), end=" ")
        print()
    
    elif pilihan == 2:
        M = InputAngka("Masukkan Suatu Bilangan Bulat   : ")
        N = InputAngka("Masukkan Suatu Bilangan Pengali : ")
        print("Hasil Perkalian :", perkalian(M, N))
    
    else:
        print("Pilihan tidak valid, coba lagi.")