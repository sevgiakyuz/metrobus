import socket
from port import SUNUCU_IP, PORT_KONTROL, PORT_ARAC, PORTLAR, KALABALIK_ESIK

class MerkezKontrol:
    def baslat(self):
        sunucu = socket.socket()
        sunucu.bind((SUNUCU_IP, PORT_KONTROL))
        sunucu.listen()
        print("Merkez kontrol sistemi çalışıyor...")

        while True:
            baglanti, _ = sunucu.accept()
            veri = baglanti.recv(1024).decode()
            baglanti.close()

            if "DURAK:" in veri and "KALABALIK:" in veri:
                _, durak_adi, _, kisi_sayisi = veri.split(":")
                kisi_sayisi = int(kisi_sayisi)

                print(f"Merkez → {durak_adi} durağında {kisi_sayisi} kişi tespit edildi.")

                if kisi_sayisi >= KALABALIK_ESIK:
                    print(f"{durak_adi} yoğun durumda. Ek araç yönlendiriliyor.")
                    self.arac_gonder(durak_adi)

    def arac_gonder(self, hedef_durak):
        durak_listesi = list(PORTLAR.keys())
        hedef_indeks = durak_listesi.index(hedef_durak)

        if hedef_indeks > 0:
            kaynak_durak = durak_listesi[hedef_indeks - 1]
        else:
            kaynak_durak = durak_listesi[-1]

        try:
            istemci = socket.socket()
            istemci.connect((SUNUCU_IP, PORT_ARAC))
            mesaj = f"{kaynak_durak}:{hedef_durak}"
            istemci.send(mesaj.encode())
            istemci.close()

            print(f"{kaynak_durak} → {hedef_durak} yönüne araç gönderildi.")
        except:
            print("Araç birimine bağlantı sağlanamadı.")
