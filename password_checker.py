
from zxcvbn import zxcvbn
import secrets
import string


# Je définis une fonction pour générer un mot de passe robuste
def generer_mot_de_passe(longueur=16):

    # Je définis les différentes catégories de caractères
    minuscules = string.ascii_lowercase
    majuscules = string.ascii_uppercase
    chiffres = string.digits
    caracteres_speciaux = "!@#$%&*+-_?"

    # Je garantis la présence d'au moins un caractère de chaque catégorie
    password = [
        secrets.choice(minuscules),
        secrets.choice(majuscules),
        secrets.choice(chiffres),
        secrets.choice(caracteres_speciaux)
    ]

    # Je complète le mot de passe avec des caractères aléatoires
    tous_caracteres = minuscules + majuscules + chiffres + caracteres_speciaux

    for i in range(longueur - 4):
        password.append(secrets.choice(tous_caracteres))

    # Je mélange les caractères pour rendre le mot de passe moins prévisible
    secrets.SystemRandom().shuffle(password)

    # Je transforme la liste en chaîne de caractères
    return "".join(password)


# Je demande à l'utilisateur s'il souhaite analyser ou générer un mot de passe
print("1. Analyser un mot de passe")
print("2. Générer un mot de passe sécurisé")

choix = input("\nVotre choix : ")


if choix == "1":

    # J'entre un mot de passe
    password = input("Entrez votre mot de passe : ")

    # Je stocke les résultats de l'analyse
    result = zxcvbn(password)

    print("\n Analyse du mot de passe ")
    print(f"Score : {result['score']} / 4")

    # Je présente les différents résultats selon le score obtenu
    if result["score"] == 0:
        print("Très faible")
    elif result["score"] == 1:
        print("Faible")
    elif result["score"] == 2:
        print("Moyen")
    elif result["score"] == 3:
        print("Fort")
    else:
        print("Très fort")

    # Je représente le temps estimé pour trouver le mot de passe
    print("\nTemps estimé pour casser le mot de passe :")
    print(result["crack_times_display"]["offline_slow_hashing_1e4_per_second"])

    # J'affiche les éventuels avertissements
    if result["feedback"]["warning"]:
        print("\nAvertissement :")
        print(result["feedback"]["warning"])

    # J'affiche les suggestions d'amélioration
    if result["feedback"]["suggestions"]:
        print("\nSuggestions :")
        for suggestion in result["feedback"]["suggestions"]:
            print("-", suggestion)


elif choix == "2":

    # Je demande la longueur souhaitée
    longueur = int(input("Longueur du mot de passe souhaitée : "))

    if longueur < 4:
        print("Erreur : la longueur minimale est de 4 caractères.")

    else:
        # Je génère un mot de passe sécurisé
        password = generer_mot_de_passe(longueur)

        print("\nMot de passe généré :")
        print(password)

        # J'analyse automatiquement le mot de passe généré
        result = zxcvbn(password)

        print(f"\nScore de sécurité : {result['score']} / 4")


else:
    print("Choix invalide.")
