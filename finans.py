import datetime

#renkler ve stiller
YESIL = "\033[92m"
KIRMIZI = "\033[91m"        
SARI = "\033[93m"
RESET  = "\033[0m"
MAVİ = "\033[94m"
print(f"\n{SARI}🌟 BEYZANUR'UN AKILLI FİNANS ASİSTANI  🌟{RESET} ") 
toplam_harcamalar = 0
xp = 0

try: 
    butce = float(input("💰 Bugün ne kadar harcama yapmayı düşünüyorsun kanki? "))
    ILK_BUTCE = butce

except: 
    butce = 1000
    ILK_BUTCE = 1000
    print(f"{KIRMIZI}Hatalı giriş! Bütçe 1000 TL atandı.{RESET}")




while True:
    mekan = input("\n📍 Harcama yaptığın yeri yaz (örneğin: Yemek, Ulaşım, Eğlence, Diğer ): ")
    if mekan.lower() == "çıkış":
        print(f"{SARI}Görüşürüz! Harcamalarını kontrol altında tutmaya devam et!{RESET}")
        break
    try:
        miktar = float(input("💸 Ne kadar harcadın? "))
    except:
        print("Lütfen geçerli bir sayı girin.")
        continue


    # emoji modu (Kelimeye göre emoji seçimi)
    if "yemek" in mekan.lower():
        emoji = "🍽️"
    elif "ulaşım" in mekan.lower():
        emoji = "🚗"
    elif "eğlence" in mekan.lower():
        emoji = "🎮"
    else:
        emoji = "📦"

# Hesaplamalar
    toplam_harcamalar += miktar
    butce -= miktar
    xp += 10 # Her harcama 10 XP kazandırır

    # 2. YAPAY ZEKA TAVSİYESİ (Miktara göre tepki)
    print(f"\n{emoji} {mekan.upper()} kaydı alındı.")
    
    if miktar > 500 and  miktar < 0:

        print(f"{KIRMIZI}⚠️ Ooo, bu harcama biraz ağır oldu! Kemerleri sıkalım mı?{RESET}")
    elif miktar < 50:
        print(f"{YESIL}✅ Çerez parasıymış, sorun yok.{RESET}")

        # 3. GAMER MODU (Unvan Belirleme)
    if xp < 30: unvan = "Yeni Başlayan"
    elif xp < 70: unvan = "Bütçe Yönetici"
    else: unvan = "Tasarruf Ustası 🏆"

    print(f"📊 Durum: {unvan} | Mevcut XP: {xp}")
    print(f"💵 Kalan Paran: {YESIL}{butce} TL{RESET}")

    # Kritik Bütçe Uyarısı
    if butce < 0:
        print(f"{MAVİ}🆘 OOOOPSS! Bütçeyi aştın kanki! ({butce} TL){RESET}")
    elif butce < (ILK_BUTCE * 0.2):
        print(f"{KIRMIZI}🚨 DİKKAT: Bütçenin %80'i bitti! Tehlike çanları çalıyor.{RESET}")

        # DOSYAYA KAYDETME (Yeni Özellik ✨)
    tarih = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
    with open("harcamalarim.txt", "a", encoding="utf-8") as dosya:

     dosya.write(f"\n--- {tarih} ---\n")
     dosya.write(f"Toplam Harcanan: {toplam_harcamalar} TL\n")
     dosya.write(f"Kazanılan XP: {xp} | Unvan: {unvan}\n")

print(f"\n{SARI}--- GÜNÜN SONUNDA ---{RESET}")
print(f"Toplam Harcama: {toplam_harcamalar} TL")
print(f"Kalan Bakiyen: {butce} TL")
print("Bu veriler hafızaya (ve istersen dosyaya) kaydedildi. Adamsın!")