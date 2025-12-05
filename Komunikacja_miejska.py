
class Pojazd:
    def __init__(self, predkosc_max: float):
        self.predkosc_max = predkosc_max

    def __str__(self):
        return "Maksymalna prędkość pojazdu wynosi: " + str(self.predkosc_max)
    
class PojazdKomunikacjiMiejskiej(Pojazd):
    def __init__(self, predkosc_max, nr_pojazdu: int, rodzaj_zajezdni: "Zajezdnia" ):
        super().__init__(predkosc_max)
        self.nr_pojazdu = nr_pojazdu
        self.rodzaj_zajezdni = rodzaj_zajezdni

class Tramwaj(PojazdKomunikacjiMiejskiej):
    def __init__(self, predkosc_max, nr_pojazdu, rodzaj_zajezdni, ilosc_wagonow: int):
        super().__init__(predkosc_max, nr_pojazdu, rodzaj_zajezdni)
        
        if ilosc_wagonow < 1 or ilosc_wagonow > 3:
            raise ValueError("Liczba wagonów musi być z przedziału domkniętego 1-3")
        
        self.ilosc_wagonow = ilosc_wagonow
        
    def __str__(self):
        return "Nr pojazdu: " + str(self.nr_pojazdu) + ", " + "Rodzaj zajezdni: " + str(self.rodzaj_zajezdni.nazwa) + ", " + "Prędkość maksymalna: " + str(self.predkosc_max) + ", " + "Ilość wagonów: " + str(self.ilosc_wagonow)
    
class Autobus(PojazdKomunikacjiMiejskiej):
    def __init__(self, predkosc_max, nr_pojazdu, rodzaj_zajezdni, zuzycie_paliwa: float):
        super().__init__(predkosc_max, nr_pojazdu, rodzaj_zajezdni)
        self.zuzycie_paliwa = zuzycie_paliwa

    def __str__(self):
        return "Nr pojazdu: " + str(self.nr_pojazdu) + ", " + "Rodzaj zajezdni: " + str(self.rodzaj_zajezdni.nazwa) + ", " + "Prędkość maksymalna: " + str(self.predkosc_max) + ", "  + "Zuzycie miesieczne paliwa wynosi: " + str(self.zuzycie_paliwa)
    
class Zajezdnia:
    def __init__(self, nazwa: str):
        self.nazwa = nazwa
        
        self.lista_pojazdow = []

    def dodaj_pojazd(self, pojazd):

        self.lista_pojazdow.append(pojazd)

        pojazd.zajezdnia = self  

    def __str__(self):
        return "Nazwa zajezdni: " + str(self.nazwa) + "\n" + "Lista pojazdów: " + "\n".join([str(pojazd) for pojazd in self.lista_pojazdow])    
    
class ZajezdniaAutobusowa(Zajezdnia):
    def __init__(self, nazwa):
        super().__init__(nazwa)
    
    def ilosc_paliwa(self):
        
        suma = 0

        for pojazd in self.lista_pojazdow:
            suma += pojazd.zuzycie_paliwa

        return suma
    
    def __str__(self):
        return f"Zajezdnia {self.nazwa}:\n" \
           f"Łącznie zużyto: {self.ilosc_paliwa()} l paliwa\n" \
           + "\n".join(str(pojazd) for pojazd in self.lista_pojazdow)
    
class ZajezdniaTramwajowa(Zajezdnia):
    def __init__(self, nazwa):
        super().__init__(nazwa)

    def ilosc_wagonow(self):

        suma = 0

        for pojazd in self.lista_pojazdow:
            suma += pojazd.ilosc_wagonow

        return suma
    
    def __str__(self):
        return f"Zajezdnia {self.nazwa}:\n" \
           f"Sumaryczna ilość wagonów: {self.ilosc_wagonow()}\n" \
           + "\n".join(str(pojazd) for pojazd in self.lista_pojazdow)

# Tworzymy zajezdnie
zajezdnia_autobusowa = ZajezdniaAutobusowa("Zajezdnia Miejska Autobusowa")
zajezdnia_tramwajowa = ZajezdniaTramwajowa("Zajezdnia Miejska Tramwajowa")

# Tworzymy pojazdy
autobus1 = Autobus(predkosc_max=80, nr_pojazdu=101, rodzaj_zajezdni=zajezdnia_autobusowa, zuzycie_paliwa=150.5)
autobus2 = Autobus(predkosc_max=75, nr_pojazdu=102, rodzaj_zajezdni=zajezdnia_autobusowa, zuzycie_paliwa=200.0)

tramwaj1 = Tramwaj(predkosc_max=60, nr_pojazdu=201, rodzaj_zajezdni=zajezdnia_tramwajowa, ilosc_wagonow=2)
tramwaj2 = Tramwaj(predkosc_max=55, nr_pojazdu=202, rodzaj_zajezdni=zajezdnia_tramwajowa, ilosc_wagonow=3)

# Dodajemy pojazdy do zajezdni
zajezdnia_autobusowa.dodaj_pojazd(autobus1)
zajezdnia_autobusowa.dodaj_pojazd(autobus2)

zajezdnia_tramwajowa.dodaj_pojazd(tramwaj1)
zajezdnia_tramwajowa.dodaj_pojazd(tramwaj2)

# Wypisujemy opisy zajezdni
print(zajezdnia_autobusowa)
print()
print(zajezdnia_tramwajowa)
