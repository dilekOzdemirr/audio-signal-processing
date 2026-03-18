# Audio Signal Processing & Analysis 🎧📊

Bu proje, Python kullanılarak dijital ses sinyalleri üzerinde temel sinyal işleme (signal processing) ve özellik çıkarımı tekniklerinin uygulandığı bir çalışmadır. İki farklı ses kaydı (.wav) üzerinde gürültü ekleme, filtreleme ve frekans analizi işlemleri gerçekleştirilmiştir.

## 🚀 Proje İçeriği ve Özellikler

Bu script (`odev.py`) çalıştırıldığında sırasıyla aşağıdaki işlemleri gerçekleştirir ve sonuçları grafik (.png) olarak kaydeder/gösterir:

1. **Orijinal Sinyal Analizi:** Ses dosyasının zaman uzayındaki (time-domain) dalga formunun çizdirilmesi.
2. **Gürültü Ekleme (Noisy Signal):** Orijinal ses sinyaline yapay beyaz gürültü (white noise) eklenmesi.
3. **Alçak Geçiren Filtre (Low-Pass Filter):** Gürültülü sinyaldeki yüksek frekanslı bileşenlerin temizlenmesi.
4. **Yüksek Geçiren Filtre (High-Pass Filter):** Sinyaldeki düşük frekanslı bileşenlerin süzülmesi.
5. **MFCC Çıkarımı (Mel-Frequency Cepstral Coefficients):** Konuşma ve ses tanıma sistemlerinde (speech recognition) sıklıkla kullanılan MFCC özelliklerinin matris olarak elde edilmesi ve spektrogram şeklinde görselleştirilmesi.

## 🛠️ Kullanılan Teknolojiler
* **Python**
* **SciPy / Librosa:** Sinyal işleme, filtre tasarımı ve MFCC çıkarımı işlemleri için.
* **Matplotlib:** Dalga formları ve MFCC spektrogramlarının görselleştirilmesi için.
* **NumPy:** Matris ve dizi işlemleri için.

## ⚙️ Kurulum ve Çalıştırma

Projeyi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyebilirsiniz:

1. Repoyu bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/dilekOzdemirr/audio-signal-processing.git](https://github.com/dilekOzdemirr/audio-signal-processing.git)
