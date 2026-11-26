# moinho

O moinho de três e o Achi, os dois jogos de alinhar três no tabuleiro de nove pontos,
resolvidos por inteiro em Python 3.10+, sem dependência nenhuma. São dezesseis variantes de
regra, todas as posições alcançáveis de cada uma resolvidas de trás para frente, e dois
juízes que não dividem código com a análise conferindo cada resposta.

## Os jogos

```
0 - 1 - 2
|   |   |
3 - 4 - 5
|   |   |
6 - 7 - 8
```

Cada jogador tem 3 peças (moinho de três) ou 4 (Achi, de Gana). Primeiro os dois se
alternam pondo uma peça num ponto vazio. Quem já pôs todas passa a mover: leva uma peça a
um ponto vazio vizinho. Quem faz três em linha ganha, e quem está na vez e não tem lance
perde. No Achi sobra um ponto vazio só, e todo o jogo de movimento acontece em volta dele.

As três chaves de regra, combinadas de todo jeito:

- **diagonais**: as duas diagonais contam como linha e como caminho;
- **movimento livre**: a peça vai para qualquer ponto vazio, não só para o vizinho;
- **sem abrir no centro**: a primeira peça da partida não pode ir no ponto 4, uma regra
  comum para tirar a vantagem de quem começa.

## Os quatro achados

- **No moinho de três com diagonais, quem começa ganha em 9 lances, mas só pelo centro.**
  Abrir num canto empata, e abrir no meio de um lado **perde**. Com o centro proibido, o
  jogo vira empate.
- **No Achi com diagonais, proibir o centro entrega a vitória ao outro.** Com o centro
  liberado, quem começa ganha em 11 lances, e só abrindo nele: as outras oito aberturas
  perdem. Com o centro proibido, quem começa perde em 12. A regra feita para tirar a
  vantagem de quem começa passa a vantagem inteira para o adversário.
- **O Achi com movimento vizinho não tem empate.** Nas quatro variantes, nenhuma das mais
  de 5.700 posições de cada uma empata. Sem diagonais, quem começa perde em 10 lances, abra
  onde abrir.
- **Com movimento livre, as oito variantes empatam.** Nenhuma combinação de peças,
  diagonais e centro tira o jogo do empate quando a peça pode ir para qualquer ponto vazio,
  nem mesmo no moinho com diagonais, que com movimento vizinho é vitória de quem começa.

## As dezesseis variantes

| peças | diagonais | movimento | abrir no centro | quem começa | lances | posições | ganha | perde | empata |
|---|---|---|---|---|---|---|---|---|---|
| 3 | sim | vizinho | pode | ganha | 9 | 5.390 | 2.997 | 1.185 | 1.208 |
| 3 | sim | vizinho | proibido | empata | - | 5.381 | 2.988 | 1.184 | 1.209 |
| 3 | sim | livre | pode | empata | - | 5.390 | 3.334 | 1.084 | 972 |
| 3 | sim | livre | proibido | empata | - | 5.381 | 3.330 | 1.084 | 967 |
| 3 | não | vizinho | pode | empata | - | 5.466 | 1.994 | 730 | 2.742 |
| 3 | não | vizinho | proibido | empata | - | 5.457 | 1.994 | 730 | 2.733 |
| 3 | não | livre | pode | empata | - | 5.470 | 2.502 | 522 | 2.446 |
| 3 | não | livre | proibido | empata | - | 5.461 | 2.502 | 522 | 2.437 |
| 4 | sim | vizinho | pode | ganha | 11 | 5.716 | 3.527 | 2.189 | 0 |
| 4 | sim | vizinho | proibido | perde | 12 | 5.707 | 3.518 | 2.189 | 0 |
| 4 | sim | livre | pode | empata | - | 5.768 | 2.960 | 1.680 | 1.128 |
| 4 | sim | livre | proibido | empata | - | 5.759 | 2.956 | 1.680 | 1.123 |
| 4 | não | vizinho | pode | perde | 10 | 5.886 | 3.714 | 2.172 | 0 |
| 4 | não | vizinho | proibido | perde | 10 | 5.877 | 3.709 | 2.168 | 0 |
| 4 | não | livre | pode | empata | - | 5.971 | 2.160 | 954 | 2.857 |
| 4 | não | livre | proibido | empata | - | 5.962 | 2.160 | 954 | 2.848 |

"Ganha", "perde" e "empata" são para quem está na vez em cada posição, e "lances" conta os
lances dos dois até o fim, com o vencedor apressando e o perdedor esticando.

## Aberturas

Valor para quem abre, ponto por ponto:

| variante | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| moinho, com diagonais | empata | perde | empata | perde | **ganha** | perde | empata | perde | empata |
| Achi, com diagonais | perde | perde | perde | perde | **ganha** | perde | perde | perde | perde |
| Achi, sem diagonais | perde | perde | perde | perde | perde | perde | perde | perde | perde |

## Os dois juízes

**O certificado** não calcula nada: pega a resposta pronta e confere, posição por posição,
que ela fecha com os filhos. Quem ganha tem um filho perdedor a exatamente um lance a menos,
e nenhum mais curto. Quem perde só tem filhos vencedores, e o mais longo está a um lance a
menos. Quem empata não tem filho perdedor e tem algum empatado. As posições finais são
julgadas de novo do zero. A bateria também estraga a resposta de propósito (troca um valor,
troca uma distância, inventa um empate) e exige que o certificado reclame.

**A varredura ingênua** esquece fila e contadores. Passa por todas as posições de novo e de
novo, decidindo o que dá para decidir pelos filhos, até uma passada não mudar nada. Nas
dezesseis variantes, as 90.042 posições saíram iguais às da análise retrógrada, e o
certificado não achou nenhuma posição ruim.

## O que as medidas me corrigiram

Nada quebrou. A análise, o certificado e a varredura ingênua concordaram na primeira rodada
nas dezesseis variantes, e os casos de cabeça da bateria (vizinhos, linhas, a peça que só
tem um lance) passaram como escritos. Como um juiz que nunca discorda pode não estar
medindo nada, a bateria tem os três testes que estragam a resposta e exigem que o
certificado reclame. Ele reclamou nos três.

## Rodar

```bash
pip install -e ".[dev]"
pytest
python -m moinho              # as dezesseis variantes
python -m moinho partida      # a partida perfeita do moinho de três
python -m moinho achi         # o Achi com e sem abrir no centro
python ferramentas/medidor.py
```

## Mapa

| arquivo | o que faz |
|---|---|
| `moinho/nucleo.py` | as regras, as posições alcançáveis e a análise retrógrada |
| `moinho/juiz.py` | o certificado e a varredura ingênua |
| `moinho/medidas.py` | resumo, aberturas, juízes e a partida perfeita |
| `testes/test_medidas.py` | os números acima, presos |

54 testes. MIT.
