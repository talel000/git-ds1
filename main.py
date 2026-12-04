# Gestion des taches
taches = []

while True:
    print(" GESTION DES TACHES ")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer une tache comme terminee")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Entrez le titre de la tache : ")
        if titre == "":
            print("Erreur : Le titre ne peut pas etre vide.")
        else:
            taches.append(titre)
            print("Tache ajoutee avec succes.")

    elif choix == "2":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            print("Liste des taches ")
            numero = 1
            for tache in taches:
                print(numero, "-", tache)
                numero = numero + 1

    elif choix == "3":
        if len(taches) == 0:
            print("La liste est vide.")
        else:
            mot_cle = input("Entrez le mot-cle a rechercher : ")
            trouve = False
            numero = 1
            for tache in taches:
                if mot_cle in tache:
                    print(numero, "-", tache)
                    trouve = True
                numero = numero + 1
            if not trouve:
                print("Aucune tache ne contient ce mot-cle.")

    elif choix == "4":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            print(" Liste des taches ")
            numero = 1
            for tache in taches:
                print(numero, "-", tache)
                numero = numero + 1

            saisie = input("Entrez le numero de la tache a modifier : ")
            if not saisie.isdigit():
                print("Erreur : Veuillez entrer un numero valide.")
            else:
                num = int(saisie)
                if num < 1 or num > len(taches):
                    print("Erreur : Ce numero de tache n'existe pas.")
                else:
                    nouveau_titre = input("Entrez le nouveau titre : ")
                    if nouveau_titre == "":
                        print("Erreur : Le titre ne peut pas etre vide.")
                    else:
                        taches[num - 1] = nouveau_titre
                        print("Tache modifiee avec succes.")

    elif choix == "5":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            print("\n--- Liste des taches ---")
            numero = 1
            for tache in taches:
                print(numero, "-", tache)
                numero = numero + 1

            saisie = input("Entrez le numero de la tache a supprimer : ")
            if not saisie.isdigit():
                print("Erreur : Veuillez entrer un numero valide.")
            else:
                num = int(saisie)
                if num < 1 or num > len(taches):
                    print("Erreur : Ce numero de tache n'existe pas.")
                else:
                    conf = input("Confirmer la suppression ? (oui/non) : ")
                    if conf.lower() == "oui" or conf.lower() == "o":
                        taches.pop(num - 1)
                        print("Tache supprimee avec succes.")
                    else:
                        print("Suppression annulee.")

    elif choix == "6":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            print("\n--- Liste des taches ---")
            numero = 1
            for tache in taches:
                print(numero, "-", tache)
                numero = numero + 1

            saisie = input("Entrez le numero de la tache terminee : ")
            if not saisie.isdigit():
                print("Erreur : Veuillez entrer un numero valide.")
            else:
                num = int(saisie)
                if num < 1 or num > len(taches):
                    print("Erreur : Ce numero de tache n'existe pas.")
                else:
                    if "[Terminee]" in taches[num - 1]:
                        print("Cette tache est deja marquee comme terminee.")
                    else:
                        taches[num - 1] = taches[num - 1] + " [Terminee]"
                        print("Tache marquee comme terminee.")

    elif choix == "0":
        print("Fin du programme. A bientot !")
        break
    else:
        print("Erreur : Choix invalide.")