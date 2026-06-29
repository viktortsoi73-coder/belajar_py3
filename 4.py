import time

def bensin(tangki):
    jumlah = tangki

    while jumlah < 10:
        print(f"isi tangki {jumlah}")

        time.sleep(1)

        jumlah = jumlah +  1
    if jumlah <= 5:
        return"bensin sekarat"
print(bensin(1))
