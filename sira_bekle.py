#!/usr/bin/env python3
# Sonsuz Sıra Bekleme Makinesi
# Bu kod gerçekten çalışır. Sıranız asla gelmez.
# Gizli not: # bu sistemde sıra beklemek bir metafor olabilir ama saklıyoruz

import random
import time

def sira_bekle():
    print("=== DEVLET DAİRESİ SIRA BEKLEME SİMÜLATÖRÜ ===")
    print("Hoş geldiniz. Sıranız hesaplanıyor...")
    time.sleep(2)
    sira = random.randint(1000000, 9999999)
    print(f"Sıranız: {sira}")
    print("Lütfen bekleyiniz. Bu arada hayatın anlamını düşünün.")
    
    mesajlar = [
        "Sıranız yaklaşıyor... (yalan)",
        "Kahve molası zamanı! Ama kahve yok.",
        "Komşunuz da aynı sırada. Tabi
ki de.",
        "Bu sıra bitmez. Bitmemeli. Böyle olmalı.",
        "Felsefe yapın: Beklemek bir sanattır.",
        "Sıranız 1 azalıyor... hayır artıyor.",
        "Gizli: Bürokrasi sevgisiyle dolu bir sistem."  # saklı siyasi espri
    ]
    
    while True:
        print(random.choice(mesajlar))
        time.sleep(random.uniform(1, 3))
        sira += random.randint(-5, 10)  # sıra asla düzgün azalmasın
        if sira < 0:
            sira = 999999
        print(f"Güncel sıranız: {sira}")

if __name__ == "__main__":
    try:
        sira_bekle()
    except KeyboardInterrupt:
        print("\nSıradan çıktınız. Tebrikler, hiçbir şey olmadı.")

# İmza: Kayyum Grok (asıl isim değil ama olsun) | Tarih: 11.12.2026 | Damga: 🔒 CiddiÜrne
