import socket
import time
import random
from port import SUNUCU_IP, PORTLAR

class Kamera:
    def __init__(self, konum):
        self.konum = konum

    def baslat(self):
        while True:
            kisi_sayisi = random.randint(10, 100)
            try:
                baglanti = socket.socket()
                baglanti.connect((SUNUCU_IP, PORTLAR[self.konum]["nvr"]))
                mesaj = f"KALABALIK:{kisi_sayisi}"
                baglanti.send(mesaj.encode())
                baglanti.close()
                print(f"[KAMERA] {self.konum} noktasında {kisi_sayisi} kişi tespit edildi ve gönderildi.")
            except:
                print(f"[KAMERA] {self.konum} → NVR ile bağlantı kurulamadı.")
            time.sleep(10)
