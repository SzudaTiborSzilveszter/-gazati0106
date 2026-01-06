import random

def sorsolas():
    cv=0
    list=[]
    while cv<5:
        szam=random.randint(10,20)
        list.append(szam)
        if cv==0:
            print(f"\t{szam}",end="-")
        elif cv==4:
            print(f"{szam}")
        else:
            print(f"{szam}",end="-")
        cv+=1
    return list

def kisebb(list):
    cv=1
    kicsi=0
    while cv<len(list):
        if list[cv]<list[cv-1]:
            kicsi+=1
        cv+=1
    return kicsi

def konzolba_ir(kicsi):
    print(f"\tKisebb számok száma: {kicsi}")

def fajlba_ir(kicsi):
    f=open("vegeredmeny.txt", "w", encoding="UTF-8")
    f.write("II/F:")
    f.write(f"\n\tKisebb számok száma: {kicsi}")
