from  enum import Enum


class Mode(Enum):
    RANGE = 1
    QUANTITY = 2

modes = {
    Mode.RANGE.value: "Przedział",
    Mode.QUANTITY.value: "Ilość"
}

def start():
    print("\nWybierz tryb:")
    for j in range(len(modes)):
        print(f"{j+1}. {modes.get(j+1)}")

    primeMode = convert_to_enum("\nTryb:\n")
    match primeMode:
        case Mode.RANGE:
            primeFloor = get_int("\nPodaj dolną granice przedziału:\n")
            primeRange = get_int("\nPodaj górną granicę przedziału(włączie):\n")

        case Mode.QUANTITY:
            primeFloor = 0
            primeRange = get_int("\nPodaj ile liczb pierwszych wypisać:\n")

        case _:
            print("\nNieprawidłowy tryb!\n")
            start()

    output = handle_modes(primeRange, primeMode, primeFloor)
    if output == []:
        print("Nie znaleziono liczb pierwszych!")

    else:
        for i in range(len(output)):
            print(f"{i+1}. {output[i]}")

        if i+1 == 1:
            print(f"Znaleziono {i+1} liczbę pierwszą.")

        elif i+1 <=2 and i+1 >= 4:
            print(f"Znaleziono {i+1} liczby pierwsze.")

        else:
            print(f"Znaleziono {i+1} liczb pierwszych.")
        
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


def handle_modes(n, mode, floor):
    match mode:
        case Mode.RANGE:
            if n < 2:
                return []
            
            primeNums = sift(n)
            while True:
                if primeNums[0] < floor:
                    del primeNums[0]

                else:
                    break

            return primeNums
        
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
