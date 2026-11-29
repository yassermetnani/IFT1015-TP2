import sys

def readFile(path):
    return open(path, 'rb').read().decode('utf-8')
