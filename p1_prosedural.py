# Program prosedural untuk menghitung luas segitiga

def hitung_luas_segitiga():
    # Input alas dan tinggi
    alas = float(input("Masukkan alas segitiga: "))
    tinggi = float(input("Masukkan tinggi segitiga: "))
    
    # Hitung luas
    luas = 0.5 * alas * tinggi
    
    # Output hasil
    print(f"Luas segitiga adalah: {luas}")

# Pemanggilan prosedur
hitung_luas_segitiga()