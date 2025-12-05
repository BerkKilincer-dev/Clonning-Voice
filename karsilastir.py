# -*- coding: utf-8 -*-
"""
Kalite Karsilastirma
Normal vs Yuksek Kalite ses uretimi karsilastirmasi
"""

import sys
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from voice_cloner import VoiceCloner
from optimize_voice import OptimizedVoiceCloner

print("""
============================================================
         KALITE KARSILASTIRMA
============================================================

Bu program ayni metni iki farkli kalite modunda konusturur:
1. Normal Kalite (Hizli)
2. Yuksek Kalite (Optimize)

Sonra iki sesi dinleyerek farki gorebilirsiniz!

============================================================
""")

# Test metni
test_metin = input("\nTest metni (veya Enter'a basin varsayilan icin): ").strip()

if not test_metin:
    test_metin = "Merhaba, ben yapay zeka ile olusturulmus bir sesim. Bu test iki farkli kalite modunu karsilastirmak icin hazirlanmistir."

print(f"\n[*] Test metni: {test_metin}")
print("\n" + "="*60)

# 1. Normal Kalite
print("\n[1/2] NORMAL KALITE URETILIYOR...")
print("-"*60)

normal_cloner = VoiceCloner(audio_folder="waw")
normal_cloner.clone_voice(
    text=test_metin,
    output_path="normal_kalite.wav",
    language="tr"
)

print("\n[OK] Normal kalite hazir: normal_kalite.wav")

# 2. Yuksek Kalite
print("\n" + "="*60)
print("\n[2/2] YUKSEK KALITE URETILIYOR...")
print("-"*60)
print("[*] Bu biraz daha uzun surebilir...")

optimize_cloner = OptimizedVoiceCloner(audio_folder="waw")
optimize_cloner.clone_voice_high_quality(
    text=test_metin,
    output_path="yuksek_kalite.wav",
    language="tr",
    num_references=8,
    temperature=0.70,
    repetition_penalty=6.0
)

# Sonuc
print("\n" + "="*60)
print("KARSILASTIRMA TAMAMLANDI!")
print("="*60)
print("\n[OK] Iki ses dosyasi olusturuldu:")
print("\n  1. normal_kalite.wav  (Hizli mod)")
print("  2. yuksek_kalite.wav  (Optimize mod)")
print("\n[*] Her iki dosyayi da dinleyerek farki gorun!")
print("\n[*] Genelde yuksek_kalite.wav daha dogal ve benzeri olacaktir.")
print("\n" + "="*60)

