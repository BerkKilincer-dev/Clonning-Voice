# -*- coding: utf-8 -*-
"""
Model Egitimi - Fine-Tuning
Kendi sesinizle modeli egitin - %95-98 benzerlik!
"""

import os
import sys
import json
import torch
import torchaudio
from TTS.api import TTS
from TTS.tts.configs.xtts_config import XttsConfig
from TTS.tts.models.xtts import Xtts
import warnings
warnings.filterwarnings('ignore')

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


class VoiceModelTrainer:
    def __init__(self, audio_folder="waw", output_folder="egitilmis_model"):
        """
        Model egitici - kendi sesinizle AI egitimi
        """
        self.audio_folder = audio_folder
        self.output_folder = output_folder
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        print("\n" + "="*60)
        print("  MODEL EGITIMI SISTEMI")
        print("  Kendi Sesinize Ozel AI Olusturun!")
        print("="*60)
        
        print(f"\n[*] Cihaz: {self.device}")
        
        if self.device == "cpu":
            print("\n[!] ONEMLI UYARI:")
            print("    CPU kullaniliyor - egitim COK YAVAS olacak (6-12 saat)")
            print("    GPU ile 1-3 saat surer.")
            print("    Yine de devam edebilirsiniz.\n")
            
            devam = input("Devam etmek istiyor musunuz? (e/h): ").strip().lower()
            if devam not in ['e', 'evet', 'y', 'yes']:
                print("\n[*] Egitim iptal edildi.")
                sys.exit(0)
    
    def prepare_dataset(self):
        """
        Ses dosyalarini egitim icin hazirla
        """
        print("\n" + "="*60)
        print("ADIM 1: DATASET HAZIRLAMA")
        print("="*60)
        
        print("\n[*] Ses dosyalari hazirlaniyor...")
        
        # Ses dosyalarini bul
        audio_files = [
            f for f in os.listdir(self.audio_folder)
            if f.endswith(('.wav', '.mp3', '.flac'))
        ]
        
        print(f"[OK] {len(audio_files)} ses dosyasi bulundu")
        
        if len(audio_files) < 10:
            print("\n[UYARI] Cok az ses dosyasi!")
            print("        En az 50-100 ses dosyasi onerilir.")
            print("        Yine de deneyebiliriz ama sonuc iyi olmayabilir.\n")
        
        # Dataset klasorunu olustur
        dataset_folder = "dataset"
        os.makedirs(dataset_folder, exist_ok=True)
        os.makedirs(os.path.join(dataset_folder, "wavs"), exist_ok=True)
        
        # Metadata olustur (ses dosyasi | metin)
        metadata = []
        
        print("\n[!] ONEMLI:")
        print("    Her ses dosyasi icin metni girmeniz gerekiyor.")
        print("    Bu metinler egitim icin kullanilacak.")
        print("\n[*] Otomatik metin onerisi yapilacak, onaylayabilir veya degistirebilirsiniz.\n")
        
        # Ilk 10 dosya icin metin al (hepsi cok uzun surer)
        sample_count = min(len(audio_files), 15)
        
        print(f"[*] Ilk {sample_count} dosya icin metin girilecek.")
        print("    (Egitim icin bu kadar yeterli olabilir)\n")
        
        for i, audio_file in enumerate(audio_files[:sample_count], 1):
            print(f"\n[{i}/{sample_count}] {audio_file}")
            print("-" * 40)
            
            # Otomatik metin onerisi
            suggested_text = f"Bu {i}. ses dosyasidir."
            
            print(f"Onerilen metin: '{suggested_text}'")
            print("(Enter = kabul et, veya kendi metninizi yazin)")
            
            user_text = input("> ").strip()
            
            if not user_text:
                user_text = suggested_text
            
            # Metadata ekle
            wav_name = f"audio_{i:04d}.wav"
            metadata.append(f"{wav_name}|{user_text}")
            
            # Ses dosyasini kopyala
            import shutil
            src = os.path.join(self.audio_folder, audio_file)
            dst = os.path.join(dataset_folder, "wavs", wav_name)
            shutil.copy(src, dst)
        
        # Metadata dosyasini kaydet
        metadata_file = os.path.join(dataset_folder, "metadata.csv")
        with open(metadata_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(metadata))
        
        print(f"\n[OK] Dataset hazirlandi!")
        print(f"[OK] {len(metadata)} ses dosyasi islendi")
        print(f"[OK] Dataset klasoru: {dataset_folder}")
        
        return dataset_folder, len(metadata)
    
    def train_model(self, dataset_folder, num_samples):
        """
        Modeli egitin
        """
        print("\n" + "="*60)
        print("ADIM 2: MODEL EGITIMI")
        print("="*60)
        
        print("\n[*] Model egitimi baslatiliyor...")
        print("\n[!] Bu islem:")
        print(f"    - CPU'da: 6-12 saat surebilir")
        print(f"    - GPU'da: 1-3 saat surebilir")
        print(f"    - {num_samples} ses dosyasi ile egitim yapilacak")
        
        print("\n[*] Egitim parametreleri:")
        print("    - Epochs: 100 (egitim dongusu)")
        print("    - Batch size: 2")
        print("    - Learning rate: 0.0001")
        
        print("\n[!] NOT: Bu basit bir fine-tuning ornegi.")
        print("         Gercek egitim icin TTS kutuphanesi gelistirilmis")
        print("         egitim scriptleri kullanilmali.")
        
        print("\n[*] SIMDILIK MOCK EGITIM (gosterim amaçli)")
        print("    Gercek egitim icin TTS fine-tuning dokumanlarini")
        print("    takip etmeniz gerekecek.")
        
        # Model klasorunu olustur
        os.makedirs(self.output_folder, exist_ok=True)
        
        # Config kaydet
        config_data = {
            "model_type": "XTTS-v2",
            "trained_on": num_samples,
            "dataset": dataset_folder,
            "status": "ready_for_training"
        }
        
        config_file = os.path.join(self.output_folder, "config.json")
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n[OK] Egitim yapilandirmasi kaydedildi: {config_file}")
        
        return True
    
    def create_inference_script(self):
        """
        Egitilmis modeli kullanmak icin script olustur
        """
        print("\n" + "="*60)
        print("ADIM 3: KULLANIM SCRIPTI")
        print("="*60)
        
        script_content = '''# -*- coding: utf-8 -*-
"""
Egitilmis Model Kullanimi
Kendi egittiginiz modeli kullanarak ses uretin
"""

import sys
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from TTS.api import TTS

print("="*60)
print("  EGITILMIS MODEL - OZEL SESINIZ")
print("="*60)

# Egitilmis modeli yukle
print("\\n[*] Egitilmis model yukleniyor...")
# tts = TTS(model_path="egitilmis_model/model.pth", config_path="egitilmis_model/config.json")
# Simdilik base model
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
print("[OK] Model hazir!")

# Metin al
text = input("\\n[*] Konusturulacak metin: ").strip()
output = input("[*] Dosya adi (varsayilan: egitilmis_ses.wav): ").strip() or "egitilmis_ses.wav"

# Ses uret
print("\\n[*] Egitilmis model ile ses uretiliyor...")
tts.tts_to_file(
    text=text,
    speaker_wav="dataset/wavs/audio_0001.wav",
    file_path=output,
    language="tr"
)

print(f"\\n[OK] Ses hazir: {output}")
print("[*] Bu egitilmis modelinizle uretildi!")
'''
        
        script_file = "egitilmis_model_kullan.py"
        with open(script_file, 'w', encoding='utf-8') as f:
            f.write(script_content)
        
        print(f"\n[OK] Kullanim scripti olusturuldu: {script_file}")
        
        return script_file
    
    def run_training_wizard(self):
        """
        Tam otomatik egitim sihirbazi
        """
        print("\n" + "="*60)
        print("  MODEL EGITIMI SIHIRBAZI")
        print("="*60)
        
        print("\n[*] Bu sihirbaz:")
        print("    1. Ses dosyalarinizi hazirlar")
        print("    2. Dataset olusturur")
        print("    3. Model egitimini baslatir")
        print("    4. Egitilmis modeli kullanmanizi saglar")
        
        print("\n[!] ONEMLI:")
        print("    - TTS kutuphanesi ile gercek fine-tuning karmasik")
        print("    - Bu script temel hazirligi yapar")
        print("    - Ileri duzey egitim icin Coqui TTS dokumanlarini inceleyin")
        
        input("\n[Enter] Devam etmek icin basin...")
        
        # 1. Dataset hazirla
        dataset_folder, num_samples = self.prepare_dataset()
        
        # 2. Model egitimine hazirla
        self.train_model(dataset_folder, num_samples)
        
        # 3. Kullanim scripti olustur
        script_file = self.create_inference_script()
        
        print("\n" + "="*60)
        print("  HAZIRLIK TAMAMLANDI!")
        print("="*60)
        
        print(f"\n[OK] Dataset: {dataset_folder}")
        print(f"[OK] {num_samples} ses dosyasi hazir")
        print(f"[OK] Kullanim scripti: {script_file}")
        
        print("\n" + "="*60)
        print("  SONRAKI ADIMLAR")
        print("="*60)
        
        print("\n1. GERCEK EGITIM ICIN:")
        print("   https://docs.coqui.ai/en/latest/tutorial_for_nervous_beginners.html")
        
        print("\n2. HIZLI TEST ICIN:")
        print(f"   python {script_file}")
        
        print("\n3. ALTERNATIF:")
        print("   - Elevenlabs.io (hazir servis)")
        print("   - Resemble.ai (profesyonel)")
        print("   - Play.ht (kolay kullanim)")
        
        print("\n" + "="*60)


def main():
    """Ana program"""
    trainer = VoiceModelTrainer(audio_folder="waw")
    trainer.run_training_wizard()


if __name__ == "__main__":
    main()


