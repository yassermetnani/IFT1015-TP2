# J.A.(20373865) et Y. M.(20365600) 29.11
# Ce code cherche les occurrences d'un motif donné dans des fichiers. 
# Il renvoie les lignes du fichier donné en entrée dans lesquelles le motif est trouvé

import sys

def readFile(path):
    return open(path, 'rb').read().decode('utf-8')

# Arguments optionnels

if len(sys.argv) == 4:

    arg_optionnel = sys.argv[1]

    if arg_optionnel == "-v":
        print("version 1.0 - Ce code cherche les occurrences d'un motif donné dans des fichiers. ")

    elif arg_optionnel == "-h":
        print("fqdo.py <arg optionnel> <motif> <fichier>\nArguments optionnels:\n-v: Affiche une brève description de la commande et son numéro de version.\n-n: Affiche les numéros de ligne des sorties.\n")

    elif arg_optionnel == "-n":
        print("En cours...")

    elif arg_optionnel[0] == "-":
        print("Erreur: Argument optionnel inconnu")