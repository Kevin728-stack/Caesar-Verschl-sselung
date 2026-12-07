def verschluesseln(text, verschiebung):
    ergebnis = ""
    for zeichen in text:
        if zeichen.isalpha():
            if zeichen.islower():
                startwert = ord("a")
            else:
                startwert = ord("A")
            verschoben = (ord(zeichen) - startwert + verschiebung) % 26 + startwert
            ergebnis += chr(verschoben)
        else:
            ergebnis += zeichen
    return ergebnis


def entschluesseln(text, verschiebung):
    return verschluesseln(text, -verschiebung)

def brute_force(text):
    for verschiebung in range(1, 26):
        print(f"Verschiebung {verschiebung}: {entschluesseln(text, verschiebung)}")

def main():
    print("=== Caesar-Verschlüsselung ===")
    while True:
        print("\n1) Verschlüsseln")
        print("2) Entschlüsseln")
        print("3) Brute-Force")
        print("4) Beenden")
        wahl = input("Deine Wahl: ")

        if wahl == "1":
            text = input("Text: ")
            try:
                verschiebung = int(input("Verschiebung: "))
            except ValueError:
                print("Bitte eine ganze Zahl eingeben.")
                continue
            print(f"Verschlüsselter Text: {verschluesseln(text, verschiebung)}")
        elif wahl == "2":
            text = input("Text: ")
            try:
                verschiebung = int(input("Verschiebung: "))
            except ValueError:
                print("Bitte eine ganze Zahl eingeben.")
                continue
            print(f"Entschlüsselter Text: {entschluesseln(text, verschiebung)}")
        elif wahl == "3":
            text = input("Text: ")
            brute_force(text)
        elif wahl == "4":
            print("Tschüss!")
            break
        else:
            print("Bitte 1, 2, 3 oder 4 eingeben.")

main()