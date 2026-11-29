# J.A.(20373865) et Y. M.(20365600) 29.11
# Ce code cherche les occurrences d'un motif donné dans des fichiers. 
# Il renvoie les lignes du fichier donné en entrée dans lesquelles le motif est trouvé

import sys

def readFile(path):
    return open(path, 'rb').read().decode('utf-8')

