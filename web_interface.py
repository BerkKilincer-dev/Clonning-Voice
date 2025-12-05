"""
Ses Klonlama Web Arayüzü
Gradio kullanarak kolay kullanımlı web arayüzü
"""

import gradio as gr
import os
from voice_cloner import VoiceCloner
import warnings
warnings.filterwarnings('ignore')


# Voice Cloner'ı başlat
print("🚀 Ses Klonlama sistemi başlatılıyor...")
cloner = VoiceCloner(audio_folder="waw")


def generate_speech(text, language, num_references):
    """
    Web arayüzünden ses üretir.
    
    Args:
        text: Konuşturulacak metin
        language: Dil seçimi
        num_references: Kullanılacak referans ses sayısı
    
    Returns:
        Oluşturulan ses dosyasının yolu
    """
    if not text or len(text.strip()) == 0:
        return None, "⚠️ Lütfen bir metin girin!"
    
    try:
        output_path = "web_output.wav"
        cloner.clone_voice_multi_reference(
            text=text,
            output_path=output_path,
            num_references=int(num_references),
            language=language
        )
        return output_path, f"✅ Ses başarıyla oluşturuldu! ({language.upper()})"
    
    except Exception as e:
        return None, f"❌ Hata: {str(e)}"


def get_audio_info():
    """Yüklü ses dosyaları hakkında bilgi verir."""
    try:
        audio_files = cloner.get_audio_files()
        return f"📊 Toplam {len(audio_files)} ses dosyası mevcut\n🎤 Örnek: {os.path.basename(audio_files[0]) if audio_files else 'Yok'}"
    except Exception as e:
        return f"❌ Hata: {str(e)}"


# Gradio arayüzü
with gr.Blocks(theme=gr.themes.Soft(), title="🎙️ Ses Klonlama AI") as demo:
    
    gr.Markdown(
        """
        # 🎙️ Ses Klonlama Yapay Zekası
        
        Ses örneklerinizi kullanarak istediğiniz metni konuşturun!
        
        **Nasıl Kullanılır:**
        1. Konuşturulacak metni yazın
        2. Dil seçin (Türkçe veya İngilizce)
        3. "Ses Üret" butonuna tıklayın
        4. Oluşturulan sesi dinleyin ve indirin
        """
    )
    
    with gr.Row():
        with gr.Column(scale=2):
            # Giriş alanları
            text_input = gr.Textbox(
                label="📝 Konuşturulacak Metin",
                placeholder="Buraya konuşturulmasını istediğiniz metni yazın...",
                lines=5
            )
            
            with gr.Row():
                language_choice = gr.Radio(
                    choices=["tr", "en"],
                    value="tr",
                    label="🌍 Dil Seçimi",
                    info="tr: Türkçe, en: İngilizce"
                )
                
                num_refs = gr.Slider(
                    minimum=1,
                    maximum=10,
                    value=3,
                    step=1,
                    label="🎤 Referans Ses Sayısı",
                    info="Daha fazla referans = daha iyi kalite (ama daha yavaş)"
                )
            
            generate_btn = gr.Button("🎵 Ses Üret", variant="primary", size="lg")
            
        with gr.Column(scale=1):
            # Bilgi paneli
            info_box = gr.Textbox(
                label="ℹ️ Sistem Bilgisi",
                value=get_audio_info(),
                interactive=False,
                lines=3
            )
    
    # Çıktı alanları
    with gr.Row():
        status_output = gr.Textbox(label="📊 Durum", interactive=False)
    
    audio_output = gr.Audio(
        label="🔊 Oluşturulan Ses",
        type="filepath"
    )
    
    # Örnek metinler
    gr.Markdown("### 📋 Örnek Metinler (Tıklayarak Deneyin)")
    
    with gr.Row():
        example1 = gr.Button("Örnek 1: Selamlaşma", size="sm")
        example2 = gr.Button("Örnek 2: Bilgilendirme", size="sm")
        example3 = gr.Button("Örnek 3: Hikaye", size="sm")
    
    # Event handlers
    generate_btn.click(
        fn=generate_speech,
        inputs=[text_input, language_choice, num_refs],
        outputs=[audio_output, status_output]
    )
    
    example1.click(
        lambda: "Merhaba! Ben yapay zeka tabanlı bir ses klonlama sistemi. Size nasıl yardımcı olabilirim?",
        outputs=text_input
    )
    
    example2.click(
        lambda: "Bu sistem, verilen ses örneklerini kullanarak istediğiniz metni doğal bir şekilde konuşturabilir. Türkçe ve İngilizce dilleri desteklenmektedir.",
        outputs=text_input
    )
    
    example3.click(
        lambda: "Bir varmış bir yokmuş. Evvel zaman içinde, kalbur saman içinde. Teknolojinin insanlığa hediye ettiği en güzel şeylerden biri yapay zeka olmuş.",
        outputs=text_input
    )
    
    gr.Markdown(
        """
        ---
        **💡 İpuçları:**
        - Daha uzun metinler biraz daha fazla zaman alabilir
        - Noktalama işaretleri konuşma tonunu etkiler
        - En iyi sonuçlar için net ve düzgün Türkçe/İngilizce kullanın
        """
    )


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🌐 Web arayüzü başlatılıyor...")
    print("="*60)
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )

