
def config_senha(self, open_file):
    input_senha = input('informe a sua senha')
    if input_senha == 'alberto123':
        return open_file
    else:
      raise ValueError('A senha está errada')


def abrir_arquivo(self):
    with open('projetos/notas.txt' , 'r') as file: 
        resultado = file.read()
        return resultado.rstrip()
    
open_file = abrir_arquivo()
print(open_file)