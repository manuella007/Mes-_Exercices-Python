nbr1 = int(input("Entrez le nbr1:"))
nbr2 = int(input("Entrez le nbr2:"))
nbr3 = float(input("Entrez le nbr3:"))
sign = input("operation (+,-,*,/)")
if sign =="+":
    print("resultat",nbr1 + nbr2)
elif sign =="-":
    print("resultat",nbr2 - nbr3)
elif sign =="*":
    print("resultat",nbr3 * nbr1)
elif sign =="/":
    if nbr2 != 0:
     print("resultat",nbr2 / nbr1)
else:
        print("ERREUR: division par zéro")
        
        print("GOODBYE !")
