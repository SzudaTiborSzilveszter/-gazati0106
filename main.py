import bejelentkezes
import sorozat
import rendeles

"""print("I/A,B:")
bejelentkezes.adatbekeres()
print("II/A,B:")
list=sorozat.sorsolas()
print("II/C,D:")
kicsi=sorozat.kisebb(list)
sorozat.konzolba_ir(kicsi)
sorozat.fajlba_ir(kicsi)"""
print("III/A,B:")
rendelesek=rendeles.beolvas()
rendeles.adatok_szama(rendelesek)
print("III/C:")
rendeles.tipus(rendelesek)
print("III/D:")
rendeles.legnagyobb(rendelesek)