"""
YouTube Şarkı İndirici
Kullanıcıdan şarkı ismi alır, YouTube'da arar ve indirir.
"""

from pytubefix import YouTube, Search
import os
import sys
import subprocess
import shutil
from pathlib import Path

def temizle_ekran():
    """Ekranı temizler"""
    os.system('cls' if os.name == 'nt' else 'clear')

def ffmpeg_kontrol():
    """FFmpeg'in sistemde kurulu olup olmadığını kontrol eder"""
    return shutil.which("ffmpeg") is not None

def ffmpeg_kurulum_mesaji():
    """FFmpeg kurulum talimatlarını gösterir"""
    print("\n" + "!" * 60)
    print("⚠️  FFmpeg bulunamadı!".center(60))
    print("!" * 60)
    print("\nMP3 dönüştürme için FFmpeg gereklidir.")
    print("\n📥 FFmpeg Kurulum Talimatları:\n")
    
    if sys.platform == "win32":
        print("🪟 Windows:")
        print("1. https://ffmpeg.org/download.html adresine gidin")
        print("2. Windows için FFmpeg indirin")
        print("3. Zip dosyasını çıkartın")
        print("4. 'bin' klasörünü sistem PATH'ine ekleyin")
        print("\nVEYA Chocolatey ile:")
        print("   choco install ffmpeg")
        
    elif sys.platform == "darwin":
        print("🍎 Mac:")
        print("Homebrew ile:")
        print("   brew install ffmpeg")
        
    else:  # Linux
        print("🐧 Linux:")
        print("Ubuntu/Debian:")
        print("   sudo apt update")
        print("   sudo apt install ffmpeg")
        print("\nFedora:")
        print("   sudo dnf install ffmpeg")
        print("\nArch:")
        print("   sudo pacman -S ffmpeg")
    
    print("\n" + "-" * 60)
    print("💡 İpucu: FFmpeg olmadan sadece MP4 formatında indirebilirsiniz.")
    print("-" * 60 + "\n")

def youtube_ara(sorgu):
    """YouTube'da şarkı arar ve ilk 5 sonucu döndürür"""
    print(f"\n🔍 '{sorgu}' aranıyor...")
    
    try:
        arama = Search(sorgu)
        sonuclar = arama.results[:5]  # İlk 5 sonuç
        return sonuclar
    except Exception as e:
        print(f"❌ Arama hatası: {e}")
        return []

def video_bilgisi_goster(video, sira):
    """Video bilgilerini gösterir"""
    sure_dakika = video.length // 60
    sure_saniye = video.length % 60
    
    print(f"\n{sira}. 🎵 {video.title}")
    print(f"   👤 Kanal: {video.author}")
    print(f"   ⏱️  Süre: {sure_dakika}:{sure_saniye:02d}")
    print(f"   👁️  İzlenme: {video.views:,}")
    print(f"   🔗 Link: {video.watch_url}")

def video_indir(video, format_turu):
    """Videoyu indirir"""
    try:
        yt = YouTube(video.watch_url)
        
        # İndirme klasörü
        indirme_klasoru = str(Path.home() / "Downloads" / "YouTube_Muzik")
        os.makedirs(indirme_klasoru, exist_ok=True)
        
        print(f"\n📥 İndiriliyor: {yt.title}")
        
        if format_turu == "mp3":
            # FFmpeg kontrolü
            if not ffmpeg_kontrol():
                print("\n❌ FFmpeg bulunamadı! MP3 dönüştürme yapılamıyor.")
                print("💡 MP4 formatında indirmek ister misiniz? (e/h): ", end="")
                cevap = input().strip().lower()
                
                if cevap == 'e':
                    format_turu = "mp4"
                    print("📁 MP4 formatına geçiliyor...\n")
                else:
                    print("\n⚠️  FFmpeg kurulum talimatları için programı yeniden başlatın.")
                    return False
        
        if format_turu == "mp3":
            # Sadece ses indir ve MP3'e çevir
            print("🎵 MP3 formatında indiriliyor...")
            stream = yt.streams.filter(only_audio=True).first()
            
            # Önce geçici dosya olarak indir
            temp_dosya = stream.download(output_path=indirme_klasoru, filename_prefix="temp_")
            
            # FFmpeg ile MP3'e çevir
            mp3_dosya = os.path.join(indirme_klasoru, f"{yt.title}.mp3")
            # Dosya adını temizle (özel karakterleri kaldır)
            mp3_dosya = mp3_dosya.replace('"', '').replace("'", '').replace('|', '').replace('/', '-')
            
            print("🔄 MP3'e dönüştürülüyor...")
            try:
                subprocess.run([
                    'ffmpeg', '-i', temp_dosya,
                    '-vn',  # Video yok
                    '-ar', '44100',  # Ses örnekleme hızı
                    '-ac', '2',  # Stereo
                    '-b:a', '192k',  # Bit hızı
                    mp3_dosya,
                    '-y'  # Üzerine yaz
                ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                
                # Geçici dosyayı sil
                os.remove(temp_dosya)
                print(f"✅ İndirildi: {mp3_dosya}")
                
            except subprocess.CalledProcessError:
                print("❌ MP3 dönüştürme hatası!")
                print(f"⚠️  Ses dosyası indirildi ama dönüştürülemedi: {temp_dosya}")
                return False
            
        else:  # mp4
            # En iyi kalitede video+ses indir
            print("🎬 MP4 formatında indiriliyor...")
            stream = yt.streams.get_highest_resolution()
            dosya_adi = stream.download(output_path=indirme_klasoru)
            print(f"✅ İndirildi: {dosya_adi}")
        
        return True
        
    except Exception as e:
        print(f"❌ İndirme hatası: {e}")
        return False

def ana_program():
    """Ana program akışı"""
    print("=" * 60)
    print("🎵 YOUTUBE MÜZİK İNDİRİCİ 🎵".center(60))
    print("=" * 60)
    
    # FFmpeg kontrolü yap
    ffmpeg_var = ffmpeg_kontrol()
    
    if ffmpeg_var:
        print("✅ FFmpeg bulundu - MP3 ve MP4 indirme mevcut")
    else:
        print("⚠️  FFmpeg bulunamadı - Sadece MP4 indirme mevcut")
        print("💡 MP3 indirmek için FFmpeg kurmanız gerekiyor")
        print("   (Detaylı bilgi için 'ffmpeg' yazın)")
    
    while True:
        # 1. Şarkı adını al
        print("\n" + "-" * 60)
        sarki_adi = input("🎼 Şarkı adını girin (çıkmak için 'q', FFmpeg bilgisi için 'ffmpeg'): ").strip()
        
        if sarki_adi.lower() == 'q':
            print("\n👋 Görüşmek üzere!")
            break
        
        if sarki_adi.lower() == 'ffmpeg':
            ffmpeg_kurulum_mesaji()
            continue
        
        if not sarki_adi:
            print("❌ Lütfen bir şarkı adı girin!")
            continue
        
        # 2. YouTube'da ara
        sonuclar = youtube_ara(sarki_adi)
        
        if not sonuclar:
            print("❌ Sonuç bulunamadı!")
            continue
        
        # 3. Sonuçları göster
        print("\n" + "=" * 60)
        print("📋 BULUNAN ŞARKILAR:".center(60))
        print("=" * 60)
        
        for i, video in enumerate(sonuclar, 1):
            video_bilgisi_goster(video, i)
        
        # 4. Kullanıcıdan seçim al
        print("\n" + "-" * 60)
        try:
            secim = input("Hangi şarkıyı indirmek istersiniz? (1-5, iptal için 0): ").strip()
            
            if secim == '0':
                print("❌ İptal edildi.")
                continue
            
            secim_no = int(secim)
            
            if secim_no < 1 or secim_no > len(sonuclar):
                print("❌ Geçersiz seçim!")
                continue
            
            secilen_video = sonuclar[secim_no - 1]
            
        except ValueError:
            print("❌ Lütfen geçerli bir sayı girin!")
            continue
        
        # 5. Onay al
        print(f"\n✅ Seçilen: {secilen_video.title}")
        onay = input("Bu şarkıyı indirmek istiyor musunuz? (e/h): ").strip().lower()
        
        if onay != 'e':
            print("❌ İndirme iptal edildi.")
            continue
        
        # 6. Format seç
        print("\n📁 Format Seçimi:")
        
        if ffmpeg_var:
            print("1. 🎵 MP3 (Sadece ses)")
            print("2. 🎬 MP4 (Video)")
            format_secim = input("Seçiminiz (1/2): ").strip()
        else:
            print("⚠️  FFmpeg olmadığı için sadece MP4 indirme mevcut")
            print("2. 🎬 MP4 (Video)")
            format_secim = input("MP4 için '2' yazın (veya iptal için başka tuş): ").strip()
        
        if format_secim == '1':
            if ffmpeg_var:
                format_turu = "mp3"
            else:
                print("❌ MP3 indirme için FFmpeg gerekli!")
                print("💡 'ffmpeg' yazarak kurulum talimatlarını görebilirsiniz")
                continue
        elif format_secim == '2':
            format_turu = "mp4"
        else:
            print("❌ Geçersiz format! MP4 seçiliyor...")
            format_turu = "mp4"
        
        # 7. İndir
        basarili = video_indir(secilen_video, format_turu)
        
        if basarili:
            print("\n🎉 İşlem başarılı!")
        
        # Devam etmek ister mi?
        print("\n" + "-" * 60)
        devam = input("Başka bir şarkı indirmek ister misiniz? (e/h): ").strip().lower()
        
        if devam != 'e':
            print("\n👋 Görüşmek üzere!")
            break
        
        temizle_ekran()

if __name__ == "__main__":
    try:
        ana_program()
    except KeyboardInterrupt:
        print("\n\n👋 Program kapatıldı!")
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
