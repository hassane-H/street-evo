from src.repository import lister_seances, get_seance_par_date
from src.db import get_connection

def afficher_seances():
    seances = lister_seances()
    for seance in seances:
        affichage = f" id: {seance[0]} | date: {seance[1]}"
        if not( seance[2] == None):
            affichage += f" | note: {seance[2]}"
        print(affichage)




def afficher_detail_seance():
    date_saisie = input("Date de la séance (YYYY-MM-DD) : ").strip()
    details = get_seance_par_date(date_saisie)
    if not details :
        print("pas de séances faites le " + date_saisie)
    else:
        for detail in details:
            affichage = f"id:{detail[0]} | nom : {detail[1]} "
            if detail[2] == None:  # si on compte en durée  ( et non en repetitions  )
                affichage += (f"| duree : {detail[3]}sec")
            else:  # si on compte en repetitions ( et non en durée )
                affichage += (f"| repetitions : {detail[2]}")
            if detail[4]:
                affichage += (f"| lestage : {detail[4]}kg")
            print(affichage)

def main():
    while True:
        print("\n=== STREET-EVO ===")
        print("1. Lister les séances")
        print("2. Voir le détail d'une séance")
        print("0. Quitter")

        choix = input("Ton choix : ").strip()

        if choix == "1":
            afficher_seances()
        elif choix == "2":
            afficher_detail_seance()
        elif choix == "0":
            print("À plus !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()