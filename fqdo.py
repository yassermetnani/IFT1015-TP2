# J.A.(20373865) et Y. M.(20365600) 29.11
# Ce code cherche les occurrences d'un motif donné dans des fichiers. 
# Il renvoie les lignes du fichier donné en entrée dans lesquelles le motif est trouvé

import sys

def readFile(path):
    return open(path, 'rb').read().decode('utf-8')

def decouperEnLignes(texte):
    lignes = texte.split('\r\n')
    if len(lignes) == 1:
        lignes = texte.split('\r')
        if len(lignes) == 1:
            lignes = texte.split('\n')
    if lignes[-1] == '':
        lignes.pop()
    return lignes

def numLignes(texte):
    liste = decouperEnLignes(texte)
    resultat = ""
    for i in range(len(liste)):
        resultat += str(i + 1) + ": " + liste[i] + "\n"
    return resultat

def trouver(motif, bloc):
    lignes = decouperEnLignes(bloc)
    found = False
    for ligne in lignes :
        if str(motif) in ligne:
            print(ligne)
            found = True
    if not found:
        print("Aucune occurrence du motif", motif, "n'a été trouvée dans le fichier.")

# Arguments optionnels seuls et pas assez d'arguments

if len(sys.argv) == 2 and "-h" in sys.argv:
    print("fqdo.py <arg optionnel> <motif> <fichier>\nArguments optionnels:\n-v: Affiche une brève description de la commande et son numéro de version.\n-n: Affiche les numéros de ligne des sorties.\n")
elif len(sys.argv) == 2 and "-v" in sys.argv:
    print("version 1.0 - Ce code cherche les occurrences d'un motif donné dans des fichiers. ")
elif len(sys.argv) < 3:
    print("Erreur: Arguments manquants. Utilisez -h pour l'aide.")

# Sans arguments optionnels

if len(sys.argv) == 3:

    motif = sys.argv[1]
    fichier = sys.argv[2]
    contenu = readFile(fichier)
    trouver(motif, contenu)

# Avec arguments optionnels

if len(sys.argv) == 4:

    arg_optionnel = sys.argv[1]
    motif = sys.argv[2]
    fichier = sys.argv[3]
    contenu = readFile(fichier)  
    nbrLignes = len(decouperEnLignes(contenu))  

    if arg_optionnel == "-v":
        print("version 1.0 - Ce code cherche les occurrences d'un motif donné dans des fichiers. ")
        trouver(motif, contenu)

    elif arg_optionnel == "-h":
        print("fqdo.py <arg optionnel> <motif> <fichier>\nArguments optionnels:\n-v: Affiche une brève description de la commande et son numéro de version.\n-n: Affiche les numéros de ligne des sorties.\n")
        trouver(motif, contenu)

    elif arg_optionnel == "-n":
        contenu = numLignes(contenu)
        trouver(motif, contenu)

    elif arg_optionnel[0] == "-":
        print("Erreur: Argument optionnel inconnu")
