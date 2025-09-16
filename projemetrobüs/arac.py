import socket
from port import SUNUCU_IP, PORT_ARAC, PORTLAR

class Arac:
    def baslat(self):
        sunucu = socket.socket()
        sunucu.bind((SUNUCU_IP, PORT_ARAC))
        sunucu.listen()
        print("Araç sistemi aktif durumda...")

        while True:
            baglanti, _ = sunucu.accept()
            veri = baglanti.recv(1024).decode()
            baglanti.close()

            kaynak_durak, hedef_durak = veri.split(":")
            print(f"Araç hareket etti: {kaynak_durak} → {hedef_durak}")

            try:
                istemci = socket.socket()
                istemci.connect((SUNUCU_IP, PORTLAR[hedef_durak]["durak"]))
                mesaj = f"{kaynak_durak} yönünden gelen araç durağa ulaştı."
                istemci.send(mesaj.encode())
                istemci.close()
                print(f"{hedef_durak} durağına bilgi verildi.")
            except:
                print(f"{hedef_durak} durağına bağlantı sağlanamadı.")
