#Muhammet Ensar Dökel present 
#Oyunun tüm hakları saklıdır
#BATTAL GAZi

import random

bitti = False
can = 100
iksir = 3
iksird = 20

dusmanlar = [("Körmüs", 20),("Tepegöz",30),("Erlik han",30)]
dusmansayi=random.randint(1,6)
dusmanlarlistesi=[]


for i in range(dusmansayi):
    #x=random.randint(0,2)
    while True:
     #dusmanlarlistesi.append(dusmanlar[x])
     x=random.randint(0,2)
     z=dusmanlar[x]
     dusmanlaraynı=False
     for dusman in dusmanlarlistesi:
      if dusman==z:
        dusmanlaraynı=True
        break
    if dusmanlaraynı==False:
        break
    dusmanlarlistesi.append(z)

print(f"7 Kule zindanlarına hoş geldiniz. Battal Gazi'nin kaçmasına yardımcı olun. Karşına toplam {dusmansayi} düşman çıkacak")
for dusman, hasar in dusmanlarlistesi:
    if bitti:
        break
    while True:
     print("karşına" ,dusman,"çıktı! ne yapacacaksın?")
     secim = input("1 savaş 2 iksir iç 3 kaç ")
     if secim == "1":
         if can > hasar:
             can = can-hasar
             print(dusman,"Öldü! kalan canın" ,can)
             break
         if can <= hasar:
             print("canın yetmedi, öldün")
             bitti = True
             break
     elif secim == "2":
         if iksir>0:
            can = can + iksird
            iksir = iksir - 1
            print("iksir içtin, yeni canın",can,"kalan iksirin",iksir)
         elif iksir <=0:
            print("iksirin yok!")
     elif secim == "3":
        bitti = True
        print("kaçtın!")
        break
     else:
        print("geçersiz seçim")
if not bitti:
    print("tebrikler")