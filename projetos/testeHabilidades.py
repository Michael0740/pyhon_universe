
class Carro_A:
    def __init__(self,espaco=float,velocidade=float):
        self._espaco = espaco
        self._velocidade= velocidade 
        
    @property
    def espaco(self):
        return self._espaco 
    @espaco.setter
    def espaco(self,espaco):
        if espaco < 0: 
            raise ValueError('a velocidade não pode ser negativa')
        self._espaco = espaco
        
    
       
class Carro_B:
    def __init__(self,espaco=float,velocidade=float):
        self._espaco = espaco
        self._velocidade= velocidade 
        pass