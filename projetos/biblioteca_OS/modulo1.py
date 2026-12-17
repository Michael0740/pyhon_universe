#neste arquivo irei começar com as aulas voltadas a biblioteca OS 
#Neste primeiro arquivo irá constar todos os conceitos fundamentais da biblioteca OS 

import os 
#pasta = os.getcwd()
#print(f'a pasta que procuras é essa {pasta}') 

#essa função apresenta o diretório (pasta) atual (getcwd)
#os.chdir (caminho)-> mudar o diretório(pasta) atual 
#print('antes:', os.getcwd())
#os.chdir('...')
#print('Depois',os.getcwd())
#os.listdir 
#devolve uma lista com os nomes das entradas da pasta. O ponto representa o diretório atual
#A ordem não deve ser considerada garantida. 
#for nome in os.listdir('.'):
    #print(nome)
#os.scandir - listar com metadados 
#with os.scandir('.') as entradas:
    #for entrada in entradas:
       # tipo= 'pasta' if entrada.is_dir() else 'ficheiro'
        #print(entrada.name, tipo)
        
#scandir() devolve um iterador de objetos os.DirEntry. Cada entrada pode fornecer nome, caminho e verificações de
#tipo eficientes. O bloco with fecha o iterador corretamente.


#Criar, renomear e remover diretórios
#os.mkdir('projetos')
#print('pasta criada!')
#Cria um único diretório. Se a pasta já existir, pode ocorrer FileExistsError. 
#os.makedirs() — criar uma árvore de pastas
#os.makedirs("projetos/python/os/exercicios", exist_ok=True)
#Cria também os diretórios intermédios. Com exist_ok=True, não falha apenas porque a pasta final já existe.
#os.rmdir() — remover pasta vazia
#os.rmdir("pasta_vazia")
#os.rename() e os.replace()
#os.rename("rascunho.txt", "relatorio.txt")
# os.replace("temporario.txt", "final.txt")
#rename() altera o nome ou move uma entrada conforme as regras do sistema. replace() substitui o destino se
#permitido. O comportamento perante destinos existentes pode variar entre sistemas operativos.


