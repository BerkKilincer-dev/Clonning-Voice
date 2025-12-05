# -*- coding: utf-8 -*-
"""
Hizli Baslangic Scripti
En basit kullanim icin - direkt calistirin!
"""

import sys
from voice_cloner import VoiceCloner

# Windows console encoding fix
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def quick_demo():
    """Hizli demo - sistemi test edin"""
    
    print("""
    ============================================================
         SES KLONLAMA YAPAY ZEKASI - HIZLI BASLANGIC
    ============================================================
    """)
    
    # Sistemi baslat
    print("[*] Sistem baslatiliyor...")
    cloner = VoiceCloner(audio_folder="waw")
    
    print("\n" + "="*60)
    print("[*] Ornek 1: Basit Metin")
    print("="*60)
    
    text1 = "Merhaba! Ben yapay zeka ile olusturulmus bir sesim. Nasilsiniz?"
    output1 = "demo_1_basit.wav"
    
    cloner.clone_voice(text1, output1, language="tr")
    
    print("\n" + "="*60)
    print("[*] Ornek 2: Daha Uzun Metin")
    print("="*60)
    
    text2 = """
    Bu ses klonlama sistemi, yapay zeka teknolojisi kullanarak 
    verilen ses orneklerinden ogrenir ve istediginiz metni dogal 
    bir sekilde konusturabilir. Hem Turkce hem de Ingilizce 
    desteklenmektedir.
    """
    output2 = "demo_2_uzun.wav"
    
    cloner.clone_voice(text2, output2, language="tr")
    
    print("\n" + "="*60)
    print("[*] Ornek 3: Ingilizce")
    print("="*60)
    
    text3 = "Hello! This is a demonstration of voice cloning technology. It sounds pretty natural, doesn't it?"
    output3 = "demo_3_english.wav"
    
    cloner.clone_voice(text3, output3, language="en")
    
    # Kendi metninizi deneyin
    print("\n" + "="*60)
    print("[*] SIMDI SIZ DENEYIN!")
    print("="*60)
    
    while True:
        custom_text = input("\n[*] Konusturulacak metin (cikmak icin 'q'): ").strip()
        
        if custom_text.lower() == 'q':
            break
        
        if not custom_text:
            print("[UYARI] Lutfen bir metin girin!")
            continue
        
        lang = input("[*] Dil (tr/en, varsayilan tr): ").strip() or "tr"
        output_name = input("[*] Dosya adi (varsayilan: custom_output.wav): ").strip() or "custom_output.wav"
        
        try:
            cloner.clone_voice(custom_text, output_name, language=lang)
            print(f"\n[OK] Harika! Ses dosyaniz hazir: {output_name}")
        except Exception as e:
            print(f"\n[HATA] Hata olustu: {e}")
    
    print("\n" + "="*60)
    print("[OK] DEMO TAMAMLANDI!")
    print("="*60)
    print("\n[*] Daha fazla ozellik icin:")
    print("  * Web arayuzu: python web_interface.py")
    print("  * Tam versiyon: python voice_cloner.py")
    print("  * Ses analizi: python analyze_audio.py")
    print("\n[OK] Iyi eglenceler!")


if __name__ == "__main__":
    quick_demo()
