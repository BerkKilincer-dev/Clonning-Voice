# -*- coding: utf-8 -*-
"""
Simdi Konustur - Ultra Kalite
"""

import sys
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from optimize_voice import OptimizedVoiceCloner

print("""
============================================================
         ULTRA KALITE SES KLONLAMA - HAZIR!
============================================================

En iyi kalite modunda ses olusturacagiz!
Bu mod daha yavaş ama sonuc MUKEMMEL olacak!

============================================================
""")

# Kullanicidan metin al
print("\nKONUSTURULACAK METNI YAZIN:")
print("(Uzun metin yazabilirsiniz, birden fazla cumle olabilir)\n")

metin = input("> ").strip()

if not metin:
    print("\n[HATA] Metin bos olamaz!")
    input("\nCikmak icin Enter'a basin...")
    sys.exit(1)

# Dil secimi
print("\n" + "-"*60)
print("DIL SECIMI:")
print("  1. Turkce (tr)")
print("  2. Ingilizce (en)")
dil_sec = input("\nSeciminiz (1/2, varsayilan: 1): ").strip() or "1"

if dil_sec == "2":
    dil = "en"
    dil_adi = "Ingilizce"
else:
    dil = "tr"
    dil_adi = "Turkce"

# Dosya adi
print("\n" + "-"*60)
print("DOSYA ADI:")
varsayilan = "benim_ultra_sesim.wav"
dosya = input(f"Dosya adi (varsayilan: {varsayilan}): ").strip() or varsayilan

if not dosya.endswith('.wav'):
    dosya += '.wav'

# Onay
print("\n" + "="*60)
print("HAZIR! SIMDI URETILIYOR:")
print("="*60)
print(f"\n[*] Metin: {metin[:80]}{'...' if len(metin) > 80 else ''}")
print(f"[*] Dil: {dil_adi}")
print(f"[*] Dosya: {dosya}")
print(f"[*] Kalite: ULTRA (En Yuksek)")
print("\n" + "="*60)
print("\n[*] Sistem yukleniyor...")

# Sistemi baslat
cloner = OptimizedVoiceCloner(audio_folder="waw")

print("\n[*] Ultra kalite modunda ses uretiliyor...")
print("[*] Bu 20-40 saniye surebilir, lutfen bekleyin...\n")

# Ses uret
try:
    cloner.clone_voice_ultra_quality(
        text=metin,
        output_path=dosya,
        language=dil
    )
    
    print("\n" + "="*60)
    print("MUKEMMEL! SES DOSYASI HAZIR!")
    print("="*60)
    print(f"\n[OK] Dosya: {dosya}")
    print("\n[*] Simdi bu dosyayi cift tiklayarak dinleyebilirsiniz!")
    print("\n[*] Normal moda gore COK DAHA DOGAL olmali!")
    print("\n" + "="*60)
    
except Exception as e:
    print(f"\n[HATA] Bir sorun olustu: {e}")
    print("\n[*] Lutfen tekrar deneyin.")

print("\n")
input("Cikmak icin Enter'a basin...")

