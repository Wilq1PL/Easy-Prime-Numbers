# To do:
# Przedział nie od 0
from  enum import Enum

class Mode(Enum):
    RANGE = 1
    QUANTITY = 2


def start():
    primeMode = convert_to_enum("\nWybierz tryb:\n")
    match primeMode:
        case Mode.RANGE:
#            primeFloor = get_int("\nPodaj dolną granice przedziału:\n")
            primeRange = get_int("\nPodaj górną garnicę przedziału(włączie):\n")

        case Mode.QUANTITY:
            primeRange = get_int("\nPodaj ile liczb pierwszych wypisać:\n")

        case _:
            print("\nNieprawidłowy tryb!\n")
            start()
    output = handle_modes(primeRange, primeMode)
    if output == []:
        print("Nie znaleziono liczb pierwszych!")
    else:
        for o in range(len(output)):
            print(f"{o+1}. {output[o]}")
        if o+1 == 1:
            print(f"Znaleziono {o+1} liczbę pierwszą.")
        elif o+1 <=2 and o+1 >= 4:
            print(f"Znaleziono {o+1} liczby pierwsze.")
        else:
            print(f"Znaleziono {o+1} liczb pierwszych.")
        
def convert_to_enum(text):
    while True:
        try:
            convEnum = Mode(get_int(text))
            break
        except:
            print("\nNieprawidłowy tryb!\n")

        return convEnum


def get_int(text):
    while True:
        try:
            convNum = int(input(text))
            break
        except:
            print("Nieprawidłowa liczba!")
            
    return convNum


def handle_modes(n, mode):
    match mode:
        case Mode.RANGE:
            if n < 2:
                return []
            return sift(n)
        
        case Mode.QUANTITY:
            if n <= 0:
                return []
            m = 11 * n
            while True:
                primeNums = sift(m)
                primeNumsCount = len(primeNums)
                if primeNumsCount == n:
                    break
                elif primeNumsCount > n:
                    del primeNums[n:primeNumsCount]
                    break
                elif primeNumsCount < n:
                    m *= 2
            return primeNums

def sift(n):
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):   
        if prime[i]:
            for j in range(i * i, n + 1, i):
                prime[j] = False

    return [i for i in range(n + 1) if prime[i]]

start()
