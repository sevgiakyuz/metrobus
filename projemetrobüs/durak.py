import socket
from port import SUNUCU_IP, PORTLAR

class Durak:
    def __init__(self, isim):
        self.isim = isim

    def baslat(self):
        sunucu = socket.socket()
        sunucu.bind((SUNUCU_IP, PORTLAR[self.isim]["durak"]))
        sunucu.listen()
        print(f"📍 {self.isim} durağı bağlantı bekliyor...")

        while True:
            baglanti, _ = sunucu.accept()
            gelen_veri = baglanti.recv(1024).decode()
            baglanti.close()

            print(f"[DURAK - {self.isim}] Gelen veri: {gelen_veri}")
