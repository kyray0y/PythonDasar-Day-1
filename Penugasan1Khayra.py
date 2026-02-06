#Program mencetak segitiga bintang
n = int(input("Masukkan jumlah baris: "))

for i in range(1, n + 1):
    # mencetak spasi
    print(" " * (n - i), end="")
    # mencetak bintang
    print("* " * i)