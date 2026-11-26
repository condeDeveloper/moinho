"""Os dois juizes nas dezesseis variantes, e um certificado que tem de reclamar."""

import pytest

from moinho.juiz import certificado, varredura_ingenua
from moinho.medidas import analise, todas_as_regras
from moinho.nucleo import EMPATA, GANHA, INICIO, PERDE, Analise, Regras


@pytest.mark.parametrize('regras', todas_as_regras())
def test_certificado_limpo(regras):
    assert certificado(analise(*regras)) == []


@pytest.mark.parametrize('regras', todas_as_regras())
def test_varredura_ingenua_concorda(regras):
    a = analise(*regras)
    valores, _ = varredura_ingenua(a)
    assert valores == a.valor


def test_certificado_pega_valor_trocado():
    a = Analise(Regras())
    a.valor[INICIO] = PERDE
    assert INICIO in certificado(a)


def test_certificado_pega_distancia_errada():
    a = Analise(Regras())
    a.distancia[INICIO] = 7
    assert INICIO in certificado(a)


def test_certificado_pega_empate_falso():
    a = Analise(Regras())
    a.valor[INICIO] = EMPATA
    assert INICIO in certificado(a)
    assert a.valor[INICIO] != GANHA
