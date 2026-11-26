"""Moinho de tres e Achi no tabuleiro de nove pontos, resolvidos de tras para frente."""

from .juiz import certificado, varredura_ingenua
from .nucleo import EMPATA, GANHA, INICIO, PERDE, Analise, Regras

__all__ = ["Analise", "EMPATA", "GANHA", "INICIO", "PERDE", "Regras",
           "certificado", "varredura_ingenua"]
