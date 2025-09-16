import socket
from port import SUNUCU_IP, PORTLAR, PORT_KONTROL

class NVR:
    def __init__(self, istasyon_adi):
        self.istasyon = istasyon_adi

    def baslat(self):
        sunucu = socket.socket()
        sunucu.bind((SUNUCU_IP, PORTLAR[self.istasyon]["nvr"]))
        sunucu.listen()
        print(f"{self.istasyon} NVR birimi veri bekliyor...")

        while True:
            baglanti, _ = sunucu.accept()
            gelen_veri = baglanti.recv(1024).decode()
            baglanti.close()

            if "KALABALIK:" in gelen_veri:
                try:
                    istemci = socket.socket()
                    istemci.connect((SUNUCU_IP, PORT_KONTROL))
                    kisi_sayisi = gelen_veri.split(":")[1]
                    mesaj = f"DURAK:{self.istasyon}:KALABALIK:{kisi_sayisi}"
                    istemci.send(mesaj.encode())
                    istemci.close()
                    print(f"NVR → {self.istasyon} istasyonundan merkez birime bilgi iletildi.")
                except:
                    print(f"NVR → {self.istasyon} merkezle bağlantı kuramadı.")
