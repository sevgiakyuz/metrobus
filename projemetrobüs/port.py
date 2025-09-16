# Genel sistem ayarları ve port tanımlamaları

SUNUCU_IP = "127.0.0.1"

PORTLAR = {
    "Cennet": {"kamera": 8001, "nvr": 8002, "durak": 8003},
    "Beşyol": {"kamera": 8011, "nvr": 8012, "durak": 8013},
    "Sefaköy":   {"kamera": 8021, "nvr": 8022, "durak": 8023},
    "Avcılar":      {"kamera": 8031, "nvr": 8032, "durak": 8033},
    "Florya":   {"kamera": 8041, "nvr": 8042, "durak": 8043}
}

PORT_KONTROL = 8090   # Merkezi kontrol dinleme portu
PORT_ARAC = 8091     # Araç haberleşme portu

KALABALIK_ESIK = 60
