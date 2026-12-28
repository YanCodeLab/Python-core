from funcionarios import *
from rich import print

def main():

    f1 = Horista('Paula', 12, 200)
    f1.cal_salario()
    f1.analisa_salario()

    f2 = Mensalista('amanda', 9500)
    f2. cal_salario()
    f2.analisa_salario()


if __name__ == '__main__':
    main()

