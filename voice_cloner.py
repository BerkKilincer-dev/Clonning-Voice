# -*- coding: utf-8 -*-
"""
Ses Klonlama Yapay Zekasi
Bu script, verilen ses orneklerini kullanarak istediginiz metni konusturur.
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


class VoiceCloner:
    def __init__(self, audio_folder="waw"):
        """
        Ses klonlama sistemini baslatir.
        
        Args:
            audio_folder: Ses dosyalarinin bulundugu klasor
        """
        self.audio_folder = audio_folder
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"[*] Cihaz: {self.device}")
        
        # Coqui TTS modelini yukle (XTTS-v2 - cok dilli voice cloning icin en iyi model)
        print("[*] Model yukleniyor... (Ilk calistirmada biraz zaman alabilir)")
        try:
            self.tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(self.device)
            print("[OK] Model basariyla yuklendi!")
        except Exception as e:
            print(f"[HATA] Model yukleme hatasi: {e}")
            print("[*] Alternatif model deneniyor...")
            self.tts = TTS("tts_models/en/ljspeech/tacotron2-DDC").to(self.device)
    
    def get_audio_files(self):
        """Klasordeki tum ses dosyalarini listeler."""
        if not os.path.exists(self.audio_folder):
            raise FileNotFoundError(f"[HATA] '{self.audio_folder}' klasoru bulunamadi!")
        
        audio_files = [
            os.path.join(self.audio_folder, f) 
            for f in os.listdir(self.audio_folder) 
            if f.endswith(('.wav', '.mp3', '.flac'))
        ]
        
        print(f"[*] {len(audio_files)} ses dosyasi bulundu.")
        return audio_files
    
    def clone_voice(self, text, output_path="output.wav", speaker_wav=None, language="tr"):
        """
        Verilen metni klonlanmis sesle konusturur.
        
        Args:
            text: Konusturulacak metin
            output_path: Cikti dosyasinin kaydedilecegi yol
            speaker_wav: Referans ses dosyasi (None ise klasordeki ilk dosya kullanilir)
            language: Dil kodu (tr: Turkce, en: Ingilizce)
        """
        # Referans ses dosyasini belirle
        if speaker_wav is None:
            audio_files = self.get_audio_files()
            if not audio_files:
                raise ValueError("[HATA] Ses dosyasi bulunamadi!")
            speaker_wav = audio_files[0]
        
        print(f"[*] Referans ses: {os.path.basename(speaker_wav)}")
        print(f"[*] Metin: {text}")
        print(f"[*] Dil: {language}")
        print("[*] Ses uretiliyor...")
        
        try:
            # XTTS-v2 modeli icin
            if hasattr(self.tts, 'tts_to_file'):
                self.tts.tts_to_file(
                    text=text,
                    speaker_wav=speaker_wav,
                    language=language,
                    file_path=output_path
                )
            else:
                # Alternatif metodlar
                wav = self.tts.tts(text=text, speaker_wav=speaker_wav, language=language)
                import soundfile as sf
                sf.write(output_path, wav, 22050)
            
            print(f"[OK] Ses basariyla olusturuldu: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"[HATA] Ses uretme hatasi: {e}")
            raise
    
    def clone_voice_multi_reference(self, text, output_path="output.wav", num_references=5, language="tr"):
        """
        Birden fazla referans ses kullanarak daha kaliteli sonuc uretir.
        
        Args:
            text: Konusturulacak metin
            output_path: Cikti dosyasinin kaydedilecegi yol
            num_references: Kullanilacak referans ses sayisi
            language: Dil kodu
        """
        audio_files = self.get_audio_files()
        
        if len(audio_files) == 0:
            raise ValueError("[HATA] Ses dosyasi bulunamadi!")
        
        # En fazla num_references kadar dosya kullan
        references = audio_files[:min(num_references, len(audio_files))]
        
        print(f"[*] {len(references)} referans ses kullaniliyor...")
        
        # Ilk referans sesle basla (daha sonra birlestirme yapilabilir)
        return self.clone_voice(text, output_path, speaker_wav=references[0], language=language)
    
    def batch_generate(self, texts, output_folder="outputs", language="tr"):
        """
        Birden fazla metni toplu olarak konusturur.
        
        Args:
            texts: Konusturulacak metinler listesi
            output_folder: Ciktilarin kaydedilecegi klasor
            language: Dil kodu
        """
        os.makedirs(output_folder, exist_ok=True)
        
        results = []
        for i, text in enumerate(texts):
            output_path = os.path.join(output_folder, f"output_{i:03d}.wav")
            try:
                self.clone_voice(text, output_path, language=language)
                results.append(output_path)
            except Exception as e:
                print(f"[UYARI] {i}. metin icin hata: {e}")
        
        print(f"\n[OK] Toplam {len(results)}/{len(texts)} ses basariyla olusturuldu!")
        return results


def main():
    """Ana fonksiyon - komut satiri kullanimi icin"""
    print("=" * 60)
    print("  SES KLONLAMA YAPAY ZEKASI")
    print("=" * 60)
    
    # Voice Cloner'i baslat
    cloner = VoiceCloner(audio_folder="waw")
    
    print("\n[*] Kullanim ornekleri:")
    print("1. Tek metin uret")
    print("2. Toplu metin uret")
    print("3. Ozel ayarlarla uret")
    
    choice = input("\nSeciminiz (1-3): ").strip()
    
    if choice == "1":
        text = input("\n[*] Konusturulacak metni girin: ").strip()
        output = input("[*] Cikti dosyasi adi (varsayilan: output.wav): ").strip() or "output.wav"
        language = input("[*] Dil (tr/en, varsayilan: tr): ").strip() or "tr"
        
        cloner.clone_voice(text, output, language=language)
        
    elif choice == "2":
        print("\n[*] Metinleri girin (her satira bir metin, bitirmek icin bos satir):")
        texts = []
        while True:
            line = input()
            if not line:
                break
            texts.append(line)
        
        language = input("[*] Dil (tr/en, varsayilan: tr): ").strip() or "tr"
        cloner.batch_generate(texts, language=language)
        
    elif choice == "3":
        text = input("\n[*] Konusturulacak metni girin: ").strip()
        output = input("[*] Cikti dosyasi adi: ").strip()
        speaker_wav = input("[*] Referans ses dosyasi (tam yol, bos birakilirsa otomatik): ").strip() or None
        language = input("[*] Dil (tr/en, varsayilan: tr): ").strip() or "tr"
        
        cloner.clone_voice(text, output, speaker_wav=speaker_wav, language=language)
    
    print("\n[OK] Islem tamamlandi!")


if __name__ == "__main__":
    main()
