from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class Funcionario(ABC): # CLASSE MÃE ABSTRATA

    sal_min = 1612
    inss = 7.5

    def __init__(self, nome, sal_bruto):
        self.nome = nome
        self.sal_bruto = sal_bruto
        self.salario_liquido = 0


    @abstractmethod
    def cal_salario(self):
        pass

    def analisa_salario(self):
        cont_sal_min = self.salario_liquido / Funcionario.sal_min #contador de salarios minimos

        conteudo = f'O salario de [blue]{self.nome}[/] Funcionario {self.__class__.__name__} é de [green]R${self.salario_liquido:.2f}[/] e corresponde á [yellow]{cont_sal_min:.1f} salarios minimos[/] '

        painel = Panel(conteudo, title='Analise de Salario')
        print(painel)

class Horista(Funcionario): # Classe filha -  Recebe herança

    def __init__(self, nome, valor_hora, horas_trabalhadas): # Metodo contrutor
        super().__init__(nome, sal_bruto=0) # pega atributos da classe mae
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def cal_salario(self):
        self.sal_bruto = self.valor_hora * self.horas_trabalhadas
        valor_descontado = Funcionario.inss * (self.sal_bruto / 100)
        self.salario_liquido = self.sal_bruto - valor_descontado


class Mensalista(Funcionario):
 # observe que aqui não precisa do init da filha ele vai usar o da mae
    #def __init__(self, nome, sal_bruto):
        #super().__init__(nome, sal_bruto)

    def cal_salario(self):
        valor_descontado = Funcionario.inss * (self.sal_bruto / 100)
        self.salario_liquido = self.sal_bruto - valor_descontado



