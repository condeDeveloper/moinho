"""Linha de comando.

    python -m moinho              as dezesseis variantes, em uma linha cada
    python -m moinho partida      a partida perfeita do moinho de tres com diagonais
    python -m moinho achi         a do achi com diagonais, com e sem abrir no centro
"""

import sys

from .medidas import partida, resumo, todas_as_regras
from .nucleo import Regras

SIMBOLO = {0: '.', 1: 'X', 2: 'O'}


def desenha(tab):
    return '\n'.join('   ' + ' '.join(SIMBOLO[tab[3 * i + j]] for j in range(3)) for i in range(3))


def mostra_partida(regras):
    print(Regras(*regras).nome())
    s = resumo(*regras)
    print('quem comeca: %s%s' % (s['inicio'], '' if s['lances'] is None else ' em %d lances' % s['lances']))
    for i, tab in enumerate(partida(*regras)):
        print('lance %d' % i)
        print(desenha(tab))
    print()


def main():
    alvo = sys.argv[1] if len(sys.argv) > 1 else 'tudo'
    if alvo == 'partida':
        mostra_partida((3, True, False, False))
    elif alvo == 'achi':
        mostra_partida((4, True, False, False))
        mostra_partida((4, True, False, True))
    else:
        for r in todas_as_regras():
            s = resumo(*r)
            print('%-62s quem comeca %s%s' % (Regras(*r).nome(), s['inicio'],
                                             '' if s['lances'] is None else ' em %d' % s['lances']))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
