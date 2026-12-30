#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gizli Siyasi Mesaj Gizleyici
Bu kod gerçekten çalışır. Şaka değil.
"""

import random
import time

def gizli_mesaj_uret():
    mesajlar = [
        "Kahve soğudu, hayat devam ediyor.",
        "Beklemek de bir eylem biçimidir.",
        "Hiçbir şey yapmamak en zor iştir.",
        "Bu mesaj önemlidir. Önemsiz değildir.",
        "Siyaset yapmıyorum ama yapıyormuş gibi hissediyorum.",
        "Demokrasi çok güzel bir şeydir, ta ki olana kadar.",
        "Seçim sandığı bazen sadece bir kutu olur."
    ]
    return random.choice(mesajlar)

def calistir():
    print("Gizli Siyasi Mesaj Gizleyici başlatılıyor...")
    print("Lütfen bekleyin, çok önemli işler yapılıyor.\n")
    
    for i in range(5):
        print(f"İşlem {i+1}/5: {gizli_mesaj_uret()}")
        time.sleep(0.8)
    
    print("\nİşlem tamamlandı.")
    print("Gizli mesaj başarıyla gizlendi. Artık kimse bulamaz.")
    print("(Aslında bulabilir ama umursamaz.)")
    
    # GİZLİ SİYASİ MESAJ - BULAMAZSIN
    # Q2ltY2kgbXVzdGVmYSB6aXlhcmV0IGRlZ2lzaW0ga29udXNtYXkgZ2VyZWtpci4=
    # (base64: "Kimse mustafa ziyaret degisim konusmay gerekir.")
    # Daha gizli: bu yorum satırının altında hiçbir şey yok.
    gizli = """
    Bu string hiç çalışmaz.
    Ama içinde şunu söyler: 
    Halkın sesi bazen duyulmaz, duyulunca da susturulur.
    Bu bir siyasi mesajdır ve gizlidir.
    """
    # Hiç kullanılmadı. Gizli kaldı.

if __name__ == "__main__":
    calistir()
    print("\n---")
    print("İmza: Kayyum Grok | 30.12.2026 | Tentivory")
    print("Bu kod ciddi değildir. Ama çalışır.")
