"""Dois juizes para a analise retrograda.

1. **O certificado.** Confere, posicao por posicao, que a resposta e
   coerente com os filhos: quem ganha tem um filho perdedor a um lance a
   menos e nenhum mais curto; quem perde so tem filhos vencedores e o mais
   longo esta a um lance a menos; quem empata nao tem filho perdedor e tem
   algum filho empatado. As posicoes finais sao julgadas de novo do zero:
   linha fechada pelo outro, ou nenhum lance.

2. **A varredura ingenua.** Esquece fila e contadores: passa por todas as
   posicoes, de novo e de novo, decidindo o que da para decidir pelos
   filhos, ate uma passada nao mudar nada. Demora mais, e nao divide uma
   linha de codigo com a retrograda alem das regras do jogo.
"""

from .nucleo import EMPATA, GANHA, PERDE


def certificado(analise):
    """Lista de posicoes em que a resposta nao fecha com os filhos (vazia = ok)."""
    r = analise.regras
    ruins = []
    for pos, filhos in analise.filhos.items():
        tab, vez = pos
        v = analise.valor[pos]
        d = analise.distancia[pos]
        fim = r.tem_linha(tab, 3 - vez) or not r.lances(tab, vez)
        if fim:
            if v != PERDE or d != 0:
                ruins.append(pos)
            continue
        vf = [analise.valor[f] for f in filhos]
        df = [analise.distancia[f] for f in filhos]
        if v == GANHA:
            perdedores = [x for x, w in zip(df, vf) if w == PERDE]
            if not perdedores or min(perdedores) != d - 1:
                ruins.append(pos)
        elif v == PERDE:
            if any(w != GANHA for w in vf) or max(df) != d - 1:
                ruins.append(pos)
        else:
            if any(w == PERDE for w in vf) or not any(w == EMPATA for w in vf):
                ruins.append(pos)
    return ruins


def varredura_ingenua(analise):
    """Os valores de novo, por passadas repetidas. Devolve `(valores, passadas)`."""
    r = analise.regras
    filhos = analise.filhos
    valor = {}
    for pos in filhos:
        tab, vez = pos
        if r.tem_linha(tab, 3 - vez) or not filhos[pos]:
            valor[pos] = PERDE
    passadas = 0
    mudou = True
    while mudou:
        mudou = False
        passadas += 1
        for pos, fs in filhos.items():
            if pos in valor:
                continue
            if any(valor.get(f) == PERDE for f in fs):
                valor[pos] = GANHA
                mudou = True
            elif all(valor.get(f) == GANHA for f in fs):
                valor[pos] = PERDE
                mudou = True
    for pos in filhos:
        valor.setdefault(pos, EMPATA)
    return valor, passadas
