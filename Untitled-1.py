#Muhammet Ensar Dökel present 
#Oyunun tüm hakları saklıdır

can = 100
iksir =3
dusmanlar =[("goblin",20),("Ork",30),("ejderha",50)]
oyunbitti = False
for dusman, hasar in dusmanlar:
    print()
    print("karşına",dusman,"çıktı!" ,"kalan can",can)
    secim = input(" 1 savaş 2 iksir iç (+30 can) 3 kaç")
