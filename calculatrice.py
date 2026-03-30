def calculatrice():
    print("--- Ma Super Calculatrice ---")
    try:
        num1 = float(input("Entrez le premier nombre : "))
        operateur = input("Choisissez l'opération (+, -, *, /, **) : ")
        num2 = float(input("Entrez le deuxième nombre : "))

        if operateur == '+':
            res = num1 + num2
        elif operateur == '-':
            res = num1 - num2
        elif operateur == '*':
            res = num1 * num2
        elif operateur == '/':
            res = num1 / num2
        elif operateur == '**':
            res= num1 ** num2
        else:
            print("Erreur : Opérateur inconnu.")
            return

        print(f"Le résultat est : {res}")
    except ZeroDivisionError:
        print("Erreur : On ne peut pas diviser par zéro !")
    except ValueError:
        print("Erreur : Entre bien des chiffres, pas des lettres.")

if __name__ == "__main__":
    calculatrice()
