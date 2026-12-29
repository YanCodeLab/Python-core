from personagens import *
from rich import print, inspect

def main():

    p1 = Mago('Atlas', 1000)
    p2 = Guerreiro('Joel', 5000 )

    p1.status()
    p2.status()

    p1.atacar(p2, 100)
    p2.atacar(p1, 100)
    p1.curar()
    p2.curar()

    p1.status()
    p2.status()


if __name__ == '__main__':
    main()