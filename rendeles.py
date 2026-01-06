from Order import Rendeles

def beolvas():
    rendelesek=[]
    f=open("rendeles.txt", "r", encoding="UTF-8")
    f.readline()
    sorok = f.readlines()
    f.close()
    for i in range(len(sorok)):
        soradatok = sorok[i].split("-")
        rendeles = Rendeles(soradatok[0],soradatok[1],soradatok[2])
        rendelesek.append(rendeles)
    return rendelesek

def adatok_szama(rendelesek):
    print(f"\tA rendelések száma: {len(rendelesek)}.")

def tipus(rendelesek):
    cv=0
    bg=0
    while cv<len(rendelesek):
        if rendelesek[cv].cikk =="BG01":
            bg+=1
        cv+=1
    print(f"\tA „BG01”  típushoz tartozó megrendelések összes mennyisége: {bg}")

def legnagyobb(rendelesek):
    cv=1
    legnagyobb=0
    while cv<len(rendelesek):
        if rendelesek[cv].mennyiseg>legnagyobb:
            legnagyobb=rendelesek[cv].mennyiseg
        cv+=1
    print(f"\tA legnagyobb mennyiségű rendelési tételhez tartozó rendelési szám: {legnagyobb}")