"""O tabuleiro de nove pontos, as regras e a analise retrograda.

Os pontos sao numerados assim:

    0 - 1 - 2
    |   |   |
    3 - 4 - 5
    |   |   |
    6 - 7 - 8

Cada jogador tem `pecas` pecas (3 no moinho de tres, 4 no Achi). Primeiro
eles se alternam pondo uma peca num ponto vazio. Quem ja pos todas passa a
MOVER: leva uma peca a um ponto vazio vizinho (ou a qualquer ponto vazio,
na variante `livre`). Quem faz tres em linha ganha. Quem esta na vez e nao
tem lance perde.

Variantes, todas combinaveis:

- `diagonais`: as duas diagonais contam como linha E como caminho;
- `livre`: no movimento, a peca vai para qualquer ponto vazio;
- `sem_centro`: o primeiro a jogar nao pode abrir no centro.

A analise retrograda parte das posicoes decididas e volta: uma posicao em
que algum lance leva a derrota do outro e vitoria; uma em que todos os lances
levam a vitoria do outro e derrota. O que sobra e empate por repeticao. A
distancia guardada e o numero de lances ate o fim com os dois jogando certo
(o vencedor apressa, o perdedor estica).
"""

from collections import deque

ORTOGONAIS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]
DIAGONAIS = [(0, 4, 8), (2, 4, 6)]

VIZ_ORTO = {
    0: (1, 3), 1: (0, 2, 4), 2: (1, 5),
    3: (0, 4, 6), 4: (1, 3, 5, 7), 5: (2, 4, 8),
    6: (3, 7), 7: (4, 6, 8), 8: (5, 7),
}
VIZ_DIAG = {0: (4,), 2: (4,), 6: (4,), 8: (4,), 4: (0, 2, 6, 8)}

GANHA, PERDE, EMPATA = 1, -1, 0


class Regras:
    def __init__(self, pecas=3, diagonais=True, livre=False, sem_centro=False):
        if pecas not in (3, 4):
            raise ValueError('pecas: 3 ou 4')
        self.pecas = pecas
        self.diagonais = diagonais
        self.livre = livre
        self.sem_centro = sem_centro
        self.linhas = ORTOGONAIS + (DIAGONAIS if diagonais else [])
        self.vizinhos = {}
        for p in range(9):
            v = list(VIZ_ORTO[p])
            if diagonais:
                v += list(VIZ_DIAG.get(p, ()))
            self.vizinhos[p] = tuple(sorted(v))

    def nome(self):
        partes = ['moinho de tres' if self.pecas == 3 else 'achi (4 pecas)']
        partes.append('com diagonais' if self.diagonais else 'sem diagonais')
        partes.append('movimento livre' if self.livre else 'movimento vizinho')
        if self.sem_centro:
            partes.append('sem abrir no centro')
        return ', '.join(partes)

    def tem_linha(self, tab, j):
        return any(tab[a] == j and tab[b] == j and tab[c] == j for a, b, c in self.linhas)

    def lances(self, tab, vez):
        """As posicoes seguintes, como tabuleiros (tuplas de 9 com 0, 1, 2)."""
        saida = []
        postas = tab.count(vez)
        if postas < self.pecas:
            primeira = sum(1 for x in tab if x) == 0
            for p in range(9):
                if tab[p] == 0:
                    if primeira and self.sem_centro and p == 4:
                        continue
                    novo = list(tab)
                    novo[p] = vez
                    saida.append(tuple(novo))
        else:
            for de in range(9):
                if tab[de] != vez:
                    continue
                destinos = range(9) if self.livre else self.vizinhos[de]
                for para in destinos:
                    if tab[para] == 0:
                        novo = list(tab)
                        novo[de] = 0
                        novo[para] = vez
                        saida.append(tuple(novo))
        return saida


INICIO = ((0,) * 9, 1)


class Analise:
    """Todas as posicoes alcancaveis, resolvidas de tras para frente.

    Uma posicao e `(tabuleiro, vez)`. `valor[pos]` e GANHA, PERDE ou EMPATA
    para quem esta na vez; `distancia[pos]` e o numero de lances ate o fim.
    """

    def __init__(self, regras):
        self.regras = regras
        self.filhos = {}
        self.valor = {}
        self.distancia = {}
        self._alcanca()
        self._resolve()

    def _alcanca(self):
        r = self.regras
        fila = deque([INICIO])
        self.filhos[INICIO] = None
        while fila:
            tab, vez = fila.popleft()
            outro = 3 - vez
            if r.tem_linha(tab, outro):
                self.filhos[(tab, vez)] = []        # o outro acabou de fechar linha
                self.valor[(tab, vez)] = PERDE
                self.distancia[(tab, vez)] = 0
                continue
            filhos = [(t, outro) for t in r.lances(tab, vez)]
            self.filhos[(tab, vez)] = filhos
            if not filhos:
                self.valor[(tab, vez)] = PERDE          # sem lance, perde
                self.distancia[(tab, vez)] = 0
            for f in filhos:
                if f not in self.filhos:
                    self.filhos[f] = None
                    fila.append(f)

    def _resolve(self):
        pais = {p: [] for p in self.filhos}
        for p, fs in self.filhos.items():
            for f in fs:
                pais[f].append(p)
        faltam = {p: len(fs) for p, fs in self.filhos.items()}
        fila = deque(p for p in self.filhos if p in self.valor)
        while fila:
            f = fila.popleft()
            vf, df = self.valor[f], self.distancia[f]
            for p in pais[f]:
                if p in self.valor:
                    continue
                if vf == PERDE:
                    # o primeiro filho perdedor a chegar e o mais curto: a fila
                    # anda em ordem de distancia
                    self.valor[p] = GANHA
                    self.distancia[p] = df + 1
                    fila.append(p)
                else:
                    faltam[p] -= 1
                    if faltam[p] == 0:
                        self.valor[p] = PERDE
                        self.distancia[p] = df + 1   # o ultimo a chegar e o mais longo
                        fila.append(p)
        for p in self.filhos:
            if p not in self.valor:
                self.valor[p] = EMPATA
                self.distancia[p] = None

    def inicio(self):
        return self.valor[INICIO], self.distancia[INICIO]

    def lances_vencedores(self, pos):
        return [f for f in self.filhos[pos] if self.valor[f] == PERDE]
