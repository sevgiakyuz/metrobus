import threading
import time
from port import PORTLAR, KALABALIK_ESIK
from merkez import MerkezKontrol
from arac import Arac
from nvr import NVR
from durak import Durak
from kamera import Kamera

def sistem_baslat():
    print("Metrobüs İzleme Sistemi başlatılıyor...\n")

    # Merkez kontrol birimi aktif hale getirilir
    kontrol = MerkezKontrol()
    t_merkez = threading.Thread(target=kontrol.baslat, daemon=True)
    t_merkez.start()

    # Taşıt haberleşme sistemi devreye alınır
    arac = Arac()
    t_tasit = threading.Thread(target=arac.baslat, daemon=True)
    t_tasit.start()

    time.sleep(1)  # Diğer servislerden önce sunucular hazır olsun diye bekleniyor

    # Her durak için NVR ve durak bileşenleri başlatılıyor
    for istasyon in PORTLAR:
        nvr = NVR(istasyon)
        threading.Thread(target=nvr.baslat, daemon=True).start()

        durak = Durak(istasyon)
        threading.Thread(target=durak.baslat, daemon=True).start()

        time.sleep(0.5)  # Eş zamanlı çakışmaları önlemek için kısa gecikme

    time.sleep(1)

    # Kamera birimleri aktifleşiyor
    for istasyon in PORTLAR:
        kamera = Kamera(istasyon)
        threading.Thread(target=kamera.baslat, daemon=True).start()

    print(f"Sistem hazır. Kalabalık eşik değeri: {KALABALIK_ESIK}")
    print("İzleme başladı. Durdurmak için Ctrl+C kombinasyonunu kullanabilirsiniz.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nSistem durduruluyor...")

if __name__ == "__main__":
    sistem_baslat()
