from abc import ABC, abstractmethod
from random import randint, randrange
from rich import print
from rich.panel import Panel


class Personagem(ABC): #Classe Mãe Abstrata

    #Atributos
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    #Metodos
    def atacar(self, alvo, forca = 50):
        if self.vida > 0 and alvo.vida > 0: # Se ambos tiverem vida
            golpe = self.golpes[randrange(0, len(self.golpes))] # Sorteia um golpe
            print(f'[green]{self.nome}[/]({self.vida}) atacou [red]{alvo.nome}[/]({alvo.vida}) com o golpe [yellow]{golpe}[/]')
            alvo.receber_dano(forca) # Alvo receebe dano

        else:  # Se alguem ja estiver sem vida
            print(f'O ataque de {self.nome} --> {alvo.nome} não pode acontecer pois alguem, ja morreu')


    def receber_dano(self, dano):
        fator = randint(0, dano) # Sorteia até quanto de dano pode receber
        self.vida -= fator # Retira o dano da vida
        if self.vida < 0: #Se vida for menor que 0
            self.vida = 0 #vida so cehga até 0 (impende que tenha vida negativa)

        print(f'[blue]{self.nome}[/] recebeu [red]dano de {fator}[/]!') #Mensagem de dano recebido


    def status(self):

       conteudo = (f'[blue]Classe:[/] [yellow]{self.__class__.__name__}[/]\n'
                   f'[blue]Vida:[/] [yellow]{self.vida}[/]\n'
                   f'[blue]Golpes:[/] [yellow]{self.golpes}[/]\n')

       status = Panel(conteudo, title=self.nome)
       print(status)


    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
  def __init__(self, nome, vida):
    super().__init__(nome, vida)
    self.golpes = ['Corte Sísmico', 'Investida', 'Fúria do Colosso']

  def curar(self):
       fator = randint(1,100)
       self.vida += fator
       print(f'[blue]{self.nome}[/] enrolou ataduras no ferimento, [green]recuperou {fator} pontos de vida[/]')


class Mago(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ['Centelha Arcana', 'Prisão Etérea', 'Cataclismo Astral']


    def curar(self):
        fator = randint(1, 100)
        self.vida += fator
        print(f'[blue]{self.nome}[/] conjurou magia de cura no ferimento, [green]recuperou {fator} pontos de vida[/]')


class Assasino(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ['Corte das Sombras', 'Investida Sombria', 'Execução do Monarca']

    def curar(self):
        fator = randint(1,100)
        self.vida += fator
        print(f'[blue]{self.nome}[/] absorveu as sombras ao seu redor e  [green]recuperou {fator} pontos de vida[/]')
