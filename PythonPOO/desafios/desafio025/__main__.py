from veiculos import *

def main():
    dist = 10


# USE MOTO, CAMINHAO OU DRONE E MUDE A VARIAVEL DIST ACIMA PARA AUMENTAR OU DIMINUIR A DISTANCIA
    entrega = Caminhao(dist)
    print(f'Frete de {type(entrega).__name__} em {dist}KM = {entrega.calcular_frete()}')

if __name__ == '__main__':
    main()