from abc import ABC, abstractmethod

class Transporte(ABC):

    def __init__(self, distancia):
        self.distancia = distancia

    @abstractmethod
    def calcular_frete(self):
        pass


class Moto(Transporte):

 fator = 0.50  # Atributo de classe

 def __init__(self, distancia):
     super().__init__(distancia)


 def calcular_frete(self):
     return f'R${self.distancia * Moto.fator}'


class Caminhao(Transporte):

    fator = 1.20

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia < 50:  # Se a distancia for menos que 50km não usa caminhão
            return f'Raio minimo para o usar o caminhão e de 50 KM'
        else:
             return f'R${self.distancia * Caminhao.fator}'


class Drone(Transporte):
    fator = 9.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia > 10:  # Se a distancia for maior que 10 km não e possivel usar o drone
            return f'Raio maximo para o usar o drone é de até 10 KM'
        else:
            return f'R${self.distancia * Drone.fator}'
