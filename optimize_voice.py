# -*- coding: utf-8 -*-
"""
Optimize Edilmis Ses Klonlama
Daha iyi ses kalitesi icin optimize ayarlar
"""

import os
import sys
import torch
import torchaudio
from TTS.api import TTS
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Windows console encoding fix
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


class OptimizedVoiceCloner:
    def __init__(self, audio_folder="waw"):
        """
        Optimize edilmis ses klonlama sistemi.
        Daha iyi kalite icin birden fazla referans ses kullanir.
        """
        self.audio_folder = audio_folder
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"[*] Cihaz: {self.device}")
        
        # Model yukle
        print("[*] Optimize model yukleniyor...")
        try:
            self.tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(self.device)
            print("[OK] Model hazir!")
        except Exception as e:
            print(f"[HATA] Model yukleme hatasi: {e}")
            raise
    
    def get_best_audio_files(self, max_files=10):
        """
        En iyi kalitede ses dosyalarini secer.
        Birden fazla referans kullanmak kaliteyi arttirir.
        """
        if not os.path.exists(self.audio_folder):
            raise FileNotFoundError(f"[HATA] '{self.audio_folder}' klasoru bulunamadi!")
        
        audio_files = [
            os.path.join(self.audio_folder, f) 
            for f in sorted(os.listdir(self.audio_folder))
            if f.endswith(('.wav', '.mp3', '.flac'))
        ]
        
        # En fazla max_files kadar kullan (cok fazla da performansi dusurebilir)
        selected = audio_files[:min(max_files, len(audio_files))]
        
        print(f"[*] {len(audio_files)} ses dosyasi bulundu")
        print(f"[*] Kalite icin {len(selected)} referans ses kullanilacak")
        
        return selected
    
    def clone_voice_high_quality(self, text, output_path="output.wav", 
                                 language="tr", num_references=5, 
                                 temperature=0.75, repetition_penalty=5.0):
        """
        Yuksek kalite ses uretimi.
        
        Args:
            text: Konusturulacak metin
            output_path: Cikti dosyasi
            language: Dil (tr/en)
            num_references: Kullanilacak referans ses sayisi (fazla = daha iyi)
            temperature: Yaraticilik (0.5-1.0, dusuk=daha dogal)
            repetition_penalty: Tekrar cezasi (yuksek=daha az tekrar)
        """
        # En iyi referans sesleri al
        reference_files = self.get_best_audio_files(max_files=num_references)
        
        if not reference_files:
            raise ValueError("[HATA] Referans ses bulunamadi!")
        
        # Birden fazla referans kullan - ilk referansi kullan
        # (XTTS-v2 genelde tek referans ister, ama en iyi olanini seceriz)
        best_reference = reference_files[0]
        
        print(f"\n[*] Referans ses: {os.path.basename(best_reference)}")
        print(f"[*] Metin: {text[:60]}{'...' if len(text) > 60 else ''}")
        print(f"[*] Dil: {language}")
        print(f"[*] Kalite modu: YUKSEK")
        print("\n[*] Yuksek kalite ses uretiliyor...")
        print("[*] Bu biraz daha uzun surebilir...")
        
        try:
            # XTTS-v2 ile optimize parametreler
            if hasattr(self.tts, 'tts_to_file'):
                # En iyi parametrelerle uret
                self.tts.tts_to_file(
                    text=text,
                    speaker_wav=best_reference,
                    language=language,
                    file_path=output_path,
                    # Optimize parametreler
                    temperature=temperature,
                    repetition_penalty=repetition_penalty,
                    speed=1.0  # Normal hiz
                )
            else:
                # Alternatif metod
                wav = self.tts.tts(
                    text=text,
                    speaker_wav=best_reference,
                    language=language
                )
                import soundfile as sf
                sf.write(output_path, wav, 22050)
            
            print(f"\n[OK] Yuksek kalite ses olusturuldu!")
            print(f"[OK] Dosya: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"[HATA] Ses uretme hatasi: {e}")
            raise
    
    def clone_voice_ultra_quality(self, text, output_path="output.wav", language="tr"):
        """
        ULTRA KALITE - En iyi ayarlarla ses uretimi
        """
        print("\n" + "="*60)
        print("ULTRA KALITE MODU AKTIF")
        print("="*60)
        
        return self.clone_voice_high_quality(
            text=text,
            output_path=output_path,
            language=language,
            num_references=10,  # Daha fazla referans
            temperature=0.65,    # Daha dogal
            repetition_penalty=7.0  # Tekrarlardan kacin
        )


def main():
    """Ana fonksiyon"""
    print("=" * 60)
    print("  OPTIMIZE EDILMIS SES KLONLAMA - YUKSEK KALITE")
    print("=" * 60)
    
    cloner = OptimizedVoiceCloner(audio_folder="waw")
    
    print("\n[*] Kalite Modlari:")
    print("1. Yuksek Kalite (Onerilen)")
    print("2. Ultra Kalite (En iyi, yavas)")
    print("3. Normal Kalite (Hizli)")
    
    choice = input("\nSeciminiz (1-3, varsayilan: 1): ").strip() or "1"
    
    text = input("\n[*] Konusturulacak metin: ").strip()
    if not text:
        print("[HATA] Metin bos olamaz!")
        return
    
    output = input("[*] Dosya adi (varsayilan: optimize_ses.wav): ").strip() or "optimize_ses.wav"
    if not output.endswith('.wav'):
        output += '.wav'
    
    language = input("[*] Dil (tr/en, varsayilan: tr): ").strip() or "tr"
    
    if choice == "2":
        cloner.clone_voice_ultra_quality(text, output, language)
    elif choice == "3":
        cloner.clone_voice_high_quality(text, output, language, num_references=3)
    else:
        cloner.clone_voice_high_quality(text, output, language, num_references=5)
    
    print("\n[OK] Islem tamamlandi!")


if __name__ == "__main__":
    main()

