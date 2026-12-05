#Muhammet Ensar Dökel present
#Oyunun tüm hakları saklıdır
#BATTAL GAZİ

import random

bitti = False
can = 100
puan = 0

tiksir = 1
yiksir = 0
ciksir = 0

tiksird = 30
yiksird = 15
ciksird = 10

tiksirp = 3
yiksirp = 2
ciksirp = 1

dusmanlar = [("Körmüs", 20, 1), ("Tepegöz", 30, 2), ("Erlik han", 40, 3)]

dusmansayi = random.randint(2, 20)

while True:
    dusmanlarlistesi = random.choices(dusmanlar, k=dusmansayi)
    if len(set(dusmanlarlistesi)) > 1:
        break

print(f"7 Kule zindanlarına hoş geldiniz. Battal Gazi'nin kaçmasına yardımcı olun. Karşına toplam {dusmansayi} düşman çıkacak")
for dusman, hasar, puanlar in dusmanlarlistesi:
    if bitti:
        break
    while True:
     print(f"karşına" ,dusman,"çıktı! canın {can}, puanın {puan} tam iksirin {iksir}, yarım iksirin {yiksir}, çeyrek iksirin {ciksir} tane. Ne yapacacaksın?")
     secim = input("""
     1 savaş
     2 mağazayı aç 
     3 tam iksir iç 
     4 yarım iksir iç
     5 çeyrek iksir iç
     6 oyundan çık """)
     if secim == "1":
         if can > hasar:
             puan = puan + puanlar
             can = can-hasar
             print(dusman,"Öldü! kalan canın" ,can,( "yeni puanın,(puan)"))
             break
         if can <= hasar:
             print("canın yetmedi, öldün")
             bitti = True
             break
     elif secim == "2":
        ayrıldı=False
        if ayrildi==True:
                break
        while not ayrildi:
                print(f"mağazaya hoş geldin! Tam iksirin {tiksir} yarım iksirin {yiksir} çeyrek iksirin {ciksir} tane, ne alacaksın?")
                sec = input("1 tam iksir al (1 Puan) 2 yarım iksir al (2 Puan) 3 çeyrek iksir al (3 Puan) 4 mağazadan ayrıl")
                if sec=="1":
                    if puan >=tiksirp:
                     tiksir = tiksir +1
                     print(f"Tam iksir aldın, tam iksir sayın {tiksir}")
                    elif puan >tiksirp:
                        print("Puanın yetmiyor")
                elif sec=="2":
                    if puan>=yiksirp:
                     yiksir=yiksir+1
                     print(f"Yarım iksir aldın, yarım iksir sayın {yiksir}")
                    elif puan<yiksirp:
                        print("Puanın yetmiyor")
                elif sec =="3":
                    if puan >= ciksirp:
                     ciksir=ciksir+1
                     print(f"Çeyrek iksir aldın, çeyrek iksir sayın {ciksir}")
                    elif puan>ciksirp:
                        print("Puanın yetmiyor")
                elif sec == "4":
                 ayrildi= True
        if ayrildi == True:
                break
     elif secim == "3":
        if tiksir > 0:
            can = can + tiksird
            tiksir = tiksir - 1
            print(f"Tam iksir içtin, yeni canın {can}, yeni tam iksir sayın {tiksir}")
        elif tiksir ==0:
            print("Tam iksirin yok, satın alabilirsin")
     elif secim =="4":
        if yiksir >0:
            can = can + yiksird
            yiksir=yiksir-1
            print(f"Yarım iksir içtin, yeni canın {can} yarım iksir sayın {yiksir}")
        elif yiksir==0:
            print("Yarım iksirin yok")
     elif secim == "5":
        if ciksir >=0:
            can = can + ciksird
            ciksir= ciksir-1
            print(f"Çeyrek iksir içtin, yeni canın {can} yeni iksir sayın {ciksir}")    
        elif ciksir ==0:
            print("Çeyrek iksirin yok")
     elif secim == "6":
        bitti = True
        print("Görüşürüz") 
        break
     else:
        print("geçersiz seçim")
if not bitti:
    print("tebrikler")