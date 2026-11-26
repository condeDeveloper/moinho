"""Regras e analise em casos que se conferem de cabeca."""

import pytest

from moinho.nucleo import EMPATA, GANHA, INICIO, PERDE, Analise, Regras


def test_vizinhos_com_e_sem_diagonais():
    assert Regras(diagonais=False).vizinhos[4] == (1, 3, 5, 7)
    assert Regras(diagonais=True).vizinhos[4] == (0, 1, 2, 3, 5, 6, 7, 8)
    assert Regras(diagonais=True).vizinhos[1] == (0, 2, 4)


def test_linhas():
    assert len(Regras(diagonais=True).linhas) == 8
    assert len(Regras(diagonais=False).linhas) == 6


def test_diagonal_so_vale_com_diagonais():
    tab = (1, 0, 0, 0, 1, 0, 0, 0, 1)
    assert Regras(diagonais=True).tem_linha(tab, 1)
    assert not Regras(diagonais=False).tem_linha(tab, 1)


def test_primeiro_lance_tem_nove_aberturas_ou_oito():
    assert len(Regras().lances(INICIO[0], 1)) == 9
    assert len(Regras(sem_centro=True).lances(INICIO[0], 1)) == 8


def test_centro_proibido_so_na_primeira_peca():
    r = Regras(sem_centro=True)
    tab = (1, 0, 0, 0, 0, 0, 0, 0, 0)
    assert any(t[4] == 2 for t in r.lances(tab, 2))


def test_movimento_so_depois_de_por_todas():
    r = Regras(pecas=3)
    tab = (1, 2, 1, 2, 0, 0, 0, 0, 0)       # cada um pos duas
    assert all(sum(1 for x in t if x) == 5 for t in r.lances(tab, 1))


def test_movimento_vizinho_e_livre():
    tab = (1, 1, 2, 2, 2, 1, 0, 0, 0)       # tres de cada, vez do 1
    vizinho = Regras(diagonais=False).lances(tab, 1)
    livre = Regras(diagonais=False, livre=True).lances(tab, 1)
    # vizinho: so a peca do 5 anda, para o 8
    assert vizinho == [(1, 1, 2, 2, 2, 0, 0, 0, 1)]
    assert len(livre) == 9                  # tres pecas, tres vazios


def test_pecas_invalidas():
    with pytest.raises(ValueError):
        Regras(pecas=5)


def test_linha_do_outro_e_derrota_imediata():
    a = Analise(Regras())
    for (tab, vez), v in a.valor.items():
        if Regras().tem_linha(tab, 3 - vez):
            assert v == PERDE
            assert a.distancia[(tab, vez)] == 0


def test_inicio_do_moinho_com_diagonais():
    a = Analise(Regras(3, True, False, False))
    assert a.inicio() == (GANHA, 9)


def test_inicio_sem_diagonais_empata():
    a = Analise(Regras(3, False, False, False))
    assert a.inicio() == (EMPATA, None)
