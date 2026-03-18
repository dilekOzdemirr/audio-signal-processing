import numpy as np
import matplotlib.pyplot as plt
import soundfile as sf
import librosa
import librosa.display
import scipy.signal as signal
import os

def plot_waveform_and_spectrogram(y, sr, title, output_filename):
    """Bir sinyalin dalga formunu ve spektrogramını çizer ve dosyaya kaydeder."""
    fig, axs = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    fig.suptitle(title, fontsize=16)
    
    librosa.display.waveshow(y, sr=sr, ax=axs[0], color='dodgerblue')
    axs[0].set_title('Dalga Formu')
    axs[0].set_ylabel('Genlik')
    axs[0].grid(True, linestyle='--', alpha=0.6)
    
    D = librosa.stft(y)
    S_db = librosa.amplitude_to_db(np.abs(D), ref=np.max)
    img = librosa.display.specshow(S_db, sr=sr, x_axis='time', y_axis='hz', ax=axs[1])
    fig.colorbar(img, ax=axs[1], format='%+2.0f dB', label='Yoğunluk (dB)')
    axs[1].set_title('Spektrogram')
    axs[1].set_xlabel('Zaman (s)')
    axs[1].set_ylabel('Frekans (Hz)')
    
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(output_filename)
    plt.show()

ses_dosyalari = ["23253516_kayit1.wav", "23253516_kayit2.wav"]

for dosya_yolu in ses_dosyalari:
    print(f"--- İşlem Başlatıldı: {dosya_yolu} ---")

    dosya_adi = os.path.splitext(os.path.basename(dosya_yolu))[0]

    try:
        y, sr = librosa.load(dosya_yolu, sr=None)
        
        plot_waveform_and_spectrogram(y, sr, 
                                      title=f"{dosya_adi} - Orijinal Sinyal", 
                                      output_filename=f"{dosya_adi}_01_orijinal.png")

        variance = np.var(y)
        noise_amp = 0.25  
        noise = np.random.normal(0, np.sqrt(variance) * noise_amp, len(y))
        y_noisy = y + noise

        plot_waveform_and_spectrogram(y_noisy, sr, 
                                      title=f"{dosya_adi} - Gürültülü Sinyal", 
                                      output_filename=f"{dosya_adi}_02_gurultulu.png")
        sf.write(f'{dosya_adi}_gurultulu.wav', y_noisy, sr)

        cutoff_low = 3000.0
        b_low, a_low = signal.butter(5, cutoff_low, btype='low', fs=sr)
        y_lowpass = signal.lfilter(b_low, a_low, y_noisy)
        
        plot_waveform_and_spectrogram(y_lowpass, sr, 
                                      title=f"{dosya_adi} - Alçak Geçiren Filtre Uygulanmış", 
                                      output_filename=f"{dosya_adi}_03_alçak_geciren.png")
        sf.write(f'{dosya_adi}_alçak_geciren.wav', y_lowpass, sr)

        cutoff_high = 500.0
        b_high, a_high = signal.butter(5, cutoff_high, btype='high', fs=sr)
        y_highpass = signal.lfilter(b_high, a_high, y_noisy)

        plot_waveform_and_spectrogram(y_highpass, sr, 
                                      title=f"{dosya_adi} - Yüksek Geçiren Filtre Uygulanmış", 
                                      output_filename=f"{dosya_adi}_04_yuksek_geciren.png")
        sf.write(f'{dosya_adi}_yuksek_geciren.wav', y_highpass, sr)

        print(f"[{dosya_adi}] için MFCC analizi yapılıyor...")
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13) 

        fig_mfcc, ax_mfcc = plt.subplots(figsize=(12, 6))
        img_mfcc = librosa.display.specshow(mfccs, sr=sr, x_axis='time', ax=ax_mfcc)
        fig_mfcc.colorbar(img_mfcc, ax=ax_mfcc, label='MFCC Katsayısı')
        ax_mfcc.set_title(f'{dosya_adi} - MFCC Analizi')
        plt.tight_layout()
        plt.savefig(f"{dosya_adi}_05_mfcc.png")
        plt.close(fig_mfcc)

        print(f"--- İşlem Tamamlandı: {dosya_yolu} ---\n")

    except FileNotFoundError:
        print(f"HATA: '{dosya_yolu}' adında bir dosya bulunamadı. Lütfen dosyanın klasörde olduğundan emin olun.")
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

print("Tüm dosyalar için işlemler tamamlandı.")