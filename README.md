# 🎵 TuneDown MP3 Ya da MP4 Formatında Müzik İndirici!

YouTube'dan şarkı arayıp MP3 veya MP4 formatında indiren basit bir Python programı.

## 🌟 Özellikler

- 🔍 YouTube'da şarkı arama
- 📋 5 sonuç gösterme (başlık, kanal, süre, izlenme)
- ✅ Kullanıcıdan onay alma
- 🎵 MP3 (sadece ses) formatında indirme
- 🎬 MP4 (video) formatında indirme
- 📁 Otomatik klasör oluşturma (Downloads/YouTube_Muzik)

## 📋 Gereksinimler

- Python 3.7 veya üzeri
- pytubefix kütüphanesi
- **FFmpeg** (MP3 indirme için - opsiyonel)

### FFmpeg Kurulumu

MP3 formatında indirme yapmak istiyorsanız FFmpeg kurmanız gerekir:

**🪟 Windows:**
```bash
# Chocolatey ile
choco install ffmpeg

# Veya manuel: https://ffmpeg.org/download.html
```

**🍎 Mac:**
```bash
brew install ffmpeg
```

**🐧 Linux:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install ffmpeg

# Fedora
sudo dnf install ffmpeg

# Arch
sudo pacman -S ffmpeg
```

**Not:** FFmpeg olmadan sadece MP4 formatında indirebilirsiniz.

## 🚀 Kurulum

1. Repoyu klonlayın:
```bash
git clone https://github.com/kullanici-adin/youtube-downloader.git
cd youtube-downloader
```

2. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

## 💻 Kullanım

Programı çalıştırın:
```bash
python youtube_downloader.py
```

### Adımlar:

1. **Şarkı adını girin**: Program şarkı ismini soracak
2. **Sonuçları görün**: En alakalı 5 şarkı gösterilecek
3. **Seçim yapın**: 1-5 arası numara girin
4. **Onaylayın**: İndirmek istediğinizi onaylayın (e/h)
5. **Format seçin**: MP3 veya MP4 seçin
6. **İndirin**: Şarkı otomatik olarak indirilecek

### Örnek Kullanım:

```
🎼 Şarkı adını girin: Tarkan Şımarık

📋 BULUNAN ŞARKILAR:

1. 🎵 Tarkan - Şımarık (Official Video)
   👤 Kanal: Tarkan
   ⏱️  Süre: 3:45
   👁️  İzlenme: 50,000,000
   🔗 Link: https://www.youtube.com/watch?v=...

Hangi şarkıyı indirmek istersiniz? (1-5, iptal için 0): 1

✅ Seçilen: Tarkan - Şımarık (Official Video)
Bu şarkıyı indirmek istiyor musunuz? (e/h): e

📁 Format Seçimi:
1. 🎵 MP3 (Sadece ses)
2. 🎬 MP4 (Video)
Seçiminiz (1/2): 1

📥 İndiriliyor: Tarkan - Şımarık (Official Video)
🎵 MP3 formatında indiriliyor...
✅ İndirildi: /Users/kullanici/Downloads/YouTube_Muzik/Tarkan - Şımarık.mp3

🎉 İşlem başarılı!
```

## 📂 İndirilen Dosyalar

Tüm dosyalar şu klasöre kaydedilir:
- **Windows**: `C:\Users\KullaniciAdin\Downloads\YouTube_Muzik`
- **Mac/Linux**: `/Users/kullaniciadin/Downloads/YouTube_Muzik`

## ⚠️ Önemli Notlar

- Program sadece eğitim amaçlıdır
- Telif hakkı korumalı içerikleri indirirken dikkatli olun
- YouTube'un kullanım koşullarına uygun davranın
- İndirilen müzikleri ticari amaçla kullanmayın

## 🛠️ Sorun Giderme

### "ModuleNotFoundError: No module named 'pytubefix'"
```bash
pip install pytubefix
```

### "FFmpeg bulunamadı" hatası
Program başladığında FFmpeg kontrolü yapar. Eğer FFmpeg yoksa:
- Program sadece MP4 formatında indirme yapabilir
- MP3 indirmek için yukarıdaki FFmpeg kurulum talimatlarını takip edin
- Kurulum sonrası programı yeniden başlatın

### FFmpeg kurulu ama hata veriyor
```bash
# FFmpeg'in kurulu olduğunu doğrulayın
ffmpeg -version

# PATH'e ekli olduğunu kontrol edin
# Windows: "where ffmpeg"
# Mac/Linux: "which ffmpeg"
```

### İndirme hatası
- İnternet bağlantınızı kontrol edin
- Video özel veya kısıtlı olabilir
- Programı yeniden başlatmayı deneyin

## 📝 Lisans

MIT License - Detaylar için LICENSE dosyasına bakın.


## 👨‍💻 Geliştirici

Selman Farisi Cüzdan - [@selmancuzdan42](https://github.com/selmancuzdan42)

