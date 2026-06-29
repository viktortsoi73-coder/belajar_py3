import time
def bom_meledak(waktu_mulai):
    detik = waktu_mulai

    while detik < 12:
        print(f"bomakan meldak {detik}")
        time.sleep(2)
        detik = detik + 1
    return "udah meledak kaburr"
print(bom_meledak(1))
