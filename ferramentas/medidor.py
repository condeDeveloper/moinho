"""Medidor: as tabelas do README em markdown. Todas as 16 variantes, em segundos.

    python ferramentas/medidor.py
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from moinho.medidas import aberturas, juizes, resumo, todas_as_regras  # noqa: E402


def sim(x):
    return 'sim' if x else 'nao'


def main():
    t0 = time.time()
    print('## As dezesseis variantes')
    print()
    print('| pecas | diagonais | movimento | abrir no centro | quem comeca | lances | posicoes | ganha | perde | empata |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for r in todas_as_regras():
        pecas, diag, livre, sem_centro = r
        s = resumo(*r)
        print('| %d | %s | %s | %s | %s | %s | %d | %d | %d | %d |' % (
            pecas, sim(diag), 'livre' if livre else 'vizinho', 'proibido' if sem_centro else 'pode',
            s['inicio'], '-' if s['lances'] is None else s['lances'],
            s['posicoes'], s['ganha'], s['perde'], s['empata']))

    print()
    print('## Os juizes')
    print()
    print('| pecas | diagonais | movimento | abrir no centro | certificado: posicoes ruins | varredura ingenua: divergencias | passadas |')
    print('|---|---|---|---|---|---|---|')
    for r in todas_as_regras():
        pecas, diag, livre, sem_centro = r
        ruins, div, passadas = juizes(*r)
        print('| %d | %s | %s | %s | %d | %d | %d |' % (
            pecas, sim(diag), 'livre' if livre else 'vizinho', 'proibido' if sem_centro else 'pode',
            ruins, div, passadas))

    print()
    print('## Aberturas (valor para quem abre, ponto 0 a 8)')
    print()
    for r in [(3, True, False, False), (4, True, False, False), (4, False, False, False)]:
        a = aberturas(*r)
        print('%s: %s' % (r, ' '.join('%d=%s' % (p, a[p]) for p in sorted(a))))

    print()
    print('medido em %.1f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
