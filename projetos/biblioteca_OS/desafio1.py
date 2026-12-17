import os 

if os.path.exists('notas.txt'):
    if os.path.isfile('notas.txt'):
        os.remove('notas.txt')
        print('arquivo removido')
    else:
        print(' o caminho existe, mas não é um ficheiro')