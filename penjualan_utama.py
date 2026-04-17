import  device  

def main():
    hp1 = device.Handphone("Xiaomi", "Poco X5 5G", 10000000, 14)
    hp2 = device.Handphone("iPhone", "17 Pro Max", 25000000, 6)
    hp3 = device.Handphone("iPhone", "15 Pro ", 16000000, 9)

    #Menampilkan katalog produk
    print("\nKatalog Produk Saat Ini:")
    hp1.tampilkan_info()
    hp2.tampilkan_info()
    hp3.tampilkan_info()

    #Simulasi transaksi
    hp1.beli(2)
    hp2.beli(5)

    #Menampilkan Stok Akhir
    print("\n" + "====================================")
    print("Update stok akhir:")
    hp1.tampilkan_info()
    hp2.tampilkan_info()
    hp3.tampilkan_info()

if __name__ == "__main__":
    main()