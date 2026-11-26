"""As tabelas do README: as dezesseis variantes, resolvidas e julgadas."""

from collections import Counter
from functools import lru_cache

from .juiz import certificado, varredura_ingenua
from .nucleo import EMPATA, GANHA, INICIO, PERDE, Analise, Regras

NOME_VALOR = {GANHA: 'ganha', PERDE: 'perde', EMPATA: 'empata'}


def todas_as_regras():
    saida = []
    for pecas in (3, 4):
        for diagonais in (True, False):
            for livre in (False, True):
                for sem_centro in (False, True):
                    saida.append((pecas, diagonais, livre, sem_centro))
    return saida


@lru_cache(maxsize=None)
def analise(pecas, diagonais, livre, sem_centro):
    return Analise(Regras(pecas, diagonais, livre, sem_centro))


def aberturas(pecas, diagonais, livre, sem_centro):
    """Para cada ponto da primeira peca: o valor para quem abriu."""
    a = analise(pecas, diagonais, livre, sem_centro)
    saida = {}
    for f in a.filhos[INICIO]:
        ponto = f[0].index(1)
        # o valor do filho e para o outro; para quem abriu, inverte
        saida[ponto] = NOME_VALOR[-a.valor[f]]
    return saida


def resumo(pecas, diagonais, livre, sem_centro):
    a = analise(pecas, diagonais, livre, sem_centro)
    v, d = a.inicio()
    c = Counter(a.valor.values())
    return {
        'posicoes': len(a.valor),
        'ganha': c.get(GANHA, 0),
        'perde': c.get(PERDE, 0),
        'empata': c.get(EMPATA, 0),
        'inicio': NOME_VALOR[v],
        'lances': d,
    }


def juizes(pecas, diagonais, livre, sem_centro):
    """`(posicoes ruins no certificado, divergencias da varredura ingenua, passadas)`."""
    a = analise(pecas, diagonais, livre, sem_centro)
    ruins = certificado(a)
    ing, passadas = varredura_ingenua(a)
    div = sum(1 for p in a.valor if ing[p] != a.valor[p])
    return len(ruins), div, passadas


def partida(pecas, diagonais, livre, sem_centro):
    """Uma partida com os dois jogando certo, ate o fim (ou 12 lances se empata)."""
    a = analise(pecas, diagonais, livre, sem_centro)
    pos = INICIO
    seq = [pos[0]]
    for _ in range(40):
        fs = a.filhos[pos]
        if not fs:
            break
        v = a.valor[pos]
        if v == GANHA:
            pos = min((f for f in fs if a.valor[f] == PERDE), key=lambda f: (a.distancia[f], f))
        elif v == PERDE:
            pos = max(fs, key=lambda f: (a.distancia[f], f))
        else:
            if len(seq) > 12:
                break
            pos = min(f for f in fs if a.valor[f] == EMPATA)
        seq.append(pos[0])
    return seq
