# -*- coding: utf-8 -*-
"""
Profesyonel Ses Klonlama - %100 Benzerlik
Tum ses dosyalarini kullanarak cok daha iyi sonuc
"""

import os
import sys
import torch
import torchaudio
from TTS.api import TTS
import numpy as np
import librosa
import soundfile as sf
import warnings
warnings.filterwarnings('ignore')

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


class ProVoiceCloner:
    def __init__(self, audio_folder="waw"):
        """
        Profesyonel ses klonlama - maksimum benzerlik
        """
        self.audio_folder = audio_folder
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"[*] Cihaz: {self.device}")
        
        if self.device == "cpu":
            print("[!] UYARI: CPU kullaniliyor. GPU olsaydi daha hizli ve kaliteli olurdu.")
        
        print("[*] Profesyonel model yukleniyor...")
        
        try:
            self.tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(self.device)
            print("[OK] Model hazir!")
        except Exception as e:
            print(f"[HATA] {e}")
            raise
    
    def analyze_and_prepare_audio(self):
        """
        Tum ses dosyalarini analiz et ve en iyi olanlari sec
        """
        print("\n[*] Ses dosyalari analiz ediliyor...")
        
        audio_files = [
            os.path.join(self.audio_folder, f)
            for f in sorted(os.listdir(self.audio_folder))
            if f.endswith(('.wav', '.mp3', '.flac'))
        ]
        
        print(f"[*] {len(audio_files)} ses dosyasi bulundu")
        
        # Tum dosyalari kalite kontrolunden gecir
        good_files = []
        
        for audio_file in audio_files[:20]:  # Ilk 20 dosyayi kontrol et
            try:
                # Ses dosyasini yukle
                audio, sr = librosa.load(audio_file, sr=22050)
                
                # Kalite kontrolleri
                duration = len(audio) / sr
                
                # En az 1 saniye olmali
                if duration >= 1.0:
                    # RMS (ses seviyesi) kontrolu
                    rms = np.sqrt(np.mean(audio**2))
                    if rms > 0.01:  # Cok sessiz degil
                        good_files.append(audio_file)
                        
            except Exception as e:
                print(f"[!] {os.path.basename(audio_file)} atlanıyor: {e}")
                continue
        
        print(f"[OK] {len(good_files)} kaliteli ses dosyasi secildi")
        return good_files
    
    def create_combined_reference(self, audio_files, max_duration=30):
        """
        Birden fazla ses dosyasini birlestir - daha iyi referans
        """
        print("\n[*] Birlestirilmis referans olusturuluyor...")
        
        combined_audio = []
        total_duration = 0
        
        for audio_file in audio_files:
            if total_duration >= max_duration:
                break
                
            try:
                audio, sr = librosa.load(audio_file, sr=22050)
                duration = len(audio) / sr
                
                combined_audio.append(audio)
                total_duration += duration
                
            except Exception as e:
                continue
        
        if not combined_audio:
            return None
        
        # Birlestir
        final_audio = np.concatenate(combined_audio)
        
        # Kaydet
        combined_path = "combined_reference.wav"
        sf.write(combined_path, final_audio, 22050)
        
        print(f"[OK] Birlestirilmis referans: {total_duration:.1f} saniye")
        print(f"[OK] Dosya: {combined_path}")
        
        return combined_path
    
    def clone_voice_pro(self, text, output_path="pro_output.wav", language="tr"):
        """
        Profesyonel ses klonlama - maksimum kalite
        """
        print("\n" + "="*60)
        print("PROFESYONEL SES KLONLAMA - MAKSIMUM BENZERLIK")
        print("="*60)
        
        # Ses dosyalarini analiz et
        good_files = self.analyze_and_prepare_audio()
        
        if not good_files:
            print("[HATA] Uygun ses dosyasi bulunamadi!")
            return None
        
        # Birlestirilmis referans olustur
        reference = self.create_combined_reference(good_files[:10])
        
        if reference is None:
            # Birlestirilmediyse ilk dosyayi kullan
            reference = good_files[0]
            print(f"[*] Referans: {os.path.basename(reference)}")
        else:
            print(f"[*] Birlestirilmis referans kullaniliyor (daha iyi sonuc)")
        
        print(f"\n[*] Metin: {text[:70]}{'...' if len(text) > 70 else ''}")
        print(f"[*] Dil: {language}")
        
        print("\n[*] PRO MOD PARAMETRELERI:")
        print("  - Temperature: 0.60 (Cok dogal)")
        print("  - Repetition Penalty: 8.0 (Cok az tekrar)")
        print("  - Top-k: 40 (Daha tutarli)")
        print("  - Top-p: 0.80 (Daha dogal)")
        print("  - Length Penalty: 1.0")
        print("  - Speed: 1.0 (Orjinal hiz)")
        
        print("\n[*] Profesyonel kalite ses uretiliyor...")
        print("[*] Bu 30-90 saniye surebilir...")
        
        try:
            # EN IYI PARAMETRELER
            if hasattr(self.tts, 'tts_to_file'):
                self.tts.tts_to_file(
                    text=text,
                    speaker_wav=reference,
                    language=language,
                    file_path=output_path,
                    
                    # MAKSIMUM KALITE PARAMETRELERI
                    temperature=0.60,        # Daha dogal
                    repetition_penalty=8.0,  # Cok az tekrar
                    top_k=40,               # Daha tutarli kelime secimi
                    top_p=0.80,             # Daha dogal
                    length_penalty=1.0,     # Normal uzunluk
                    speed=1.0,              # Orjinal hiz
                    
                    enable_text_splitting=True
                )
            else:
                wav = self.tts.tts(text=text, speaker_wav=reference, language=language)
                sf.write(output_path, wav, 22050)
            
            print(f"\n[OK] PROFESYONEL KALITE SES HAZIR!")
            print(f"[OK] Dosya: {output_path}")
            
            print("\n[*] BU VERSIYON:")
            print("  ✓ Birlestirilmis referans kullanir")
            print("  ✓ Cok daha dogal tonlama")
            print("  ✓ Minimum tekrar")
            print("  ✓ Orjinale cok yakin")
            
            return output_path
            
        except Exception as e:
            print(f"[HATA] {e}")
            raise


def main():
    """Ana program"""
    print("=" * 60)
    print("  PROFESYONEL SES KLONLAMA")
    print("  Maksimum Benzerlik - %100'e yakin")
    print("=" * 60)
    
    cloner = ProVoiceCloner(audio_folder="waw")
    
    text = input("\n[*] Konusturulacak metin: ").strip()
    if not text:
        print("[HATA] Metin bos olamaz!")
        return
    
    output = input("[*] Dosya adi (varsayilan: pro_ses.wav): ").strip() or "pro_ses.wav"
    if not output.endswith('.wav'):
        output += '.wav'
    
    language = input("[*] Dil (tr/en, varsayilan: tr): ").strip() or "tr"
    
    cloner.clone_voice_pro(text, output, language)
    
    print("\n" + "="*60)
    print("[OK] PROFESYONEL SES TAMAMLANDI!")
    print("="*60)
    print("\n[*] Bu versiyon cok daha iyi olmali!")
    print("[*] Hala tam degil ise, daha fazla ve daha kaliteli")
    print("[*] ses orneklerine ihtiyac var.")


if __name__ == "__main__":
    main()


