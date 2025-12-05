# -*- coding: utf-8 -*-
"""
Ses dosyalarini analiz eden yardimci script
"""

import os
import sys
import librosa
import numpy as np
import soundfile as sf
from pathlib import Path

# Windows console encoding fix
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


class AudioAnalyzer:
    def __init__(self, audio_folder="waw"):
        self.audio_folder = audio_folder
    
    def analyze_file(self, file_path):
        """Tek bir ses dosyasını analiz eder."""
        try:
            # Ses dosyasını yükle
            audio, sr = librosa.load(file_path, sr=None)
            duration = librosa.get_duration(y=audio, sr=sr)
            
            # Temel özellikler
            rms = librosa.feature.rms(y=audio)[0]
            zcr = librosa.feature.zero_crossing_rate(audio)[0]
            
            return {
                'file': os.path.basename(file_path),
                'duration': duration,
                'sample_rate': sr,
                'samples': len(audio),
                'rms_mean': float(np.mean(rms)),
                'rms_std': float(np.std(rms)),
                'zcr_mean': float(np.mean(zcr)),
                'channels': 1 if audio.ndim == 1 else audio.shape[0]
            }
        except Exception as e:
            return {'file': os.path.basename(file_path), 'error': str(e)}
    
    def analyze_all(self):
        """Klasördeki tüm ses dosyalarını analiz eder."""
        if not os.path.exists(self.audio_folder):
            print(f"❌ '{self.audio_folder}' klasörü bulunamadı!")
            return []
        
        audio_files = [
            os.path.join(self.audio_folder, f)
            for f in os.listdir(self.audio_folder)
            if f.endswith(('.wav', '.mp3', '.flac'))
        ]
        
        print(f"🔍 {len(audio_files)} ses dosyası analiz ediliyor...")
        
        results = []
        for i, file in enumerate(audio_files, 1):
            print(f"  [{i}/{len(audio_files)}] {os.path.basename(file)}")
            result = self.analyze_file(file)
            results.append(result)
        
        return results
    
    def print_summary(self, results):
        """Analiz sonuçlarının özetini yazdırır."""
        print("\n" + "="*60)
        print("📊 SES DOSYALARI ANALİZ SONUÇLARI")
        print("="*60)
        
        if not results:
            print("❌ Analiz edilecek dosya bulunamadı.")
            return
        
        # Hatalı dosyalar
        errors = [r for r in results if 'error' in r]
        if errors:
            print(f"\n⚠️  {len(errors)} dosyada hata:")
            for e in errors:
                print(f"  - {e['file']}: {e['error']}")
        
        # Başarılı analizler
        valid = [r for r in results if 'error' not in r]
        if not valid:
            return
        
        print(f"\n✅ Başarıyla analiz edilen: {len(valid)} dosya")
        
        # İstatistikler
        total_duration = sum(r['duration'] for r in valid)
        avg_duration = total_duration / len(valid)
        
        sample_rates = set(r['sample_rate'] for r in valid)
        
        print(f"\n📈 İstatistikler:")
        print(f"  • Toplam süre: {total_duration:.2f} saniye ({total_duration/60:.2f} dakika)")
        print(f"  • Ortalama süre: {avg_duration:.2f} saniye")
        print(f"  • En kısa: {min(r['duration'] for r in valid):.2f} saniye")
        print(f"  • En uzun: {max(r['duration'] for r in valid):.2f} saniye")
        print(f"  • Sample rate(ler): {', '.join(map(str, sample_rates))} Hz")
        
        print(f"\n📋 Detaylı Liste:")
        print(f"{'Dosya':<20} {'Süre':<10} {'Sample Rate':<12} {'Örnekler':<12}")
        print("-" * 60)
        
        for r in valid[:10]:  # İlk 10 dosya
            print(f"{r['file']:<20} {r['duration']:<10.2f} {r['sample_rate']:<12} {r['samples']:<12}")
        
        if len(valid) > 10:
            print(f"  ... ve {len(valid) - 10} dosya daha")
        
        # Kalite değerlendirmesi
        print(f"\n💡 Değerlendirme:")
        if total_duration < 60:
            print("  ⚠️  Toplam ses süresi biraz kısa. Daha iyi sonuçlar için en az 2-3 dakika ses önerilir.")
        else:
            print("  ✅ Ses süresi yeterli.")
        
        if len(sample_rates) > 1:
            print("  ⚠️  Farklı sample rate'ler tespit edildi. Tutarlılık için tüm dosyalar aynı rate'e dönüştürülebilir.")
        else:
            print("  ✅ Tüm dosyalar aynı sample rate'e sahip.")


def main():
    print("🎵 Ses Dosyaları Analiz Aracı\n")
    
    analyzer = AudioAnalyzer(audio_folder="waw")
    results = analyzer.analyze_all()
    analyzer.print_summary(results)
    
    print("\n✨ Analiz tamamlandı!")


if __name__ == "__main__":
    main()

