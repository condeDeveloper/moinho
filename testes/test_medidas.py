"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from moinho.medidas import aberturas, juizes, partida, resumo, todas_as_regras

INICIOS = {
    (3, True, False, False): ('ganha', 9),
    (3, True, False, True): ('empata', None),
    (3, True, True, False): ('empata', None),
    (3, True, True, True): ('empata', None),
    (3, False, False, False): ('empata', None),
    (3, False, False, True): ('empata', None),
    (3, False, True, False): ('empata', None),
    (3, False, True, True): ('empata', None),
    (4, True, False, False): ('ganha', 11),
    (4, True, False, True): ('perde', 12),
    (4, True, True, False): ('empata', None),
    (4, True, True, True): ('empata', None),
    (4, False, False, False): ('perde', 10),
    (4, False, False, True): ('perde', 10),
    (4, False, True, False): ('empata', None),
    (4, False, True, True): ('empata', None),
}


def test_quem_comeca_em_cada_variante():
    for r in todas_as_regras():
        s = resumo(*r)
        assert (s['inicio'], s['lances']) == INICIOS[r], r


def test_juizes_limpos_em_todas():
    for r in todas_as_regras():
        ruins, div, _ = juizes(*r)
        assert (ruins, div) == (0, 0), r


def test_moinho_com_diagonais():
    assert resumo(3, True, False, False) == {
        'posicoes': 5390, 'ganha': 2997, 'perde': 1185, 'empata': 1208,
        'inicio': 'ganha', 'lances': 9}


def test_meio_do_lado_perde_no_moinho():
    a = aberturas(3, True, False, False)
    assert [p for p in a if a[p] == 'ganha'] == [4]
    assert sorted(p for p in a if a[p] == 'perde') == [1, 3, 5, 7]
    assert sorted(p for p in a if a[p] == 'empata') == [0, 2, 6, 8]


def test_achi_com_movimento_vizinho_nao_tem_empate():
    for r in [(4, True, False, False), (4, True, False, True),
              (4, False, False, False), (4, False, False, True)]:
        assert resumo(*r)['empata'] == 0, r


def test_achi_so_o_centro_ganha():
    a = aberturas(4, True, False, False)
    assert [p for p in a if a[p] == 'ganha'] == [4]
    assert all(a[p] == 'perde' for p in a if p != 4)


def test_movimento_livre_sempre_empata():
    for r in todas_as_regras():
        if r[2]:
            assert resumo(*r)['inicio'] == 'empata', r


def test_partida_perfeita_do_moinho_tem_nove_lances():
    seq = partida(3, True, False, False)
    assert len(seq) == 10                    # o tabuleiro vazio e mais nove
    assert seq[1][4] == 1                    # abre no centro
