import math
import matplotlib.pyplot as plot

A = 16807
B = 0
C = 2147483647

aktualne_ziarno = 1

def ustaw_ziarno(ziarno):
    global aktualne_ziarno
    if ziarno is not None:
        aktualne_ziarno = ziarno
    else:
        aktualne_ziarno = 12345

def GenU():
    global aktualne_ziarno
    aktualne_ziarno = (A * aktualne_ziarno + B) % C
    return aktualne_ziarno / C


def generuj_pa(lam, ilosc_liczb):
    dane = []
    q = math.exp(-lam)

    for i in range(ilosc_liczb):
        X = -1
        S = 1.0
        while S > q:
            U = GenU()
            S = S * U
            X = X + 1
        dane.append(X)
    return dane


def generuj_n(mu, sigma, ilosc_liczb):
    dane = []

    for i in range(ilosc_liczb):
        U1 = GenU()
        U2 = GenU()
        Z0 = math.sqrt(-2.0 * math.log(U1)) * math.cos(2.0 * math.pi * U2)
        X = mu + sigma * Z0
        dane.append(X)
    return dane


ILOSC = 10000
ustaw_ziarno(54)

dane_p = generuj_pa(lam=5, ilosc_liczb=ILOSC)
dane_n = generuj_n(mu=15, sigma=3, ilosc_liczb=ILOSC)

plot.figure(1)
plot.title("Rozkład Poissona (lambda=5)")
plot.hist(dane_p, bins=50, edgecolor='black')
plot.xlabel("Wartość")
plot.ylabel("Ilość wystąpień")

plot.figure(2)
plot.title("Rozkład Normalny (mu=10, sigma=2)")
plot.hist(dane_n, bins=100, edgecolor='black', color='orange')
plot.xlabel("Wartość")
plot.ylabel("Ilość wystąpień")

plot.show()