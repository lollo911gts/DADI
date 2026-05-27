import random
import time

print(" BENVENUTO NEL SIMULATORE DI DADI! ")
print("Regole: Indovina se la somma sarà bassa (2-6) o alta (7-12)")
print("Raddoppi se indovini, perdi la scommessa se sbagli")
print("-"*60)

monete = 50

while monete > 0:
    print(f"Monete attuali: {monete}")
    print("-"*60)
    
    while True:
        try:
            puntata = int(input(f"Quanto vuoi scommettere? (Da 1 a {monete}): "))
            if 1 <= puntata <= monete:
                break
            else:
                print(f"Scelta non valida, devi puntare da 1 a {monete} monete.")
        except ValueError:
                print("Inserisci un numero intero valido")
    while True:
        pronostico = input("Su cosa punti? Scrivi BASSA (2-6) o ALTA (7-12): ").upper().strip()
        if pronostico in ["ALTA", "BASSA"]:
            break
        
    print(f"Hai puntato {puntata} monete su {pronostico}...")
    print("\nSto lanciando i dadi...")
    time.sleep(3)

    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
 
    totale = dado1 + dado2
    
    print("-"*60)
    print(f"Primo dado: {dado1}  | Secondo dado: {dado2}")
    print(f"Somma totale: {totale}")
    print("-"*60)
    
    if totale > 7:
        risultato_reale = "ALTA"
    else:
        risultato_reale = "BASSA"
    
    print(f"Il risultato è: {risultato_reale}!")
    
    if pronostico == risultato_reale:
        print(f"Complimenti ! Hai indovinato, vinci {puntata} monete.")
        monete += puntata
    else:
        print(f"Peccato! Hai sbagliato, perdi {puntata} monete.")
        monete -= puntata
        
    print(f"Hai {monete} monete.")
        
    if monete <= 0:
        print("\nHai finito le monete! GAME OVER")
        break
    
    scelta = input("\nVuoi fare un altro lancio? (sì/no): ").lower().strip()
    if scelta in ["no", "n"]:
        print(f"\nTi ritiri dal tavolo con {monete} monete. Ottimo gioco! Alla prossima!")
        break