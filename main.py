# To do:
# Przedział nie od 0


def start():
    primeMode = get_int("\nWybierz tryb:\n")
    match primeMode:
        case 1:
            primeRange = get_int("\nPodaj do której liczby wypisać liczby pierwsze:\n")

        case 2:
            primeRange = get_int("\nPodaj ile liczb pierwszych wypisać:\n")

        case _:
            print("\nNieprawidłowy tryb!\n")
            start()
    # 1 = przedział
    # 2 = ile liczb
    output = (sift(primeRange, primeMode))
    if output == []:
        print("Nie znaleziono liczb pierwszych!")
    else:
        for o in range(len(output)):
            print(f"{o+1}. {output[o]}")
    print(f"Znaleziono {o+1} liczb pierwszych.")
#    print(output)
def get_int(text):
    while True:
        try:
            convNum = int(input(text))
            break
        except:
            print("Nieprawidłowa liczba!")
            
    return convNum


def sift(n, mode):
    match mode:
        case 1:
            if n < 2:
                return []
            prime = [True] * (n + 1)
            prime[0] = prime[1] = False

            for i in range(2, int(n ** 0.5) + 1):   
                if prime[i]:
                    for j in range(i * i, n + 1, i):
                        prime[j] = False

            return [i for i in range(n + 1) if prime[i]]
        
        case 2:
            if n <= 0:
                return []
            y = 1
            m = 2
            while True:
                prime = [True] * (m + 1)
                prime[0] = prime[1] = False

                for i in range(2, int(m ** 0.5) + 1):
                    if prime[i]:
                        for j in range(i * i, m + 1, i):
                            prime[j] = False
                
                primeNums = [i for i in range(m + 1) if prime[i]]
                if len(primeNums) == n:
                    break
                else:
                    m +=1
            return primeNums
        
        case _:
            print("Nieprawidłowy tryb!")
            start

start()
