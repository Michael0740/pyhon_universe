print('--BEM-VINDO A NOSSA LOJA TECH--')

class vendas:
    def __init__(self,produto,preco,desconto):
        self.produto = produto 
        self._preco = preco 
        self.desconto = desconto
    @property
    def preco(self):
        return self._preco
    @preco.setter
    def preco(self, valor_preco):
        if valor_preco < 0: 
            raise ValueError ("O preço não pode ser negativo")
        self._preco = valor_preco 
    
    
def main():
    vender = vendas ('bloco de notas',0,'20%')
    print (f'{vender.preco}')

if __name__=='__main__':
    main()

    
    

