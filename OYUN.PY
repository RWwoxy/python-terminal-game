import random
import time
import os
 
class CounterNationV2:
    def __init__(self):
        self.can = 100
        self.cephane = 30
        self.dusman_can = 100
        self.skor = 0
        self.level = 1
        self.oyun_devam = True
        self.silah = "AK-47"
        self.silah_hasi = 25
        self.para = 1000
        self.kill_sayisi = 0
        self.oyuncu_adi = ""
        
    def ekrani_temizle(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def banner_goster(self):
        print("╔══════════════════════════════════════════════╗")
        print("║             🎯 COUNTERNATION V2 🎯           ║")
        print("║              TERMINAL FPS OYUNU              ║")
        print("╚══════════════════════════════════════════════╝")
        print()
    
    def durum_goster(self):
        self.banner_goster()
        print("╔══════════════════════════════════════════════╗")
        print("║                 📊 SAVAŞ DURUMU             ║")
        print("╠══════════════════════════════════════════════╣")
        print(f"║ ❤️  Sağlık:      {self.can:<3}/100              ║")
        print(f"║ 🔫 Cephane:     {self.cephane:<3}/30              ║")
        print(f"║ 🎯 Silah:       {self.silah:<12}        ║")
        print(f"║ 💀 Düşman Canı: {self.dusman_can:<3}                 ║")
        print(f"║ ⭐ Skor:        {self.skor:<6}             ║")
        print(f"║ 💰 Para:        ${self.para:<5}             ║")
        print(f"║ 🎮 Level:       {self.level:<2}                  ║")
        print(f"║ 💀 Kill Sayısı: {self.kill_sayisi:<2}                 ║")
        print("╚══════════════════════════════════════════════╝")
        print()
    
    def silah_satin_al(self):
        self.ekrani_temizle()
        self.banner_goster()
        print("╔══════════════════════════════════════════════╗")
        print("║                 🛒 SİLAH MAĞAZASI           ║")
        print("╠══════════════════════════════════════════════╣")
        print("║ 1. 🔫 AK-47        - Hasar: 25 - $800       ║")
        print("║ 2. 🔫 M4A1         - Hasar: 20 - $600       ║")
        print("║ 3. 🔫 AWP          - Hasar: 80 - $1500      ║")
        print("║ 4. 🔫 Desert Eagle - Hasar: 35 - $400       ║")
        print("║ 5. 💊 Sağlık Kiti  - +50 Can   - $300       ║")
        print("║ 6. 🎒 Cephane      - +30 Mermi - $200       ║")
        print("║ 0. 🔙 Geri Dön                              ║")
        print("╚══════════════════════════════════════════════╝")
        print(f"║ 💰 Mevcut Paran: ${self.para:<5}             ║")
        print("╚══════════════════════════════════════════════╝")
        
        try:
            secim = input("\nSeçimin (0-6): ").strip()
            
            if secim == "1" and self.para >= 800:
                self.silah = "AK-47"
                self.silah_hasi = 25
                self.para -= 800
                print("✅ AK-47 satın alındı!")
            elif secim == "2" and self.para >= 600:
                self.silah = "M4A1"
                self.silah_hasi = 20
                self.para -= 600
                print("✅ M4A1 satın alındı!")
            elif secim == "3" and self.para >= 1500:
                self.silah = "AWP"
                self.silah_hasi = 80
                self.para -= 1500
                print("✅ AWP satın alındı!")
            elif secim == "4" and self.para >= 400:
                self.silah = "Desert Eagle"
                self.silah_hasi = 35
                self.para -= 400
                print("✅ Desert Eagle satın alındı!")
            elif secim == "5" and self.para >= 300:
                self.can = min(100, self.can + 50)
                self.para -= 300
                print("✅ Sağlık kiti kullanıldı! +50 Can")
            elif secim == "6" and self.para >= 200:
                self.cephane += 30
                self.para -= 200
                print("✅ Cephane satın alındı! +30 Mermi")
            elif secim == "0":
                return
            else:
                print("❌ Yetersiz para veya geçersiz seçim!")
            
            time.sleep(2)
        except:
            print("❌ Geçersiz seçim!")
            time.sleep(1)
    
    def ates_et(self):
        if self.cephane <= 0:
            print("❌ Cephane kalmadı! Mağazadan alabilirsin.")
            return False
        
        self.cephane -= 1
        vurus_sansi = random.randint(1, 10)
        
        if vurus_sansi >= 3:  # %70 isabet şansı
            hasar = random.randint(self.silah_hasi - 5, self.silah_hasi + 5)
            self.dusman_can -= hasar
            print(f"🎯 İsabetli atış! Düşmana {hasar} hasar!")
            
            if self.dusman_can <= 0:
                self.dusman_öldü()
            else:
                print(f"💀 Düşmanın kalan canı: {self.dusman_can}")
        else:
            print("💨 Iskaladın! Düşman kaçırdı.")
        
        return True
    
    def yeniden_doldur(self):
        if self.cephane >= 30:
            print("✅ Zaten maksimum cephane!")
            return
        
        print("🔫 Cephane yeniden dolduruluyor...")
        time.sleep(2)
        self.cephane = 30
        print("✅ Cephane doldu! +30 Mermi")
        time.sleep(1)
    
    def dusman_saldirisi(self):
        saldiri_sansi = random.randint(1, 10)
        
        if saldiri_sansi >= 4:  # %60 saldırı şansı
            hasar = random.randint(8, 20) + (self.level * 2)
            self.can -= hasar
            print(f"💥 Düşman ateş açtı! {hasar} hasar aldın!")
            
            if self.can <= 0:
                self.oyun_bitti()
        else:
            print("✅ Düşmanın ateşinden kaçtın!")
    
    def dusman_öldu(self):
        puan = self.level * 100
        para_kazanci = random.randint(200, 500)
        
        self.skor += puan
        self.para += para_kazanci
        self.kill_sayisi += 1
        self.level += 1
        
        print(f"🎉 Düşmanı yendin! +{puan} puan!")
        print(f"💰 +${para_kazanci} para kazandın!")
        print(f"🎊 Level {self.level}'a yükseldin!")
        print(f"💀 Toplam kill: {self.kill_sayisi}")
        
        # Yeni düşman oluştur
        self.dusman_can = 100 + (self.level * 15)
        time.sleep(3)
    
    def iyilestir(self):
        if self.can >= 100:
            print("❤️ Zaten maksimum cana sahipsin!")
            return
        
        iyilestirme = random.randint(15, 25)
        self.can = min(100, self.can + iyilestirme)
        print(f"💊 Kendini iyileştirdin! +{iyilestirme} can")
        time.sleep(1)
    
    def bilgi_ekrani(self):
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════╗")
        print("║                 ℹ️ BİLGİ EKRANI             ║")
        print("╠══════════════════════════════════════════════╣")
        print("║ 🎮 Oyun: CounterNation V2                    ║")
        print("║ 👨‍💻 Kodlayan: roxy"WEB                        ║")
        print("║ 🤖 Yardımcı: Yapay Zeka                     ║")
        print("║ 💬 Discord: https://discord.gg/ves9nWtD6b    ║")
        print("║                                              ║")
        print("║            🎯 OYUN KONTROLLERİ              ║")
        print("║ 1 - Ateş Et       4 - İyileş                ║")
        print("║ 2 - Yeniden Doldur 5 - Bilgi                 ║")
        print("║ 3 - Mağaza        6 - Çıkış                 ║")
        print("║                                              ║")
        print("║            🎮 OYUN HAKKINDA                 ║")
        print("║ • Düşmanları yen, para kazan                ║")
        print("║ • Mağazadan daha iyi silahlar al            ║")
        print("║ • Level atla, daha güçlü düşmanlarla savaş  ║")
        print("║ • Yüksek skor yapmaya çalış                 ║")
        print("╚══════════════════════════════════════════════╝")
        
        input("\nDevam etmek için Enter'a basın...")
    
    def oyun_bitti(self):
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════╗")
        print("║                 💀 OYUN BİTTİ               ║")
        print("╠══════════════════════════════════════════════╣")
        print(f"║ Final Skorun: {self.skor:<8}                 ║")
        print(f"║ Ulaştığın Level: {self.level:<4}                ║")
        print(f"║ Toplam Kill: {self.kill_sayisi:<4}                 ║")
        print(f"║ Kalan Para: ${self.para:<5}                 ║")
        print("║                                              ║")
        print("║           🎮 GAME OVER 🎮                   ║")
        print("╚══════════════════════════════════════════════╝")
        self.oyun_devam = False
    
    def kontrol_et(self):
        if self.can <= 0:
            self.oyun_bitti()
            return False
        return True
    
    def oyuncu_adi_al(self):
        self.ekrani_temizle()
        self.banner_goster()
        print("Operatif kod adını gir:")
        self.oyuncu_adi = input("👤 Operatif Adı: ").strip()
        if not self.oyuncu_adi:
            self.oyuncu_adi = "Operatif-01"
    
    def oyna(self):
        self.oyuncu_adi_al()
        
        print(f"\n🎮 Hoş geldin {self.oyuncu_adi}!")
        print("CounterNation V2'ye hazır mısın?")
        print("Düşmanları yen, para kazan ve efsanevi silahlar al!")
        time.sleep(3)
        
        while self.oyun_devam:
            self.ekrani_temizle()
            self.durum_goster()
            
            print("🕹️  Aksiyonlar:")
            print("1. 🔫 Ateş Et")
            print("2. 🔄 Yeniden Doldur")
            print("3. 🛒 Silah Mağazası")
            print("4. 💊 İyileş")
            print("5. ℹ️ Bilgi Ekranı")
            print("6. 🚪 Çıkış")
            
            try:
                secim = input("\nSeçimin (1-6): ").strip()
                
                if secim == "1":
                    if self.ates_et():
                        self.dusman_saldirisi()
                elif secim == "2":
                    self.yeniden_doldur()
                    self.dusman_saldirisi()
                elif secim == "3":
                    self.silah_satin_al()
                    continue
                elif secim == "4":
                    self.iyilestir()
                    self.dusman_saldirisi()
                elif secim == "5":
                    self.bilgi_ekrani()
                    continue
                elif secim == "6":
                    print("Oyundan çıkılıyor...")
                    break
                else:
                    print("❌ Geçersiz seçim! 1-6 arası bir sayı gir.")
                    time.sleep(1)
                    continue
                
                if not self.kontrol_et():
                    break
                
                time.sleep(2)
                
            except KeyboardInterrupt:
                print("\nOyundan çıkılıyor...")
                break
            except Exception as e:
                print(f"❌ Bir hata oluştu: {e}")
                time.sleep(1)
                continue
 
# Oyunu başlat
if __name__ == "__main__":
    while True:
        oyun = CounterNationV2()
        oyun.oyna()
        
        tekrar = input("\nTekrar oynamak ister misin? (e/h): ").lower()
        if tekrar != 'e':
            print("CounterNation V2'yi oynadığın için teşekkürler! 👋")
            break
