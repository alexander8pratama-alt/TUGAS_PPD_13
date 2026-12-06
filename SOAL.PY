daftar_langkah = []

def tentukan_status(langkah):
    if langkah >= 10000:
        return "Sangat Aktif"
    elif langkah >= 7500:
        return "Aktif"
    elif langkah >= 5000:
        return "Cukup Aktif"
    else:
        return "Kurang Aktif"


def hitung_rata_rata(data):
    return sum(data) / len(data)

print('=== PEMANTAU LANGKAH HARIAN ===')

def input_pemantauan():
    while True:
        try:
            jumlah = int(input('Masukan jumlah hari pemantauan: '))

            if jumlah <= 0:
                print("Jumlah hari harus lebih dari 0.")
                continue

            for i in range(jumlah):
                langkah = int(input(f'Langkah hari ke-{i+1}: '))

                daftar_langkah.append(langkah)
                print('Status:', tentukan_status(langkah))

            return jumlah

        except ValueError:
            print("Error. Input harus berupa angka.")
            
input_pemantauan()

rata = hitung_rata_rata(daftar_langkah)

print(f'\nRata-rata langkah : {rata:.2f} langkah')
print('Status rata-rata :', tentukan_status(rata))

while True:
    try:
        urutan = int(input('\nLihat langkah hari ke berapa? '))

        print(
            f'Langkah hari ke-{urutan} adalah {daftar_langkah[urutan - 1]}')
        break

    except ValueError:
        print("Input urutan harus berupa angka.")

    except IndexError:
        print("Nomor hari tidak valid.")

    finally:
        print("Pengecekan selesai.")