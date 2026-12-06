#Muhammet Ensar Dökel present
#Oyunun tüm hakları saklıdır
#BATTAL GAZİ

import random

bitti = False
can = 100
puan = 0
vurusp= 10
vuruspp=6
tiksir = 1
yiksir = 0
ciksir = 0
tiksird = 30
yiksird = 15
ciksird = 10
tiksirp = 3
yiksirp = 2
ciksirp = 1

dusmanlar = [("Körmüs", 25,5, 3,), ("Tepegöz", 45,10, 4), ("Erlik han", 70,15, 6)]

dusmansayi = random.randint(2, 10)

while True:
    dusmanlarlistesi = random.choices(dusmanlar, k=dusmansayi)
    if len(set(dusmanlarlistesi)) > 1:
        break

print(f"7 Kule zindanlarına hoş geldiniz. Battal Gazi'nin kaçmasına yardımcı olun. Karşına toplam {dusmansayi} düşman çıkacak")

for dusman, dusman_can, hasar,odul in dusmanlarlistesi:
    if bitti:
        break
    while True:
        print(f"Karşında {dusman} var! Düşman canı {dusman_can} Canın {can}, puanın {puan}, tam iksirin {tiksir}, yarım iksirin {yiksir}, çeyrek iksirin {ciksir} tane. Ne yapacaksın?")
        secim = input("""
1 savaş
2 mağazayı aç
3 tam iksir iç
4 yarım iksir iç
5 çeyrek iksir iç
6 oyundan çık
> """)

        if secim == "1":
            kritikvurus=random.randint(1,100)
            if kritikvurus>15:
             dusman_can=dusman_can-vurusp
             if dusman_can<=0:
                 puan=puan+odul
                 print(f"Düşmanı öldürdün, kalan canın {can} yeni puanın {puan}")
                 break
             elif can>hasar:
                 can=can-hasar
                 print("duşmanın kalan canı ",(dusman_can), "senin kalan canın" ,(can))
             elif can<=hasar:
                 print("Malesef öldün. Görüşürüz")
                 bitti=True
                 break
            elif kritikvurus<=15:
                dusman_can=dusman_can-vurusp*2
                if dusman_can<=0:
                 puan=puan+odul
                 print(f"Kritik vuruş! Düşmanı öldürdün, kalan canın {can} yeni puanın {puan}")
                 break
                elif can>hasar:
                 can=can-hasar
                 print("Kritik vuruş! duşmanın kalan canı ",(dusman_can), "senin kalan canın" ,(can))
                elif can<=hasar:
                 print("Malesef öldün. Görüşürüz")
                 bitti=True
                 break
        elif secim == "2":
            while True:
                print(f"Puanın {puan}. Tam iksirin {tiksir}, yarım iksirin {yiksir}, çeyrek iksirin {ciksir} tane, ne alacaksın?")
                sec = input(f"""
1 tam iksir al ({tiksirp} Puan) 
2 yarım iksir al ({yiksirp} Puan) 
3 çeyrek iksir al ({ciksirp} Puan) 
4 vuruş puanını 5 arttır ({vuruspp} puan)
5 mağazadan ayrıl """)
                if sec == "1":
                    if puan >= tiksirp:
                        puan = puan - tiksirp
                        tiksir = tiksir + 1
                        print(f"Tam iksir aldın, tam iksir sayın {tiksir}")
                    else:
                        print("Puanın yetmiyor")
                elif sec == "2":
                    if puan >= yiksirp:
                        puan = puan - yiksirp
                        yiksir = yiksir + 1
                        print(f"Yarım iksir aldın, yarım iksir sayın {yiksir}")
                    else:
                        print("Puanın yetmiyor")
                elif sec == "3":
                    if puan >= ciksirp:
                        puan = puan - ciksirp
                        ciksir = ciksir + 1
                        print(f"Çeyrek iksir aldın, çeyrek iksir sayın {ciksir}")
                    else:
                        print("Puanın yetmiyor")
                elif sec=="4":
                    if vurusp<25:
                        if puan >=vuruspp:
                         vurusp=vurusp+5
                         puan=puan-vuruspp
                         vuruspp=vuruspp+2
                         print("yeni vuruş puanın ",(vurusp))
                        elif puan<vuruspp:
                            print("Puanın yetmiyor")
                    elif vurusp>=25:
                        print("vuruş puanın maksimum, satın alamazsın")

                elif sec == "5":
                    break
                else:
                    print("Geçersiz seçim")

        elif secim == "3":
            if tiksir > 0:
                if tiksird+ can>100:
                 can = 100
                 tiksir = tiksir - 1
                 print(f"Tam iksir içtin, yeni canın {can}, tam iksir sayın {tiksir}")
                else:
                    tiksir=tiksir-1
                    can=tiksird+can
                    print(f"Tam iksir içtin, yeni canın {can}, tam iksir sayın {tiksir}")
            else:
                print("Tam iksirin yok, satın alabilirsin")

        elif secim == "4":
            if yiksir > 0:
                if yiksird+can>100:
                    can=100
                    yiksir=yiksir-1
                    print(f"Yarım iksir içtin, yeni canın {can}, yarım iksir sayın {yiksir}")
                else:
                    can=can+yiksird
                    yiksir=yiksir-1
                    print(f"Yarım iksir içtin, yeni canın {can}, yarım iksir sayın {yiksir}")
            else:
                print("Yarım iksirin yok, satın alabilirsin")

        elif secim == "5":
            if ciksir > 0:
                if ciksird+can>100:
                    can=100
                    ciksir=ciksir-1
                    print(f"Çeyrek iksir içtin, yeni canın {can}, çeyrek iksir sayın {ciksir}")
                else:
                    can = can + ciksird
                    ciksir = ciksir - 1
                    print(f"Çeyrek iksir içtin, yeni canın {can}, çeyrek iksir sayın {ciksir}")
            else:
                print("Çeyrek iksirin yok, satın alabilirsin")

        elif secim == "6":
            bitti = True
            print("Görüşürüz")
            break

        else:
            print("Geçersiz seçim")

if not bitti:
    print("Tebrikler, zindandan kaçtın!")